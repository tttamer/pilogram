#!/usr/bin/env python3
"""
Generate Pilot Example for Balizamento (IALA Region B - Sinais Laterais & Canais Preferenciais)
Based strictly on Complementares/bg4.png (Marinha do Brasil / DHN).
3-Slide 1080x1080 compact carousel:
- Slide 01: Visual channel entry diagram (Port Entry -> V on BB, E on BE + Bifurcation VEV/EVE)
- Slide 02: High-contrast comparison table (Cor, Formato, Tope, Luz/Ritmo)
- Slide 03: Foco de Prova (PSCPP)
"""
from __future__ import annotations
import json
import os
import subprocess
import tempfile
import textwrap
from pathlib import Path

OUT_MEDIA = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/posts/media")
OUT_POSTS = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/posts")
STATE_PATH = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/state.json")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

S = 1080
SAFE_L = 80
SAFE_R = 1000
SAFE_W = SAFE_R - SAFE_L


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def wrap_lines(text: str, font_size: int, max_w: int, bold: bool = False) -> list[str]:
    avg_w = font_size * (0.58 if bold else 0.53)
    max_chars = max(12, int(max_w / avg_w))
    lines = textwrap.wrap(text, width=max_chars)
    for ln in lines:
        assert len(ln) * avg_w <= max_w + 14, f"Overflow: {ln!r}"
    return lines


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


def draw_buoy_green(cx: float, cy: float, modified: bool = False) -> str:
    """Draw IALA B Port-hand Green buoy (cylindrical + cylinder topmark, optional red horizontal band)."""
    out = []
    # Waterline base
    out.append(f'<ellipse cx="{cx}" cy="{cy + 42}" rx="34" ry="9" fill="#CBD5E1"/>')
    # Cylinder body
    out.append(f'<rect x="{cx - 22}" y="{cy - 8}" width="44" height="50" rx="4" fill="#10B981" stroke="#031036" stroke-width="2.5"/>')
    if modified:
        out.append(f'<rect x="{cx - 22}" y="{cy + 9}" width="44" height="16" fill="#EF4444" stroke="#031036" stroke-width="1.5"/>')
    # Pole + Cylinder topmark
    out.append(f'<line x1="{cx}" y1="{cy - 8}" x2="{cx}" y2="{cy - 34}" stroke="#031036" stroke-width="3"/>')
    out.append(f'<rect x="{cx - 11}" y="{cy - 52}" width="22" height="18" rx="2" fill="#10B981" stroke="#031036" stroke-width="2"/>')
    return "".join(out)


def draw_buoy_red(cx: float, cy: float, modified: bool = False) -> str:
    """Draw IALA B Starboard-hand Red buoy (conical + cone apex-up topmark, optional green horizontal band)."""
    out = []
    out.append(f'<ellipse cx="{cx}" cy="{cy + 42}" rx="34" ry="9" fill="#CBD5E1"/>')
    # Conical body
    out.append(f'<polygon points="{cx},{cy - 12} {cx + 26},{cy + 42} {cx - 26},{cy + 42}" fill="#EF4444" stroke="#031036" stroke-width="2.5"/>')
    if modified:
        out.append(f'<polygon points="{cx - 11},{cy + 10} {cx + 11},{cy + 10} {cx + 17},{cy + 24} {cx - 17},{cy + 24}" fill="#10B981" stroke="#031036" stroke-width="1.5"/>')
    # Pole + Cone apex-up topmark
    out.append(f'<line x1="{cx}" y1="{cy - 12}" x2="{cx}" y2="{cy - 34}" stroke="#031036" stroke-width="3"/>')
    out.append(f'<polygon points="{cx},{cy - 54} {cx + 12},{cy - 34} {cx - 12},{cy - 34}" fill="#EF4444" stroke="#031036" stroke-width="2"/>')
    return "".join(out)


