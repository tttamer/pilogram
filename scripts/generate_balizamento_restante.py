#!/usr/bin/env python3
"""
Generate Balizamento carousels (036-039) with:
- Visual buoy/sign drawings INSIDE tables
- Larger, zoom-free typography (20-26 px+)
- Dedicated separate post for Bridge Signs (039) vs Waterway Buoys/Margins (038)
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
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def wrap_lines(text: str, font_size: float, max_w: float, bold: bool = False) -> list[str]:
    avg_w = font_size * (0.58 if bold else 0.53)
    max_chars = max(10, int(max_w / avg_w))
    return textwrap.wrap(text, width=max_chars)


def render_svg_to_png(svg_str: str, out_png: Path):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(f'<!DOCTYPE html><html><body style="margin:0;padding:0;overflow:hidden;">{svg_str}</body></html>')
        html_path = tf.name
    try:
        subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", f"--window-size={S},{S}", "--hide-scrollbars", f"--screenshot={out_png}", f"file://{html_path}"],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    finally:
        os.unlink(html_path)


def cover_header(badge: str, title: str, subtitle: str, num: str, total: str) -> str:
    bw = max(210, len(badge) * 20 + 44)
    tx = 80 + bw + 20
    return f'''
    <rect x="80" y="54" width="{bw}" height="62" rx="12" fill="#031036"/>
    <text x="{80 + bw/2}" y="96" fill="#F5BE00" font-size="30" font-weight="900" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(badge)}</text>
    <text x="{tx}" y="82" fill="#031036" font-size="23" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>
    <text x="{tx}" y="109" fill="#475569" font-size="17" font-weight="700" font-family="system-ui, -apple-system, sans-serif">{esc(subtitle)}</text>
    <circle cx="964" cy="85" r="36" fill="none" stroke="#F5BE00" stroke-width="6.5"/>
    <text x="964" y="91" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{num}/{total}</text>
    <g transform="translate(80, 984)">
      <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="#031036"/>
      <text x="36" y="18" fill="#031036" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
    </g>
    <text x="1000" y="1002" fill="#031036" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">IALA REGIÃO B • DHN / NORMAM</text>
    '''


def inner_header(header_txt: str, num: str, total: str, dark_bg: bool = False) -> str:
    tc = "#FFFFFF" if dark_bg else "#031036"
    return f'''
    <text x="80" y="92" fill="{tc}" font-size="21" font-weight="900" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">{esc(header_txt)}</text>
    <circle cx="964" cy="88" r="36" fill="none" stroke="#FFFFFF" stroke-width="6.5"/>
    <text x="964" y="94" fill="{tc}" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{num}/{total}</text>
    <g transform="translate(80, 984)">
      <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="{tc}"/>
      <text x="36" y="18" fill="{tc}" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
    </g>
    <text x="1000" y="1002" fill="{tc}" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">IALA REGIÃO B • DHN / NORMAM</text>
    '''


def make_visual_table(
    header_txt: str,
    title: str,
    num: str,
    total: str,
    col_widths: list[int],
    col_headers: list[tuple[str, str]],
    rows: list[tuple[str, list[str]]],
    visual_fn,
    footnote: str = "",
) -> str:
    """Table with a dedicated visual drawing column + large readable text."""
    assert sum(col_widths) <= SAFE_W + 4
    col_x = []
    cx = SAFE_L
    for w in col_widths:
        col_x.append(cx)
        cx += w

    parts = []
    for i, (h1, h2) in enumerate(col_headers):
        w = col_widths[i] - 6
        parts.append(f'<rect x="{col_x[i]}" y="205" width="{w}" height="78" rx="10" fill="#031036"/>')
        align = "start" if i == 0 else "middle"
        tx = col_x[i] + 14 if i == 0 else col_x[i] + w / 2
        parts.append(f'<text x="{tx}" y="240" fill="#F5BE00" font-size="19" font-weight="900" font-family="system-ui, sans-serif" text-anchor="{align}">{esc(h1)}</text>')
        if h2:
            parts.append(f'<text x="{tx}" y="266" fill="#CBD5E1" font-size="14.5" font-weight="600" font-family="system-ui, sans-serif" text-anchor="{align}">{esc(h2)}</text>')

    avail_h = (812 if footnote else 935) - 295
    row_h = min(145, avail_h // max(1, len(rows)))
    y = 295
    for r_idx, (vkey, cells) in enumerate(rows):
        bg = "#FFFBEB" if r_idx % 2 == 0 else "#FEF3C7"
        # Visual cell is column index 1
        for i in range(len(col_widths)):
            w = col_widths[i] - 6
            if i == 1:
                parts.append(f'<rect x="{col_x[i]}" y="{y}" width="{w}" height="{row_h - 8}" rx="10" fill="#FFFFFF" stroke="#D97706" stroke-width="1.5"/>')
                parts.append(visual_fn(vkey, col_x[i] + w / 2, y + (row_h - 8) / 2))
            else:
                cell_idx = 0 if i == 0 else i - 1
                cell = cells[cell_idx]
                parts.append(f'<rect x="{col_x[i]}" y="{y}" width="{w}" height="{row_h - 8}" rx="10" fill="{bg}" stroke="#D97706" stroke-width="1.5"/>')
                fsize = 20 if len(cell) < 28 else 18.5
                align = "start" if i == 0 else "middle"
                tx = col_x[i] + 16 if i == 0 else col_x[i] + w / 2
                lines = wrap_lines(cell, fsize, w - 26, bold=True)
                ty = y + (row_h - 8) / 2 - (len(lines) - 1) * 13 + 7
                for ln in lines:
                    parts.append(f'<text x="{tx}" y="{ty}" fill="#031036" font-size="{fsize}" font-weight="800" font-family="system-ui, sans-serif" text-anchor="{align}">{esc(ln)}</text>')
                    ty += 25
        y += row_h

    if footnote:
        fn_lines = wrap_lines(footnote, 19, SAFE_W - 48, bold=True)
        parts.append(f'<rect x="{SAFE_L}" y="822" width="{SAFE_W - 6}" height="118" rx="14" fill="#031036"/>')
        fy = 862 if len(fn_lines) <= 2 else 850
        for ln in fn_lines[:3]:
            parts.append(f'<text x="{SAFE_L + 24}" y="{fy}" fill="#F5BE00" font-size="19" font-weight="800" font-family="system-ui, sans-serif">{esc(ln)}</text>')
            fy += 28

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#F5BE00"/>
  {inner_header(header_txt, num, total, dark_bg=False)}
  <text x="{SAFE_L}" y="175" fill="#031036" font-size="30" font-weight="900" font-family="system-ui, sans-serif">{esc(title)}</text>
  {"".join(parts)}
</svg>'''


def make_foco_slide(header_txt: str, title: str, num: str, total: str, cards: list[tuple[str, str, str, str]]) -> str:
    parts = []
    y = 275
    for c_title, l1, l2, accent in cards:
        parts.append(f'<rect x="92" y="{y}" width="908" height="182" rx="16" fill="#0A1B4D" stroke="{accent}" stroke-width="2"/>')
        parts.append(f'<text x="122" y="{y + 44}" fill="{accent}" font-size="23" font-weight="900" font-family="system-ui, sans-serif">{esc(c_title)}</text>')
        ly = y + 84
        for ln in wrap_lines(l1, 21, 840, bold=True)[:2]:
            parts.append(f'<text x="122" y="{ly}" fill="#FFFFFF" font-size="21" font-weight="700" font-family="system-ui, sans-serif">{esc(ln)}</text>')
            ly += 27
        for ln in wrap_lines(l2, 19, 840, bold=False)[:2]:
            parts.append(f'<text x="122" y="{ly + 6}" fill="#CBD5E1" font-size="19" font-weight="600" font-family="system-ui, sans-serif">{esc(ln)}</text>')
            ly += 25
        y += 204

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#031036"/>
  <rect x="0" y="0" width="34" height="{S}" fill="#F5BE00"/>
  {inner_header(header_txt, num, total, dark_bg=True)}
  <text x="92" y="224" fill="#F5BE00" font-size="38" font-weight="900" font-family="system-ui, sans-serif">{esc(title)}</text>
  {"".join(parts)}
</svg>'''


def save_post(post_id: str, created_at: str, chapter: str, pages: str, anchor: str, caption: str, tags: list[str], difficulty: int, slides_spec: list[tuple[str, str, str, str | None, str]]):
    slide_objs = []
    for idx, (stype, stitle, body, tip, svg_str) in enumerate(slides_spec, 1):
        img_name = f"{post_id.replace('2026-12-16-sec5-', '')}-s{idx:02d}.png"
        render_svg_to_png(svg_str, OUT_MEDIA / img_name)
        s_obj: dict = {"type": stype, "title": stitle, "media_url": f"./content/posts/media/{img_name}"}
        if stype == "question":
            s_obj["prompt"] = body
        elif body:
            s_obj["body"] = body
        if tip:
            s_obj["exam_tip"] = tip
        slide_objs.append(s_obj)

    post_obj = {
        "id": post_id,
        "created_at": created_at,
        "batch_cycle": 1,
        "persona_id": "migueles.bowditch",
        "section_id": "sec-5",
        "source": {"book": "DHN / Marinha do Brasil – Carta 12.000 & Sistema B da IALA", "chapter": chapter, "pages": pages, "anchor_concept": anchor},
        "format": "flashcard_carousel",
        "slides": slide_objs,
        "infographic": None,
        "video": None,
        "caption": caption,
        "tags": tags,
        "difficulty": difficulty,
    }
    (OUT_POSTS / f"{post_id}.json").write_text(json.dumps(post_obj, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Created {post_id} ({len(slide_objs)} slides)")


# Visual drawing helpers for tables
def draw_nonlat_buoy(key: str, cx: float, cy: float) -> str:
    if key == "pe":
        return (
            f'<polygon points="{cx-14},{cy+32} {cx-7},{cy-6} {cx+7},{cy-6} {cx+14},{cy+32}" fill="#0F172A" stroke="#031036" stroke-width="2"/>'
            f'<polygon points="{cx-10},{cy+18} {cx-8},{cy+6} {cx+8},{cy+6} {cx+10},{cy+18}" fill="#EF4444"/>'
            f'<line x1="{cx}" y1="{cy-6}" x2="{cx}" y2="{cy-34}" stroke="#031036" stroke-width="2.5"/>'
            f'<circle cx="{cx}" cy="{cy-34}" r="6.5" fill="#031036"/>'
            f'<circle cx="{cx}" cy="{cy-19}" r="6.5" fill="#031036"/>'
        )
    if key == "eb":
        return (
            f'<circle cx="{cx}" cy="{cy+12}" r="22" fill="#FFFFFF" stroke="#031036" stroke-width="2"/>'
            f'<path d="M {cx-9} {cy-7} L {cx-9} {cy+31} M {cx} {cy-10} L {cx} {cy+34} M {cx+9} {cy-7} L {cx+9} {cy+31}" stroke="#EF4444" stroke-width="6"/>'
            f'<circle cx="{cx}" cy="{cy+12}" r="22" fill="none" stroke="#031036" stroke-width="2"/>'
            f'<line x1="{cx}" y1="{cy-10}" x2="{cx}" y2="{cy-30}" stroke="#031036" stroke-width="2.5"/>'
            f'<circle cx="{cx}" cy="{cy-31}" r="7" fill="#EF4444" stroke="#031036" stroke-width="1.5"/>'
        )
    if key == "esp":
        return (
            f'<rect x="{cx-16}" y="{cy-2}" width="32" height="34" rx="4" fill="#FACC15" stroke="#031036" stroke-width="2"/>'
            f'<line x1="{cx}" y1="{cy-2}" x2="{cx}" y2="{cy-24}" stroke="#031036" stroke-width="2.5"/>'
            f'<path d="M {cx-9} {cy-36} L {cx+9} {cy-18} M {cx+9} {cy-36} L {cx-9} {cy-18}" stroke="#FACC15" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M {cx-9} {cy-36} L {cx+9} {cy-18} M {cx+9} {cy-36} L {cx-9} {cy-18}" stroke="#031036" stroke-width="1.8" stroke-linecap="round"/>'
        )
    # novo perigo (duplicated icon)
    return (
        f'<rect x="{cx-26}" y="{cy-2}" width="18" height="28" rx="3" fill="#031036"/>'
        f'<rect x="{cx-26}" y="{cy+8}" width="18" height="8" fill="#FACC15"/>'
        f'<rect x="{cx+8}" y="{cy-2}" width="18" height="28" rx="3" fill="#031036"/>'
        f'<rect x="{cx+8}" y="{cy+8}" width="18" height="8" fill="#FACC15"/>'
        f'<text x="{cx}" y="{cy-14}" fill="#B91C1C" font-size="14" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">2× IDÊNTICOS</text>'
    )


def draw_cardinal_buoy(key: str, cx: float, cy: float) -> str:
    if key == "N":
        return (
            f'<polygon points="{cx},{cy-42} {cx+9},{cy-28} {cx-9},{cy-28}" fill="#031036"/>'
            f'<polygon points="{cx},{cy-25} {cx+9},{cy-11} {cx-9},{cy-11}" fill="#031036"/>'
            f'<rect x="{cx-12}" y="{cy-5}" width="24" height="19" fill="#031036"/>'
            f'<rect x="{cx-12}" y="{cy+14}" width="24" height="19" fill="#FACC15" stroke="#031036" stroke-width="1.5"/>'
        )
    if key == "E":
        return (
            f'<polygon points="{cx},{cy-42} {cx+9},{cy-28} {cx-9},{cy-28}" fill="#031036"/>'
            f'<polygon points="{cx-9},{cy-24} {cx+9},{cy-24} {cx},{cy-10}" fill="#031036"/>'
            f'<rect x="{cx-12}" y="{cy-5}" width="24" height="13" fill="#031036"/>'
            f'<rect x="{cx-12}" y="{cy+8}" width="24" height="13" fill="#FACC15" stroke="#031036" stroke-width="1"/>'
            f'<rect x="{cx-12}" y="{cy+21}" width="24" height="13" fill="#031036"/>'
        )
    if key == "S":
        return (
            f'<polygon points="{cx-9},{cy-40} {cx+9},{cy-40} {cx},{cy-26}" fill="#031036"/>'
            f'<polygon points="{cx-9},{cy-23} {cx+9},{cy-23} {cx},{cy-9}" fill="#031036"/>'
            f'<rect x="{cx-12}" y="{cy-5}" width="24" height="19" fill="#FACC15" stroke="#031036" stroke-width="1.5"/>'
            f'<rect x="{cx-12}" y="{cy+14}" width="24" height="19" fill="#031036"/>'
        )
    # W
    return (
        f'<polygon points="{cx-9},{cy-42} {cx+9},{cy-42} {cx},{cy-28}" fill="#031036"/>'
        f'<polygon points="{cx},{cy-24} {cx+9},{cy-10} {cx-9},{cy-10}" fill="#031036"/>'
        f'<rect x="{cx-12}" y="{cy-5}" width="24" height="13" fill="#FACC15" stroke="#031036" stroke-width="1"/>'
        f'<rect x="{cx-12}" y="{cy+8}" width="24" height="13" fill="#031036"/>'
        f'<rect x="{cx-12}" y="{cy+21}" width="24" height="13" fill="#FACC15" stroke="#031036" stroke-width="1"/>'
    )


def draw_margin_sign(key: str, cx: float, cy: float) -> str:
    box = f'<rect x="{cx-28}" y="{cy-28}" width="56" height="56" fill="#FFFFFF" stroke="#B91C1C" stroke-width="3.5"/>'
    if key == "sq":
        return box + f'<rect x="{cx-13}" y="{cy-13}" width="26" height="26" fill="none" stroke="#B91C1C" stroke-width="3.5"/>'
    return box + f'<text x="{cx}" y="{cy+11}" fill="#B91C1C" font-size="34" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">{key}</text>'


def draw_bridge_sign(key: str, cx: float, cy: float) -> str:
    if key == "proib":
        return (
            f'<rect x="{cx-36}" y="{cy-22}" width="72" height="44" fill="#EF4444" stroke="#031036" stroke-width="2.5"/>'
            f'<rect x="{cx-36}" y="{cy-7}" width="72" height="14" fill="#FFFFFF"/>'
        )
    if key == "two_way":
        return f'<polygon points="{cx},{cy-30} {cx+30},{cy} {cx},{cy+30} {cx-30},{cy}" fill="#FACC15" stroke="#031036" stroke-width="2.5"/>'
    if key == "one_way":
        return (
            f'<polygon points="{cx-20},{cy-24} {cx+4},{cy} {cx-20},{cy+24} {cx-44},{cy}" fill="#FACC15" stroke="#031036" stroke-width="2.5"/>'
            f'<polygon points="{cx+20},{cy-24} {cx+44},{cy} {cx+20},{cy+24} {cx-4},{cy}" fill="#FACC15" stroke="#031036" stroke-width="2.5"/>'
        )
    if key == "pilar_dir":
        return (
            f'<rect x="{cx-28}" y="{cy-28}" width="56" height="56" fill="#FFFFFF" stroke="#031036" stroke-width="2.5"/>'
            f'<polygon points="{cx},{cy-18} {cx+18},{cy+16} {cx-18},{cy+16}" fill="#10B981" stroke="#031036" stroke-width="1.5"/>'
        )
    # pilar_esq
    return (
        f'<rect x="{cx-28}" y="{cy-28}" width="56" height="56" fill="#FFFFFF" stroke="#031036" stroke-width="2.5"/>'
        f'<rect x="{cx-16}" y="{cy-16}" width="32" height="32" fill="#EF4444" stroke="#031036" stroke-width="1.5"/>'
    )


def build_all():
    # 036: Perigo Isolado, Águas Seguras, Especial & Novos Perigos (with visual table!)
    p036_s1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#FFFFFF"/>
  {cover_header('IALA "B"', "PERIGO ISOLADO, ÁGUAS SEGURAS & ESPECIAL", "SINAIS NÃO-LATERAIS & NOVOS PERIGOS", "01", "03")}
  <rect x="80" y="165" width="445" height="360" rx="16" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>
  <text x="302" y="204" fill="#031036" font-size="22" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">PERIGO ISOLADO (PE)</text>
  <ellipse cx="302" cy="365" rx="45" ry="10" fill="#CBD5E1"/>
  <polygon points="282,365 292,275 312,275 322,365" fill="#0F172A" stroke="#031036" stroke-width="2"/>
  <polygon points="286,328 289,306 315,306 318,328" fill="#EF4444"/>
  <line x1="302" y1="275" x2="302" y2="225" stroke="#031036" stroke-width="3"/>
  <circle cx="302" cy="230" r="10" fill="#031036"/><circle cx="302" cy="254" r="10" fill="#031036"/>
  <text x="302" y="415" fill="#031036" font-size="20" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Tope: 2 esferas pretas</text>
  <text x="302" y="446" fill="#B91C1C" font-size="19" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Preta c/ faixa encarnada</text>
  <text x="302" y="480" fill="#1D4ED8" font-size="21" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">Luz: BRANCA • Lp(2)</text>

  <rect x="555" y="165" width="445" height="360" rx="16" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>
  <text x="777" y="204" fill="#031036" font-size="22" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">ÁGUAS SEGURAS (EB)</text>
  <ellipse cx="777" cy="365" rx="45" ry="10" fill="#CBD5E1"/>
  <circle cx="777" cy="330" r="34" fill="#FFFFFF" stroke="#031036" stroke-width="2.5"/>
  <path d="M 762 299 L 762 361 M 777 296 L 777 364 M 792 299 L 792 361" stroke="#EF4444" stroke-width="10"/>
  <circle cx="777" cy="330" r="34" fill="none" stroke="#031036" stroke-width="2.5"/>
  <line x1="777" y1="296" x2="777" y2="235" stroke="#031036" stroke-width="3"/>
  <circle cx="777" cy="232" r="11" fill="#EF4444" stroke="#031036" stroke-width="2"/>
  <text x="777" y="415" fill="#031036" font-size="20" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Tope: 1 esfera encarnada</text>
  <text x="777" y="446" fill="#B91C1C" font-size="19" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Faixas VERTICAIS encarn./brancas</text>
  <text x="777" y="480" fill="#1D4ED8" font-size="19.5" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">Branca: Iso / Oc / LpL 10s / Mo(A)</text>

  <rect x="80" y="550" width="445" height="365" rx="16" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>
  <text x="302" y="590" fill="#031036" font-size="22" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">BALIZAMENTO ESPECIAL (A)</text>
  <ellipse cx="302" cy="755" rx="45" ry="10" fill="#CBD5E1"/>
  <rect x="278" y="700" width="48" height="55" rx="5" fill="#FACC15" stroke="#031036" stroke-width="2.5"/>
  <line x1="302" y1="700" x2="302" y2="648" stroke="#031036" stroke-width="3"/>
  <path d="M 288 622 L 316 650 M 316 622 L 288 650" stroke="#FACC15" stroke-width="9" stroke-linecap="round"/>
  <path d="M 288 622 L 316 650 M 316 622 L 288 650" stroke="#031036" stroke-width="2" stroke-linecap="round"/>
  <text x="302" y="805" fill="#031036" font-size="20" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Tope: "X" amarelo</text>
  <text x="302" y="836" fill="#92400E" font-size="19" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Cor: Amarela (formato opcional)</text>
  <text x="302" y="870" fill="#B45309" font-size="19.5" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">Luz: AMARELA (ritmo próprio)</text>

  <rect x="555" y="550" width="445" height="365" rx="16" fill="#031036"/>
  <text x="777" y="594" fill="#F5BE00" font-size="23" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">NOVOS PERIGOS</text>
  <text x="582" y="644" fill="#FFFFFF" font-size="19" font-weight="700" font-family="system-ui, sans-serif">• Obstruções não cartografadas.</text>
  <text x="582" y="692" fill="#FFFFFF" font-size="19" font-weight="700" font-family="system-ui, sans-serif">• Grave: sinal DUPLICADO (idêntico).</text>
  <text x="582" y="742" fill="#F5BE00" font-size="19.5" font-weight="800" font-family="system-ui, sans-serif">• Luz: Lampejos RÁPIDOS (LpR/LpMR).</text>
  <text x="582" y="792" fill="#38BDF8" font-size="20" font-weight="900" font-family="system-ui, sans-serif">• Racon: código Morse "D" (– • •)</text>
  <text x="582" y="826" fill="#CBD5E1" font-size="18" font-weight="600" font-family="system-ui, sans-serif">  (traço de 1 MN na tela do radar).</text>
</svg>'''

    p036_s2 = make_visual_table(
        "IALA B • SINAIS NÃO-LATERAIS", "Tabela Visual: Não-Laterais & Novos Perigos", "02", "03",
        [190, 145, 305, 280],
        [("SINAL", "Carta"), ("VISUAL", "Bóia + Tope"), ("COR & FORMATO", "Cego"), ("LUZ & RITMO", "Luminoso")],
        [
            ("pe", ["Perigo Isolado (PE)", "Preta c/ faixa(s) encarnada(s) • 2 esferas pretas", "Branca • Lp(2)"]),
            ("eb", ["Águas Seguras (EB)", "Faixas verticais encarn. e brancas • 1 esfera encarnada", "Branca • Iso, Oc, LpL 10s, Mo(A)"]),
            ("esp", ["Especial (A)", "Amarela • Tope em 'X' amarelo", "Amarela • Ritmo próprio"]),
            ("novo", ["Novo Perigo", "Cardinal/Lateral duplicado se grave", "LpR / LpMR + Racon 'D' (1 MN)"]),
        ],
        draw_nonlat_buoy,
        footnote="ÁGUAS SEGURAS: indica águas navegáveis em torno do sinal (meio de canal ou aproximação de terra)."
    )

    p036_s3 = make_foco_slide(
        "IALA B • SINAIS NÃO-LATERAIS", "FOCO DE PROVA • NÃO-LATERAIS", "03", "03",
        [
            ("1. ESFERAS PRETAS vs ENCARNADA", "2 esferas PRETAS verticais = Perigo Isolado (luz branca Lp-2).", "1 esfera ENCARNADA = Águas Seguras (luz branca Iso / Oc / LpL 10s / Mo-A).", "#F5BE00"),
            ("2. FAIXAS HORIZONTAIS vs VERTICAIS", "Perigo Isolado: faixas HORIZONTAIS encarnadas sobre fundo preto.", "Águas Seguras: faixas VERTICAIS encarnadas e brancas.", "#10B981"),
            ("3. NOVO PERIGO: RACON 'D'", "Racon codificado com a letra Morse 'D' (– • •) exibindo 1 MN na tela do radar.", "O sinal duplicado só é retirado quando o perigo já estiver divulgado.", "#38BDF8"),
        ]
    )

    save_post(
        "2026-12-16-sec5-balizamento-036-nao-laterais", "2026-12-16T23:26:00Z",
        "Balizamento Cego e Luminoso – Sinais Não-Laterais", "Quadro Resumo IALA B (bg4)",
        "Perigo Isolado, Águas Seguras, Balizamento Especial e Novos Perigos",
        "Balizamento IALA Região B: Perigo Isolado, Águas Seguras, Balizamento Especial e Novos Perigos com tabela visual integrada. #Balizamento #IALAB #PerigoIsolado #AguasSeguras #PSCPP",
        ["Balizamento", "IALAB", "PerigoIsolado", "AguasSeguras", "NovosPerigos"], 2,
        [
            ("question", "Slide 1/3 • Sinais Não-Laterais & Novos Perigos", "Como distinguir visualmente (dia e noite) Perigo Isolado, Águas Seguras, Balizamento Especial e Novos Perigos?", None, p036_s1),
            ("concept", "Slide 2/3 • Tabela Visual (bg4)", "Comparativo visual integrado de cor, formato, tope e ritmo luminoso.", None, p036_s2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Perigo Isolado: 2 esferas pretas e Lp(2) branca; Águas Seguras: 1 esfera encarnada e Mo(A)/Iso/Oc/LpL 10s; Novo Perigo: Racon 'D'.", p036_s3),
        ]
    )

    # 037: Sinais Cardinais (Norte, Leste, Sul, Oeste) with visual table!
    cx, cy = 540, 540
    p037_s1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#FFFFFF"/>
  {cover_header('IALA "B"', "SINAIS CARDINAIS (N • L • S • O)", "QUADRANTES DE PASSAGEM SEGURA & CONES", "01", "03")}
  <line x1="210" y1="210" x2="870" y2="870" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="10 6"/>
  <line x1="870" y1="210" x2="210" y2="870" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="10 6"/>
  <circle cx="{cx}" cy="{cy}" r="58" fill="#FEE2E2" stroke="#EF4444" stroke-width="3"/>
  <text x="{cx}" y="{cy - 4}" fill="#B91C1C" font-size="17" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">PONTO DE</text>
  <text x="{cx}" y="{cy + 18}" fill="#B91C1C" font-size="17" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">REFERÊNCIA</text>

  <g transform="translate(540, 295)">
    <polygon points="0,-58 14,-36 -14,-36" fill="#031036"/>
    <polygon points="0,-32 14,-10 -14,-10" fill="#031036"/>
    <rect x="-18" y="-2" width="36" height="32" fill="#031036"/>
    <rect x="-18" y="30" width="36" height="32" fill="#FACC15" stroke="#031036" stroke-width="1.5"/>
    <text x="0" y="-76" fill="#031036" font-size="23" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">NORTE (PASSAR AO NORTE)</text>
    <text x="0" y="94" fill="#1D4ED8" font-size="19" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">LpR ou LpMR (contínuo)</text>
  </g>

  <g transform="translate(540, 770)">
    <polygon points="-14,-58 14,-58 0,-36" fill="#031036"/>
    <polygon points="-14,-32 14,-32 0,-10" fill="#031036"/>
    <rect x="-18" y="-2" width="36" height="32" fill="#FACC15" stroke="#031036" stroke-width="1.5"/>
    <rect x="-18" y="30" width="36" height="32" fill="#031036"/>
    <text x="0" y="94" fill="#031036" font-size="23" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">SUL (PASSAR AO SUL)</text>
    <text x="0" y="122" fill="#1D4ED8" font-size="19" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">GrLpR(6)+LpL 15s / GrLpMR(6)+LpL 10s</text>
  </g>

  <g transform="translate(835, 520)">
    <polygon points="0,-58 14,-36 -14,-36" fill="#031036"/>
    <polygon points="-14,-30 14,-30 0,-8" fill="#031036"/>
    <rect x="-18" y="-2" width="36" height="22" fill="#031036"/>
    <rect x="-18" y="20" width="36" height="22" fill="#FACC15" stroke="#031036" stroke-width="1"/>
    <rect x="-18" y="42" width="36" height="22" fill="#031036"/>
    <text x="0" y="94" fill="#031036" font-size="22" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">LESTE (3h)</text>
    <text x="0" y="120" fill="#1D4ED8" font-size="18" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">GrLpR(3) 10s / LpMR(3) 5s</text>
  </g>

  <g transform="translate(245, 520)">
    <polygon points="-14,-58 14,-58 0,-36" fill="#031036"/>
    <polygon points="0,-32 14,-10 -14,-10" fill="#031036"/>
    <rect x="-18" y="-2" width="36" height="22" fill="#FACC15" stroke="#031036" stroke-width="1"/>
    <rect x="-18" y="20" width="36" height="22" fill="#031036"/>
    <rect x="-18" y="42" width="36" height="22" fill="#FACC15" stroke="#031036" stroke-width="1"/>
    <text x="0" y="94" fill="#031036" font-size="22" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">OESTE (9h)</text>
    <text x="0" y="120" fill="#1D4ED8" font-size="18" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">GrLpR(9) 15s / LpMR(9) 10s</text>
  </g>
</svg>'''

    p037_s2 = make_visual_table(
        "IALA B • SINAIS CARDINAIS", "Tabela Visual dos 4 Sinais Cardinais", "02", "03",
        [160, 140, 310, 310],
        [("SINAL", "Quadrante"), ("VISUAL", "Cones + Cor"), ("TOPE & PINTURA", "Pilar / Charuto"), ("LUZ BRANCA", "Relógio 12/3/6/9h")],
        [
            ("N", ["Norte (N)", "2 cones ▲▲ • Preto sobre amarelo", "LpR ou LpMR (contínuo)"]),
            ("E", ["Leste (E)", "Base a base ▲▼ • Preto c/ faixa amarela", "GrLpMR(3) 5s ou GrLpR(3) 10s"]),
            ("S", ["Sul (S)", "2 cones ▼▼ • Amarelo sobre preto", "GrLpMR(6)+LpL 10s / GrLpR(6)+LpL 15s"]),
            ("W", ["Oeste (W)", "Ponta a ponta ▼▲ • Amarelo c/ faixa preta", "GrLpMR(9) 10s ou GrLpR(9) 15s"]),
        ],
        draw_cardinal_buoy,
        footnote="RELÓGIO: 12h (N = contínuo) • 3h (E = 3 lampejos) • 6h (S = 6 + 1 longo) • 9h (W = 9 lampejos)."
    )

    p037_s3 = make_foco_slide(
        "IALA B • SINAIS CARDINAIS", "FOCO DE PROVA • CARDINAIS", "03", "03",
        [
            ("1. O NOME INDICA O LADO SEGURO!", "O sinal cardinal indica o quadrante onde estão as águas MAIS PROFUNDAS (seguras).", "Ex.: Sinal Cardinal Leste deve ser deixado a Oeste (passar pelo LESTE dele)!", "#F5BE00"),
            ("2. MACETE DOS CONES = CORES", "Os cones apontam onde está a faixa PRETA: Norte (▲▲) = preto em cima; Sul (▼▼) = preto embaixo.", "Oeste (▼▲ pontas p/ centro) = faixa preta no meio; Leste (▲▼) = preto nas pontas.", "#10B981"),
            ("3. POR QUE O SUL TEM UM LAMPEJO LONGO (LpL)?", "Para evitar confundir 6 lampejos curtos com 3 (Leste) ou 9 (Oeste) em mar agitado.", "O lampejo longo (LpL) logo após os 6 rápidos garante a identificação do Sul!", "#38BDF8"),
        ]
    )

    save_post(
        "2026-12-16-sec5-balizamento-037-cardinais", "2026-12-16T23:27:00Z",
        "Balizamento – Sinais Cardinais (N, E, S, W)", "Quadro Resumo IALA B (bg5)",
        "Sinais Cardinais (Quadrantes, Cones, Cores e Ritmos do Relógio)",
        "Sinais Cardinais da IALA em 3 slides: quadrantes de passagem segura, tabela visual com cones/cores e relógio 12/3/6/9h. #Balizamento #SinaisCardinais #IALAB #PSCPP",
        ["Balizamento", "SinaisCardinais", "IALAB", "Carta12000"], 2,
        [
            ("question", "Slide 1/3 • Sinais Cardinais (N, L, S, O)", "Como identificar os 4 Sinais Cardinais pelos cones, cores e ritmos de luz branca, e por qual lado passar?", None, p037_s1),
            ("concept", "Slide 2/3 • Tabela Visual dos 4 Cardinais", "Tope, pintura e características luminosas integradas.", None, p037_s2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Os cones apontam onde fica a cor preta; a luz segue o relógio (3, 6+LpL, 9, contínuo); o nome do sinal indica o quadrante seguro.", p037_s3),
        ]
    )

    # 038: Hidrovia Tietê-Paraná (Bóias Fluviais & Convenções de Margem) - 2 spacious slides!
    p038_s1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#FFFFFF"/>
  {cover_header("TIETÊ-PARANÁ", "BÓIAS DE DEMARCAÇÃO DE ROTA", "MONTANTE (SUBINDO) vs JUSANTE (DESCENDO)", "01", "02")}

  <!-- Two big, spacious cards with large readable fonts (22-26 px) -->
  <rect x="80" y="180" width="440" height="580" rx="18" fill="#ECFDF5" stroke="#10B981" stroke-width="3"/>
  <text x="300" y="238" fill="#047857" font-size="28" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">BÓIA VERDE (V)</text>
  <polygon points="300,275 365,395 235,395" fill="#10B981" stroke="#031036" stroke-width="3"/>
  <rect x="242" y="405" width="116" height="14" rx="3" fill="#047857"/>
  <text x="300" y="468" fill="#031036" font-size="22" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Subindo o rio (Montante):</text>
  <text x="300" y="502" fill="#047857" font-size="25" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">Deixar por BOMBORDO</text>
  <line x1="130" y1="538" x2="470" y2="538" stroke="#A7F3D0" stroke-width="2"/>
  <text x="300" y="588" fill="#031036" font-size="22" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Descendo o rio (Jusante):</text>
  <text x="300" y="622" fill="#047857" font-size="25" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">Deixar por BORESTE</text>
  <text x="300" y="705" fill="#475569" font-size="19" font-weight="700" font-family="system-ui, sans-serif" text-anchor="middle">Adesivo noturno refletivo branco</text>

  <rect x="560" y="180" width="440" height="580" rx="18" fill="#FEF2F2" stroke="#EF4444" stroke-width="3"/>
  <text x="780" y="238" fill="#B91C1C" font-size="28" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">BÓIA ENCARNADA (E)</text>
  <polygon points="780,275 845,395 715,395" fill="#EF4444" stroke="#031036" stroke-width="3"/>
  <rect x="722" y="405" width="116" height="14" rx="3" fill="#B91C1C"/>
  <text x="780" y="468" fill="#031036" font-size="22" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Subindo o rio (Montante):</text>
  <text x="780" y="502" fill="#B91C1C" font-size="25" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">Deixar por BORESTE</text>
  <line x1="610" y1="538" x2="950" y2="538" stroke="#FECACA" stroke-width="2"/>
  <text x="780" y="588" fill="#031036" font-size="22" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">Descendo o rio (Jusante):</text>
  <text x="780" y="622" fill="#B91C1C" font-size="25" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">Deixar por BOMBORDO</text>
  <text x="780" y="705" fill="#475569" font-size="19" font-weight="700" font-family="system-ui, sans-serif" text-anchor="middle">Adesivo noturno refletivo branco</text>

  <!-- Bottom rule bar -->
  <rect x="80" y="795" width="920" height="130" rx="16" fill="#031036"/>
  <text x="540" y="846" fill="#F5BE00" font-size="23" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">SUBIR O RIO (MONTANTE) = ENTRAR NO PORTO (IALA B)</text>
  <text x="540" y="886" fill="#FFFFFF" font-size="21" font-weight="700" font-family="system-ui, sans-serif" text-anchor="middle">Subindo: Encarnada a BE e Verde a BB  |  Descendo (Jusante): inverte os bordos!</text>
</svg>'''

    p038_s2 = make_visual_table(
        "TIETÊ-PARANÁ • CONVENÇÕES", "Convenções de Balizas em Margem", "02", "02",
        [200, 140, 580],
        [("SÍMBOLO", "Margem"), ("VISUAL", "Placa"), ("SIGNIFICADO PARA A NAVEGAÇÃO", "Hidrovia Tietê-Paraná")],
        [
            ("H", ["Letra H", "Indica MEIO DE CANAL (navegar no centro do rio)"]),
            ("+", ["Cruz (+)", "Indica PERIGO ISOLADO no leito ou próximo"]),
            ("sq", ["Quadrado (□)", "Indica CANAL JUNTO À MARGEM sinalizada"]),
            ("Y", ["Letra Y", "Indica BIFURCAÇÃO do canal navegável"]),
            ("X", ["Letra X", "Indica MUDANÇA DE MARGEM (cruzar para o outro lado)"]),
        ],
        draw_margin_sign,
    )

    save_post(
        "2026-12-16-sec5-balizamento-038-tiete-parana", "2026-12-16T23:28:00Z",
        "Balizamento Fluvial – Hidrovia Tietê-Paraná", "Quadro Resumo Hidrovia (bg5)",
        "Bóias Fluviais (Montante/Jusante) e Convenções de Margem",
        "Hidrovia Tietê-Paraná em 2 slides amplos e fáceis de ler: bóias Verde/Encarnada (montante vs jusante) e tabela visual de convenções (H, +, □, Y, X). #Balizamento #Hidrovia #TieteParana #PSCPP",
        ["Balizamento", "Hidrovia", "TieteParana"], 2,
        [
            ("question", "Slide 1/2 • Bóias na Hidrovia (Montante vs Jusante)", "Ao subir o rio (montante) e ao descer o rio (jusante), de qual bordo se deixam as bóias Verde (V) e Encarnada (E)?", None, p038_s1),
            ("answer", "Slide 2/2 • Tabela Visual de Convenções de Margem", "Significado dos símbolos H, +, □, Y e X nas margens.", "Subir o rio (montante) equivale a entrar no porto na IALA B (Encarnada a BE e Verde a BB); descer o rio (jusante) inverte.", p038_s2),
        ]
    )

    # 039: Dedicated Post ONLY for Placas de Sinalização em Pontes!
    p039_s1 = make_visual_table(
        "BALIZAMENTO • PONTES", "Placas de Sinalização em Pontes", "01", "02",
        [240, 150, 530],
        [("PLACA", "Ponte"), ("VISUAL", "Símbolo"), ("SIGNIFICADO & REGRA DE PASSAGEM", "NORMAM / Hidrovia")],
        [
            ("proib", ["Retangular Encarnada", "TRÁFEGO PROIBIDO sob este vão da ponte"]),
            ("two_way", ["1 Losango Amarelo", "Tráfego permitido nos DOIS SENTIDOS"]),
            ("one_way", ["2 Losangos Amarelos", "Tráfego permitido em SENTIDO ÚNICO (outro lado: Proibido)"]),
            ("pilar_dir", ["Triângulo Verde", "Pilar de ponte à DIREITA de quem sobe ou desce"]),
            ("pilar_esq", ["Retângulo Encarnado", "Pilar de ponte à ESQUERDA de quem sobe ou desce"]),
        ],
        draw_bridge_sign,
    )

    p039_s2 = make_foco_slide(
        "BALIZAMENTO • PONTES", "FOCO DE PROVA • PLACAS DE PONTES", "02", "02",
        [
            ("1. PILAR À DIREITA vs ESQUERDA NÃO INVERTE!", "As placas nos pilares valem IGUAL para quem sobe OU desce o rio!", "Triângulo Verde = pilar à DIREITA | Retângulo Encarnado = pilar à ESQUERDA.", "#10B981"),
            ("2. 1 LOSANGO vs 2 LOSANGOS AMARELOS", "1 losango amarelo no vão = passagem liberada nos DOIS sentidos.", "2 losangos amarelos = SENTIDO ÚNICO (do outro lado da ponte há placa de Proibido).", "#F5BE00"),
            ("3. VÃO FECHADO / PROIBIDO", "Placa retangular encarnada com faixa branca horizontal = tráfego PROIBIDO.", "Sempre confirmar altura livre (gabarito vertical) e calado antes da travessia.", "#EF4444"),
        ]
    )

    save_post(
        "2026-12-16-sec5-balizamento-039-placas-pontes", "2026-12-16T23:29:00Z",
        "Sinalização de Pontes em Hidrovias (NORMAM)", "Quadro Resumo Pontes (bg5)",
        "Placas de Sinalização em Pontes (Vãos e Pilares)",
        "Publicação dedicada às Placas de Sinalização em Pontes: tabela visual com os 5 símbolos oficiais e regras de travessia. #Balizamento #Pontes #Hidrovia #NORMAM #PSCPP",
        ["Balizamento", "Pontes", "Hidrovia", "NORMAM"], 2,
        [
            ("question", "Slide 1/2 • Tabela Visual de Placas em Pontes", "O que indicam cada uma das 5 placas oficiais instaladas nos vãos e pilares de pontes em hidrovias?", None, p039_s1),
            ("answer", "Slide 2/2 • Foco de Prova: Travessia de Pontes", "Diferença entre 1 e 2 losangos amarelos e regra fixa dos pilares.", "As placas de pilar (Triângulo Verde = direita; Retângulo Encarnado = esquerda) não dependem de estar subindo ou descendo o rio.", p039_s2),
        ]
    )

    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    state["total_study_posts"] = len(list(OUT_POSTS.glob("*.json")))
    state["last_generated_at"] = "2026-12-16T23:29:00Z"
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Done! total_study_posts={state['total_study_posts']}")


if __name__ == "__main__":
    build_all()
