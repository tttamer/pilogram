#!/usr/bin/env python3
"""
Generate Pilot Example (3-Slide Carousel): REGRA 22 - RIPEAM (Visibilidade das Luzes de Navegação)
- Slide 01: Clean schematic sector diagram (Regra 21 reference + Regra 22 title)
- Slide 02: High-contrast comparison table ((a) >=50m, (b) 12-50m / <20m, (c) <12m, (d) submerged)
- Slide 03: Quick memorization & exam traps (Foco PSCPP)
Strict bleed margins (96..984 px) & strict RIPEAM colors (BE=Green, BB=Red).
"""
from __future__ import annotations
import json
import os
import subprocess
import tempfile
from pathlib import Path

OUT_MEDIA = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/posts/media")
OUT_POSTS = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/posts")
STATE_PATH = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/state.json")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

S = 1080


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_svg_to_png(svg_str: str, out_png: Path):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(
            f'<!DOCTYPE html><html><body style="margin:0;padding:0;overflow:hidden;">{svg_str}</body></html>'
        )
        html_path = tf.name
    try:
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--window-size={S},{S}",
                "--hide-scrollbars",
                f"--screenshot={out_png}",
                f"file://{html_path}",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        os.unlink(html_path)


def slide_header_footer(num: str, total: str, dark_bg: bool = False, ring_color: str = "#F5BE00") -> str:
    text_col = "#FFFFFF" if dark_bg else "#031036"
    return f'''
    <text x="80" y="92" fill="{text_col}" font-size="22" font-weight="900" letter-spacing="1.1" font-family="system-ui, -apple-system, sans-serif">REGRA 22 - RIPEAM • VISIBILIDADE DAS LUZES</text>
    <circle cx="964" cy="88" r="36" fill="none" stroke="{ring_color}" stroke-width="6.5"/>
    <text x="964" y="94" fill="{text_col}" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{num}/{total}</text>
    <g transform="translate(80, 984)">
      <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="{text_col}"/>
      <text x="36" y="18" fill="{text_col}" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
    </g>
    <text x="1000" y="1002" fill="{text_col}" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">RIPEAM-72 • COLREG 2018</text>
    '''