def make_slide_01() -> str:
    # White schematic diagram: Harbor entry ("ENTRANDO NO PORTO")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#FFFFFF"/>

  <!-- Cover Header -->
  <rect x="80" y="54" width="235" height="62" rx="12" fill="#031036"/>
  <text x="197.5" y="96" fill="#F5BE00" font-size="30" font-weight="900" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">IALA "B"</text>
  <text x="335" y="82" fill="#031036" font-size="23" font-weight="900" font-family="system-ui, -apple-system, sans-serif">SINAIS LATERAIS &amp; PREFERENCIAIS</text>
  <text x="335" y="109" fill="#475569" font-size="17" font-weight="700" font-family="system-ui, -apple-system, sans-serif">BALIZAMENTO DA MARINHA DO BRASIL (IALA REGIÃO B)</text>
  <circle cx="964" cy="85" r="36" fill="none" stroke="#F5BE00" stroke-width="6.5"/>
  <text x="964" y="91" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">01/03</text>

  <!-- Channel water background -->
  <rect x="130" y="160" width="820" height="750" rx="20" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="2.5"/>
  <text x="540" y="200" fill="#1E3A8A" font-size="20" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">SENTIDO CONVENCIONAL: ENTRANDO NO PORTO ▲</text>

  <!-- Direction arrow up the channel -->
  <line x1="540" y1="860" x2="540" y2="620" stroke="#3B82F6" stroke-width="5" stroke-dasharray="12 8"/>
  <polygon points="540,595 524,625 556,625" fill="#3B82F6"/>

  <!-- Ship entering harbor (with accurate RIPEAM colors: BE=Green, BB=Red) -->
  <g transform="translate(540, 745)">
    <path d="M 0 -75 C 26 -38, 28 24, 21 62 L -21 62 C -28 24, -26 -38, 0 -75 Z" fill="#0F172A" stroke="#031036" stroke-width="2.5"/>
    <path d="M 0 -71 C 23 -35, 25 24, 18 59 L 0 59 Z" fill="#10B981"/>
    <path d="M 0 -71 C -23 -35, -25 24, -18 59 L 0 59 Z" fill="#EF4444"/>
    <rect x="-12" y="-8" width="24" height="28" rx="3" fill="#FFFFFF" stroke="#031036" stroke-width="2"/>
  </g>
  <text x="540" y="845" fill="#031036" font-size="17" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">NAVIO DEMANDANDO O PORTO</text>

  <!-- Left side (Bombordo): GREEN BUOY (V) -->
  {draw_buoy_green(270, 690, modified=False)}
  <text x="270" y="768" fill="#047857" font-size="22" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">BOMBORDO (V)</text>
  <text x="270" y="794" fill="#031036" font-size="17" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">Verde • Cilíndrica</text>
  <text x="270" y="818" fill="#475569" font-size="16" font-weight="600" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">Deixar por BB ao entrar</text>

  <!-- Right side (Boreste): RED BUOY (E) -->
  {draw_buoy_red(810, 690, modified=False)}
  <text x="810" y="768" fill="#B91C1C" font-size="22" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">BORESTE (E)</text>
  <text x="810" y="794" fill="#031036" font-size="17" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">Encarnada • Cônica</text>
  <text x="810" y="818" fill="#475569" font-size="16" font-weight="600" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">Deixar por BE ao entrar</text>

  <!-- Divider line for Bifurcation section -->
  <line x1="170" y1="535" x2="910" y2="535" stroke="#93C5FD" stroke-width="2" stroke-dasharray="8 6"/>
  <text x="540" y="255" fill="#031036" font-size="19" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">BIFURCAÇÃO: SINAIS DE CANAL PREFERENCIAL (RITMO Lp 2+1)</text>

  <!-- Left Bifurcation: VEV (Canal Preferencial a Boreste) -->
  {draw_buoy_green(320, 355, modified=True)}
  <text x="320" y="432" fill="#047857" font-size="20" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">PREFERENCIAL A BORESTE</text>
  <text x="320" y="458" fill="#031036" font-size="17" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">(Bombordo Modificado • VEV)</text>
  <text x="320" y="484" fill="#047857" font-size="17" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">Luz Verde: Lp(2+1) V</text>

  <!-- Right Bifurcation: EVE (Canal Preferencial a Bombordo) -->
  {draw_buoy_red(760, 355, modified=True)}
  <text x="760" y="432" fill="#B91C1C" font-size="20" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">PREFERENCIAL A BOMBORDO</text>
  <text x="760" y="458" fill="#031036" font-size="17" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">(Boreste Modificado • EVE)</text>
  <text x="760" y="484" fill="#B91C1C" font-size="17" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">Luz Encarnada: Lp(2+1) E</text>

  <!-- Footer -->
  <g transform="translate(80, 984)">
    <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="#031036"/>
    <text x="36" y="18" fill="#031036" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
  </g>
  <text x="1000" y="1002" fill="#031036" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">IALA REGIÃO B • DHN / NORMAM</text>
