# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Recompute the effects printed in the "Known model limits" section of the README.

Purpose
-------
Compares the 36-month gap (IBM Cloud minus AWS) under each known limit with the number the
README prints. Some cases change the configuration or ``src/tco.py`` in memory and run the published cost
model; backup, object tier, whole hosts, standby product and load balancer are computed beside
it from the captured prices, and requests from a fixed USD 0.28 per million. The published tables are not written.

How to run
----------
``python3 -m unittest discover -s tests -p test_known_limits.py`` from the repository root.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/block-storage-tco
"""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

import tco  # noqa: E402

CFG = tco.carregar()
README = (RAIZ / "README.md").read_text(encoding="utf-8")
GENERAL = "gen2-volume-general-purpose"
HOURS = tco.HORAS_MES
MONTHS = tco.MESES


def gap(phase: int, cfg: dict = CFG) -> float:
    """Return the 36-month gap, IBM Cloud minus AWS, at the published sizing."""
    ibm, aws = (tco.cenario(cfg, n, phase, 1.0)["total_36m"] for n in ("ibm", "aws"))
    return ibm - aws


def block(phase: int, cfg: dict) -> float:
    """Return the block-storage part of the gap."""
    ibm, aws = (tco.cenario(cfg, n, phase, 1.0)["tco"]["bloco"] for n in ("ibm", "aws"))
    return ibm - aws


BASE = {phase: gap(phase) for phase in (1, 2)}


def with_general_disks(servers: tuple[str, ...] | None) -> dict:
    """Return a configuration whose named servers (``None`` = all) use general-purpose disks."""
    cfg = dict(CFG)
    cfg["projeto"] = copy.deepcopy(CFG["projeto"])
    for entry in cfg["projeto"]["de_para"]:
        if servers is None or entry["id"] in servers:
            entry["fase1_ibm"]["disco"] = GENERAL
    return cfg


def growth(item: str) -> float:
    """Return the monthly growth rate declared for ``bloco`` or ``objeto``."""
    return CFG["premissas"]["dados_e_trafego"][f"{item}_crescimento_mes_pct"] / 100


def factor(rate: float) -> float:
    """Return the sum of ``(1 + rate) ** m`` over the horizon."""
    return ((1 + rate) ** MONTHS - 1) / rate


def disk_patches(per_volume: bool, monthly: bool) -> list:
    """Patch the block price: allowance counted per volume, quantities priced month by month."""
    aws, phase1, kube = tco.Modelo.disco_aws, tco.Modelo.fase1, tco.Modelo.kubernetes
    rate = growth("bloco")

    def disk(self, kind, gb):
        n = getattr(self, "_volumes", 1) if per_volume else 1
        months = range(MONTHS) if monthly else [None]
        cost = sum(aws(self, kind, gb * (1 + rate) ** (m or 0) / n)[0] * n for m in months) / (
            factor(rate) if monthly else 1
        )
        return (cost, *aws(self, kind, gb)[1:])

    def phase1_n(self, cloud, server, target, mult):
        self._volumes = target.get("instancias", 1)
        return phase1(self, cloud, server, target, mult)

    def kube_n(self, cloud, server, vcpu, ram, n):
        self._volumes = n
        return kube(self, cloud, server, vcpu, ram, n)

    return [
        mock.patch.object(tco.Modelo, "disco_aws", disk),
        mock.patch.object(tco.Modelo, "fase1", phase1_n),
        mock.patch.object(tco.Modelo, "kubernetes", kube_n),
    ]


def backup_effect() -> float:
    """Return the phase 1 effect of letting the backup copy grow with the disks."""
    total = 0.0
    for cloud, sign in (("ibm", 1), ("aws", -1)):
        month = tco.cenario(CFG, cloud, 1, 1.0)["mensal"]["backup"]
        total += sign * month * (factor(growth("bloco")) - MONTHS)
    return total


def s3_effect() -> float:
    """Return the effect of pricing S3 month by month, across its first tier."""
    rate = growth("objeto")
    gb = CFG["premissas"]["dados_e_trafego"]["objeto_armazenado_tb"] * tco.GB_POR_TB
    price = CFG["catalogo"].aws_um(
        "AmazonS3", lambda a: a.get("usagetype") == "SAE1-TimedStorage-ByteHrs"
    )
    monthly = sum(price.custo(gb * (1 + rate) ** m) for m in range(MONTHS))
    return price.custo(gb) * factor(rate) - monthly


class TestKnownLimits(unittest.TestCase):
    """Every effect with a number in the table comes out of the published model."""

    def printed(self, value: float, expected: float, signed: bool = True) -> None:
        """Assert the value to the cent and its presence in the README."""
        self.assertAlmostEqual(value, expected, delta=0.0051)
        text = f"{abs(expected):,.2f}"
        self.assertIn(("+" if expected > 0 else "−") * signed + text, README)

    def under(self, patches: list, phase: int, cfg: dict = CFG) -> float:
        """Return the gap of a phase with the patches applied."""
        for p in patches:
            p.start()
        try:
            return gap(phase, cfg)
        finally:
            for p in patches:
                p.stop()

    def test_two_databases_on_general_purpose_disks(self) -> None:
        """AWS stays cheaper and block storage stays above the whole gap."""
        cfg = with_general_disks(("banco-1", "banco-5"))
        for phase, effect, left in ((1, -87667.81, 10164.35), (2, -65344.01, 63102.86)):
            self.printed(gap(phase, cfg) - BASE[phase], effect)
            self.printed(gap(phase, cfg), left, signed=False)
            self.assertGreater(block(phase, cfg), gap(phase, cfg))
        self.assertAlmostEqual(block(1, cfg), 22838.79, delta=0.0051)

    def test_every_server_on_general_purpose_disks(self) -> None:
        """Sensitivity test: phase 1 reverses and IBM Cloud is the cheaper provider."""
        cfg = with_general_disks(None)
        self.assertLess(gap(1, cfg), 0)
        self.printed(gap(1, cfg), -25669.61, signed=False)
        self.printed(gap(2, cfg), 56721.61, signed=False)

    def test_general_disks_from_the_price_records(self) -> None:
        """The block line of both cases from the price records; the other lines come from the model."""
        prices = RAIZ / "data" / "precos" / "api"

        def ibm(plan: str) -> float:
            body = json.loads(
                (prices / f"ibm-is.volume-{plan}-br-sao-2026-08-13.json").read_text("utf-8")
            )
            (metric,) = body["precos_no_pais"].values()
            ((_, unit),) = metric["faixas"]
            return unit * 730

        ec2 = json.loads((prices / "aws-AmazonEC2-sa-east-1-2026-08-13.json").read_text("utf-8"))
        ec2 = ec2.get("conteudo", ec2)

        def aws(usage: str) -> float:
            (sku,) = (
                k for k, v in ec2["products"].items() if v["attributes"].get("usagetype") == usage
            )
            (term,) = ec2["terms"]["OnDemand"][sku].values()
            (dimension,) = term["priceDimensions"].values()
            return float(dimension["pricePerUnit"]["USD"])

        general, fast = ibm("gen2-volume-general-purpose"), ibm("gen2-volume-10iops-tier")
        gp3, iops = aws("SAE1-EBS:VolumeUsage.gp3"), aws("SAE1-EBS:VolumeP-IOPS.gp3")
        case = json.loads((RAIZ / "configs" / "caso-xyz.json").read_text("utf-8"))["servidores"]
        plan = json.loads((RAIZ / "configs" / "projeto-tecnico.json").read_text("utf-8"))
        target = {e["id"]: e["fase1_ibm"] for e in plan["de_para"]}
        months = sum(1.015**m for m in range(36))

        def difference(all_general: bool) -> float:
            total = 0.0
            for server in case:
                disk = target[server["id"]]
                gb = server["armazenamento_gb"] * disk.get("instancias", 1)
                quick = not all_general and disk["disco"] != "gen2-volume-general-purpose"
                paid_iops = max(0, gb * (10 if quick else 3) - 3000)
                total += gb * (fast if quick else general) - gb * gp3 - paid_iops * iops
            return total * months

        self.assertAlmostEqual(difference(False), 110506.60, delta=0.0051)
        other_lines = BASE[1] - block(1, CFG)
        self.assertAlmostEqual(difference(True) + other_lines, -25669.61, delta=0.0051)

    def test_replicated_storage(self) -> None:
        """DocumentDB billed once or at two copies; Redis without disk."""
        original = tco.Modelo.gerenciado_aws

        def copies(k):
            def managed(self, server, service, vcpu, ram, gb):
                total, disk, *rest = original(self, server, service, vcpu, ram, gb)
                if service == "DocumentDB":
                    disk = disk / self.replicas_aws(server["id"]) * k
                return (total, disk, *rest)

            return [mock.patch.object(tco.Modelo, "gerenciado_aws", managed)]

        self.printed(self.under(copies(1), 2) - BASE[2], 18396.03)
        self.printed(self.under(copies(2), 2) - BASE[2], 9198.01)
        cfg = dict(CFG)
        cfg["membros"] = copy.deepcopy(CFG["membros"])
        cfg["membros"]["multiplicador_de_disco_por_motor"]["redis"] = 0
        self.printed(gap(2, cfg) - BASE[2], -5940.70)

    def test_readable_standby_product(self) -> None:
        """MySQL on the captured three-instance product instead of three single instances."""
        products = CFG["catalogo"].aws_produtos(
            "AmazonRDS",
            lambda a: (
                a.get("databaseEngine") == "MySQL"
                and a.get("deploymentOption") == "Multi-AZ (readable standbys)"
            ),
        )
        price = {a["instanceType"]: t.preco for a, t in products if a.get("instanceType")}
        single = tco.Modelo(CFG).escada(
            ("aws", "rds", ("MySQL", "Single-AZ", "No license required"))
        )
        effect = 0.0
        for vcpu, ram, kind in ((4, 16, "db.m5d.xlarge"), (8, 32, "db.m5d.2xlarge")):
            unit = tco.escolher(single, vcpu, ram, kind)["usd_hora"]
            effect -= (price[kind] - 3 * unit) * HOURS * MONTHS
        self.printed(effect, -13718.16)

    def test_allowance_and_growth(self) -> None:
        """The two effects alone and together, in phase 1 and in phase 2."""
        self.printed(self.under(disk_patches(True, False), 1) - BASE[1], 1347.37)
        self.printed(self.under(disk_patches(False, True), 1) - BASE[1], -1330.47)
        self.printed(self.under(disk_patches(True, True), 1) - BASE[1], -304.47)
        self.printed(self.under(disk_patches(True, True), 2) - BASE[2], -15.10)

    def test_backup_and_object_tier(self) -> None:
        """Backup growing with the disks, and S3 crossing its first tier."""
        self.printed(backup_effect(), -659.74)
        self.printed(s3_effect(), 23.75)

    def test_phase_1_corrections_together(self) -> None:
        """Two databases on general disks, allowance, growth, backup and S3 in one run."""
        cfg = with_general_disks(("banco-1", "banco-5"))
        together = self.under(disk_patches(True, True), 1, cfg) + backup_effect() + s3_effect()
        self.printed(together, 8519.26, signed=False)

    def test_smallest_size_first(self) -> None:
        """The pre-registered order of the size choice: capacity first, then price."""

        def smallest(ladder, vcpu, ram, where):
            fits = [d for d in ladder if d["vcpu"] >= vcpu and d["ram"] >= ram]
            if not fits:
                raise LookupError(where)
            return min(
                fits, key=lambda d: (d["vcpu"], d["ram"], d.get("usd_hora", d.get("usd_mes")))
            )

        patch = [mock.patch.object(tco, "escolher", smallest)]
        self.assertAlmostEqual(self.under(patch, 1), BASE[1], places=2)
        self.printed(self.under(patch, 2) - BASE[2], -1208.88)

    def test_managed_databases_by_resource(self) -> None:
        """Redis 2-8 and PostgreSQL 6-24 at the per-vCPU and per-GB rates, two members each."""
        effect = 0.0
        for engine, vcpu, ram, host in (
            ("redis", 2, 8, "databases-for-redis-4-16"),
            ("postgresql", 6, 24, "postgresql-isolated-8-32"),
        ):
            rates = {
                k: v["faixas"][0][1]
                for k, v in CFG["catalogo"]
                .metricas_ibm(f"databases-for-{engine}", "standard")
                .items()
            }
            prefix = f"databases-for-{engine}"
            by_resource = vcpu * rates[f"{prefix}-cpu"] + ram * rates[f"{prefix}-ram"]
            effect -= (rates[host] - by_resource) * 2 * MONTHS
        self.printed(effect, -16842.72)

    def test_units_and_load_balancer_base(self) -> None:
        """One terabyte as 1,000 GB, and the load balancer without the serverless traffic."""
        patch = [mock.patch.object(tco, "GB_POR_TB", 1000)]
        for phase in (1, 2):
            self.printed(self.under(patch, phase) - BASE[phase], 161.41)
        rate = CFG["catalogo"].ibm("is.load-balancer", "gen2-load-balancer", "data-processed")
        self.printed(-rate.preco * 0.71 * tco.GB_POR_TB * MONTHS, -304.92)

    def test_documentdb_requests_that_close_the_gap(self) -> None:
        """At USD 0.28 per million requests, the sustained rate that consumes the phase 2 gap."""
        per_100 = 0.28 * 100 * 3600 * HOURS / 1e6 * MONTHS
        self.printed(per_100, 2649.02, signed=False)
        self.assertEqual(round(BASE[2] / per_100 * 100, -2), 4800)
        self.assertIn("about 4,800", README)


if __name__ == "__main__":
    unittest.main()