def make_slide_01_diagram() -> str:
    cx, cy = 540, 580
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#FFFFFF"/>

  <!-- Bold Cover Header directly on Diagram Slide -->
  <rect x="80" y="54" width="215" height="62" rx="12" fill="#031036"/>
  <text x="187.5" y="96" fill="#F5BE00" font-size="34" font-weight="900" letter-spacing="1.2" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">REGRA 22</text>
  <text x="315" y="82" fill="#031036" font-size="24" font-weight="900" font-family="system-ui, -apple-system, sans-serif">VISIBILIDADE DAS LUZES</text>
  <text x="315" y="109" fill="#475569" font-size="18" font-weight="700" font-family="system-ui, -apple-system, sans-serif">RIPEAM-72 • ARCOS &amp; CORES (REGRA 21)</text>

  <circle cx="964" cy="85" r="36" fill="none" stroke="#F5BE00" stroke-width="6.5"/>
  <text x="964" y="91" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">01/03</text>

  <g transform="translate(80, 984)">
    <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="#031036"/>
    <text x="36" y="18" fill="#031036" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
  </g>
  <text x="1000" y="1002" fill="#031036" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">DESLIZE PARA A TABELA 👉</text>

  <!-- Outer 360 Circular ring -->
  <circle cx="{cx}" cy="{cy}" r="285" fill="none" stroke="#CBD5E1" stroke-width="2.5" stroke-dasharray="10 8"/>
  <text x="{cx}" y="{cy - 302}" fill="#031036" font-size="19" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">LUZ CIRCULAR (360°)</text>

  <!-- Masthead 225° sector -->
  <path d="M {cx} {cy} L {cx - 226} {cy + 94} A 245 245 0 1 1 {cx + 226} {cy + 94} Z" fill="#E2E8F0" opacity="0.55" stroke="#031036" stroke-width="2"/>

  <!-- Starboard Sidelight 112.5° (BE) -> GREEN -->
  <path d="M {cx} {cy} L {cx} {cy - 195} A 195 195 0 0 1 {cx + 180} {cy + 75} Z" fill="#10B981" opacity="0.28" stroke="#059669" stroke-width="3"/>

  <!-- Port Sidelight 112.5° (BB) -> RED -->
  <path d="M {cx} {cy} L {cx - 180} {cy + 75} A 195 195 0 0 1 {cx} {cy - 195} Z" fill="#EF4444" opacity="0.28" stroke="#DC2626" stroke-width="3"/>

  <!-- Sternlight 135° -> WHITE -->
  <path d="M {cx} {cy} L {cx + 180} {cy + 75} A 195 195 0 0 1 {cx - 180} {cy + 75} Z" fill="#F8FAFC" stroke="#031036" stroke-width="2.5"/>

  <!-- Towing Light 135° outer band -> YELLOW -->
  <path d="M {cx + 180} {cy + 75} L {cx + 226} {cy + 94} A 245 245 0 0 1 {cx - 226} {cy + 94} L {cx - 180} {cy + 75} A 195 195 0 0 0 {cx + 180} {cy + 75} Z" fill="#FACC15" opacity="0.45" stroke="#D97706" stroke-width="2"/>

  <!-- 3D Top-Down Vessel Hull at center -->
  <path d="M {cx} {cy - 88} C {cx + 30} {cy - 45}, {cx + 32} {cy + 30}, {cx + 24} {cy + 76} L {cx - 24} {cy + 76} C {cx - 32} {cy + 30}, {cx - 30} {cy - 45}, {cx} {cy - 88} Z" fill="#0F172A" stroke="#031036" stroke-width="2.5"/>
  <path d="M {cx} {cy - 84} C {cx + 26} {cy - 42}, {cx + 28} {cy + 30}, {cx + 21} {cy + 72} L {cx} {cy + 72} Z" fill="#10B981"/>
  <path d="M {cx} {cy - 84} C {cx - 26} {cy - 42}, {cx - 28} {cy + 30}, {cx - 21} {cy + 72} L {cx} {cy + 72} Z" fill="#EF4444"/>
  <rect x="{cx - 14}" y="{cy - 10}" width="28" height="32" rx="4" fill="#F8FAFC" stroke="#031036" stroke-width="2"/>
  <circle cx="{cx}" cy="{cy - 34}" r="7" fill="#FFFFFF" stroke="#031036" stroke-width="2.5"/>
  <circle cx="{cx + 25}" cy="{cy - 14}" r="7" fill="#10B981" stroke="#FFFFFF" stroke-width="2"/>
  <circle cx="{cx - 25}" cy="{cy - 14}" r="7" fill="#EF4444" stroke="#FFFFFF" stroke-width="2"/>
  <circle cx="{cx}" cy="{cy + 74}" r="6.5" fill="#FFFFFF" stroke="#031036" stroke-width="2"/>

  <!-- Centered Labels -->
  <text x="{cx}" y="{cy - 214}" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">MASTRO 225°</text>

  <text x="{cx - 250}" y="{cy - 120}" fill="#B91C1C" font-size="22" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">BOMBORDO (BB)</text>
  <text x="{cx - 250}" y="{cy - 92}" fill="#DC2626" font-size="19" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">Vermelha • 112,5°</text>

  <text x="{cx + 250}" y="{cy - 120}" fill="#047857" font-size="22" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="start">BORESTE (BE)</text>
  <text x="{cx + 250}" y="{cy - 92}" fill="#059669" font-size="19" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="start">Verde • 112,5°</text>

  <text x="{cx}" y="{cy + 148}" fill="#031036" font-size="18" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">ALCANÇADO (Branca 135°)</text>
  <text x="{cx}" y="{cy + 225}" fill="#92400E" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">REBOQUE (Amarela 135°)</text>