</svg>'''


def draw_mini_buoy_green(cx: float, cy: float, modified: bool = False) -> str:
    out = [
        f'<rect x="{cx - 15}" y="{cy - 4}" width="30" height="32" rx="3" fill="#10B981" stroke="#031036" stroke-width="2"/>',
    ]
    if modified:
        out.append(f'<rect x="{cx - 15}" y="{cy + 7}" width="30" height="10" fill="#EF4444" stroke="#031036" stroke-width="1"/>')
    out.append(f'<line x1="{cx}" y1="{cy - 4}" x2="{cx}" y2="{cy - 18}" stroke="#031036" stroke-width="2.5"/>')
    out.append(f'<rect x="{cx - 7}" y="{cy - 30}" width="14" height="12" rx="1.5" fill="#10B981" stroke="#031036" stroke-width="1.5"/>')
    return "".join(out)


def draw_mini_buoy_red(cx: float, cy: float, modified: bool = False) -> str:
    out = [
        f'<polygon points="{cx},{cy - 6} {cx + 18},{cy + 28} {cx - 18},{cy + 28}" fill="#EF4444" stroke="#031036" stroke-width="2"/>',
    ]
    if modified:
        out.append(f'<polygon points="{cx - 7},{cy + 8} {cx + 7},{cy + 8} {cx + 12},{cy + 18} {cx - 12},{cy + 18}" fill="#10B981" stroke="#031036" stroke-width="1"/>')
    out.append(f'<line x1="{cx}" y1="{cy - 6}" x2="{cx}" y2="{cy - 18}" stroke="#031036" stroke-width="2.5"/>')
    out.append(f'<polygon points="{cx},{cy - 31} {cx + 8},{cy - 18} {cx - 8},{cy - 18}" fill="#EF4444" stroke="#031036" stroke-width="1.5"/>')
    return "".join(out)


def make_slide_02_table() -> str:
    # 4 columns: SINAL (195) | BÓIA & TOPE (145) | COR & FORMATO (280) | LUZ & RITMO (300)
    col_widths = [195, 145, 280, 300]
    col_x = [80, 275, 420, 700]
    headers = [
        ("SINAL", "Carta 12.000"),
        ("VISUAL", "Bóia + Tope"),
        ("COR & FORMATO", "Cego"),
        ("LUZ & RITMO", "Luminoso"),
    ]
    rows = [
        ("Bombordo (V)", "green", "Verde • Cilíndrico, pilar ou charuto • Tope cilindro verde", "Verde • Qualquer ritmo, exceto Lp(2+1)", False),
        ("Boreste (E)", "red", "Encarnada • Cônico, pilar ou charuto • Tope cone encarnado ▲", "Encarnada • Qualquer ritmo, exceto Lp(2+1)", False),
        ("Pref. Boreste (VEV)", "green_mod", "Verde c/ faixa horiz. encarnada • Tope cilindro verde", "Verde • Lp(2+1)", True),
        ("Pref. Bombordo (EVE)", "red_mod", "Encarnada c/ faixa horiz. verde • Tope cone encarnado ▲", "Encarnada • Lp(2+1)", True),
    ]

    parts = []
    for i, (h1, h2) in enumerate(headers):
        w = col_widths[i] - 6
        parts.append(f'<rect x="{col_x[i]}" y="218" width="{w}" height="82" rx="10" fill="#031036"/>')
        align = "start" if i == 0 else "middle"
        tx = col_x[i] + 14 if i == 0 else col_x[i] + w / 2
        parts.append(f'<text x="{tx}" y="254" fill="#F5BE00" font-size="18.5" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="{align}">{esc(h1)}</text>')
        parts.append(f'<text x="{tx}" y="282" fill="#CBD5E1" font-size="14.5" font-weight="600" font-family="system-ui, -apple-system, sans-serif" text-anchor="{align}">{esc(h2)}</text>')

    y = 314
    row_h = 118
    for r_idx, (name, visual_key, fmt_txt, light_txt, is_lp21) in enumerate(rows):
        bg = "#FFFBEB" if r_idx % 2 == 0 else "#FEF3C7"
        # Col 0: Sinal
        w0 = col_widths[0] - 6
        parts.append(f'<rect x="{col_x[0]}" y="{y}" width="{w0}" height="{row_h - 10}" rx="10" fill="{bg}" stroke="#D97706" stroke-width="1.5"/>')
        lines0 = wrap_lines(name, 18, w0 - 20, bold=True)
        ty = y + (row_h - 10) / 2 - (len(lines0) - 1) * 12 + 6
        for ln in lines0:
            parts.append(f'<text x="{col_x[0] + 14}" y="{ty}" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
            ty += 24

        # Col 1: Visual representation inside table!
        w1 = col_widths[1] - 6
        parts.append(f'<rect x="{col_x[1]}" y="{y}" width="{w1}" height="{row_h - 10}" rx="10" fill="#FFFFFF" stroke="#D97706" stroke-width="1.5"/>')
        vcx = col_x[1] + w1 / 2
        vcy = y + 58
        if visual_key == "green":
            parts.append(draw_mini_buoy_green(vcx, vcy, False))
        elif visual_key == "red":
            parts.append(draw_mini_buoy_red(vcx, vcy, False))
        elif visual_key == "green_mod":
            parts.append(draw_mini_buoy_green(vcx, vcy, True))
        else:
            parts.append(draw_mini_buoy_red(vcx, vcy, True))

        # Col 2: Cor & Formato
        w2 = col_widths[2] - 6
        parts.append(f'<rect x="{col_x[2]}" y="{y}" width="{w2}" height="{row_h - 10}" rx="10" fill="{bg}" stroke="#D97706" stroke-width="1.5"/>')
        lines2 = wrap_lines(fmt_txt, 16.5, w2 - 22, bold=True)
        ty = y + (row_h - 10) / 2 - (len(lines2) - 1) * 11 + 5
        for ln in lines2:
            parts.append(f'<text x="{col_x[2] + w2/2}" y="{ty}" fill="#031036" font-size="16.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(ln)}</text>')
            ty += 22

        # Col 3: Luz & Ritmo + mini light-phase bar for Lp(2+1)
        w3 = col_widths[3] - 6
        parts.append(f'<rect x="{col_x[3]}" y="{y}" width="{w3}" height="{row_h - 10}" rx="10" fill="{bg}" stroke="#D97706" stroke-width="1.5"/>')
        lines3 = wrap_lines(light_txt, 17, w3 - 22, bold=True)
        ty = y + (row_h - 10) / 2 - (len(lines3) - 1) * 11 - (10 if is_lp21 else 0) + 5
        for ln in lines3:
            parts.append(f'<text x="{col_x[3] + w3/2}" y="{ty}" fill="#031036" font-size="17" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(ln)}</text>')
            ty += 22
        if is_lp21:
            lcol = "#10B981" if "green" in visual_key else "#EF4444"
            bx = col_x[3] + w3 / 2 - 58
            by = y + 72
            parts.append(f'<rect x="{bx}" y="{by}" width="116" height="16" rx="4" fill="#031036"/>')
            parts.append(f'<circle cx="{bx + 20}" cy="{by + 8}" r="4.5" fill="{lcol}"/>')
            parts.append(f'<circle cx="{bx + 42}" cy="{by + 8}" r="4.5" fill="{lcol}"/>')
            parts.append(f'<circle cx="{bx + 88}" cy="{by + 8}" r="4.5" fill="{lcol}"/>')

        y += row_h

    # Footnote
    parts.append('<rect x="80" y="802" width="914" height="132" rx="14" fill="#031036"/>')
    parts.append('<text x="108" y="846" fill="#F5BE00" font-size="20" font-weight="900" font-family="system-ui, -apple-system, sans-serif">REGRA DE OURO IALA REGIÃO B ("Red Right Returning"):</text>')
    parts.append('<text x="108" y="882" fill="#FFFFFF" font-size="19" font-weight="700" font-family="system-ui, -apple-system, sans-serif">Quem ENTRA no porto deixa ENCARNADA (E) por Boreste e VERDE (V) por Bombordo.</text>')
    parts.append('<text x="108" y="914" fill="#94A3B8" font-size="17" font-weight="600" font-family="system-ui, -apple-system, sans-serif">Sinais laterais comuns NUNCA usam o ritmo de grupo composto Lp(2+1).</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#F5BE00"/>
  <text x="80" y="92" fill="#031036" font-size="21" font-weight="900" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">IALA REGIÃO B • SINAIS LATERAIS</text>
  <circle cx="964" cy="88" r="36" fill="none" stroke="#FFFFFF" stroke-width="6.5"/>
  <text x="964" y="94" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">02/03</text>
  <text x="80" y="182" fill="#031036" font-size="30" font-weight="900" font-family="system-ui, -apple-system, sans-serif">Tabela Oficial dos Sinais Laterais (IALA B)</text>
  {"".join(parts)}
  <g transform="translate(80, 984)">
    <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="#031036"/>
    <text x="36" y="18" fill="#031036" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
  </g>
  <text x="1000" y="1002" fill="#031036" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">IALA REGIÃO B • DHN / NORMAM</text>
</svg>'''


