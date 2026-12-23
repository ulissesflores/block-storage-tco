# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, the finding cards and the gap chart from the published tables.

Purpose
-------
Every picture in the README is generated here, in five languages (en, pt-BR, es, it, he) and
two themes (light, dark). No number is typed: each one is read from the CSV files that
``run_all.py`` regenerates from the frozen price bodies, written to ``facts.json`` and locked
by ``tests/test_brand_numbers.py``.

Claim map ("no picture without a claim")
----------------------------------------
- card 1 and chart, phase 1 block-storage row: block-storage difference over 36 months
  (``output/tabelas/decomposicao-do-gap.csv``).
- card 2 and chart total row: the gap between the providers (``output/tabelas/tco-resumo.csv``).
- card 3: the phase 1 gap when `banco-1` and `banco-5` use general-purpose disks, run on the published model.
- card 4: sensitivity test, the phase 1 gap when every server uses general-purpose disks, run on the published
  model (``src/tco.py``); ``tests/test_known_limits.py`` checks the same number.
- chart: the per-item decomposition of the gap, both phases, on one common scale.

Inputs
------
``output/tabelas/*.csv`` of this repository.

Outputs
-------
``assets/brand/facts.json``, ``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``,
``gap-<lang>-<theme>.svg``.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/block-storage-tco
"""

# ruff: noqa: E501  (the long lines are display strings in five languages)

from __future__ import annotations

import copy
import csv
import json
import sys
import unittest
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TABLES = ROOT / "output" / "tabelas"
OUT = Path(__file__).resolve().parent

sys.path.insert(0, str(ROOT / "src"))
import tco  # noqa: E402

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}

#: Items drawn in the chart, in display order (the ``item_custo`` key of the CSV).
ITEMS = [
    "bloco",
    "compute",
    "objeto",
    "egress",
    "premio-gerenciado",
    "backup",
    "rede-ip-balanceador",
    "ia",
]

TEXT = {
    "en": dict(
        rtl=False,
        thousands=",",
        decimal=".",
        title="Block storage decides the bill",
        tag="In phase 1, block storage alone differs by more than the whole gap between the providers. Sensitivity test: with slower disks, the ranking reverses.",
        chips="IBM Cloud br-sao vs AWS sa-east-1  ·  prices captured 2026-08-13  ·  sealed SHA-256 chain",
        cards=[
            "USD, block-storage difference over 36 months (phase 1)",
            "USD, total gap between the providers (phase 1)",
            "USD, phase 1 gap with general-purpose disks on two database servers",
            "USD, sensitivity test: phase 1 with general-purpose disks on all servers; IBM is cheaper",
        ],
        chart_title="Where the 36-month gap comes from (USD, IBM Cloud minus AWS)",
        phase="Phase",
        p1="lift-and-shift",
        p2="modernisation",
        total="Total gap",
        right="IBM Cloud costs more",
        left="AWS costs more",
        items={
            "bloco": "Block storage",
            "compute": "Compute",
            "objeto": "Object storage",
            "egress": "Data transfer out",
            "premio-gerenciado": "Managed-service surcharge",
            "backup": "Backup",
            "rede-ip-balanceador": "Load balancers",
            "ia": "AI layer",
        },
        alt_chart="Per-item decomposition of the 36-month gap between IBM Cloud and AWS in both "
        "phases: block storage is {b1} USD in phase 1 against a total gap of {t1} USD, "
        "and {b2} USD in phase 2 against {t2} USD",
    ),
    "pt-BR": dict(
        rtl=False,
        thousands=".",
        decimal=",",
        title="O armazenamento em bloco decide a conta",
        tag="Na fase 1, só o armazenamento em bloco difere mais que a diferença total. Teste de sensibilidade: com discos mais lentos, a ordem se inverte.",
        chips="IBM Cloud br-sao vs AWS sa-east-1  ·  preços capturados em 13/08/2026  ·  cadeia SHA-256 selada",
        cards=[
            "USD, diferença do armazenamento em bloco em 36 meses (fase 1)",
            "USD, diferença total entre os provedores (fase 1)",
            "USD, diferença da fase 1 com discos de uso geral em dois servidores de banco de dados",
            "USD, sensibilidade: fase 1 com discos de uso geral em todos os servidores; IBM é mais barata",
        ],
        chart_title="De onde vem a diferença de 36 meses (USD, IBM Cloud menos AWS)",
        phase="Fase",
        p1="lift-and-shift",
        p2="modernização",
        total="Diferença total",
        right="IBM Cloud custa mais",
        left="AWS custa mais",
        items={
            "bloco": "Armazenamento em bloco",
            "compute": "Computação",
            "objeto": "Armazenamento de objetos",
            "egress": "Saída de dados",
            "premio-gerenciado": "Adicional dos gerenciados",
            "backup": "Backup",
            "rede-ip-balanceador": "Balanceadores",
            "ia": "Camada de IA",
        },
        alt_chart="Decomposição por item da diferença de 36 meses entre IBM Cloud e AWS nas duas "
        "fases: o armazenamento em bloco soma {b1} USD na fase 1 contra uma diferença "
        "total de {t1} USD, e {b2} USD na fase 2 contra {t2} USD",
    ),
    "es": dict(
        rtl=False,
        thousands=".",
        decimal=",",
        title="El almacenamiento en bloques decide la factura",
        tag="En la fase 1, solo el almacenamiento en bloques difiere más que la diferencia total. Prueba de sensibilidad: con discos más lentos, el orden se invierte.",
        chips="IBM Cloud br-sao vs AWS sa-east-1  ·  precios capturados el 13/08/2026  ·  cadena SHA-256 sellada",
        cards=[
            "USD, diferencia del almacenamiento en bloques en 36 meses (fase 1)",
            "USD, diferencia total entre los proveedores (fase 1)",
            "USD, diferencia de la fase 1 con discos de uso general en dos servidores de base de datos",
            "USD, sensibilidad: fase 1 con discos de uso general en todos los servidores; IBM, más barata",
        ],
        chart_title="De dónde viene la diferencia de 36 meses (USD, IBM Cloud menos AWS)",
        phase="Fase",
        p1="lift-and-shift",
        p2="modernización",
        total="Diferencia total",
        right="IBM Cloud cuesta más",
        left="AWS cuesta más",
        items={
            "bloco": "Almacenamiento en bloques",
            "compute": "Cómputo",
            "objeto": "Almacenamiento de objetos",
            "egress": "Salida de datos",
            "premio-gerenciado": "Adicional de gestionados",
            "backup": "Copia de seguridad",
            "rede-ip-balanceador": "Balanceadores",
            "ia": "Capa de IA",
        },
        alt_chart="Descomposición por partida de la diferencia de 36 meses entre IBM Cloud y AWS "
        "en las dos fases: el almacenamiento en bloques suma {b1} USD en la fase 1 "
        "frente a una diferencia total de {t1} USD, y {b2} USD en la fase 2 frente a {t2} USD",
    ),
    "it": dict(
        rtl=False,
        thousands=".",
        decimal=",",
        title="L'archiviazione a blocchi decide il conto",
        tag="Nella fase 1, la sola archiviazione a blocchi differisce più della differenza totale. Test di sensibilità: con dischi più lenti, l'ordine si inverte.",
        chips="IBM Cloud br-sao vs AWS sa-east-1  ·  prezzi rilevati il 13/08/2026  ·  catena SHA-256 sigillata",
        cards=[
            "USD, differenza dell'archiviazione a blocchi in 36 mesi (fase 1)",
            "USD, differenza totale tra i fornitori (fase 1)",
            "USD, differenza della fase 1 con dischi generici su due server di database",
            "USD, test di sensibilità: fase 1 con dischi generici su tutti i server; IBM costa meno",
        ],
        chart_title="Da dove viene la differenza di 36 mesi (USD, IBM Cloud meno AWS)",
        phase="Fase",
        p1="lift-and-shift",
        p2="modernizzazione",
        total="Differenza totale",
        right="IBM Cloud costa di più",
        left="AWS costa di più",
        items={
            "bloco": "Archiviazione a blocchi",
            "compute": "Calcolo",
            "objeto": "Archiviazione a oggetti",
            "egress": "Traffico in uscita",
            "premio-gerenciado": "Extra dei servizi gestiti",
            "backup": "Backup",
            "rede-ip-balanceador": "Bilanciatori",
            "ia": "Livello IA",
        },
        alt_chart="Scomposizione per voce della differenza di 36 mesi tra IBM Cloud e AWS nelle "
        "due fasi: l'archiviazione a blocchi pesa {b1} USD nella fase 1 contro una "
        "differenza totale di {t1} USD, e {b2} USD nella fase 2 contro {t2} USD",
    ),
    "he": dict(
        rtl=True,
        thousands=",",
        decimal=".",
        title="אחסון הבלוקים קובע את החשבון",
        tag="בשלב 1 אחסון הבלוקים לבדו שונה יותר מהפער כולו. מבחן רגישות: עם דיסקים איטיים יותר הדירוג מתהפך.",
        chips="IBM Cloud br-sao מול AWS sa-east-1  ·  מחירים שנלכדו ב-2026-08-13  ·  שרשרת SHA-256 חתומה",
        cards=[
            "דולר, ההפרש באחסון בלוקים ב-36 חודשים (שלב 1)",
            "דולר, הפער הכולל בין הספקים (שלב 1)",
            "דולר, הפער בשלב 1 עם דיסקים כלליים בשני שרתי מסד נתונים",
            "דולר, מבחן רגישות: שלב 1 עם דיסקים כלליים בכל השרתים; IBM זולה יותר",
        ],
        chart_title="מניין בא הפער ל-36 חודשים (דולר, IBM Cloud פחות AWS)",
        phase="שלב",
        p1="lift-and-shift",
        p2="מודרניזציה",
        total="הפער הכולל",
        right="IBM Cloud יקרה יותר",
        left="AWS יקרה יותר",
        items={
            "bloco": "אחסון בלוקים",
            "compute": "חישוב",
            "objeto": "אחסון אובייקטים",
            "egress": "תעבורת נתונים יוצאת",
            "premio-gerenciado": "תוספת עלות של שירותים מנוהלים",
            "backup": "גיבוי",
            "rede-ip-balanceador": "מאזני עומסים",
            "ia": "שכבת בינה מלאכותית",
        },
        alt_chart="פירוק הפער ל-36 חודשים בין IBM Cloud ל-AWS לפי סעיף בשני השלבים: אחסון בלוקים הוא "
        "{b1} דולר בשלב 1 מול פער כולל של {t1} דולר, ו-{b2} דולר בשלב 2 מול {t2} דולר",
    ),
}


def _rows(name: str) -> list[dict]:
    """Read one CSV table of ``output/tabelas``.

    Parameters
    ----------
    name : str
        File name inside the tables folder.

    Returns
    -------
    list of dict
        One dictionary per data row.
    """
    with (TABLES / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def general_disks_gap(servers: tuple[str, ...] | None = None) -> float:
    """Return the phase 1 gap with general-purpose disks on ``servers`` (``None`` = every server)."""
    cfg = tco.carregar()
    cfg["projeto"] = copy.deepcopy(cfg["projeto"])
    for entry in cfg["projeto"]["de_para"]:
        if servers is None or entry["id"] in servers:
            entry["fase1_ibm"]["disco"] = "gen2-volume-general-purpose"
    ibm, aws = (tco.cenario(cfg, cloud, 1, 1.0)["total_36m"] for cloud in ("ibm", "aws"))
    return round(ibm - aws, 2)


def measure() -> dict:
    """Read every number the pictures show from the published tables.

    Returns
    -------
    dict
        ``gap`` maps ``(phase, item)`` strings to USD; plus the totals, the sweep counts and
        the number of test cases of the suite (collected, not run).
    """
    gap = {
        f"{r['fase']}/{r['item_custo']}": float(r["delta_usd_36m"])
        for r in _rows("decomposicao-do-gap.csv")
    }
    total = {}
    for r in _rows("tco-resumo.csv"):
        if r["metodo"] == "iso-especificacao":
            total[(r["fase"], r["nuvem"])] = float(r["total_36m_usd"])
    sweep = _rows("ponto-de-virada.csv")
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    return {
        "gap": gap,
        "total_gap": {p: round(total[(p, "ibm")] - total[(p, "aws")], 2) for p in ("1", "2")},
        "sweep_points": len(sweep),
        "sweep_same_winner": sum(r["vencedor"] == "aws" for r in sweep),
        "gap_1_two_general_disks": general_disks_gap(("banco-1", "banco-5")),
        "gap_1_general_disks": general_disks_gap(),
        "tests": suite.countTestCases(),
    }


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language.

    Parameters
    ----------
    value : float
        Number to format.
    lang : str
        Language key of :data:`TEXT`.
    decimals : int
        Digits after the decimal mark.
    sign : bool
        Prefix ``+`` or the true minus sign.

    Returns
    -------
    str
        Formatted number.
    """
    t = TEXT[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = (
        "\u200e" if t["rtl"] else ""
    )  # keep the sign on the left of the digits inside right-to-left text
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words.

    Parameters
    ----------
    s : str
        Text to wrap.
    width : int
        Target line width in characters.


    Returns
    -------
    list of str
        The lines.
    """
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def fit(s: str, width: int, most: int) -> list[str]:
    """Wrap ``s`` and raise when it needs more than ``most`` lines, instead of cutting it.

    Parameters
    ----------
    s : str
        Text to wrap.
    width : int
        Target line width in characters.

    most : int
        Maximum number of lines.

    Returns
    -------
    list of str
        The lines.
    """
    lines = wrap(s, width)
    if len(lines) > most:
        raise ValueError(f"{len(lines)} lines, at most {most}: {s}")
    return lines


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element, with right-to-left direction when ``rtl`` is set.

    Parameters
    ----------
    x, y : float
        Anchor position.
    s : str
        The text.
    fill : str
        Colour.
    size : int
        Font size in pixels.
    weight : int
        Font weight.
    anchor : str
        Visual alignment: ``start`` puts the left edge of the text at ``x``, ``end`` the right edge.
    rtl : bool
        Right-to-left script.
    mono : bool
        Use the monospace stack.

    Returns
    -------
    str
        The element.
    """
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in (
        "start",
        "end",
    ):  # callers speak in visual terms; SVG "start" is the right end in RTL
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document.

    Parameters
    ----------
    w, h : int
        Canvas size.
    alt : str
        Accessible description.
    body : list of str
        Elements.

    Returns
    -------
    str
        The SVG source.
    """
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def logo(x: int, y: int, c: dict) -> str:
    """Draw the mark: a stack of three storage blocks, the top one carrying the bill.

    Parameters
    ----------
    x, y : int
        Top-left corner.
    c : dict
        Theme colours.

    Returns
    -------
    str
        SVG elements.
    """
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i, (wd, fill) in enumerate(((98, c["acc"]), (98, c["flat"]), (98, c["flat"]))):
        ry = y + 26 + i * 38
        g.append(f'<rect x="{x + 26}" y="{ry}" width="{wd}" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<circle cx="{x + 42}" cy="{ry + 14}" r="4.5" fill="{c["bg"] if i else c["on_acc"]}"/>'
        )
        g.append(
            f'<rect x="{x + 56}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["bg"] if i else c["on_acc"]}" opacity="0.85"/>'
        )
    return "".join(g)


def banner(lang: str, theme: str) -> str:
    """Return the README banner for one language and theme.

    Parameters
    ----------
    lang : str
        Language key.
    theme : str
        ``light`` or ``dark``.

    Returns
    -------
    str
        The SVG source.
    """
    c, T = THEMES[theme], TEXT[lang]
    w, h = 1280, 300
    rtl = T["rtl"]
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    if rtl:
        body.append(logo(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(logo(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, "block-storage-tco", c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(fit(T["tag"], 78 if not rtl else 66, 2)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    alt = f"block-storage-tco: {T['tag']}"
    return svg(w, h, alt, body)


def cards(lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards for one language and theme.

    Parameters
    ----------
    lang : str
        Language key.
    theme : str
        ``light`` or ``dark``.
    facts : dict
        Output of :func:`measure`.

    Returns
    -------
    str
        The SVG source.
    """
    c, T = THEMES[theme], TEXT[lang]
    g = facts["gap"]
    shown = [
        fmt(g["1/bloco"], lang),
        fmt(facts["total_gap"]["1"], lang),
        fmt(facts["gap_1_two_general_disks"], lang),
        fmt(facts["gap_1_general_disks"], lang),
    ]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if T["rtl"]:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if T["rtl"] else x + 24
        anchor = "end" if T["rtl"] else "start"
        fill = c["acc"] if i == 0 else (c["neg"] if i == 3 else c["ink"])
        body.append(text(cx, 90, shown[i], fill, 50, 700, anchor))
        for k, line in enumerate(fit(T["cards"][i], 32 if not T["rtl"] else 28, 3)):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, T["rtl"]))
    alt = "; ".join(f"{n} {lbl}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(lang: str, theme: str, facts: dict) -> str:
    """Return the per-item gap chart: both phases on one common scale.

    Parameters
    ----------
    lang : str
        Language key.
    theme : str
        ``light`` or ``dark``.
    facts : dict
        Output of :func:`measure`.

    Returns
    -------
    str
        The SVG source.
    """
    c, T = THEMES[theme], TEXT[lang]
    rtl = T["rtl"]
    side = "end" if rtl else "start"  # visual anchor of the reading side
    vside = "start" if rtl else "end"  # numbers sit opposite to the labels
    s = -1 if rtl else 1  # +1: values grow to the right; -1: mirrored for right-to-left scripts
    g = facts["gap"]
    w, h = 1280, 640
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(text(w - 40 if rtl else 40, 46, T["chart_title"], c["ink"], 24, 700, side, rtl))
    panel_w, row = 590, 46
    room = 150  # pixels for the largest positive bar
    k = room / max(g.values())  # one scale for both panels
    for idx, phase in enumerate(("1", "2")):
        px = 40 + (idx if not rtl else 1 - idx) * (panel_w + 20)
        left, right = px + 20, px + panel_w - 20  # inner edges of the panel
        label_x = right if rtl else left  # labels sit on the reading side
        axis_x = (right - 215 - 95) if rtl else (left + 215 + 95)
        value_x = left if rtl else right  # numbers in one column, opposite to the labels
        body.append(
            f'<rect x="{px}" y="68" width="{panel_w}" height="{h - 88}" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        name = T["p1"] if phase == "1" else T["p2"]
        body.append(
            text(label_x, 98, f"{T['phase']} {phase}: {name}", c["ink"], 18, 700, side, rtl)
        )
        body.append(
            f'<line x1="{axis_x}" y1="112" x2="{axis_x}" y2="{h - 112}" stroke="{c["line"]}" '
            f'stroke-width="1.5"/>'
        )

        def bar(v: float, y: int, fill: str, axis_x: float = axis_x) -> None:
            """Append one bar from the zero line; positive values grow in the ``s`` direction."""
            length = abs(v) * k
            end = axis_x + s * length * (1 if v > 0 else -1)
            body.append(
                f'<rect x="{min(axis_x, end):.1f}" y="{y + 6}" width="{length:.1f}" height="26" '
                f'rx="4" fill="{fill}"/>'
            )

        for r, item in enumerate(ITEMS):
            v = g[f"{phase}/{item}"]
            y = 124 + r * row
            bold = item == "bloco"
            body.append(
                text(
                    label_x, y + 24, T["items"][item], c["ink"], 15, 700 if bold else 400, side, rtl
                )
            )
            if v != 0:
                bar(v, y, c["acc"] if bold else (c["neg"] if v < 0 else c["flat"]))
            body.append(
                text(
                    value_x,
                    y + 25,
                    fmt(v, lang, 0, sign=True) if v else "0",
                    c["acc"] if bold else c["ink"],
                    14,
                    700 if bold else 400,
                    vside,
                    rtl,
                )
            )
        ty = 124 + len(ITEMS) * row + 14
        body.append(
            f'<line x1="{left}" y1="{ty - 6}" x2="{right}" y2="{ty - 6}" stroke="{c["line"]}" '
            f'stroke-width="1.5"/>'
        )
        tot = facts["total_gap"][phase]
        body.append(text(label_x, ty + 24, T["total"], c["ink"], 15, 700, side, rtl))
        bar(tot, ty, c["ink"])
        body.append(
            text(value_x, ty + 25, fmt(tot, lang, 0, sign=True), c["ink"], 14, 700, vside, rtl)
        )
        ly = h - 40
        neg_x, pos_x = (right, left) if rtl else (left, right)  # edges holding the two notes
        body.append(
            text(
                neg_x,
                ly,
                ("\u25b6 " if rtl else "\u25c0 ") + T["left"],
                c["mute"],
                13,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
        body.append(
            text(
                pos_x,
                ly,
                T["right"] + (" \u25c0" if rtl else " \u25b6"),
                c["mute"],
                13,
                400,
                "start" if rtl else "end",
                rtl,
            )
        )
    alt = T["alt_chart"].format(
        b1=fmt(g["1/bloco"], lang),
        t1=fmt(facts["total_gap"]["1"], lang),
        b2=fmt(g["2/bloco"], lang),
        t2=fmt(facts["total_gap"]["2"], lang),
    )
    return svg(w, h, alt, body)


def main() -> None:
    """Measure the facts, then write ``facts.json`` and every banner, card and chart."""
    facts = measure()
    (OUT / "facts.json").write_text(
        json.dumps(facts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    for lang in TEXT:
        for theme in THEMES:
            (OUT / f"banner-{lang}-{theme}.svg").write_text(banner(lang, theme), encoding="utf-8")
            (OUT / f"cards-{lang}-{theme}.svg").write_text(
                cards(lang, theme, facts), encoding="utf-8"
            )
            (OUT / f"gap-{lang}-{theme}.svg").write_text(
                chart(lang, theme, facts), encoding="utf-8"
            )
    print("brand written:", {k: v for k, v in facts.items() if k != "gap"})


if __name__ == "__main__":
    main()