</svg>'''


def make_slide_02_table() -> str:
    # Clean, high-contrast comparison table on Signal Gold (#F5BE00) with crisp navy table cards
    # Safe margins: x=80..1000 (width=920)
    col_x = [80, 390, 595, 800]  # Luz | >=50m | 12-50m | <12m
    col_w = [310, 205, 205, 200]
    headers = [
        ("TIPO DE LUZ", "Regra 22(a)–(c)"),
        ("L ≥ 50 m", "Alínea (a)"),
        ("12 ≤ L < 50 m", "Alínea (b)"),
        ("L < 12 m", "Alínea (c)"),
    ]
    rows = [
        ("Luz de Mastro (225°)", "6 MN", "5 MN*", "2 MN"),
        ("Bordos (BE Vd / BB Vm)", "3 MN", "2 MN", "1 MN"),
        ("Alcançado (135°)", "3 MN", "2 MN", "2 MN"),
        ("Reboque (Amarela 135°)", "3 MN", "2 MN", "2 MN"),
        ("Circular 360° (Br/Vm/Vd/Am)", "3 MN", "2 MN", "2 MN"),
    ]

    table_svg = []
    # Table Header Row (y=235..325)
    for i, (h1, h2) in enumerate(headers):
        table_svg.append(
            f'<rect x="{col_x[i]}" y="235" width="{col_w[i]-6}" height="88" rx="10" fill="#031036"/>'
        )
        cx_cell = col_x[i] + (col_w[i] - 6) / 2
        if i == 0:
            table_svg.append(
                f'<text x="{col_x[i]+20}" y="274" fill="#F5BE00" font-size="21" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(h1)}</text>'
            )
            table_svg.append(
                f'<text x="{col_x[i]+20}" y="302" fill="#94A3B8" font-size="16" font-weight="600" font-family="system-ui, -apple-system, sans-serif">{esc(h2)}</text>'
            )
        else:
            table_svg.append(
                f'<text x="{cx_cell}" y="274" fill="#F5BE00" font-size="22" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(h1)}</text>'
            )
            table_svg.append(
                f'<text x="{cx_cell}" y="302" fill="#CBD5E1" font-size="16" font-weight="600" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(h2)}</text>'
            )

    # Data Rows
    y = 335
    row_h = 88
    for r_idx, row in enumerate(rows):
        bg = "#FFFBEB" if r_idx % 2 == 0 else "#FEF3C7"
        for i, val in enumerate(row):
            table_svg.append(
                f'<rect x="{col_x[i]}" y="{y}" width="{col_w[i]-6}" height="{row_h-8}" rx="10" fill="{bg}" stroke="#D97706" stroke-width="1.5"/>'
            )
            if i == 0:
                table_svg.append(
                    f'<text x="{col_x[i]+18}" y="{y + 47}" fill="#031036" font-size="19" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{esc(val)}</text>'
                )
            else:
                cx_cell = col_x[i] + (col_w[i] - 6) / 2
                col_txt = "#B91C1C" if ("*" in val or val == "1 MN") else "#031036"
                table_svg.append(
                    f'<text x="{cx_cell}" y="{y + 49}" fill="{col_txt}" font-size="26" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(val)}</text>'
                )
        y += row_h

    # Footnotes box for * and (d)
    table_svg.append(
        '<rect x="80" y="786" width="914" height="145" rx="14" fill="#031036"/>'
    )
    table_svg.append(
        '<text x="108" y="828" fill="#F5BE00" font-size="20" font-weight="900" font-family="system-ui, -apple-system, sans-serif">* Exceção na Alínea (b): se comprimento &lt; 20 metros → Luz de Mastro = 3 MN!</text>'
    )
    table_svg.append(
        '<text x="108" y="868" fill="#FFFFFF" font-size="19" font-weight="700" font-family="system-ui, -apple-system, sans-serif">Alínea (d) — Objetos inconspícuos, parcialmente submersos, rebocados:</text>'
    )
    table_svg.append(
        '<text x="108" y="902" fill="#38BDF8" font-size="21" font-weight="900" font-family="system-ui, -apple-system, sans-serif">→ Luz circular branca (360°): 3 milhas náuticas.</text>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#F5BE00"/>
  {slide_header_footer("02", "03", dark_bg=False, ring_color="#FFFFFF")}
  <text x="80" y="188" fill="#031036" font-size="30" font-weight="900" font-family="system-ui, -apple-system, sans-serif">Tabela Oficial de Alcances Mínimos (Regra 22)</text>
  {"".join(table_svg)}
</svg>'''


