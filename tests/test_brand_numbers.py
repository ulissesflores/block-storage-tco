# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the published numbers, and only those.

Purpose
-------
Locks three things: (1) ``assets/brand/facts.json`` and every picture are what
``assets/brand/make_brand.py`` produces from the CSV tables today; (2) each of the five
README files prints the headline numbers, formatted for its language; (3) the five files
are structurally equal (same numbers, same link targets, same sections, tables and
pictures), so a translation cannot drift from the English text.

How to run
----------
``python3 -m unittest discover -s tests`` from the repository root.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/block-storage-tco
"""

from __future__ import annotations

import csv
import importlib.util
import json
import re
import unittest
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRAND = RAIZ / "assets" / "brand"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}

_spec = importlib.util.spec_from_file_location("make_brand", BRAND / "make_brand.py")
mb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mb)

NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
ALVO = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')


def _rows(nome: str) -> list[dict]:
    """Read one CSV table of ``output/tabelas``."""
    with (RAIZ / "output" / "tabelas" / nome).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _normaliza(tok: str) -> str:
    """One form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = tok.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _perfil(texto: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, link targets and structure of a README, comparable across languages."""
    texto = texto.replace("\u200e", "")
    sem_link = ALVO.sub(" ", texto)
    sem_link = re.sub(r"https?://\S+", " ", sem_link)
    sem_link = re.sub(r"`[^`]*`", " ", sem_link)
    nums = Counter(_normaliza(t) for t in NUM.findall(sem_link))
    alvos = Counter(
        a or b
        for a, b in ALVO.findall(texto)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not (a or b).startswith("https://ulissesflores.com/")
        and not re.search(r"assets/brand/(banner|cards|gap)-", a or b)
    )
    linhas = texto.split("\n")
    estrutura = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in linhas),
            "table rows": sum(ln.startswith("|") for ln in linhas),
            "pictures": texto.count("<picture>"),
            "code blocks": texto.count("```") // 2,
            "callouts": sum(ln.startswith("> [!") for ln in linhas),
        }
    )
    return nums, alvos, estrutura


class TestFatosDaArte(unittest.TestCase):
    """The pictures are generated from the tables, never typed."""

    def test_facts_json_e_o_que_o_gerador_mede_hoje(self) -> None:
        gravado = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado, json.loads(json.dumps(mb.measure())))

    def test_manchetes_batem_com_as_tabelas(self) -> None:
        f = mb.measure()
        resumo = {
            (r["fase"], r["nuvem"]): float(r["total_36m_usd"])
            for r in _rows("tco-resumo.csv")
            if r["metodo"] == "iso-especificacao"
        }
        self.assertAlmostEqual(f["gap"]["1/bloco"], 110506.5956, places=3)
        self.assertAlmostEqual(f["gap"]["2/bloco"], 216751.4952, places=3)
        self.assertAlmostEqual(
            f["total_gap"]["1"], resumo[("1", "ibm")] - resumo[("1", "aws")], places=2
        )
        self.assertAlmostEqual(
            f["total_gap"]["2"], resumo[("2", "ibm")] - resumo[("2", "aws")], places=2
        )
        self.assertEqual((f["sweep_points"], f["sweep_same_winner"]), (14, 14))

    def test_toda_figura_existe_nos_cinco_idiomas_e_dois_temas(self) -> None:
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo in ("banner", "cards", "gap"):
                    arq = BRAND / f"{tipo}-{lang}-{tema}.svg"
                    self.assertTrue(arq.is_file(), arq.name)
                    self.assertIn("<title>", arq.read_text(encoding="utf-8"))

    def test_figuras_sao_as_que_o_gerador_escreveria(self) -> None:
        f = mb.measure()
        for lang in LANGS:
            for tema in ("light", "dark"):
                self.assertEqual(
                    (BRAND / f"cards-{lang}-{tema}.svg").read_text(encoding="utf-8"),
                    mb.cards(lang, tema, f),
                    f"cards {lang} {tema}",
                )
                self.assertEqual(
                    (BRAND / f"gap-{lang}-{tema}.svg").read_text(encoding="utf-8"),
                    mb.chart(lang, tema, f),
                    f"gap {lang} {tema}",
                )
                self.assertEqual(
                    (BRAND / f"banner-{lang}-{tema}.svg").read_text(encoding="utf-8"),
                    mb.banner(lang, tema),
                    f"banner {lang} {tema}",
                )


class TestReadmes(unittest.TestCase):
    """The five README files print the same published numbers."""

    def test_manchetes_em_cada_idioma(self) -> None:
        f = mb.measure()
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            esperado = [
                mb.fmt(f["gap"]["1/bloco"], lang, 2),
                mb.fmt(f["gap"]["2/bloco"], lang, 2),
                mb.fmt(f["total_gap"]["1"], lang, 2),
                mb.fmt(f["total_gap"]["2"], lang, 2),
                mb.fmt(abs(f["gap"]["1/compute"]), lang, 2),
            ]
            for s in esperado:
                self.assertIn(s.replace("\u200e", ""), texto.replace("\u200e", ""), nome)

    def test_contagem_de_testes_e_de_arquivos(self) -> None:
        f = mb.measure()
        prov = json.loads((RAIZ / "provenance.json").read_text(encoding="utf-8"))
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertIn(f"-{f['tests']}_passing-", texto, nome)
            self.assertIn(str(prov["nfiles"]), texto, nome)

    def test_numero_velho_da_v1_6_nao_volta(self) -> None:
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertNotIn("337,257", texto)
            self.assertNotIn("337.257", texto)

    def test_veredito_da_grade_como_no_arquivo(self) -> None:
        ver = _rows("tese-veredito.csv")[0]
        self.assertEqual((ver["violacoes"], ver["pontos_avaliados"]), ("8", "24"))
        mults = {
            r["multiplicador"]
            for r in _rows("tese-grade-deltas.csv")
            if float(r["delta_pct_entre_metodos"]) >= 10
        }
        self.assertEqual(mults, {"2.5000", "3.0000"})

    def test_seletor_de_idiomas_e_destaque_do_corrente(self) -> None:
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for outro, arq in LANGS.items():
                if outro == lang:
                    self.assertNotIn(f"]({arq})", texto.split("</div>")[0], nome)
                else:
                    self.assertIn(f"]({arq})", texto.split("</div>")[0], nome)

    def test_paridade_com_o_ingles(self) -> None:
        n_en, a_en, e_en = _perfil((RAIZ / LANGS["en"]).read_text(encoding="utf-8"))
        for lang, nome in LANGS.items():
            if lang == "en":
                continue
            n, a, e = _perfil((RAIZ / nome).read_text(encoding="utf-8"))
            self.assertEqual(dict(n_en - n), {}, f"{nome}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{nome}: numbers added")
            self.assertEqual(dict(a_en - a), {}, f"{nome}: link targets missing")
            self.assertEqual(dict(a - a_en), {}, f"{nome}: link targets added")
            self.assertEqual(dict(e_en), dict(e), f"{nome}: structure differs")

    def test_pagina_do_site_no_idioma(self) -> None:
        """Each README links the page of this repository in its own language."""
        prefixo = {"en": "en/", "pt-BR": "", "es": "es/", "it": "it/", "he": "he/"}
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            url = f"https://ulissesflores.com/{prefixo[lang]}repositorios/block-storage-tco"
            self.assertEqual(texto.count(f"]({url})"), 1, nome)

    def test_todo_arquivo_local_citado_existe(self) -> None:
        """Every local image, link or recording a README names exists in the tree."""
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for a, b in ALVO.findall(texto):
                alvo = (a or b).split("#")[0]
                if not alvo or re.match(r"[a-z]+:", alvo):
                    continue
                self.assertTrue(
                    (RAIZ / alvo).exists(), f"{nome} names {alvo}, which does not exist"
                )


if __name__ == "__main__":
    unittest.main()
