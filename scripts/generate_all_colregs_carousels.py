#!/usr/bin/env python3
"""
Generate all remaining RIPEAM-72 / IMO COLREG 2018 compact carousels (Posts 019-033)
following the approved 2-to-3 slide standard:
- Slide 01: Clean white schematic/diagram with bold navy+gold rule badge
- Slide 02: High-contrast comparison table or structured rule grid on Signal Gold (#F5BE00)
- Slide 03 (where needed): Foco de Prova (PSCPP) on Deep Maritime Navy (#031036)
Strict bleed margins, automatic wrapping, no filler text, MN (Milhas Náuticas),
and strict RIPEAM colors (BE = Green #10B981, BB = Red #EF4444).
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
SAFE_W = SAFE_R - SAFE_L  # 920 px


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


def cover_header(rule_badge: str, title: str, subtitle: str, num: str, total: str) -> str:
    badge_w = max(210, len(rule_badge) * 20 + 44)
    tx = 80 + badge_w + 20
    return f'''
    <rect x="80" y="54" width="{badge_w}" height="62" rx="12" fill="#031036"/>
    <text x="{80 + badge_w/2}" y="96" fill="#F5BE00" font-size="31" font-weight="900" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(rule_badge)}</text>
    <text x="{tx}" y="82" fill="#031036" font-size="23" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>
    <text x="{tx}" y="109" fill="#475569" font-size="17" font-weight="700" font-family="system-ui, -apple-system, sans-serif">{esc(subtitle)}</text>
    <circle cx="964" cy="85" r="36" fill="none" stroke="#F5BE00" stroke-width="6.5"/>
    <text x="964" y="91" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{num}/{total}</text>
    <g transform="translate(80, 984)">
      <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="#031036"/>
      <text x="36" y="18" fill="#031036" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
    </g>
    <text x="1000" y="1002" fill="#031036" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">RIPEAM-72 • COLREG 2018</text>
    '''


def inner_header(header_txt: str, num: str, total: str, dark_bg: bool = False) -> str:
    text_col = "#FFFFFF" if dark_bg else "#031036"
    ring_col = "#FFFFFF"
    return f'''
    <text x="80" y="92" fill="{text_col}" font-size="21" font-weight="900" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">{esc(header_txt)}</text>
    <circle cx="964" cy="88" r="36" fill="none" stroke="{ring_col}" stroke-width="6.5"/>
    <text x="964" y="94" fill="{text_col}" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{num}/{total}</text>
    <g transform="translate(80, 984)">
      <polygon points="0,22 13,0 26,22 19,22 13,11 7,22" fill="{text_col}"/>
      <text x="36" y="18" fill="{text_col}" font-size="17" font-weight="800" letter-spacing="1" font-family="system-ui, -apple-system, sans-serif">PILOGRAM • PSCPP</text>
    </g>
    <text x="1000" y="1002" fill="{text_col}" font-size="16" font-weight="700" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif" text-anchor="end">RIPEAM-72 • COLREG 2018</text>
    '''


def make_table_slide(
    header_txt: str,
    title: str,
    num: str,
    total: str,
    col_widths: list[int],
    col_headers: list[tuple[str, str]],
    rows: list[list[str]],
    footnote: str = "",
) -> str:
    """Render a clean, bleed-safe comparison table on Signal Gold (#F5BE00)."""
    assert sum(col_widths) <= SAFE_W + 4, f"Table width {sum(col_widths)} > {SAFE_W}"
    col_x = []
    cx = SAFE_L
    for w in col_widths:
        col_x.append(cx)
        cx += w

    parts = []
    # Header row
    for i, (h1, h2) in enumerate(col_headers):
        w = col_widths[i] - 6
        parts.append(f'<rect x="{col_x[i]}" y="218" width="{w}" height="82" rx="10" fill="#031036"/>')
        align = "start" if i == 0 else "middle"
        tx = col_x[i] + 16 if i == 0 else col_x[i] + w / 2
        parts.append(f'<text x="{tx}" y="254" fill="#F5BE00" font-size="20" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="{align}">{esc(h1)}</text>')
        if h2:
            parts.append(f'<text x="{tx}" y="282" fill="#CBD5E1" font-size="15" font-weight="600" font-family="system-ui, -apple-system, sans-serif" text-anchor="{align}">{esc(h2)}</text>')

    # Compute row height to fit cleanly above footnote/footer
    avail_h = (805 if footnote else 920) - 312
    row_h = min(108, avail_h // max(1, len(rows)))
    y = 312
    for r_idx, row in enumerate(rows):
        bg = "#FFFBEB" if r_idx % 2 == 0 else "#FEF3C7"
        for i, cell in enumerate(row):
            w = col_widths[i] - 6
            parts.append(f'<rect x="{col_x[i]}" y="{y}" width="{w}" height="{row_h - 8}" rx="10" fill="{bg}" stroke="#D97706" stroke-width="1.5"/>')
            fsize = 18 if len(cell) > 22 else 20
            if i == 0:
                lines = wrap_lines(cell, fsize, w - 28, bold=True)
                ty = y + (row_h - 8) / 2 - (len(lines) - 1) * 12 + 6
                for ln in lines:
                    parts.append(f'<text x="{col_x[i] + 16}" y="{ty}" fill="#031036" font-size="{fsize}" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
                    ty += 24
            else:
                lines = wrap_lines(cell, fsize, w - 20, bold=True)
                ty = y + (row_h - 8) / 2 - (len(lines) - 1) * 12 + 6
                tx = col_x[i] + w / 2
                col_txt = "#B91C1C" if ("PROIBIDO" in cell or "NÃO" in cell or "OBRIGAD" in cell) else "#031036"
                for ln in lines:
                    parts.append(f'<text x="{tx}" y="{ty}" fill="{col_txt}" font-size="{fsize}" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(ln)}</text>')
                    ty += 24
        y += row_h

    if footnote:
        fn_lines = wrap_lines(footnote, 18, SAFE_W - 48, bold=True)
        parts.append(f'<rect x="{SAFE_L}" y="818" width="{SAFE_W - 6}" height="122" rx="14" fill="#031036"/>')
        fy = 856 if len(fn_lines) <= 2 else 846
        for ln in fn_lines[:3]:
            parts.append(f'<text x="{SAFE_L + 24}" y="{fy}" fill="#F5BE00" font-size="18.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
            fy += 28

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#F5BE00"/>
  {inner_header(header_txt, num, total, dark_bg=False)}
  <text x="{SAFE_L}" y="182" fill="#031036" font-size="30" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>
  {"".join(parts)}
</svg>'''


def make_foco_slide(
    header_txt: str,
    title: str,
    num: str,
    total: str,
    cards: list[tuple[str, str, str, str]],
    footer_note: str = "",
) -> str:
    """Render 3 Foco de Prova cards on Deep Maritime Navy (#031036)."""
    parts = []
    y = 290
    card_h = 165 if len(cards) == 3 else 240
    for c_title, line1, line2, accent in cards:
        parts.append(f'<rect x="92" y="{y}" width="908" height="{card_h}" rx="16" fill="#0A1B4D" stroke="{accent}" stroke-width="2"/>')
        parts.append(f'<text x="122" y="{y + 44}" fill="{accent}" font-size="23" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(c_title)}</text>')
        l1_lines = wrap_lines(line1, 20, 840, bold=True)
        ly = y + 80
        for ln in l1_lines[:2]:
            parts.append(f'<text x="122" y="{ly}" fill="#FFFFFF" font-size="20" font-weight="700" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
            ly += 26
        if line2:
            l2_lines = wrap_lines(line2, 18, 840, bold=False)
            for ln in l2_lines[:2]:
                parts.append(f'<text x="122" y="{ly + 4}" fill="#94A3B8" font-size="18" font-weight="500" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
                ly += 24
        y += card_h + 22

    if footer_note:
        parts.append(f'<text x="92" y="900" fill="#F5BE00" font-size="21" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(footer_note)}</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#031036"/>
  <rect x="0" y="0" width="34" height="{S}" fill="#F5BE00"/>
  {inner_header(header_txt, num, total, dark_bg=True)}
  <text x="92" y="232" fill="#F5BE00" font-size="38" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>
  {"".join(parts)}
</svg>'''


def ship_top(cx: float, cy: float, angle: float = 0, s: float = 1.0, label: str = "") -> str:
    """Top-down vessel with BE (Green) starboard half & BB (Red) port half."""
    out = [f'<g transform="translate({cx},{cy}) rotate({angle}) scale({s})">']
    out.append('<path d="M 0 -70 C 24 -36, 26 24, 19 60 L -19 60 C -26 24, -24 -36, 0 -70 Z" fill="#0F172A" stroke="#031036" stroke-width="2.5"/>')
    out.append('<path d="M 0 -66 C 21 -33, 23 24, 16 57 L 0 57 Z" fill="#10B981"/>')
    out.append('<path d="M 0 -66 C -21 -33, -23 24, -16 57 L 0 57 Z" fill="#EF4444"/>')
    out.append('<rect x="-11" y="-8" width="22" height="26" rx="3" fill="#FFFFFF" stroke="#031036" stroke-width="2"/>')
    out.append('<circle cx="20" cy="-12" r="5.5" fill="#10B981" stroke="#FFFFFF" stroke-width="1.5"/>')
    out.append('<circle cx="-20" cy="-12" r="5.5" fill="#EF4444" stroke="#FFFFFF" stroke-width="1.5"/>')
    out.append('</g>')
    if label:
        out.append(f'<text x="{cx}" y="{cy + 95*s}" fill="#031036" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(label)}</text>')
    return "".join(out)


def night_panel(x: float, y: float, w: float, h: float, title: str, lights: list[tuple[str, float, float]], shapes: list[tuple[str, float, float]] | None = None) -> str:
    """Side-by-side dark night view (left) + white day shape view (right) inside a diagram slide."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>']
    out.append(f'<text x="{x + w/2}" y="{y + 34}" fill="#031036" font-size="19" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(title)}</text>')
    # Night box
    nw = (w - 36) / 2
    nx = x + 12
    ny = y + 50
    nh = h - 64
    out.append(f'<rect x="{nx}" y="{ny}" width="{nw}" height="{nh}" rx="10" fill="#031036"/>')
    out.append(f'<line x1="{nx + nw/2}" y1="{ny + 24}" x2="{nx + nw/2}" y2="{ny + nh - 24}" stroke="#475569" stroke-width="3"/>')
    for col, dx, dy in lights:
        lx, ly = nx + nw / 2 + dx, ny + nh / 2 + dy
        out.append(f'<circle cx="{lx}" cy="{ly}" r="14" fill="{col}" opacity="0.28"/>')
        out.append(f'<circle cx="{lx}" cy="{ly}" r="8" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>')
    # Day box
    dx_b = nx + nw + 12
    out.append(f'<rect x="{dx_b}" y="{ny}" width="{nw}" height="{nh}" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>')
    out.append(f'<line x1="{dx_b + nw/2}" y1="{ny + 24}" x2="{dx_b + nw/2}" y2="{ny + nh - 24}" stroke="#94A3B8" stroke-width="2.5"/>')
    if shapes:
        for stype, sx, sy in shapes:
            px, py = dx_b + nw / 2 + sx, ny + nh / 2 + sy
            if stype == "ball":
                out.append(f'<circle cx="{px}" cy="{py}" r="11" fill="#031036"/>')
            elif stype == "diamond":
                out.append(f'<polygon points="{px},{py-15} {px+12},{py} {px},{py+15} {px-12},{py}" fill="#031036"/>')
            elif stype == "cone_down":
                out.append(f'<polygon points="{px-12},{py-11} {px+12},{py-11} {px},{py+13}" fill="#031036"/>')
            elif stype == "cone_up":
                out.append(f'<polygon points="{px},{py-13} {px+12},{py+11} {px-12},{py+11}" fill="#031036"/>')
            elif stype == "hourglass":
                out.append(f'<polygon points="{px-11},{py-13} {px+11},{py-13} {px},{py}" fill="#031036"/>')
                out.append(f'<polygon points="{px},{py} {px+11},{py+13} {px-11},{py+13}" fill="#031036"/>')
            elif stype == "alfa":
                out.append(f'<rect x="{px-18}" y="{py-13}" width="18" height="26" fill="#FFFFFF" stroke="#031036" stroke-width="1.5"/>')
                out.append(f'<polygon points="{px},{py-13} {px+18},{py-13} {px+12},{py} {px+18},{py+13} {px},{py+13}" fill="#1D4ED8"/>')
    else:
        out.append(f'<text x="{dx_b + nw/2}" y="{ny + nh/2 + 6}" fill="#64748B" font-size="15" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">Sem marca diurna</text>')
    return "".join(out)


def diagram_wrapper(badge: str, title: str, subtitle: str, num: str, total: str, body_svg: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
  <rect width="{S}" height="{S}" fill="#FFFFFF"/>
  {cover_header(badge, title, subtitle, num, total)}
  {body_svg}
</svg>'''


def box_white(x: float, y: float, w: float, h: float, title: str, bullets: list[str], accent: str = "#031036") -> str:
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#F8FAFC" stroke="{accent}" stroke-width="2"/>']
    out.append(f'<text x="{x + 20}" y="{y + 38}" fill="{accent}" font-size="21" font-weight="900" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>')
    ly = y + 72
    for b in bullets:
        for ln in wrap_lines(b, 18, w - 40, bold=False):
            out.append(f'<text x="{x + 20}" y="{ly}" fill="#1E293B" font-size="18" font-weight="600" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>')
            ly += 24
        ly += 6
    return "".join(out)


def generate_carousel(post_id: str, created_at: str, chapter: str, pages: str, anchor: str, caption: str, tags: list[str], difficulty: int, slides_spec: list[tuple[str, str, str, str | None, str | None]]):
    """
    slides_spec: list of (slide_type, slide_title, body_or_prompt, exam_tip, svg_str)
    """
    slide_objs = []
    for idx, (stype, stitle, body, tip, svg_str) in enumerate(slides_spec, 1):
        img_name = f"{post_id.replace('2026-12-16-sec7-', '')}-s{idx:02d}.png"
        render_svg_to_png(svg_str, OUT_MEDIA / img_name)
        s_obj: dict = {
            "type": stype,
            "title": stitle,
            "media_url": f"./content/posts/media/{img_name}",
        }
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
        "persona_id": "ripeam.colregs",
        "section_id": "sec-7",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": chapter,
            "pages": pages,
            "anchor_concept": anchor,
        },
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


def build_all():
    # 019: Parte A (Regras 1, 2, 3) - 3 slides
    s019_1 = diagram_wrapper(
        "REGRAS 1–3", "PARTE A • GENERALIDADES", "APLICAÇÃO, RESPONSABILIDADE E DEFINIÇÕES", "01", "03",
        ship_top(260, 440, 0, 1.3, "EM MOVIMENTO (UNDERWAY)")
        + box_white(460, 175, 540, 230, "REGRA 2(b) • DESVIO DAS REGRAS", [
            "• Precaução ordinária de marinheiro continua exigida (2-a).",
            "• Desvio das Regras só é permitido/exigido quando necessário para evitar PERIGO IMEDIATO."
        ], "#B91C1C")
        + box_white(460, 430, 540, 240, "REGRA 3 • EM MOVIMENTO vs SEGUIMENTO", [
            "• Em movimento (underway): NÃO fundeada, NÃO amarrada a terra, NÃO encalhada.",
            "• Com seguimento (making way): deslocando-se na água."
        ], "#047857")
        + box_white(80, 700, 920, 220, "REGRA 3 • OUTRAS DEFINIÇÕES CRÍTICAS", [
            "• Engajada na pesca: redes, linhas, arrasto que restrinjam manobra (NÃO inclui linha de corrico!).",
            "• À vista (in sight): apenas quando observada visualmente pela outra embarcação.",
            "• Comprimento e Boca: sempre comprimento total (LOA) e maior boca."
        ], "#031036")
    )
    s019_2 = make_table_slide(
        "REGRAS 1 A 3 • PARTE A", "Tabela de Definições da Regra 3", "02", "03",
        [300, 620], [("TERMO LEGAL", "Regra 3"), ("DEFINIÇÃO OFICIAL (RIPEAM-72)", "Texto-base")],
        [
            ["Em movimento (3-i)", "Não fundeada, não amarrada a terra e não encalhada"],
            ["Propulsão mecânica (3-b)", "Qualquer embarcação movimentada por máquinas"],
            ["À vela (3-c)", "Sob vela, desde que máquina propulsora NÃO esteja em uso"],
            ["Engajada na pesca (3-d)", "Apetrechos que restrinjam manobra (exclui corrico)"],
            ["À vista (3-k)", "Apenas quando uma puder ser vista visualmente pela outra"],
            ["Visibilidade restrita (3-l)", "Nevoeiro, névoa, nevada, aguaceiro, tempestade de areia"],
        ]
    )
    s019_3 = make_foco_slide(
        "REGRAS 1 A 3 • PARTE A", "FOCO DE PROVA • PARTE A", "03", "03",
        [
            ("1. LINHA DE CORRICO (TROLLING)", "Embarcação pescando com linha de corrico NÃO é 'engajada na pesca'.", "Não tem prioridade na Regra 18 nem exibe luzes da Regra 26.", "#F5BE00"),
            ("2. EM MOVIMENTO ≠ COM SEGUIMENTO", "Navio parado à deriva está EM MOVIMENTO (underway), mas SEM SEGUIMENTO.", "Isso altera as luzes de NUC/RAM/Pesca e os sinais de neblina (Regra 35-b)!", "#10B981"),
            ("3. DESVIO DA REGRA 2(b)", "Só se justifica diante de PERIGO IMEDIATO (immediate danger).", "Nunca por mera conveniência ou economia de derrota.", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-019-parte-a", "2026-12-16T23:01:00Z", "Parte A – Regras 1, 2 e 3", "Regras 1–3",
        "Aplicação, Responsabilidade e Definições Gerais",
        "Parte A do RIPEAM-72 (Regras 1, 2 e 3) em 3 slides diretos: definições literais e pegadinhas de prova. #RIPEAM #COLREG #ParteA #PSCPP",
        ["RIPEAM", "COLREGs", "ParteA", "Regra2", "Regra3"], 2,
        [
            ("question", "Slide 1/3 • Parte A (Regras 1–3)", "Quando é permitido desviar-se das Regras (Regra 2-b) e qual a diferença entre 'em movimento' e 'com seguimento'?", None, s019_1),
            ("concept", "Slide 2/3 • Tabela de Definições (Regra 3)", "Definições oficiais da Regra 3 do RIPEAM-72.", None, s019_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Linha de corrico não caracteriza embarcação engajada na pesca; embarcação à deriva está em movimento (underway), porém sem seguimento.", s019_3),
        ]
    )

    # 020: Regras 4, 5 e 6 - 2 slides
    s020_1 = diagram_wrapper(
        "REGRAS 4–6", "VIGIA & VELOCIDADE SEGURA", "QUAISQUER CONDIÇÕES DE VISIBILIDADE", "01", "02",
        '<circle cx="280" cy="520" r="190" fill="#EFF6FF" stroke="#3B82F6" stroke-width="3" stroke-dasharray="10 6"/>'
        + ship_top(280, 520, 0, 1.15, "VIGIA 360° (REGRA 5)")
        + box_white(520, 180, 480, 320, "REGRA 5 • VIGIA PERMANENTE", [
            "• Vigilância apropriada VISUAL e AUDITIVA.",
            "• Empregar TODOS OS MEIOS DISPONÍVEIS (radar, ARPA, AIS, VHF).",
            "• Objetivo: avaliar plenamente a situação e o risco de abalroamento.",
            "• Radar NUNCA substitui o vigia visual!"
        ], "#031036")
        + box_white(520, 530, 480, 360, "REGRA 4 & 6 • APLICAÇÃO", [
            "• Regra 4: Regras 4 a 10 aplicam-se em QUAISQUER condições de visibilidade.",
            "• Regra 6: Toda embarcação deve navegar sempre em VELOCIDADE SEGURA para agir de forma eficaz e parar em distância apropriada."
        ], "#047857")
    )
    s020_2 = make_table_slide(
        "REGRAS 4, 5 E 6 • RIPEAM", "Fatores da Velocidade Segura (Regra 6)", "02", "02",
        [460, 460], [("6(a) TODAS AS EMBARCAÇÕES", "6 fatores"), ("6(b) ADICIONAIS COM RADAR", "6 fatores")],
        [
            ["1. Estado da visibilidade", "1. Características e limitações do radar"],
            ["2. Densidade do tráfego (pesqueiros)", "2. Restrições da escala de distância"],
            ["3. Manobrabilidade (parada e giro)", "3. Efeito do mar, clima e interferências"],
            ["4. À noite: luzes de fundo (terra)", "4. Pequenas embarcações/gelo não detectados"],
            ["5. Vento, mar, corrente e perigos", "5. Número, posição e movimento de alvos"],
            ["6. Calado × profundidade disponível", "6. Avaliação mais exata da visibilidade"],
        ],
        footnote="FOCO PSCPP: Luzes de fundo em terra (backscatter) são fator da 6(a); pequenas embarcações/gelo ocultos no clutter são fator da 6(b)!"
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-020-vigia-velocidade", "2026-12-16T23:02:00Z", "Parte B • Seção I – Regras 4, 5 e 6", "Regras 4–6",
        "Vigia Permanente e os 6+6 Fatores da Velocidade Segura",
        "Regras 4, 5 e 6 do RIPEAM-72: vigia visual/auditiva e tabela completa dos 6+6 fatores da velocidade segura. #RIPEAM #COLREG #Regra5 #Regra6 #PSCPP",
        ["RIPEAM", "COLREGs", "Regra5", "Regra6", "Vigia"], 2,
        [
            ("question", "Slide 1/2 • Vigia e Velocidade Segura", "Quais meios compõem a vigilância da Regra 5 e quando se aplicam as Regras 4 a 10?", None, s020_1),
            ("answer", "Slide 2/2 • Tabela 6(a) + 6(b) da Velocidade Segura", "Fatores gerais e fatores adicionais com radar em uso.", "O radar complementa, mas nunca substitui a vigilância visual e auditiva exigida pela Regra 5.", s020_2),
        ]
    )

    # 021: Regras 7 e 8 - 2 slides
    s021_1 = diagram_wrapper(
        "REGRAS 7–8", "RISCO & MANOBRA EVASIVA", "MARCAÇÃO CONSTANTE E AÇÃO AMPLA", "01", "02",
        '<line x1="250" y1="680" x2="540" y2="330" stroke="#EF4444" stroke-width="4" stroke-dasharray="10 8"/>'
        + ship_top(250, 680, 35, 1.05, "NOSSO NAVIO")
        + ship_top(540, 330, 215, 0.95, "ALVO")
        + '<text x="395" y="540" fill="#B91C1C" font-size="19" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle" transform="rotate(-50, 395, 540)">MARCAÇÃO CONSTANTE = RISCO!</text>'
        + box_white(650, 200, 350, 320, "REGRA 7 • RISCO", [
            "• Na dúvida: risco EXISTE (7-a).",
            "• Proibido fazer suposições com informações radar escassas (7-c).",
            "• Marcação constante na agulha = risco existe (7-d-i)."
        ], "#B91C1C")
        + box_white(650, 545, 350, 330, "REGRA 8 • MANOBRA", [
            "• Positiva, com ampla antecedência e boa prática marinha.",
            "• Alteração AMPLA (evitar pequenas guinadas sucessivas!).",
            "• Só rumo pode bastar se houver espaço livre."
        ], "#047857")
    )
    s021_2 = make_table_slide(
        "REGRAS 7 E 8 • RIPEAM", "Regras Críticas de Risco e Manobra", "02", "02",
        [240, 680], [("DISPOSITIVO", "RIPEAM-72"), ("REGRA OBRIGATÓRIA / PEGADINHA", "Texto oficial")],
        [
            ["Regra 7(a)", "Em caso de dúvida, considerar que o risco de abalroamento EXISTE"],
            ["Regra 7(c)", "NÃO fazer suposições com base em informações escassas (radar)"],
            ["Regra 7(d)(ii)", "Mesmo com variação de marcação, pode haver risco (navio grande/reboque/curta dist.)"],
            ["Regra 8(b)", "Alteração de rumo/velocidade suficientemente grande (evitar pequenas sucessivas)"],
            ["Regra 8(e)", "Se necessário: diminuir velocidade, parar máquinas ou dar atrás"],
            ["Regra 8(f)", "Quem deve 'não impedir' continua obrigado a cumprir todas as Regras se houver risco"],
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-021-risco-manobra", "2026-12-16T23:03:00Z", "Parte B • Seção I – Regras 7 e 8", "Regras 7–8",
        "Risco de Abalroamento e Manobra Evasiva",
        "Regras 7 e 8 do RIPEAM-72: marcação constante, exceção da Regra 7(d)(ii), manobra ampla e Regra 8(f). #RIPEAM #COLREG #Regra7 #Regra8 #PSCPP",
        ["RIPEAM", "COLREGs", "Regra7", "Regra8", "RiscoDeAbalroamento"], 2,
        [
            ("question", "Slide 1/2 • Risco e Manobra (Regras 7–8)", "Quando considerar que há risco de abalroamento e quais os requisitos da manobra evasiva?", None, s021_1),
            ("answer", "Slide 2/2 • Tabela das Regras 7 e 8", "Dispositivos essenciais e pegadinhas das Regras 7 e 8.", "Mesmo quando a marcação varia, pode haver risco de abalroamento com navio muito grande, reboque ou a curta distância (Regra 7-d-ii).", s021_2),
        ]
    )

    # 022: Regra 9 (Canais Estreitos) - 3 slides
    s022_1 = diagram_wrapper(
        "REGRA 9", "CANAIS ESTREITOS", "BORDA DE BORESTE & SINAIS DA REGRA 34", "01", "03",
        '<rect x="80" y="210" width="920" height="460" rx="14" fill="#EFF6FF" stroke="#334155" stroke-width="2.5"/>'
        + '<line x1="80" y1="440" x2="1000" y2="440" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="16 10"/>'
        + '<text x="540" y="246" fill="#B91C1C" font-size="18" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">BORDA DE BOMBORDO (LADO OPOSTO)</text>'
        + '<text x="540" y="650" fill="#047857" font-size="18" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">BORDA DE BORESTE — MANTER-SE À DIREITA DO CANAL (9-a)</text>'
        + ship_top(340, 550, 90, 1.0, "ALCANÇADO (– • – •)")
        + ship_top(720, 550, 90, 1.0, "ALCANÇADOR (– – • / – – • •)")
        + box_white(80, 705, 920, 215, "REGRAS 9(b), 9(c), 9(d) & 9(g)", [
            "• 9(b) < 20 m ou À Vela: NÃO impedir navio que só navegue com segurança no canal.",
            "• 9(c) Pesca: NÃO impedir qualquer embarcação navegando dentro do canal.",
            "• 9(d) NÃO CRUZAR o canal se impedir navio restrito ao canal (dúvida: 5+ curtos).",
            "• 9(g) Evitar FUNDEAR em canal estreito."
        ], "#031036")
    )
    s022_2 = make_table_slide(
        "REGRA 9 + 34(c)/(e) • CANAIS ESTREITOS", "Sinais Sonoros em Canal Estreito", "02", "03",
        [240, 250, 430], [("SITUAÇÃO", "Regra"), ("SINAL SONORO", "Apito"), ("SIGNIFICADO OFICIAL", "Ação")],
        [
            ["Ultrapassar BE (34-c)", "– – • (2L + 1C)", "Tenciono ultrapassá-lo por seu boreste"],
            ["Ultrapassar BB (34-c)", "– – • • (2L + 2C)", "Tenciono ultrapassá-lo por seu bombordo"],
            ["Concordância (34-c)", "– • – • (Charlie)", "Concordo com sua ultrapassagem"],
            ["Dúvida (34-d)", "• • • • • (≥5 curtos)", "Dúvida se passagem é segura / não entendeu"],
            ["Curva cega (9-f / 34-e)", "– (1 longo)", "Aproximação de curva/obstáculo (e resposta)"],
        ],
        footnote="REGRA 9(e)(ii): A troca de sinais NÃO isenta a embarcação alcançadora de suas obrigações da Regra 13!"
    )
    s022_3 = make_foco_slide(
        "REGRA 9 • CANAIS ESTREITOS", "FOCO DE PROVA • REGRA 9", "03", "03",
        [
            ("1. QUANDO SE USA (– – •) / (– – • •)?", "APENAS quando a ultrapassagem exigir MANOBRA do navio alcançado.", "Se houver espaço livre para passar sem manobra do outro, não soa 34(c).", "#F5BE00"),
            ("2. PESCA vs VELA / < 20 m", "Pesca não impede NENHUMA embarcação no canal (9-c).", "< 20m e Vela não impedem quem só possa navegar dentro do canal (9-b).", "#10B981"),
            ("3. CURVA CEGA (REGRA 9-f + 34-e)", "1 apito longo (–) antes da curva com obstáculo visual.", "Quem ouvir do outro lado responde também com 1 apito longo (–).", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-022-canais-estreitos", "2026-12-16T23:04:00Z", "Parte B • Seção I – Regra 9", "Regra 9",
        "Canais Estreitos e Sinais da Regra 34(c)/(e)",
        "Regra 9 do RIPEAM-72 completa: borda de BE, não impedir, sinais em canal estreito e curva cega. #RIPEAM #COLREG #Regra9 #CanaisEstreitos #PSCPP",
        ["RIPEAM", "COLREGs", "Regra9", "CanaisEstreitos"], 2,
        [
            ("question", "Slide 1/3 • Canais Estreitos (Regra 9)", "Qual borda manter no canal, quem não pode impedir/cruzar e quais os sinais sonoros exigidos?", None, s022_1),
            ("concept", "Slide 2/3 • Tabela de Sinais (9-e/f + 34-c/e)", "Sinais de ultrapassagem e curva cega em canal estreito.", None, s022_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "A troca de sinais da Regra 34(c) não isenta a embarcação alcançadora de suas obrigações da Regra 13.", s022_3),
        ]
    )

    # 023: Regra 10 (TSS) - 3 slides
    s023_1 = diagram_wrapper(
        "REGRA 10", "ESQUEMAS DE SEPARAÇÃO (TSS)", "FAIXAS, ZONA DE SEPARAÇÃO & CRUZAMENTO", "01", "03",
        '<rect x="80" y="185" width="920" height="145" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>'
        + '<text x="540" y="218" fill="#1D4ED8" font-size="18" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">FAIXA DE TRÁFEGO ◄◄◄ (SENTIDO OESTE)</text>'
        + '<rect x="80" y="340" width="920" height="80" rx="8" fill="#FEE2E2" stroke="#EF4444" stroke-width="2" stroke-dasharray="8 6"/>'
        + '<text x="540" y="388" fill="#B91C1C" font-size="19" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">ZONA DE SEPARAÇÃO DE TRÁFEGO (PROIBIDO ENTRAR)</text>'
        + '<rect x="80" y="430" width="920" height="145" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>'
        + '<text x="540" y="463" fill="#1D4ED8" font-size="18" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">FAIXA DE TRÁFEGO ►►► (SENTIDO LESTE)</text>'
        + '<rect x="80" y="585" width="920" height="115" rx="8" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>'
        + '<text x="540" y="650" fill="#047857" font-size="18" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">ZONA DE TRÁFEGO COSTEIRO (INSHORE TRAFFIC ZONE)</text>'
        + ship_top(300, 510, 90, 0.85)
        + ship_top(740, 265, 270, 0.85)
        + box_white(80, 725, 920, 200, "REGRA 10(c) • CRUZAMENTO DE FAIXAS DE TRÁFEGO", [
            "• Evitar cruzar faixas tanto quanto possível.",
            "• Se obrigada a cruzar: fazê-lo tomando o APROAMENTO (proa / heading) o mais próximo possível da PERPENDICULAR (90°) à direção geral do fluxo."
        ], "#031036")
    )
    s023_2 = make_table_slide(
        "REGRA 10 • TSS", "Regras de Trânsito em TSS", "02", "03",
        [240, 680], [("ALÍNEA", "Regra 10"), ("DETERMINAÇÃO OFICIAL (RIPEAM-72)", "Regra")],
        [
            ["10(b)(iii)", "Entrar/sair pelos terminais; se lateralmente, no MENOR ângulo possível"],
            ["10(c)", "Cruzar com o APROAMENTO perpendicular (90°) à direção geral do fluxo"],
            ["10(d)", "Zona costeira: < 20m, vela, pesca, demanda porto/piloto/plataforma ou emergência"],
            ["10(g)", "Evitar fundear no TSS ou perto de suas extremidades"],
            ["10(i) & (j)", "Pesca não impede ninguém; < 20m e vela não impedem navio a motor"],
            ["10(k) & (l)", "RAM mantendo auxílios à navegação ou cabos submarinos: isenta na operação"],
        ]
    )
    s023_3 = make_foco_slide(
        "REGRA 10 • TSS", "FOCO DE PROVA • REGRA 10", "03", "03",
        [
            ("1. APROAMENTO (90°) ≠ RUMO NO FUNDO", "A Regra 10(c) exige APROAMENTO (heading) perpendicular ao fluxo.", "Mesmo havendo correnteza transversal, aponte a proa a 90°!", "#F5BE00"),
            ("2. ENTRADA/SAÍDA LATERAL vs CRUZAMENTO", "Entrar ou sair lateralmente: MENOR ÂNGULO possível com o fluxo (10-b-iii).", "Cruzar a faixa: APROAMENTO PERPENDICULAR (90°) ao fluxo (10-c).", "#10B981"),
            ("3. REGRA 10(a) • SEM ISENÇÃO GERAL", "Navegar em TSS NÃO isenta nenhuma embarcação das demais Regras.", "Rumos cruzados (R.15) e ultrapassagem (R.13) continuam valendo.", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-023-tss", "2026-12-16T23:05:00Z", "Parte B • Seção I – Regra 10", "Regra 10",
        "Esquemas de Separação de Tráfego (TSS)",
        "Regra 10 do RIPEAM-72 (TSS): cruzamento a 90° de aproamento, entrada lateral, zona costeira e isenções. #RIPEAM #COLREG #Regra10 #TSS #PSCPP",
        ["RIPEAM", "COLREGs", "Regra10", "TSS"], 2,
        [
            ("question", "Slide 1/3 • TSS (Regra 10)", "Como cruzar um TSS, quem pode usar a zona costeira e quais embarcações têm isenção?", None, s023_1),
            ("concept", "Slide 2/3 • Tabela da Regra 10", "Alíneas principais da Regra 10 do RIPEAM-72.", None, s023_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Cruzamento em TSS é pelo APROAMENTO (proa) perpendicular (90°), e não pelo rumo no fundo (COG).", s023_3),
        ]
    )

    # 024: Regras 11 e 12 (Vela) - 2 slides
    s024_1 = diagram_wrapper(
        "REGRAS 11–12", "EMBARCAÇÕES À VELA", "AMURAS, BARLAVENTO & DÚVIDA", "01", "02",
        '<line x1="540" y1="165" x2="540" y2="275" stroke="#3B82F6" stroke-width="5"/>'
        + '<polygon points="540,295 524,265 556,265" fill="#3B82F6"/>'
        + '<text x="540" y="152" fill="#1D4ED8" font-size="20" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">VENTO ▼</text>'
        + ship_top(310, 490, 55, 1.15, "AMURA A BB (OBRIGADO)")
        + ship_top(770, 490, 305, 1.15, "AMURA A BE (PREFERENCIAL)")
        + box_white(80, 700, 920, 220, "REGRA 12(b) • DEFINIÇÃO DE BARLAVENTO (WINDWARD)", [
            "• Lado de BARLAVENTO: é o bordo OPOSTO àquele em que estiver caçada a vela grande (mainsail).",
            "• Em navio de pano redondo: lado oposto àquele em que estiver caçada a maior vela latina.",
            "• Regra 11: Seção II aplica-se apenas a embarcações À VISTA uma da outra."
        ], "#031036")
    )
    s024_2 = make_table_slide(
        "REGRAS 11 E 12 • EMBARCAÇÕES À VELA", "Os 3 Casos da Regra 12(a)", "02", "02",
        [270, 650], [("SITUAÇÃO", "Regra 12"), ("QUEM DEVE MANOBRAR (MANTER-SE FORA DO CAMINHO)", "Regra")],
        [
            ["12(a)(i) Bordos diferentes", "A embarcação que recebe o vento por BOMBORDO (amura a BB)"],
            ["12(a)(ii) Mesmo bordo", "A embarcação que estiver a BARLAVENTO (para a de sotavento)"],
            ["12(a)(iii) Dúvida", "Vento por BB vê outra a barlavento sem certeza da amura -> MANOBRA"],
            ["Vela + Motor em uso", "Considerada PROPULSÃO MECÂNICA (perde prioridade da R.18!)"],
        ],
        footnote="FOCO PSCPP: Se o veleiro acionar o motor, exibe cone vértice p/ baixo de dia (R.25-e) e manobra como navio a motor!"
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-024-vela", "2026-12-16T23:06:00Z", "Parte B • Seção II – Regras 11 e 12", "Regras 11–12",
        "Embarcações à Vela (Amuras e Barlavento)",
        "Regras 11 e 12 do RIPEAM-72: amura a bombordo, barlavento x sotavento e regra da dúvida. #RIPEAM #COLREG #Regra12 #Vela #PSCPP",
        ["RIPEAM", "COLREGs", "Regra11", "Regra12", "Vela"], 2,
        [
            ("question", "Slide 1/2 • Embarcações à Vela (Regras 11–12)", "Como identificar o lado de barlavento e quem manobra quando duas embarcações à vela se aproximam?", None, s024_1),
            ("answer", "Slide 2/2 • Tabela dos 3 Casos da Regra 12(a)", "Regras de manobra entre veleiros e uso simultâneo de motor.", "Embarcação à vela com vento por bombordo manobra; no mesmo bordo, a de barlavento manobra.", s024_2),
        ]
    )

    # 025: Regra 19 (Visibilidade Restrita) - 3 slides
    s025_1 = diagram_wrapper(
        "REGRA 19", "VISIBILIDADE RESTRITA", "NÃO À VISTA • RADAR & APITO A VANTE", "01", "03",
        '<circle cx="540" cy="480" r="270" fill="#031036" stroke="#10B981" stroke-width="4"/>'
        + '<circle cx="540" cy="480" r="180" fill="none" stroke="#10B981" stroke-width="1.5" stroke-dasharray="8 6" opacity="0.6"/>'
        + '<circle cx="540" cy="480" r="90" fill="none" stroke="#10B981" stroke-width="1.5" opacity="0.6"/>'
        + '<line x1="270" y1="480" x2="810" y2="480" stroke="#64748B" stroke-width="2"/>'
        + '<line x1="540" y1="210" x2="540" y2="750" stroke="#64748B" stroke-width="2"/>'
        + ship_top(540, 480, 0, 0.9)
        + '<text x="540" y="192" fill="#B91C1C" font-size="19" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">A VANTE DO TRAVÉS: EVITAR GUINAR P/ BOMBORDO (BB)</text>'
        + '<text x="540" y="785" fill="#92400E" font-size="19" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">NO TRAVÉS OU A RÉ: EVITAR GUINAR EM DIREÇÃO AO ALVO</text>'
        + box_white(80, 815, 920, 125, "REGRA 19(b) • CONDIÇÃO DAS MÁQUINAS", [
            "• Velocidade segura adaptada às circunstâncias; propulsão mecânica com MÁQUINAS PRONTAS para manobra imediata."
        ], "#031036")
    )
    s025_2 = make_table_slide(
        "REGRA 19 • VISIBILIDADE RESTRITA", "Conduta Radar e Auditiva (Regra 19)", "02", "03",
        [270, 650], [("SITUAÇÃO", "Regra 19"), ("AÇÃO EXIGIDA (RIPEAM-72)", "Regra")],
        [
            ["19(a) Escopo", "Embarcações NÃO à vista uma da outra (sem preferencial!)"],
            ["19(b) Máquinas", "Velocidade segura + máquinas prontas para manobra imediata"],
            ["19(d)(i) Radar a vante", "EVITAR guinar para BB (salvo se o alvo estiver sendo alcançado)"],
            ["19(d)(ii) Radar través/ré", "EVITAR guinar EM DIREÇÃO a alvo no través ou a ré do través"],
            ["19(e) Apito a vante", "Reduzir ao mínimo de governo; se preciso, tirar todo seguimento"],
        ],
        footnote="ATENÇÃO: Na Regra 19 NÃO existe embarcação preferencial (Stand-on) — ambas têm dever igual de evitar proximidade!"
    )
    s025_3 = make_foco_slide(
        "REGRA 19 • VISIBILIDADE RESTRITA", "FOCO DE PROVA • REGRA 19", "03", "03",
        [
            ("1. SEM PREFERÊNCIA NA SEÇÃO III", "As Regras 12, 14, 15 e 18 NÃO valem quando não há contato visual.", "Todas devem manobrar para evitar grande proximidade (19-d).", "#F5BE00"),
            ("2. EXCEÇÃO DA GUINADA PARA BB (19-d-i)", "Evita-se guinar para bombordo para alvo a vante do través...", "...EXCETO se esse alvo estiver sendo ALCANÇADO por nós!", "#10B981"),
            ("3. APITO A VANTE DO TRAVÉS (19-e)", "Reduzir ao mínimo para manter o governo (steerageway) e tirar seguimento se preciso.", "Só dispensa se tiver certeza absoluta de que NÃO há risco de colisão.", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-025-visibilidade-restrita", "2026-12-16T23:07:00Z", "Parte B • Seção III – Regra 19", "Regra 19",
        "Condução em Visibilidade Restrita",
        "Regra 19 do RIPEAM-72: sem preferencial, máquinas prontas, regras de guinada no radar e apito a vante do través. #RIPEAM #COLREG #Regra19 #VisibilidadeRestrita #PSCPP",
        ["RIPEAM", "COLREGs", "Regra19", "VisibilidadeRestrita", "Radar"], 3,
        [
            ("question", "Slide 1/3 • Visibilidade Restrita (Regra 19)", "Quais manobras devem ser evitadas na detecção só por radar e o que fazer ao ouvir apito a vante do través?", None, s025_1),
            ("concept", "Slide 2/3 • Tabela da Regra 19", "Resumo estruturado das alíneas (a) a (e) da Regra 19.", None, s025_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Na Regra 19 não há navio preferencial; ao ouvir apito a vante do través, reduzir ao mínimo de governo.", s025_3),
        ]
    )

    # 026: Regra 23 (Propulsão Mecânica) - 3 slides
    s026_1 = diagram_wrapper(
        "REGRA 23", "PROPULSÃO MECÂNICA", "LUZES EM MOVIMENTO (≥50m, <50m, ACV, WIG)", "01", "03",
        night_panel(80, 175, 445, 340, "L ≥ 50 m (2 Mastros: Ré + Alto)", [("#FFFFFF", -60, 20), ("#FFFFFF", 60, -25), ("#10B981", 0, 55)])
        + night_panel(555, 175, 445, 340, "L < 50 m (2º Mastro Opcional)", [("#FFFFFF", 0, -15), ("#10B981", -45, 45), ("#EF4444", 45, 45)])
        + night_panel(80, 540, 445, 380, "ACV (Colchão de Ar): + Amarela Lamp.", [("#FFFFFF", 0, -35), ("#FACC15", 0, 5), ("#10B981", -45, 60), ("#EF4444", 45, 60)])
        + night_panel(555, 540, 445, 380, "WIG Craft: + Vermelha Lamp. Alta Int.", [("#FFFFFF", 0, -35), ("#EF4444", 0, 5), ("#10B981", -45, 60), ("#EF4444", 45, 60)])
    )
    s026_2 = make_table_slide(
        "REGRA 23 • PROPULSÃO MECÂNICA", "Luzes por Porte e Categoria", "02", "03",
        [270, 650], [("PORTE / TIPO", "Regra 23"), ("LUZES OBRIGATÓRIAS / FACULTATIVAS", "Regra")],
        [
            ["23(a) L ≥ 50 m", "2 Mastros (ré mais alto) + Bordos (BE Vd / BB Vm) + Alcançado"],
            ["23(a) L < 50 m", "1 Mastro (2º a ré opcional) + Bordos + Alcançado"],
            ["23(b) Colchão de Ar", "Luzes de 23(a) + 1 circular AMARELA LAMPEJANTE (sem desloc.)"],
            ["23(c) Embarcação WIG", "Luzes de 23(a) + 1 circular VERMELHA LAMPEJANTE de alta intens."],
            ["23(d)(i) L < 12 m", "Pode exibir 1 circular BRANCA + luzes de bordo"],
            ["23(d)(ii) L < 7 m e ≤ 7 nós", "Pode exibir apenas 1 circular BRANCA (+ bordos se praticável)"],
        ]
    )
    s026_3 = make_foco_slide(
        "REGRA 23 • PROPULSÃO MECÂNICA", "FOCO DE PROVA • REGRA 23", "03", "03",
        [
            ("1. PARADA EM MOVIMENTO (UNDERWAY)", "Propulsão mecânica parada sem seguimento MANTÉM mastro, bordos e alcançado!", "Diferente de NUC/RAM/Pesca, não apaga bordos ao parar máquinas.", "#F5BE00"),
            ("2. ACV vs WIG CRAFT", "ACV (hovercraft) sem deslocamento: circular AMARELA lampejante.", "WIG decolando/pousando/voando baixo: circular VERMELHA lampejante.", "#10B981"),
            ("3. FORA DA LINHA DE CENTRO (< 12 m)", "Em L < 12 m, a luz de mastro ou circular branca pode ser instalada fora do eixo longitudinal.", "Sempre que possível, bordos na linha de centro ou combinados.", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-026-propulsao-mecanica", "2026-12-16T23:08:00Z", "Parte C – Regra 23", "Regra 23",
        "Embarcações de Propulsão Mecânica em Movimento",
        "Regra 23 do RIPEAM-72: luzes para ≥50m, <50m, <12m, <7m (≤7 nós), ACV e WIG craft. #RIPEAM #COLREG #Regra23 #PSCPP",
        ["RIPEAM", "COLREGs", "Regra23", "ACV", "WIG"], 2,
        [
            ("question", "Slide 1/3 • Propulsão Mecânica (Regra 23)", "Quais luzes distinguem L ≥ 50m, L < 50m, ACV, WIG, L < 12m e L < 7m (≤ 7 nós)?", None, s026_1),
            ("concept", "Slide 2/3 • Tabela da Regra 23", "Quadro completo de portes e luzes especiais da Regra 23.", None, s026_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Embarcação de propulsão mecânica parada em movimento não apaga mastro nem bordos; ACV usa amarela lampejante e WIG usa vermelha lampejante.", s026_3),
        ]
    )

    # 027: Regra 24 (Reboque e Empurra) - 3 slides
    s027_1 = diagram_wrapper(
        "REGRA 24", "REBOQUE E EMPURRA", "≤ 200 m vs > 200 m • AMARELA DE REBOQUE", "01", "03",
        night_panel(80, 175, 445, 355, "Reboque ≤ 200 m (2 Mastros)", [("#FFFFFF", 0, -45), ("#FFFFFF", 0, -10), ("#FACC15", -55, 25), ("#FFFFFF", -55, 55)])
        + night_panel(555, 175, 445, 355, "Reboque > 200 m (3 Mastros + Losango)", [("#FFFFFF", 0, -60), ("#FFFFFF", 0, -25), ("#FFFFFF", 0, 10), ("#FACC15", -55, 25), ("#FFFFFF", -55, 55)], [("diamond", 0, 0)])
        + box_white(80, 560, 920, 360, "REGRAS DE OURO DO REBOQUE E EMPURRA (REGRA 24)", [
            "• Medição do reboque: da POPA do rebocador até a EXTREMIDADE A RÉ do rebocado.",
            "• Luz Amarela de Reboque (135°): verticalmente ACIMA da luz branca de alcançado (apenas no reboque pela popa!).",
            "• Unidade composta rígida (24-b): exibe luzes normais de propulsão mecânica (Regra 23).",
            "• Empurra não-rígida ou contrabordo (24-c): 2 mastros + bordos + alcançado (SEM luz amarela de reboque!)."
        ], "#031036")
    )
    s027_2 = make_table_slide(
        "REGRA 24 • REBOQUE E EMPURRA", "Configurações da Regra 24", "02", "03",
        [270, 650], [("OPERAÇÃO", "Regra 24"), ("LUZES E MARCAS EXIGIDAS", "Regra")],
        [
            ["24(a) Reboque ≤ 200 m", "2 mastros + bordos + alcançado + amarela acima; sem marca"],
            ["24(a) Reboque > 200 m", "3 mastros + bordos + alcançado + amarela + LOSANGO (ambos!)"],
            ["24(b) Composta rígida", "Luzes normais de propulsão mecânica (Regra 23)"],
            ["24(c) Empurra / Contrabordo", "2 mastros + bordos + alcançado (SEM luz amarela!)"],
            ["24(e) Rebocado", "Bordos + alcançado (+ losango se reboque > 200 m)"],
            ["24(g) Objeto submerso", "Branca 360° (3 MN): boca <25m (vante/ré); ≥25m (+2 bordos); losango"],
        ]
    )
    s027_3 = make_foco_slide(
        "REGRA 24 • REBOQUE E EMPURRA", "FOCO DE PROVA • REGRA 24", "03", "03",
        [
            ("1. EMPURRA / CONTRABORDO NÃO TEM AMARELA", "Na Regra 24(c), o rebocador exibe 2 mastros, bordos e alcançado...", "...mas NÃO exibe a luz amarela de reboque na popa!", "#F5BE00"),
            ("2. LOSANGO DIURNO (> 200 m)", "Tanto o rebocador quanto o rebocado exibem o losango preto (24-a-v e 24-e-iii).", "Mede-se da popa do rebocador à extremidade a ré do último rebocado.", "#10B981"),
            ("3. INCAPAZ DE EXIBIR (24-h)", "Quando impossível exibir as luzes de 24(e)/(g), iluminar o objeto ou cabo de reboque.", "Tomar todas as medidas possíveis para indicar a presença.", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-027-reboque-empurra", "2026-12-16T23:09:00Z", "Parte C – Regra 24", "Regra 24",
        "Reboque e Empurra",
        "Regra 24 do RIPEAM-72: reboque ≤200m vs >200m, unidade composta rígida, empurra e objetos submersos. #RIPEAM #COLREG #Regra24 #Reboque #PSCPP",
        ["RIPEAM", "COLREGs", "Regra24", "Reboque", "Empurra"], 3,
        [
            ("question", "Slide 1/3 • Reboque e Empurra (Regra 24)", "Como se mede o reboque > 200 m, onde vai a luz amarela e o que muda na empurra rígida vs não-rígida?", None, s027_1),
            ("concept", "Slide 2/3 • Tabela da Regra 24", "Resumo comparativo completo de reboque, empurra e objetos submersos.", None, s027_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Empurra ou reboque a contrabordo (24-c) não exibe luz amarela de reboque; reboque >200m exige losango no rebocador e no rebocado.", s027_3),
        ]
    )

    # 028: Regras 25 e 26 & Anexo II (Vela, Remos, Pesca) - 3 slides
    s028_1 = diagram_wrapper(
        "REGRAS 25–26", "VELA, REMOS E PESCA", "TRICOLOR, ARRASTO & OUTRAS PESCAS", "01", "03",
        night_panel(80, 175, 445, 355, "Vela (25-c): Red/Green | Motor: Cone ▼", [("#EF4444", 0, -40), ("#10B981", 0, -5), ("#EF4444", -45, 50), ("#10B981", 45, 50)], [("cone_down", 0, 0)])
        + night_panel(555, 175, 445, 355, "Arrasto (26-b): Green/White + Ampulheta", [("#10B981", 0, -40), ("#FFFFFF", 0, -5)], [("hourglass", 0, 0)])
        + night_panel(80, 555, 920, 365, "Outras Pescas (26-c): Red/White + Apetrecho >150m (Branca / Cone ▲)", [("#EF4444", -60, -35), ("#FFFFFF", -60, 0), ("#FFFFFF", 65, 15)], [("hourglass", -55, 0), ("cone_up", 55, 0)])
    )
    s028_2 = make_table_slide(
        "REGRAS 25, 26 E ANEXO II", "Vela, Remos e Embarcações de Pesca", "02", "03",
        [260, 320, 340], [("CATEGORIA", "Regra"), ("NOITE (LUZES)", "360° / Bordo"), ("DIA (MARCA)", "Formato")],
        [
            ["Vela < 20 m", "Bordos + Alcançado OU Tricolor", "Sem marca (sob vela)"],
            ["Vela (opcional 25-c)", "Vermelha sobre Verde no tope (s/ tricolor)", "Sem marca (sob vela)"],
            ["Vela + Motor (25-e)", "Luzes de propulsão mecânica", "1 Cone vértice p/ BAIXO"],
            ["Pesca Arrasto (26-b)", "Verde sobre Branca (+ mastro ré ≥50m)", "Ampulheta (2 cones vértices)"],
            ["Outras Pescas (26-c)", "Vermelha sobre Branca", "Ampulheta (+ cone ▲ se >150m)"],
        ],
        footnote="ANEXO II (Arrasto em frota): 2 Brancas = lançando redes | Branca/Vermelha = recolhendo | 2 Vermelhas = rede presa!"
    )
    s028_3 = make_foco_slide(
        "REGRAS 25 E 26 • VELA E PESCA", "FOCO DE PROVA • REGRAS 25 E 26", "03", "03",
        [
            ("1. PESCA SÓ ACENDE BORDOS COM SEGUIMENTO", "Pesqueiro em arrasto ou outras pescas SÓ exibe bordos e alcançado quando COM SEGUIMENTO na água.", "Sem seguimento, exibe apenas Verde/Branca ou Vermelha/Branca.", "#F5BE00"),
            ("2. APETRECHO ESTENDIDO > 150 m (26-c-ii)", "Na direção do apetrecho: 1 luz circular BRANCA (noite) ou 1 cone vértice para CIMA (dia).", "Não confundir: Vela+Motor = cone p/ BAIXO; Apetrecho >150m = cone p/ CIMA.", "#10B981"),
            ("3. CESTO EM PESQUEIRO < 20 m", "Na versão clássica do RIPEAM, pesqueiro < 20 m podia exibir um cesto.", "Pelas emendas atuais, a marca padrão é a ampulheta (2 cones unidos pelos vértices).", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-028-vela-pesca", "2026-12-16T23:10:00Z", "Parte C – Regras 25, 26 e Anexo II", "Regras 25–26",
        "Embarcações à Vela, a Remos e Engajadas na Pesca",
        "Regras 25, 26 e Anexo II do RIPEAM-72: tricolor, Red/Green, Green/White (arrasto), Red/White e cones diurnos. #RIPEAM #COLREG #Regra25 #Regra26 #PSCPP",
        ["RIPEAM", "COLREGs", "Regra25", "Regra26", "Pesca", "Vela"], 2,
        [
            ("question", "Slide 1/3 • Vela e Pesca (Regras 25–26)", "Qual a diferença entre Arrasto e Outras Pescas, e o que significa cada cone diurno?", None, s028_1),
            ("concept", "Slide 2/3 • Tabela das Regras 25, 26 e Anexo II", "Comparativo completo de luzes e marcas diurnas.", None, s028_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Pesqueiro só exibe luzes de bordo e alcançado quando com seguimento na água; apetrecho >150m usa cone vértice para cima.", s028_3),
        ]
    )

    # 029: Regras 27(c/e/f), 30 e 31 (Minas, Mergulho, Fundeio, Encalhe) - 3 slides
    s029_1 = diagram_wrapper(
        "R.27 / 30 / 31", "MINAS, FUNDEIO E ENCALHE", "VARREDURA, ALFA, FUNDEADA & ENCALHADA", "01", "03",
        night_panel(80, 175, 445, 355, "Varredura Minas (27-f): 3 Verdes / 3 Esferas", [("#10B981", 0, -45), ("#10B981", -35, -10), ("#10B981", 35, -10)], [("ball", 0, -40), ("ball", -35, -5), ("ball", 35, -5)])
        + night_panel(555, 175, 445, 355, "Encalhada (30-d): Fundeio + 2 Vm / 3 Esferas", [("#EF4444", 0, -45), ("#EF4444", 0, -12), ("#FFFFFF", 55, 35)], [("ball", 0, -42), ("ball", 0, -8), ("ball", 0, 26)])
        + night_panel(80, 555, 445, 365, "Fundeada (30-a): 1 ou 2 Brancas / 1 Esfera", [("#FFFFFF", -50, -20), ("#FFFFFF", 50, 25)], [("ball", 0, 0)])
        + night_panel(555, 555, 445, 365, "Mergulho Pequeno Porte (27-e): Alfa ≥ 1 m", [("#EF4444", 0, -40), ("#FFFFFF", 0, -5), ("#EF4444", 0, 30)], [("alfa", 0, 0)])
    )
    s029_2 = make_table_slide(
        "REGRAS 27(c/e/f), 30 E 31", "Minas, Mergulho, Fundeio e Encalhe", "02", "03",
        [270, 330, 320], [("SITUAÇÃO", "Regra"), ("NOITE (LUZES)", "Luzes"), ("DIA (MARCA)", "Marca")],
        [
            ["27(f) Varredura Minas", "3 Verdes 360° em cruz (perigo < 1.000 m)", "3 Esferas pretas em cruz"],
            ["27(e) Mergulho (peq.)", "Vermelha – Branca – Vermelha (RAM)", "Bandeira ALFA rígida ≥ 1 m"],
            ["30(a) Fundeada < 50 m", "1 Branca 360° (vante ou melhor vista)", "1 Esfera preta"],
            ["30(a)/(c) Fundeada ≥ 50 m", "2 Brancas (vante + alta); ≥100m: + convés", "1 Esfera preta"],
            ["30(d) Encalhada", "Fundeio + 2 Vermelhas 360° verticais", "3 Esferas pretas verticais"],
        ],
        footnote="ISENÇÕES R.30: L < 7 m fundeada fora de canal/fundeadouro dispensa luzes e esfera; Encalhada < 12 m dispensa 2 Vm / 3 esferas."
    )
    s029_3 = make_foco_slide(
        "REGRAS 27, 30 E 31", "FOCO DE PROVA • ESFERAS PRETAS", "03", "03",
        [
            ("CONTAGEM DE ESFERAS PRETAS", "1 Esfera = Fundeada (R.30-a) | 2 Esferas = Sem Governo NUC (R.27-a).", "3 Esferas verticais = Encalhada (R.30-d) | 3 Esferas em cruz = Varredura de Minas (R.27-f).", "#F5BE00"),
            ("ILUMINAÇÃO DE CONVÉS (REGRA 30-c)", "OBRIGATÓRIA em embarcação fundeada de comprimento ≥ 100 metros.", "Facultativa para comprimento inferior a 100 metros.", "#10B981"),
            ("DISTÂNCIA DE SEGURANÇA (27-f)", "Perigo aproximar-se a menos de 1.000 metros pela popa ou pelos bordos de navio em varredura de minas.", "Não confundir 3 verdes em cruz com RAM.", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-029-minas-fundeio-encalhe", "2026-12-16T23:11:00Z", "Parte C – Regras 27(c/e/f), 30 e 31", "Regras 27, 30, 31",
        "Varredura de Minas, Mergulho, Fundeadas e Encalhadas",
        "Regras 27(c/e/f), 30 e 31 do RIPEAM-72: varredura (1.000 m), bandeira Alfa, fundeio (50 m / 100 m) e encalhe (3 esferas). #RIPEAM #COLREG #Regra30 #Fundeio #PSCPP",
        ["RIPEAM", "COLREGs", "Regra27", "Regra30", "Fundeio", "Encalhe"], 2,
        [
            ("question", "Slide 1/3 • Minas, Mergulho, Fundeio e Encalhe", "Quais luzes e esferas pretas distinguem Fundeada, Sem Governo, Encalhada e Varredura de Minas?", None, s029_1),
            ("concept", "Slide 2/3 • Tabela das Regras 27, 30 e 31", "Quadro comparativo de luzes, marcas e cortes de porte.", None, s029_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "1 esfera = fundeada; 2 esferas = NUC; 3 esferas verticais = encalhada; 3 esferas em cruz = varredura de minas.", s029_3),
        ]
    )

    # 030: Regras 32, 33 e 34 (Equipamentos e Sinais de Manobra) - 2 slides
    s030_1 = diagram_wrapper(
        "REGRAS 32–34", "SINAIS DE MANOBRA À VISTA", "APITO, SINO, GONGO & SINAIS LUMINOSOS", "01", "02",
        box_white(80, 175, 445, 340, "REGRA 32 • DURAÇÃO DOS APITOS", [
            "• Apito CURTO (•): ~1 segundo.",
            "• Apito LONGO (–): 4 a 6 segundos.",
            "• Sinal Luminoso (34-b): lampejos brancos ou amarelos (~1s), intervalo ≥ 1s, entre sinais ≥ 10s, alcance 5 MN."
        ], "#031036")
        + box_white(555, 175, 445, 340, "REGRA 33 • EQUIPAMENTOS SONOROS", [
            "• L ≥ 12 m: Apito.",
            "• L ≥ 20 m: Apito + Sino.",
            "• L ≥ 100 m: Apito + Sino + Gongo (a ré).",
            "• L < 12 m: dispensado de 33(a), mas deve ter meio eficaz."
        ], "#047857")
        + box_white(80, 540, 920, 380, "REGRA 34(a) • SINAIS DE MANOBRA (APENAS À VISTA!)", [
            "• 1 apito curto (•) ou 1 lampejo: 'Estou guinando para BORESTE'.",
            "• 2 apitos curtos (• •) ou 2 lampejos: 'Estou guinando para BOMBORDO'.",
            "• 3 apitos curtos (• • •) ou 3 lampejos: 'Estou dando MÁQUINAS A RÉ' (não necessariamente andando a ré!).",
            "• Regra 34(d): ≥ 5 apitos curtos e rápidos (• • • • •) = DÚVIDA / despertar atenção.",
            "• Regra 34(f): Se apitos distarem > 100 m entre si, usar apenas UM apito para sinais de manobra."
        ], "#B91C1C")
    )
    s030_2 = make_table_slide(
        "REGRAS 32, 33 E 34 • RIPEAM", "Resumo de Equipamentos e Sinais (À Vista)", "02", "02",
        [270, 270, 380], [("REGRA", "Corte / Sinal"), ("EXIGÊNCIA / PADRÃO", "Detalhe"), ("OBSERVAÇÃO DE PROVA", "PSCPP")],
        [
            ["R.33(a) L ≥ 12 m", "Apito", "Alcance e frequência conforme Anexo III"],
            ["R.33(a) L ≥ 20 m", "Apito + Sino", "Sino substituível por som equivalente"],
            ["R.33(a) L ≥ 100 m", "Apito + Sino + Gongo", "Gongo instalado a ré (som distinto do sino)"],
            ["R.34(a) Manobra", "• BE | •• BB | ••• Ré", "Somente entre embarcações À VISTA"],
            ["R.34(b) Luminoso", "Branca ou Amarela (5 MN)", "Circular 360°, sincronizada com o apito"],
            ["R.34(d)-(e)", "••••• Dúvida | – Curva cega", "Curva cega recebe resposta de 1 longo (–)"],
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-030-sinais-manobra", "2026-12-16T23:12:00Z", "Parte D – Regras 32, 33 e 34", "Regras 32–34",
        "Equipamentos Sonoros e Sinais de Manobra",
        "Regras 32, 33 e 34 do RIPEAM-72: apito/sino/gongo (12m, 20m, 100m), sinais de manobra à vista e sinal luminoso de 5 MN. #RIPEAM #COLREG #Regra33 #Regra34 #PSCPP",
        ["RIPEAM", "COLREGs", "Regra32", "Regra33", "Regra34", "SinaisSonoros"], 2,
        [
            ("question", "Slide 1/2 • Apito, Sino, Gongo e Manobra", "Quais equipamentos sonoros são exigidos em 12m, 20m e 100m e o que significam 1, 2, 3 e 5 apitos curtos?", None, s030_1),
            ("answer", "Slide 2/2 • Tabela das Regras 32–34", "Tabela completa de equipamentos e sinais de manobra à vista.", "3 apitos curtos significa 'Estou dando máquinas a ré' (operating astern propulsion), mesmo se o navio ainda tiver seguimento a vante.", s030_2),
        ]
    )

    # 031: Regra 35 (Sinais em Visibilidade Restrita) - 3 slides
    s031_1 = diagram_wrapper(
        "REGRA 35", "SINAIS DE NEBLINA", "VISIBILIDADE RESTRITA (≤ 2 MIN / ≤ 1 MIN)", "01", "03",
        box_white(80, 175, 445, 340, "INTERVALO MÁXIMO: 2 MINUTOS", [
            "• 35(a) Prop. Mecânica COM seguimento: 1 longo (–).",
            "• 35(b) Prop. Mecânica SEM seguimento: 2 longos (– –) separados por ~2s.",
            "• 35(c) NUC, RAM, CBD, Vela, Pesca, Reboque: 1 longo + 2 curtos (– • •).",
            "• 35(e) Rebocado: 1 longo + 3 curtos (– • • •)."
        ], "#031036")
        + box_white(555, 175, 445, 340, "INTERVALO MÁXIMO: 1 MINUTO", [
            "• 35(g) Fundeada < 100 m: repique rápido de SINO por ~5s.",
            "• 35(g) Fundeada ≥ 100 m: SINO ~5s + GONGO ~5s a ré.",
            "• 35(h) Encalhada: 3 badaladas + SINO 5s + 3 badaladas (+ gongo ≥ 100m)."
        ], "#B91C1C")
        + box_white(80, 540, 920, 360, "SINAIS COMPLEMENTARES E EXCEÇÕES DA REGRA 35", [
            "• 35(d) Pesca ou RAM FUNDEADA: continua soando (– • •), NÃO toca sino de fundeio!",
            "• 35(f) Unidade composta rígida: soa sinais normais de propulsão mecânica (35-a ou 35-b).",
            "• 35(g) Opcional em fundeada: 1 curto, 1 longo, 1 curto (• – •) para indicar posição.",
            "• 35(i) Praticagem em serviço: além de (a)/(b)/(g), pode soar 4 APITOS CURTOS (• • • •)."
        ], "#047857")
    )
    s031_2 = make_table_slide(
        "REGRA 35 • VISIBILIDADE RESTRITA", "Tabela Completa de Sinais de Neblina", "02", "03",
        [300, 260, 360], [("EMBARCAÇÃO", "Regra 35"), ("SINAL", "Padrão"), ("INTERVALO MÁX.", "Tempo")],
        [
            ["Prop. Mecânica c/ seguimento", "– (1 longo)", "≤ 2 minutos (35-a)"],
            ["Prop. Mecânica s/ seguimento", "– – (2 longos)", "≤ 2 minutos (35-b)"],
            ["NUC/RAM/CBD/Vela/Pesca/Reb.", "– • • (1L + 2C)", "≤ 2 minutos (35-c/d)"],
            ["Navio Rebocado (tripulado)", "– • • • (1L + 3C)", "≤ 2 min, após rebocador (35-e)"],
            ["Fundeada (<100m / ≥100m)", "Sino 5s (+ Gongo ≥100m)", "≤ 1 minuto (35-g)"],
            ["Encalhada (<100m / ≥100m)", "3 bad. + Sino + 3 bad. (+ Gongo)", "≤ 1 minuto (35-h)"],
        ],
        footnote="PRATICAGEM (35-i): 4 apitos curtos (• • • •) de identificação | < 12 m (35-j): qualquer sinal sonoro eficaz a ≤ 2 min."
    )
    s031_3 = make_foco_slide(
        "REGRA 35 • VISIBILIDADE RESTRITA", "FOCO DE PROVA • REGRA 35", "03", "03",
        [
            ("1. 2 MINUTOS vs 1 MINUTO", "Sinais de APITO (em movimento) têm intervalo máximo de 2 MINUTOS.", "Sinais de SINO/GONGO (fundeada e encalhada) têm intervalo máximo de 1 MINUTO!", "#F5BE00"),
            ("2. PESCA OU RAM FUNDEADA (35-d)", "Embarcação engajada na pesca ou RAM quando fundeada NÃO toca sino!", "Continua soando 1 apito longo + 2 curtos (– • •) a cada ≤ 2 min.", "#10B981"),
            ("3. PROPULSÃO MECÂNICA SEM SEGUIMENTO (35-b)", "Os 2 apitos longos sucessivos são separados por ~2 segundos.", "Não confundir com fundeada (• – • opcional) nem com NUC (– • •).", "#38BDF8"),
        ]
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-031-neblina", "2026-12-16T23:13:00Z", "Parte D – Regra 35", "Regra 35",
        "Sinais Sonoros em Visibilidade Restrita",
        "Regra 35 do RIPEAM-72 completa: tabela de todos os sinais de neblina (≤2 min e ≤1 min) e pegadinhas de prova. #RIPEAM #COLREG #Regra35 #Neblina #PSCPP",
        ["RIPEAM", "COLREGs", "Regra35", "Neblina", "SinaisSonoros"], 3,
        [
            ("question", "Slide 1/3 • Sinais de Neblina (Regra 35)", "Quais são os sinais e intervalos máximos da Regra 35 para navios em movimento, especiais, fundeados e encalhados?", None, s031_1),
            ("concept", "Slide 2/3 • Tabela da Regra 35", "Quadro comparativo oficial de todos os sinais da Regra 35.", None, s031_2),
            ("answer", "Slide 3/3 • Foco de Prova", None, "Sinais de sino/gongo (fundeada/encalhada) têm intervalo máximo de 1 minuto; pesca ou RAM fundeada soa (– • •) em vez de sino.", s031_3),
        ]
    )

    # 032: Regras 36, 37 & Anexo IV - 2 slides
    s032_1 = diagram_wrapper(
        "R.36–37 / AN.IV", "ATENÇÃO & PERIGO", "HOLOFOTE E SINAIS DE PERIGO (DISTRESS)", "01", "02",
        box_white(80, 175, 920, 215, "REGRA 36 • SINAIS PARA CHAMAR ATENÇÃO", [
            "• Permitido usar sinal luminoso ou sonoro que NÃO possa ser confundido com qualquer sinal prescrito no RIPEAM.",
            "• Holofote: pode dirigir feixe para o perigo sem embaraçar/ofuscar outra embarcação. Evitar luzes intermitentes de alta intensidade (estroboscópicas)."
        ], "#031036")
        + box_white(80, 415, 920, 510, "REGRA 37 & ANEXO IV • SINAIS DE PERIGO (EXCLUSIVOS EM PERIGO REAL)", [
            "• Tiros/explosões a intervalos de ~1 minuto; som contínuo de aparelho de nevoeiro.",
            "• Foguetes lançando estrelas VERMELHAS; foguete paraquedas / facho manual de luz VERMELHA.",
            "• Sinal fumígeno de fumaça LARANJA; chamas a bordo (barril de alcatrão/óleo).",
            "• Código Morse SOS (• • • – – – • • •); palavra MAYDAY; bandeiras NC (November sobre Charlie).",
            "• Bandeira quadrada tendo acima ou abaixo uma esfera; movimento lento/repetido de braços estendidos.",
            "• Alertas GMDSS: DSC (VHF Ch.70/MF/HF), Inmarsat, EPIRB e SART/AIS-SART."
        ], "#B91C1C")
    )
    s032_2 = make_table_slide(
        "REGRA 37 & ANEXO IV • RIPEAM", "Cores e Sinais Oficiais de Perigo", "02", "02",
        [270, 650], [("TIPO DE SINAL", "Anexo IV"), ("ESPECIFICAÇÃO OFICIAL", "RIPEAM-72")],
        [
            ["Foguetes / Fachos", "Luz / estrelas sempre VERMELHAS"],
            ["Fumaça (Fumígeno)", "Fumaça densa sempre LARANJA"],
            ["Bandeiras CIS", "NC (November sobre Charlie) ou Quadrada + Esfera"],
            ["Sonoros / Mecânicos", "Tiros a ~1 min ou som contínuo de aparelho de nevoeiro"],
            ["Corporal", "Elevar e abaixar lenta e repetidamente os braços estendidos"],
            ["Busca Aérea (Item 3)", "Lona laranja c/ quadrado e círculo pretos + corante na água"],
        ],
        footnote="PROIBIÇÃO (Anexo IV-2): É proibido exibir qualquer destes sinais salvo para indicar perigo e necessidade de auxílio!"
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-032-atencao-perigo", "2026-12-16T23:14:00Z", "Parte D – Regras 36, 37 e Anexo IV", "Regras 36–37, Anexo IV",
        "Sinais para Chamar Atenção e Sinais de Perigo",
        "Regras 36, 37 e Anexo IV do RIPEAM-72: limites do holofote e lista completa de sinais de perigo (Distress Signals). #RIPEAM #COLREG #Regra37 #AnexoIV #PSCPP",
        ["RIPEAM", "COLREGs", "Regra36", "Regra37", "AnexoIV", "SinaisDePerigo"], 2,
        [
            ("question", "Slide 1/2 • Atenção e Perigo (Regras 36–37)", "Quais os limites do uso de holofote (Regra 36) e os sinais oficiais de perigo (Anexo IV)?", None, s032_1),
            ("answer", "Slide 2/2 • Tabela do Anexo IV", "Cores, bandeiras, sinais sonoros e GMDSS do Anexo IV.", "Luz de perigo é sempre VERMELHA; fumaça de perigo é sempre LARANJA; bandeiras NC ou quadrada + esfera.", s032_2),
        ]
    )

    # 033: Partes E & F (Regras 38-41) + Anexos I & III - 2 slides
    s033_1 = diagram_wrapper(
        "R.38–41 / AN.I", "PARTES E & F + ANEXOS I E III", "ISENÇÕES, AUDITORIA IMO & COTAS TÉCNICAS", "01", "02",
        box_white(80, 175, 445, 340, "PARTE E • REGRA 38 (ISENÇÕES)", [
            "• Aplica-se a navios cuja quilha foi batida antes de 15/07/1977.",
            "• Isenções permanentes: reposicionamento de mastro ≥150m e bordos.",
            "• Isenções temporárias: 4 anos (alcance/som) e 9 anos (cores Anexo I)."
        ], "#031036")
        + box_white(555, 175, 445, 340, "PARTE F • REGRAS 39–41 (III CODE)", [
            "• Adicionada pela Res. IMO A.1085(28).",
            "• R.39: Definições (Audit, Audit Scheme A.1067, III Code A.1070).",
            "• R.40/41: Auditoria obrigatória periódica pela IMO aos Estados Contratantes."
        ], "#047857")
        + box_white(80, 540, 920, 380, "ANEXO I • COTAS DE INSTALAÇÃO DE LUZES (L ≥ 20 m)", [
            "• Altura da luz de mastro de vante: ≥ 6 m (se boca > 6 m, ≥ boca, sem precisar exceder 12 m).",
            "• Posição longitudinal do mastro de vante: a ≤ 1/4 L da roda de proa.",
            "• Separação horizontal entre os 2 mastros: ≥ 1/2 L (sem precisar exceder 100 m).",
            "• Diferença vertical entre mastros: luz de ré ≥ 4,5 m mais alta que a de vante.",
            "• Telas das luzes de bordo: pintadas internamente de PRETO FOSCO (matte black)."
        ], "#B91C1C")
    )
    s033_2 = make_table_slide(
        "ANEXO I & ANEXO III • PARÂMETROS", "Cotas de Mastros (An.I) & Apitos (An.III)", "02", "02",
        [300, 310, 310], [("PORTE DO NAVIO", "Anexo III"), ("FREQUÊNCIA APITO", "Hz"), ("ALCANCE AUDÍVEL", "MN")],
        [
            ["L ≥ 200 metros", "70 – 200 Hz", "2,0 MN"],
            ["75 m ≤ L < 200 m", "130 – 350 Hz", "1,5 MN"],
            ["20 m ≤ L < 75 m", "250 – 700 Hz", "1,0 MN"],
            ["L < 20 metros", "250 – 700 Hz (ou >)", "0,5 MN"],
            ["Anexo I: Telas Bordos", "Preto fosco (matte black)", "L ≥ 20 m obrigatório"],
        ],
        footnote="FOCO PSCPP: Quanto MAIOR o navio, mais GRAVE (menor frequência em Hz) é o apito! E na Parte F (R.39–41), a auditoria IMO (III Code) é obrigatória."
    )
    generate_carousel(
        "2026-12-16-sec7-colregs-033-partes-ef-anexos", "2026-12-16T23:15:00Z", "Partes E & F (Regras 38–41) e Anexos I & III", "Regras 38–41, Anexos I e III",
        "Isenções, Auditoria Obrigatória (III Code) e Cotas Técnicas",
        "Partes E e F (Regras 38–41) + Anexos I e III do COLREG 2018: isenções de 1977, III Code, cotas de mastros e frequências de apitos. #RIPEAM #COLREG #ParteF #AnexoI #AnexoIII #PSCPP",
        ["RIPEAM", "COLREGs", "Regra38", "ParteF", "AnexoI", "AnexoIII"], 3,
        [
            ("question", "Slide 1/2 • Partes E & F e Anexo I", "O que trata a Parte F (Regras 39–41) e quais são as cotas de altura e separação de mastros do Anexo I?", None, s033_1),
            ("answer", "Slide 2/2 • Tabela do Anexo III e Anexo I", "Frequências de apito por porte e cor das telas das luzes de bordo.", "Parte F (Res. A.1085-28) institui auditorias obrigatórias do Código III; telas de luzes de bordo devem ser pintadas de preto fosco.", s033_2),
        ]
    )

    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    state["total_study_posts"] = len(list(OUT_POSTS.glob("*.json")))
    state["last_generated_at"] = "2026-12-16T23:15:00Z"
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"All 15 carousels generated! total_study_posts={state['total_study_posts']}")


if __name__ == "__main__":
    build_all()