def make_slide_03_summary() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#031036"/>
  <rect x="0" y="0" width="34" height="{S}" fill="#F5BE00"/>
  {slide_header_footer("03", "03", dark_bg=True, ring_color="#FFFFFF")}

  <text x="96" y="245" fill="#F5BE00" font-size="40" font-weight="900" font-family="system-ui, -apple-system, sans-serif">FOCO DE PROVA • REGRA 22</text>

  <rect x="96" y="330" width="896" height="145" rx="16" fill="#0A1B4D" stroke="#F5BE00" stroke-width="2"/>
  <text x="128" y="378" fill="#F5BE00" font-size="25" font-weight="900" font-family="system-ui, -apple-system, sans-serif">1. CORTE DOS 20 METROS NA LUZ DE MASTRO</text>
  <text x="128" y="416" fill="#FFFFFF" font-size="21" font-weight="600" font-family="system-ui, -apple-system, sans-serif">De 20 m a 50 m = 5 MN. Entre 12 m e 20 m cai para 3 MN!</text>
  <text x="128" y="450" fill="#94A3B8" font-size="18" font-weight="500" font-family="system-ui, -apple-system, sans-serif">Decorar sequência do mastro: 6 (≥50) • 5 (20–50) • 3 (12–20) • 2 (&lt;12)</text>

  <rect x="96" y="500" width="896" height="145" rx="16" fill="#0A1B4D" stroke="#10B981" stroke-width="2"/>
  <text x="128" y="548" fill="#10B981" font-size="25" font-weight="900" font-family="system-ui, -apple-system, sans-serif">2. ÚNICA LUZ DE 1 MILHA EM TODO O RIPEAM</text>
  <text x="128" y="586" fill="#FFFFFF" font-size="21" font-weight="600" font-family="system-ui, -apple-system, sans-serif">Apenas as LUZES DE BORDO em embarcações &lt; 12 m têm 1 MN.</text>
  <text x="128" y="620" fill="#94A3B8" font-size="18" font-weight="500" font-family="system-ui, -apple-system, sans-serif">Alcançado, reboque e circular continuam com 2 MN mesmo abaixo de 12 m!</text>

  <rect x="96" y="670" width="896" height="145" rx="16" fill="#0A1B4D" stroke="#38BDF8" stroke-width="2"/>
  <text x="128" y="718" fill="#38BDF8" font-size="25" font-weight="900" font-family="system-ui, -apple-system, sans-serif">3. OBJETOS SUBMERSOS REBOCADOS (ALÍNEA d)</text>
  <text x="128" y="756" fill="#FFFFFF" font-size="21" font-weight="600" font-family="system-ui, -apple-system, sans-serif">Luz circular branca com alcance de 3 MN (não 2 MN!).</text>
  <text x="128" y="790" fill="#94A3B8" font-size="18" font-weight="500" font-family="system-ui, -apple-system, sans-serif">Complementa a Regra 24(g) para dracones / objetos inconspícuos.</text>

  <!-- Bookmark CTA -->
  <path d="M 96 855 L 130 855 L 130 905 L 113 891 L 96 905 Z" fill="#FFFFFF"/>
  <text x="150" y="888" fill="#F5BE00" font-size="24" font-weight="900" font-family="system-ui, -apple-system, sans-serif">MN = Milhas Náuticas (RIPEAM-72)</text>