def make_slide_03_foco() -> str:
    cards = [
        ("1. NÃO CONFUNDIR COM AS LUZES DO NAVIO (RIPEAM)!", "No navio (RIPEAM): Boreste = Verde, Bombordo = Vermelho.", "Na bóia IALA B (entrando no porto): Boreste = ENCARNADA (E), Bombordo = VERDE (V)!", "#F5BE00"),
        ("2. COMO LER O CANAL PREFERENCIAL (VEV vs EVE)", "A cor PRINCIPAL (topo e base) diz qual sinal lateral foi modificado.", "VEV = Bombordo Modificado (deixa por BB -> canal preferencial é a BORESTE)!", "#10B981"),
        ("3. RITMO EXCLUSIVO Lp(2+1)", "Grupo de lampejos compostos (2+1) identifica exclusivamente Canal Preferencial.", "Bóias laterais simples usam qualquer ritmo EXCETO Lp(2+1).", "#38BDF8"),
    ]
    parts = []
    y = 280
    for c_title, l1, l2, accent in cards:
        parts.append(f'<rect x="92" y="{y}" width="908" height="175" rx="16" fill="#0A1B4D" stroke="{accent}" stroke-width="2"/>')
        parts.append(f'<text x="122" y="{y + 44}" fill="{accent}" font-size="22" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(c_title)}</text>')
        ly = y + 82
        for ln in wrap_lines(l1, 20, 840, bold=True)[:2]:
            parts.append(f'<text x="122" y="{ly}" fill="#FFFFFF" font-size="20" font-weight="700" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
            ly += 26
        for ln in wrap_lines(l2, 18, 840, bold=False)[:2]:
            parts.append(f'<text x="122" y="{ly + 6}" fill="#94A3B8" font-size="18.5" font-weight="600" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
            ly += 24
        y += 198

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#031036"/>
  <rect x="0" y="0" width="34" height="{S}" fill="#F5BE00"/>
  <text x="80" y="92" fill="#FFFFFF" font-size="21" font-weight="900" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">IALA REGIÃO B • SINAIS LATERAIS</text>
  <circle cx="964" cy="88" r="36" fill="none" stroke="#FFFFFF" stroke-width="6.5"/>
  <text x="964" y="94" fill="#FFFFFF" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">03/03</text>
  <text x="92" y="226" fill="#F5BE00" font-size="38" font-weight="900" font-family="system-ui, -apple-system, sans-serif">FOCO DE PROVA • IALA REGIÃO B</text>
  {"".join(parts)}
  <g transform="translate(80, 984)">
    <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="#FFFFFF"/>
    <text x="36" y="18" fill="#FFFFFF" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
  </g>
  <text x="1000" y="1002" fill="#FFFFFF" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">IALA REGIÃO B • DHN / NORMAM</text>
</svg>'''


def main():
    slides = [
        ("balizamento-iala-laterais-s01.png", make_slide_01()),
        ("balizamento-iala-laterais-s02.png", make_slide_02_table()),
        ("balizamento-iala-laterais-s03.png", make_slide_03_foco()),
    ]
    for fname, svg in slides:
        render_svg_to_png(svg, OUT_MEDIA / fname)
        print(f"Generated {fname}")

    post_obj = {
        "id": "2026-12-16-sec5-balizamento-034-iala-laterais",
        "created_at": "2026-12-16T23:20:00Z",
        "batch_cycle": 1,
        "persona_id": "migueles.bowditch",
        "section_id": "sec-5",
        "source": {
            "book": "DHN / Marinha do Brasil – Carta 12.000 (INT 1) & Sistema B da IALA",
            "chapter": "Balizamento Cego e Luminoso – Sinais Laterais",
            "pages": "Quadro Resumo IALA B (bg4)",
            "anchor_concept": "Sinais Laterais e Canais Preferenciais (IALA Região B)"
        },
        "format": "flashcard_carousel",
        "slides": [
            {
                "type": "question",
                "title": "Slide 1/3 • Sinais Laterais & Canais Preferenciais (IALA B)",
                "prompt": "Para quem ENTRA no porto (Sistema B da IALA): de qual bordo se deixam as bóias Verde (V) e Encarnada (E), e como identificar o canal preferencial em uma bifurcação?",
                "media_url": "./content/posts/media/balizamento-iala-laterais-s01.png"
            },
            {
                "type": "concept",
                "title": "Slide 2/3 • Tabela Oficial dos Sinais Laterais (IALA B)",
                "body": "• Bombordo (V): Verde, cilíndrica/pilar/charuto, tope cilindro verde, luz verde (qualquer ritmo, exceto Lp 2+1).\n• Boreste (E): Encarnada, cônica/pilar/charuto, tope cone encarnado vértice p/ cima, luz encarnada (qualquer ritmo, exceto Lp 2+1).\n• Canal Preferencial a Boreste (VEV): Verde c/ faixa larga horizontal encarnada, tope cilindro verde, luz verde Lp(2+1).\n• Canal Preferencial a Bombordo (EVE): Encarnada c/ faixa larga horizontal verde, tope cone encarnado, luz encarnada Lp(2+1).",
                "media_url": "./content/posts/media/balizamento-iala-laterais-s02.png"
            },
            {
                "type": "answer",
                "title": "Slide 3/3 • Foco de Prova (PSCPP)",
                "exam_tip": "(1) Não inverter com as luzes de bordo do RIPEAM: na bóia IALA B entrando no porto, Encarnada fica a Boreste ('Red Right Returning') e Verde a Bombordo. (2) O ritmo Lp(2+1) é exclusivo dos Canais Preferenciais.",
                "media_url": "./content/posts/media/balizamento-iala-laterais-s03.png"
            }
        ],
        "infographic": None,
        "video": None,
        "caption": "Balizamento IALA Região B (Brasil): Sinais Laterais e Canais Preferenciais em 3 slides visuais com tabela oficial e regra de entrada no porto. #Balizamento #IALAB #Carta12000 #PSCPP #Praticagem",
        "tags": ["Balizamento", "IALAB", "SinaisLaterais", "CanalPreferencial", "Carta12000"],
        "difficulty": 2
    }

    (OUT_POSTS / f"{post_obj['id']}.json").write_text(json.dumps(post_obj, ensure_ascii=False, indent=2), encoding="utf-8")
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    state["total_study_posts"] = len(list(OUT_POSTS.glob("*.json")))
    state["last_generated_at"] = "2026-12-16T23:20:00Z"
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {post_obj['id']}.json; total_study_posts={state['total_study_posts']}")


if __name__ == "__main__":
    main()