</svg>'''


def main():
    # Clean old 04..07 slides if present
    for old_idx in ["04", "05", "06", "07"]:
        old_p = OUT_MEDIA / f"colregs-r22-slide-{old_idx}.png"
        if old_p.exists():
            old_p.unlink()

    slides_svg = [
        ("colregs-r22-slide-01.png", make_slide_01_diagram()),
        ("colregs-r22-slide-02.png", make_slide_02_table()),
        ("colregs-r22-slide-03.png", make_slide_03_summary()),
    ]
    for fname, svg_str in slides_svg:
        out_png = OUT_MEDIA / fname
        render_svg_to_png(svg_str, out_png)
        print(f"Generated {fname} ({out_png.stat().st_size // 1024} KB)")

    post_obj = {
        "id": "2026-12-16-sec7-colregs-018-regra22-visibilidade",
        "created_at": "2026-12-16T22:55:00Z",
        "batch_cycle": 1,
        "persona_id": "ripeam.colregs",
        "section_id": "sec-7",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte C – Luzes e Marcas • Regra 22",
            "pages": "Regra 22(a)–(d)",
            "anchor_concept": "Visibilidade das Luzes de Navegação (Tabela de Alcances Mínimos)"
        },
        "format": "flashcard_carousel",
        "slides": [
            {
                "type": "question",
                "title": "Slide 1/3 • Setores & Arcos Horizontais (Regra 21)",
                "prompt": "Qual é o alcance mínimo luminoso (em milhas náuticas) exigido pela Regra 22 para cada porte de embarcação? Deslize para ver a tabela comparativa e as pegadinhas!",
                "media_url": "./content/posts/media/colregs-r22-slide-01.png"
            },
            {
                "type": "concept",
                "title": "Slide 2/3 • Tabela Oficial de Alcances (Regra 22)",
                "body": "TRECHO LITERAL • RIPEAM-72 Regra 22:\n• (a) L ≥ 50 m: Mastro 6 MN | Bordo, Alcançado, Reboque, Circular 3 MN.\n• (b) 12 m ≤ L < 50 m: Mastro 5 MN (se < 20 m: 3 MN) | Demais 2 MN.\n• (c) L < 12 m: Mastro, Alcançado, Reboque, Circular 2 MN | Bordo 1 MN.\n• (d) Objetos inconspícuos, parcialmente submersos, rebocados: Circular branca 3 MN.",
                "media_url": "./content/posts/media/colregs-r22-slide-02.png"
            },
            {
                "type": "answer",
                "title": "Slide 3/3 • Pegadinhas de Prova (PSCPP)",
                "exam_tip": "(1) Entre 12 m e 20 m, a luz de mastro cai de 5 MN para 3 MN. (2) Abaixo de 12 m, somente as luzes de bordo caem para 1 MN — alcançado, reboque e circular continuam com 2 MN! (3) Objetos parcialmente submersos = 3 MN.",
                "media_url": "./content/posts/media/colregs-r22-slide-03.png"
            }
        ],
        "infographic": None,
        "video": None,
        "caption": "Regra 22 do RIPEAM-72 em carrossel compacto de 3 slides: diagrama de setores, tabela comparativa por porte e pegadinhas de prova! #RIPEAM #COLREG #Regra22 #PSCPP #Praticagem",
        "tags": ["RIPEAM", "COLREGs", "Regra22", "AlcanceDeLuzes", "Tabela"],
        "difficulty": 2
    }

    out_post = OUT_POSTS / f"{post_obj['id']}.json"
    out_post.write_text(json.dumps(post_obj, ensure_ascii=False, indent=2), encoding="utf-8")

    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    state["total_study_posts"] = len(list(OUT_POSTS.glob("*.json")))
    state["last_generated_at"] = "2026-12-16T22:55:00Z"
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {out_post.name} (3 slides); total_study_posts={state['total_study_posts']}")


if __name__ == "__main__":
    main()
