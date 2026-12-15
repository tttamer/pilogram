#!/usr/bin/env python3
"""
Generate 17 high-precision 3D isometric tactical PNGs (1600x1200) for all
COLREG 2018 / RIPEAM-72 rules (Posts 018-034), matching the visual style of
nomenclatura-do-navio-ripeam-dark.png.

Strict RIPEAM color coding:
- Boreste (BE / Starboard) = GREEN (#10B981)
- Bombordo (BB / Port)    = RED   (#EF4444)
- Masthead / Sternlight   = WHITE (#F8FAFC)
- Towing Light            = YELLOW (#FACC15)
"""
from __future__ import annotations
import math
import os
import subprocess
import tempfile
from pathlib import Path

OUT_DIR = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/posts/media")
OUT_DIR.mkdir(parents=True, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

W, H = 1600, 1200


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def iso_project(x: float, y: float, z: float, cx: float, cy: float, scale: float = 1.0):
    """Project 3D (x=forward, y=starboard, z=up) into 2D isometric SVG coordinates."""
    # Classic 30-deg isometric: +x goes down-right (bow), +y goes down-left (starboard), +z goes up
    # Let's orient +x (bow) toward right-down (30 deg) or right-up (-20 deg) like nomenclatura-do-navio-ripeam-dark.png!
    # In nomenclatura-do-navio-ripeam-dark.png, AR is left-up, AV is right-down, BE is near-side (down-left of centerline), BB is far-side.
    px = cx + (x * 0.88 - y * 0.65) * scale
    py = cy + (x * 0.24 + y * 0.42 - z) * scale
    return round(px, 1), round(py, 1)


def draw_iso_ship(
    cx: float,
    cy: float,
    scale: float = 1.0,
    bow_dir: str = "right",
    masts: int = 2,
    lights: list[tuple[str, str, float, float, float]] | None = None,
    shapes: list[tuple[str, float, float, float]] | None = None,
    label: str = "",
) -> str:
    """
    Draw a rich 3D isometric vessel with submerged obras vivas, obras mortas,
    green BE deck/rail, red BB deck/rail, 3D superstructure, masts, and lights/shapes.
    lights: list of (color_hex, glow_id, x, y, z) in ship-space (x in [-140..140], y in [-28..28], z in [0..110])
    shapes: list of ('ball'|'diamond'|'cone_down'|'cone_up'|'cylinder'|'hourglass', x, y, z)
    """
    flip = -1.0 if bow_dir == "left" else 1.0

    def P(x, y, z):
        return iso_project(x * flip, y * flip, z, cx, cy, scale)

    def poly(pts_3d):
        return " ".join(f"{P(x, y, z)[0]},{P(x, y, z)[1]}" for x, y, z in pts_3d)

    parts = []
    # Water shadow / wake ellipse
    wx, wy = P(0, 0, -14)
    rx, ry = round(175 * scale, 1), round(52 * scale, 1)
    parts.append(
        f'<ellipse cx="{wx}" cy="{wy}" rx="{rx}" ry="{ry}" fill="#020617" opacity="0.55"/>'
    )

    # Obras vivas (submerged dark navy)
    parts.append(
        f'<polygon points="{poly([(-130, 22, -16), (110, 22, -16), (145, 0, -14), (135, 0, 0), (105, 24, 0), (-125, 24, 0)])}" fill="#0F294A" stroke="#1E40AF" stroke-width="1.4"/>'
    )
    # Obras mortas (hull side)
    parts.append(
        f'<polygon points="{poly([(-125, 24, 0), (105, 24, 0), (142, 0, 0), (152, 0, 22), (105, 26, 20), (-128, 26, 18)])}" fill="url(#hullGrad)" stroke="#CBD5E1" stroke-width="1.6"/>'
    )
    # Waterline stripe
    w1, w2, w3 = P(-125, 24, 0), P(105, 24, 0), P(142, 0, 0)
    parts.append(
        f'<polyline points="{w1[0]},{w1[1]} {w2[0]},{w2[1]} {w3[0]},{w3[1]}" fill="none" stroke="#38BDF8" stroke-width="2.2"/>'
    )

    # Deck: split along centerline (y=0) into BE (Starboard, +y, GREEN) and BB (Port, -y, RED)
    # Note: when flip == 1 (bow right), +y is near side (BE). When flip == -1 (bow left), y*flip flips so +y is still right-hand looking toward bow!
    parts.append(
        f'<polygon points="{poly([(-128, 0, 18), (152, 0, 22), (105, 26, 20), (-128, 26, 18)])}" fill="#065F46" stroke="#10B981" stroke-width="2.2"/>'
    )
    parts.append(
        f'<polygon points="{poly([(-128, 0, 18), (152, 0, 22), (105, -26, 20), (-128, -26, 18)])}" fill="#7F1D1D" stroke="#EF4444" stroke-width="2.2"/>'
    )

    # Superstructure 3D box (aft-midship)
    sx0, sx1, sy, sz0, sz1 = -75, -15, 19, 19, 52
    # Near side (+y)
    parts.append(
        f'<polygon points="{poly([(sx0, sy, sz0), (sx1, sy, sz0), (sx1, sy, sz1), (sx0, sy, sz1)])}" fill="#94A3B8" stroke="#334155" stroke-width="1.4"/>'
    )
    # Front face (+x)
    parts.append(
        f'<polygon points="{poly([(sx1, -sy, sz0), (sx1, sy, sz0), (sx1, sy, sz1), (sx1, -sy, sz1)])}" fill="#CBD5E1" stroke="#334155" stroke-width="1.4"/>'
    )
    # Top face (+z)
    parts.append(
        f'<polygon points="{poly([(sx0, -sy, sz1), (sx1, -sy, sz1), (sx1, sy, sz1), (sx0, sy, sz1)])}" fill="#F1F5F9" stroke="#334155" stroke-width="1.4"/>'
    )

    # Bridge wings + sidelights
    bx, by = P(-25, 23, 46)
    parts.append(
        f'<circle cx="{bx}" cy="{by}" r="{round(5.5*scale,1)}" fill="#10B981" stroke="#FFFFFF" stroke-width="1.4" filter="url(#glowGreen)"/>'
    )
    px_b, py_b = P(-25, -23, 46)
    parts.append(
        f'<circle cx="{px_b}" cy="{py_b}" r="{round(5.5*scale,1)}" fill="#EF4444" stroke="#FFFFFF" stroke-width="1.4" filter="url(#glowRed)"/>'
    )

    # Masts
    if masts >= 1:
        m1b = P(-40, 0, 52)
        m1t = P(-40, 0, 108)
        parts.append(
            f'<line x1="{m1b[0]}" y1="{m1b[1]}" x2="{m1t[0]}" y2="{m1t[1]}" stroke="#E2E8F0" stroke-width="{round(2.8*scale,1)}" stroke-linecap="round"/>'
        )
    if masts >= 2:
        m2b = P(95, 0, 21)
        m2t = P(95, 0, 82)
        parts.append(
            f'<line x1="{m2b[0]}" y1="{m2b[1]}" x2="{m2t[0]}" y2="{m2t[1]}" stroke="#E2E8F0" stroke-width="{round(2.5*scale,1)}" stroke-linecap="round"/>'
        )

    # Lights
    if lights:
        for col, gid, lx, ly, lz in lights:
            px_l, py_l = P(lx, ly, lz)
            parts.append(
                f'<circle cx="{px_l}" cy="{py_l}" r="{round(12*scale,1)}" fill="{col}" opacity="0.28"/>'
            )
            parts.append(
                f'<circle cx="{px_l}" cy="{py_l}" r="{round(6.5*scale,1)}" fill="{col}" stroke="#FFFFFF" stroke-width="1.6" filter="url(#{gid})"/>'
            )

    # Day shapes
    if shapes:
        for stype, sx, sy_p, sz in shapes:
            px_s, py_s = P(sx, sy_p, sz)
            r = round(8.5 * scale, 1)
            if stype == "ball":
                parts.append(
                    f'<circle cx="{px_s}" cy="{py_s}" r="{r}" fill="#020617" stroke="#E2E8F0" stroke-width="2"/>'
                )
            elif stype == "diamond":
                parts.append(
                    f'<polygon points="{px_s},{py_s-r*1.25} {px_s+r},{py_s} {px_s},{py_s+r*1.25} {px_s-r},{py_s}" fill="#020617" stroke="#E2E8F0" stroke-width="2"/>'
                )
            elif stype == "cone_down":
                parts.append(
                    f'<polygon points="{px_s-r},{py_s-r} {px_s+r},{py_s-r} {px_s},{py_s+r*1.1}" fill="#020617" stroke="#E2E8F0" stroke-width="2"/>'
                )
            elif stype == "cone_up":
                parts.append(
                    f'<polygon points="{px_s},{py_s-r*1.1} {px_s+r},{py_s+r} {px_s-r},{py_s+r}" fill="#020617" stroke="#E2E8F0" stroke-width="2"/>'
                )
            elif stype == "cylinder":
                parts.append(
                    f'<rect x="{px_s-r*0.75}" y="{py_s-r*1.3}" width="{r*1.5}" height="{r*2.6}" rx="2" fill="#020617" stroke="#E2E8F0" stroke-width="2"/>'
                )
            elif stype == "hourglass":
                parts.append(
                    f'<polygon points="{px_s-r},{py_s-r*1.1} {px_s+r},{py_s-r*1.1} {px_s},{py_s}" fill="#020617" stroke="#E2E8F0" stroke-width="1.8"/>'
                )
                parts.append(
                    f'<polygon points="{px_s},{py_s} {px_s+r},{py_s+r*1.1} {px_s-r},{py_s+r*1.1}" fill="#020617" stroke="#E2E8F0" stroke-width="1.8"/>'
                )

    if label:
        lx_p, ly_p = P(0, 0, -34)
        parts.append(
            f'<rect x="{lx_p-115}" y="{ly_p-14}" width="230" height="26" rx="6" fill="#0F172A" stroke="#334155" stroke-width="1.2"/>'
        )
        parts.append(
            f'<text x="{lx_p}" y="{ly_p+4}" fill="#E2E8F0" font-size="13" font-weight="700" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(label)}</text>'
        )

    return "\n".join(parts)


def make_cards(cards: list[tuple[str, str, str, list[tuple[str, str, str]]]]) -> str:
    """
    Render 4 thematic legend cards at bottom (y=820..1168).
    cards: list of (title, subtitle, accent_hex, [(badge, term, desc), ...])
    """
    out = []
    card_w = 362
    gap = 24
    start_x = 40
    y0 = 820
    h = 348
    for i, (title, subtitle, accent, items) in enumerate(cards):
        x = start_x + i * (card_w + gap)
        out.append(
            f'<rect x="{x}" y="{y0}" width="{card_w}" height="{h}" rx="14" fill="#111827" stroke="#1F2937" stroke-width="1.5"/>'
        )
        out.append(
            f'<path d="M {x} {y0+14} Q {x} {y0} {x+14} {y0} L {x+card_w-14} {y0} Q {x+card_w} {y0} {x+card_w} {y0+14} L {x+card_w} {y0+54} L {x} {y0+54} Z" fill="{accent}" opacity="0.18"/>'
        )
        out.append(
            f'<line x1="{x}" y1="{y0+54}" x2="{x+card_w}" y2="{y0+54}" stroke="{accent}" stroke-width="1.5" opacity="0.6"/>'
        )
        out.append(
            f'<text x="{x+16}" y="{y0+24}" fill="#F8FAFC" font-size="14" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>'
        )
        out.append(
            f'<text x="{x+16}" y="{y0+43}" fill="#94A3B8" font-size="11.5" font-weight="500" font-family="system-ui, -apple-system, sans-serif">{esc(subtitle)}</text>'
        )
        iy = y0 + 72
        step = min(68, (h - 76) // max(1, len(items)))
        for badge, term, desc in items:
            bcol = accent
            if "BE" in term or "Verde" in badge or "Boreste" in term:
                bcol = "#059669"
            elif "BB" in term or "Vermelho" in badge or "Bombordo" in term:
                bcol = "#DC2626"
            out.append(
                f'<rect x="{x+14}" y="{iy}" width="44" height="22" rx="5" fill="{bcol}"/>'
            )
            out.append(
                f'<text x="{x+36}" y="{iy+15}" fill="#FFFFFF" font-size="11" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{esc(badge)}</text>'
            )
            out.append(
                f'<text x="{x+68}" y="{iy+14}" fill="#F1F5F9" font-size="12.5" font-weight="700" font-family="system-ui, -apple-system, sans-serif">{esc(term)}</text>'
            )
            out.append(
                f'<text x="{x+68}" y="{iy+31}" fill="#94A3B8" font-size="11.2" font-family="system-ui, -apple-system, sans-serif">{esc(desc)}</text>'
            )
            iy += step
    return "\n".join(out)


def wrap_svg(title: str, subtitle: str, stage_svg: str, cards_svg: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="hullGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#64748B"/>
      <stop offset="100%" stop-color="#334155"/>
    </linearGradient>
    <filter id="glowGreen" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#10B981" flood-opacity="0.95"/>
    </filter>
    <filter id="glowRed" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#EF4444" flood-opacity="0.95"/>
    </filter>
    <filter id="glowWhite" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#FFFFFF" flood-opacity="0.95"/>
    </filter>
    <filter id="glowYellow" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#FACC15" flood-opacity="0.95"/>
    </filter>
  </defs>

  <!-- Canvas Background -->
  <rect width="{W}" height="{H}" fill="#090D16"/>

  <!-- Top Header -->
  <text x="40" y="48" fill="#F8FAFC" font-size="28" font-weight="900" letter-spacing="0.8" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>
  <text x="40" y="74" fill="#94A3B8" font-size="14.5" font-weight="500" font-family="system-ui, -apple-system, sans-serif">{esc(subtitle)}</text>

  <!-- Official RIPEAM Color Pills -->
  <g transform="translate(880, 26)">
    <rect x="0" y="0" width="235" height="36" rx="18" fill="#064E3B" stroke="#10B981" stroke-width="1.5"/>
    <circle cx="22" cy="18" r="7" fill="#10B981"/>
    <text x="38" y="23" fill="#ECFDF5" font-size="13" font-weight="700" font-family="system-ui, -apple-system, sans-serif">BORESTE (BE) • Verde 112,5°</text>

    <rect x="247" y="0" width="248" height="36" rx="18" fill="#7F1D1D" stroke="#EF4444" stroke-width="1.5"/>
    <circle cx="269" cy="18" r="7" fill="#EF4444"/>
    <text x="285" y="23" fill="#FEF2F2" font-size="13" font-weight="700" font-family="system-ui, -apple-system, sans-serif">BOMBORDO (BB) • Verm. 112,5°</text>

    <rect x="507" y="0" width="173" height="36" rx="18" fill="#1E293B" stroke="#94A3B8" stroke-width="1.5"/>
    <circle cx="527" cy="18" r="7" fill="#F8FAFC"/>
    <text x="543" y="23" fill="#F8FAFC" font-size="13" font-weight="700" font-family="system-ui, -apple-system, sans-serif">Mastro / Popa • Br.</text>
  </g>

  <!-- Main 3D Stage -->
  <rect x="40" y="96" width="1520" height="704" rx="18" fill="#0F172A" stroke="#1E293B" stroke-width="2"/>
  {stage_svg}

  <!-- Bottom 4 Legend Cards -->
  {cards_svg}
</svg>'''


def render_svg_to_png(svg_str: str, out_png: Path):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(
            f'<!DOCTYPE html><html><body style="margin:0;padding:0;background:#090D16;overflow:hidden;">{svg_str}</body></html>'
        )
        html_path = tf.name
    try:
        cmd = [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--window-size={W},{H}",
            "--hide-scrollbars",
            f"--screenshot={out_png}",
            f"file://{html_path}",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        os.unlink(html_path)


def box_panel(x: float, y: float, w: float, h: float, title: str, lines: list[str], accent: str = "#38BDF8") -> str:
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#090D16" stroke="{accent}" stroke-width="1.8" opacity="0.92"/>',
        f'<text x="{x+18}" y="{y+28}" fill="{accent}" font-size="15" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{esc(title)}</text>',
    ]
    ly = y + 54
    for ln in lines:
        out.append(
            f'<text x="{x+18}" y="{ly}" fill="#E2E8F0" font-size="13.5" font-weight="500" font-family="system-ui, -apple-system, sans-serif">{esc(ln)}</text>'
        )
        ly += 24
    return "\n".join(out)


def build_all():
    specs = []

    # 018: Part A - Rules 1, 2, 3
    s018 = (
        draw_iso_ship(460, 430, scale=1.35, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108), ("#FFFFFF", "glowWhite", 95, 0, 82)],
                      label="EMBARCAÇÃO EM MOVIMENTO (UNDERWAY)")
        + box_panel(830, 130, 690, 210, "REGRA 2 • RESPONSABILIDADE (PRECAUÇÃO ORDINÁRIA)", [
            "• 2(a): Nada isenta embarcação, proprietário, comandante ou tripulação",
            "  das consequências de negligência no cumprimento das Regras.",
            "• 2(b): Ao interpretar as Regras, considerar TODOS os perigos da navegação",
            "  e limitações das embarcações, podendo DESVIAR-SE das Regras se",
            "  necessário para evitar PERIGO IMEDIATO (immediate danger)."
        ], "#F59E0B")
        + box_panel(830, 365, 690, 210, "REGRA 3 • DEFINIÇÕES ESSENCIAIS DE PROVA", [
            "• Em movimento (Underway): NÃO fundeada, NÃO amarrada a terra, NÃO encalhada.",
            "• Propulsão Mecânica: qualquer embarcação movimentada por máquinas.",
            "• À Vela: navegando à vela, desde que a propulsão mecânica NÃO esteja em uso.",
            "• Engajada na Pesca: redes, linhas, arrasto que restrinjam manobra (NÃO corrico!).",
            "• À Vista (In sight): apenas quando uma pode ser observada VISUALMENTE pela outra."
        ], "#38BDF8")
        + box_panel(830, 595, 690, 180, "COMPRIMENTO, BOCA & WIG (REGRA 3-j & 3-m)", [
            "• Comprimento e Boca: sempre o comprimento TOTAL (LOA) e a MAIOR boca.",
            "• Visibilidade Restrita: nevoeiro, névoa, nevada, aguaceiro, tempestade de areia.",
            "• Embarcação WIG (Wing-In-Ground): efeito solo próximo à superfície."
        ], "#10B981")
    )
    c018 = make_cards([
        ("1. REGRA 1 • APLICAÇÃO", "Águas navegáveis por navios de mar", "#38BDF8", [
            ("1(a)", "Alto-mar e águas conexas", "Todas as embarcações em águas navegáveis"),
            ("1(b)", "Regras especiais locais", "Autoridade p/ portos, rios, lagos e canais"),
            ("1(c)", "Luzes adicionais (navios)", "Guerra, comboio e pesca em frota (não confundir)"),
        ]),
        ("2. REGRA 2 • RESPONSABILIDADE", "Cláusula de Salvaguarda", "#F59E0B", [
            ("2(a)", "Precaução ordinária", "Prática normal de marinheiro continua exigida"),
            ("2(b)", "Desvio obrigatório", "Permitido/exigido apenas em PERIGO IMEDIATO"),
            ("OBS", "Pegadinha de prova", "Não basta conveniência: exige perigo imediato"),
        ]),
        ("3. REGRA 3 • EM MOVIMENTO", "Underway vs Making Way", "#10B981", [
            ("3(i)", "Em movimento (Underway)", "Nem fundeada, nem amarrada, nem encalhada"),
            ("M/W", "Com seguimento", "Deslocando-se na água (acende bordos/alcançado)"),
            ("PES", "Corrico (Trolling)", "NÃO caracteriza embarcação engajada na pesca!"),
        ]),
        ("4. CATEGORIAS ESPECIAIS", "Definições literais da Regra 3", "#A855F7", [
            ("NUC", "Sem Governo — Regra 3(f)", "Circunstância excepcional impede manobra"),
            ("RAM", "Manobra Restrita — 3(g)", "Natureza do serviço restringe manobra"),
            ("CBD", "Calado Restrito — 3(h)", "Relação calado x profundidade/largura disponível"),
        ]),
    ])
    specs.append(("colregs-3d-018-part-a-rules1-3.png", "RIPEAM PARTE A • REGRAS 1, 2 E 3", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Aplicação, Responsabilidade e Definições Gerais", s018, c018))

    # 019: Rules 4, 5, 6 (Lookout & Safe Speed)
    s019 = (
        draw_iso_ship(420, 450, scale=1.3, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108), ("#FFFFFF", "glowWhite", 95, 0, 82)],
                      label="VIGILÂNCIA 360° & VELOCIDADE SEGURA")
        + '<ellipse cx="420" cy="450" rx="280" ry="150" fill="none" stroke="#38BDF8" stroke-width="2" stroke-dasharray="10 6" opacity="0.6"/>'
        + '<ellipse cx="420" cy="450" rx="190" ry="100" fill="none" stroke="#10B981" stroke-width="1.5" stroke-dasharray="6 6" opacity="0.5"/>'
        + box_panel(800, 125, 720, 185, "REGRA 5 • VIGIA (LOOK-OUT)", [
            "• Texto literal: 'Cada embarcação deve manter, permanentemente, uma",
            "  vigilância apropriada, visual e auditiva, bem como através de todos os",
            "  meios disponíveis apropriados às circunstâncias e condições existentes,",
            "  a fim de avaliar plenamente a situação e o risco de abalroamento.'"
        ], "#38BDF8")
        + box_panel(800, 330, 720, 225, "REGRA 6(a) • VELOCIDADE SEGURA — TODAS AS EMBARCAÇÕES", [
            "1. Estado da visibilidade;  2. Densidade de tráfego (pesqueiros/outros);",
            "3. Manobrabilidade (distância de parada e curva de giro);",
            "4. À noite: luzes de fundo (terra ou reflexão das próprias luzes);",
            "5. Vento, mar e corrente, e proximidade de perigos à navegação;",
            "6. Calado em relação à profundidade disponível."
        ], "#10B981")
        + box_panel(800, 575, 720, 200, "REGRA 6(b) • FATORES ADICIONAIS COM RADAR OPERACIONAL", [
            "1. Características, eficiência e limitações do equipamento radar;",
            "2. Restrições impostas pela escala de distância do radar em uso;",
            "3. Efeito do estado do mar, clima e interferências na detecção;",
            "4. Possibilidade de embarcações pequenas/gelo NÃO serem detectadas;",
            "5. Número, posição e movimento de embarcações; 6. Visibilidade exata."
        ], "#F59E0B")
    )
    c019 = make_cards([
        ("1. REGRA 4 • APLICAÇÃO", "Seção I da Parte B", "#38BDF8", [
            ("R.4", "Todas as visibilidades", "Regras 4 a 10 valem de dia, noite e nevoeiro"),
            ("OBJ", "Continuidade", "Não dependem de estar 'à vista uma da outra'"),
            ("OBS", "Base legal", "Alinham vigia, velocidade, risco, canal e TSS"),
        ]),
        ("2. REGRA 5 • VIGIA", "Visual + Auditiva + Meios", "#10B981", [
            ("VIS", "Vigilância visual", "Olho humano contínuo no passadiço/proa"),
            ("AUD", "Vigilância auditiva", "Atenção a apitos, sinos, gongos e VHF"),
            ("RAD", "Todos os meios", "Radar/ARPA/AIS complementam, NUNCA substituem"),
        ]),
        ("3. REGRA 6(a) • 6 FATORES", "Para qualquer embarcação", "#F59E0B", [
            ("1-2", "Visibilidade & Tráfego", "Densidade e concentrações de pesqueiros"),
            ("3-4", "Manobra & Luzes", "Parada/giro + luzes de terra (backscatter)"),
            ("5-6", "Vento/Mar & Calado", "Correnteza, perigos e profundidade sob quilha"),
        ]),
        ("4. REGRA 6(b) • 6 RADAR", "Quando radar está em uso", "#A855F7", [
            ("1-2", "Equipamento & Escala", "Limitações técnicas e escala selecionada"),
            ("3-4", "Clutter & Pequenos alvos", "Mar/chuva ocultam botes, madeira e gelo"),
            ("5-6", "Alvos & Alcance visual", "Avaliação mais exata da distância da terra"),
        ]),
    ])
    specs.append(("colregs-3d-019-rules4-6-lookout-speed.png", "RIPEAM REGRAS 4, 5 E 6 • VIGIA E VELOCIDADE SEGURA", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Seção I: Quaisquer Condições de Visibilidade", s019, c019))

    # 020: Rules 7 & 8 (Risk of Collision & Action to Avoid)
    s020 = (
        draw_iso_ship(380, 520, scale=1.15, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108)], label="NOSSO NAVIO")
        + draw_iso_ship(720, 240, scale=1.0, bow_dir="left", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108)], label="ALVO (MARCAÇÃO CONSTANTE)")
        + '<line x1="420" y1="500" x2="710" y2="250" stroke="#EF4444" stroke-width="3" stroke-dasharray="8 6"/>'
        + '<text x="580" y="365" fill="#EF4444" font-size="15" font-weight="800" font-family="system-ui, sans-serif">MARCAÇÃO CONSTANTE = RISCO DE ABALROAMENTO!</text>'
        + box_panel(860, 125, 660, 300, "REGRA 7 • RISCO DE ABALROAMENTO", [
            "• 7(a): Na DÚVIDA se há risco, considerar que EXISTE.",
            "• 7(b): Radar: plotagem sistemática (ARPA). NUNCA fazer suposições",
            "  com base em informações escassas (especialmente de radar).",
            "• 7(d)(i): Risco EXISTE se a marcação na agulha (bússola) de uma",
            "  embarcação que se aproxima NÃO variar apreciavelmente.",
            "• 7(d)(ii): Mesmo com variação de marcação, pode haver risco com",
            "  navio muito grande, reboque ou a curta distância."
        ], "#EF4444")
        + box_panel(860, 445, 660, 325, "REGRA 8 • MANOBRA PARA EVITAR ABALROAMENTO", [
            "• 8(a): Positiva, com ampla antecedência, conforme boa marinharia.",
            "• 8(b): Alteração de rumo/velocidade suficientemente GRANDE para ser",
            "  prontamente percebida visualmente ou pelo radar (evitar pequenas",
            "  alterações sucessivas!).",
            "• 8(c): Só alteração de RUMO pode ser a manobra mais eficaz se houver",
            "  espaço livre suficiente.",
            "• 8(e): Se necessário: reduzir velocidade, parar máquinas ou dar atrás.",
            "• 8(f): 'Não impedir a passagem': tomar ação antecipada e seguir regras."
        ], "#10B981")
    )
    c020 = make_cards([
        ("1. REGRA 7(a) & 7(c)", "Princípio da Prudência", "#EF4444", [
            ("7(a)", "Em caso de dúvida", "Assumir que o risco de abalroamento EXISTE"),
            ("7(c)", "Informações escassas", "Proibido fazer suposições por dados radar pobres"),
            ("CBDR", "Constant Bearing", "Marcação constante + distância diminuindo"),
        ]),
        ("2. REGRA 7(d)(ii)", "Exceção à Variação", "#F59E0B", [
            ("GRAN", "Navios muito grandes", "Marcação pode variar e ainda haver colisão"),
            ("REB", "Reboques longos", "Dimensão do conjunto exige margem extra"),
            ("CURT", "Curta distância", "Qualquer aproximação curta mantém o risco"),
        ]),
        ("3. REGRA 8(a)-(c)", "Manobra Eficaz", "#10B981", [
            ("8(a)", "Antecedência & Positiva", "Clara e de acordo com a boa prática marinha"),
            ("8(b)", "Ampla (Substantial)", "Evitar guinadas sucessivas pequenas!"),
            ("8(c)", "Apenas rumo", "Mais eficaz se houver amplo espaço de manobra"),
        ]),
        ("4. REGRA 8(d)-(f)", "Distância Segura & Não Impedir", "#38BDF8", [
            ("8(d)", "Passar a distância segura", "Verificar eficácia até estar safa e livre"),
            ("8(e)", "Ganhar tempo", "Reduzir velocidade, parar ou dar máquinas a ré"),
            ("8(f)", "Não impedir (Not impede)", "Não exime de cumprir as Regras ao haver risco"),
        ]),
    ])
    specs.append(("colregs-3d-020-rules7-8-risk-action.png", "RIPEAM REGRAS 7 E 8 • RISCO E MANOBRA EVASIVA", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Marcação Constante, Plotagem e Ação Ampla", s020, c020))

    # 021: Rule 9 (Narrow Channels)
    s021 = (
        '<polygon points="80,220 900,150 900,660 80,730" fill="#0B192C" stroke="#334155" stroke-width="2"/>'
        '<line x1="80" y1="475" x2="900" y2="405" stroke="#475569" stroke-width="2" stroke-dasharray="14 10"/>'
        '<text x="490" y="195" fill="#EF4444" font-size="14" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">BORDA DE BOMBORDO (LADO OPOSTO)</text>'
        '<text x="490" y="685" fill="#10B981" font-size="14" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">BORDA DE BORESTE (MANTER-SE À DIREITA DO CANAL)</text>'
        + draw_iso_ship(340, 520, scale=1.05, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108)], label="ALCANÇADO (– • – •)")
        + draw_iso_ship(630, 490, scale=1.05, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108)], label="ALCANÇADOR (– – • BE / – – •• BB)")
        + box_panel(930, 125, 590, 315, "REGRA 9 • CANAIS ESTREITOS E VIAS DE ACESSO", [
            "• 9(a): Manter-se tão próximo quanto possível do limite exterior à",
            "  sua BORESTE (BE), sempre que seguro e praticável.",
            "• 9(b): Embarcação < 20 m ou à VELA NÃO deve impedir a passagem",
            "  de navio que só possa navegar com segurança dentro do canal.",
            "• 9(c): Embarcação engajada na PESCA NÃO deve impedir a passagem.",
            "• 9(d): NÃO CRUZAR o canal se impedir navio restrito ao canal.",
            "  (Em dúvida, o navio no canal soa 5+ apitos curtos • • • • •).",
            "• 9(g): Evitar FUNDEAR em canal estreito sempre que possível."
        ], "#10B981")
        + box_panel(930, 460, 590, 315, "REGRA 9(e)-(f) & 34(c),(e) • SINAIS SONOROS", [
            "• Quando ultrapassagem exige manobra do alcançado (9-e):",
            "  - Alcançador propõe por BE: 2 longos + 1 curto (– – •)",
            "  - Alcançador propõe por BB: 2 longos + 2 curtos (– – • •)",
            "  - Alcançado concorda: 1 longo, 1 curto, 1 longo, 1 curto (– • – •)",
            "  - Dúvida sobre segurança: no mínimo 5 curtos (• • • • •)",
            "• 9(f) + 34(e) Curva sem visibilidade (obstáculo):",
            "  - Aproximação: 1 apito longo (–); resposta do outro lado: 1 longo (–)."
        ], "#FACC15")
    )
    c021 = make_cards([
        ("1. REGRA 9(a) • BORESTE", "Regra de circulação no canal", "#10B981", [
            ("9(a)", "Manter borda de BE", "Tão próximo quanto seguro e praticável"),
            ("9(g)", "Proibido fundear", "Evitar fundeio em canal estreito"),
            ("CUR", "Curva cega — 9(f)", "1 longo (–); quem ouve responde 1 longo (–)"),
        ]),
        ("2. REGRA 9(b)-(d)", "Quem não pode impedir", "#EF4444", [
            ("9(b)", "< 20m e À Vela", "Não impedem navio restrito ao canal"),
            ("9(c)", "Engajada na Pesca", "Não impede nenhuma embarcação no canal"),
            ("9(d)", "Cruzar o canal", "Proibido se impedir navio restrito ao canal"),
        ]),
        ("3. REGRA 9(e) + 34(c)", "Ultrapassagem com acordo", "#F59E0B", [
            ("BE", "2 Longos + 1 Curto", "Proposta de ultrapassar por Boreste (– – •)"),
            ("BB", "2 Longos + 2 Curtos", "Proposta de ultrapassar por Bombordo (– – • •)"),
            ("OK", "Charlie (– • – •)", "Concordância do navio alcançado"),
        ]),
        ("4. REGRA 9(e)(ii)", "Pegadinha Clássica", "#38BDF8", [
            ("13", "Regra 13 continua!", "Alcançador NÃO fica isento da Regra 13"),
            ("34(d)", "5+ curtos e rápidos", "Dúvida do alcançado sobre segurança"),
            ("OBS", "Ultrapassagem livre", "Sem precisar manobra do alcançado: sem apito"),
        ]),
    ])
    specs.append(("colregs-3d-021-rule9-narrow-channels.png", "RIPEAM REGRA 9 • CANAIS ESTREITOS", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Navegação em Canais Estreitos e Sinais da Regra 34", s021, c021))

    # 022: Rule 10 (TSS - Traffic Separation Schemes)
    s022 = (
        '<polygon points="80,170 920,170 920,330 80,330" fill="#0B2438" stroke="#38BDF8" stroke-width="1.5"/>'
        '<polygon points="80,330 920,330 920,420 80,420" fill="#450A0A" stroke="#EF4444" stroke-width="2" stroke-dasharray="8 6"/>'
        '<polygon points="80,420 920,420 920,580 80,580" fill="#0B2438" stroke="#38BDF8" stroke-width="1.5"/>'
        '<polygon points="80,580 920,580 920,730 80,730" fill="#064E3B" opacity="0.35" stroke="#10B981" stroke-width="1.5"/>'
        '<text x="500" y="200" fill="#38BDF8" font-size="14" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">FAIXA DE TRÁFEGO (SENTIDO OESTE ◄◄◄)</text>'
        '<text x="500" y="380" fill="#FCA5A5" font-size="15" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">ZONA DE SEPARAÇÃO DE TRÁFEGO (PROIBIDO ENTRAR)</text>'
        '<text x="500" y="450" fill="#38BDF8" font-size="14" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">FAIXA DE TRÁFEGO (SENTIDO LESTE ►►►)</text>'
        '<text x="500" y="695" fill="#6EE7B7" font-size="14" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">ZONA DE TRÁFEGO COSTEIRO (INSHORE TRAFFIC ZONE)</text>'
        + draw_iso_ship(310, 505, scale=0.95, bow_dir="right", masts=2, label="NAVEGAÇÃO NA FAIXA")
        + draw_iso_ship(670, 255, scale=0.95, bow_dir="left", masts=2, label="NAVEGAÇÃO NA FAIXA")
        + box_panel(950, 125, 570, 320, "REGRA 10 • ESQUEMAS DE SEPARAÇÃO DE TRÁFEGO (TSS)", [
            "• 10(a): NÃO isenta nenhuma embarcação de outra Regra.",
            "• 10(b): Seguir a faixa no sentido geral; manter-se safo da linha/zona",
            "  de separação; entrar/sair nos extremos ou com o MENOR ÂNGULO possível.",
            "• 10(c): Evitar cruzar faixas! Se precisar cruzar, fazer com o",
            "  APROAMENTO o mais PERPENDICULAR (90°) possível à direção geral!",
            "• 10(d): Zona de Tráfego Costeiro: só quem NÃO pode usar com segurança",
            "  a faixa, ou embarcações < 20m, à vela, pesca, ou demandando porto/piloto."
        ], "#38BDF8")
        + box_panel(950, 465, 570, 310, "REGRAS 10(e)-(l) • EXCEÇÕES E RESTRIÇÕES", [
            "• 10(e): Não entrar na zona de separação (salvo emergência, pesca dentro",
            "  da zona ou cruzamento permitido).",
            "• 10(g): Evitar fundear no TSS ou perto de suas extremidades.",
            "• 10(i): Embarcação engajada na pesca NÃO deve impedir passagem.",
            "• 10(j): Embarcação < 20 m ou à vela NÃO deve impedir navio a motor.",
            "• 10(k)/(l): RAM em manutenção de auxílios/cabos submarinos é isenta",
            "  na medida necessária à operação."
        ], "#FACC15")
    )
    c022 = make_cards([
        ("1. REGRA 10(c) • CRUZAR TSS", "Pegadinha nº 1 de Prova", "#38BDF8", [
            ("90°", "Aproamento (Heading)", "Perpendicular no APROAMENTO, não no rumo no fundo!"),
            ("OBS", "Com correnteza", "Proa aponta a 90° mesmo com abatimento"),
            ("ENT", "Entrar/sair lateralmente", "Com o MENOR ângulo possível ao fluxo"),
        ]),
        ("2. REGRA 10(d) • ZONA COSTEIRA", "Inshore Traffic Zone", "#10B981", [
            ("USO", "Quem pode usar", "< 20m, vela, pesca, demanda porto/piloto/plataforma"),
            ("TRÂ", "Trânsito direto", "Navio em trânsito deve usar a faixa do TSS"),
            ("EMG", "Perigo imediato", "Permitido usar para evitar perigo imediato"),
        ]),
        ("3. REGRA 10(i) & (j)", "Não impedir passagem", "#EF4444", [
            ("10(i)", "Engajada na pesca", "Não pode impedir NENHUMA embarcação na faixa"),
            ("10(j)", "< 20m ou à Vela", "Não pode impedir navio de propulsão mecânica"),
            ("10(a)", "Sem isenção geral", "Regras de manobra da Parte B continuam valendo"),
        ]),
        ("4. REGRA 10(k) & (l)", "Isenções para RAM", "#F59E0B", [
            ("10(k)", "Auxílios à navegação", "RAM mantendo bóias/balizamento é isenta"),
            ("10(l)", "Cabos submarinos", "RAM lançando/reparando cabos é isenta"),
            ("10(g)", "Fundeio", "Evitar fundear dentro ou nos extremos do TSS"),
        ]),
    ])
    specs.append(("colregs-3d-022-rule10-tss.png", "RIPEAM REGRA 10 • ESQUEMAS DE SEPARAÇÃO DE TRÁFEGO", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Faixas, Cruzamento a 90° e Zona Costeira", s022, c022))

    # 023: Rules 11 & 12 (Sailing Vessels)
    s023 = (
        '<line x1="480" y1="130" x2="480" y2="270" stroke="#38BDF8" stroke-width="4"/>'
        '<polygon points="480,285 468,260 492,260" fill="#38BDF8"/>'
        '<text x="480" y="118" fill="#38BDF8" font-size="16" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">DIREÇÃO DO VENTO ▼</text>'
        + draw_iso_ship(270, 480, scale=1.0, bow_dir="right", masts=1, label="AMURA A BOMBORDO (OBRIGADO)")
        + draw_iso_ship(670, 480, scale=1.0, bow_dir="left", masts=1, label="AMURA A BORESTE (PREFERENCIAL)")
        + box_panel(920, 125, 600, 210, "REGRA 11 & 12(b) • DEFINIÇÕES DE VENTO", [
            "• Regra 11: Aplica-se a embarcações À VISTA uma da outra.",
            "• Regra 12(b) BARLAVENTO (Windward): é o bordo OPOSTO ao lado",
            "  em que está caçada a vela grande (mainsail) — ou nos navios de",
            "  pano redondo, o lado oposto à maior vela latina."
        ], "#38BDF8")
        + box_panel(920, 355, 600, 415, "REGRA 12(a) • TRÊS CASOS DE EMBARCAÇÕES À VELA", [
            "• (i) VENTO EM BORDOS DIFERENTES:",
            "  A que recebe o vento por BOMBORDO (amura a BB) manobra!",
            "• (ii) VENTO PELO MESMO BORDO:",
            "  A embarcação a BARLAVENTO (windward) manobra para a de",
            "  SOTAVENTO (leeward)!",
            "• (iii) DÚVIDA:",
            "  Se recebe vento por BB e vê outra a barlavento sem certeza",
            "  do bordo do vento da outra -> MANOBRA!"
        ], "#10B981")
    )
    c023 = make_cards([
        ("1. REGRA 12(a)(i)", "Bordos Diferentes", "#EF4444", [
            ("BB", "Vento por Bombordo", "Veleiro com amura a BB é o OBRIGADO"),
            ("BE", "Vento por Boreste", "Veleiro com amura a BE é o PREFERENCIAL"),
            ("EX", "Vela grande a BE", "Significa que o vento entra por Bombordo!"),
        ]),
        ("2. REGRA 12(a)(ii)", "Mesmo Bordo", "#10B981", [
            ("BAR", "Barlavento (Windward)", "Recebe o vento primeiro -> É O OBRIGADO"),
            ("SOT", "Sotavento (Leeward)", "Está abrigado do vento -> PREFERENCIAL"),
            ("MEM", "Macete", "'Quem está no vento, dá o vento (manobra)'"),
        ]),
        ("3. REGRA 12(a)(iii)", "Regra da Dúvida", "#F59E0B", [
            ("DÚV", "Amura a BB vê barlavento", "Não tem certeza da amura da outra -> MANOBRA"),
            ("12b", "Lado de barlavento", "Oposto ao bordo da vela grande (mainsail)"),
            ("13", "Ultrapassagem (R.13)", "Veleiro alcançando outro sempre manobra!"),
        ]),
        ("4. REGRA 11 • ESCOPO", "Seção II (À Vista)", "#A855F7", [
            ("VIS", "Visibilidade visual", "Seção II só vale quando à vista uma da outra"),
            ("MOT", "Vela + Motor", "Com motor em uso = Propulsão Mecânica (R.18)!"),
            ("MAR", "Cone vértice p/ baixo", "Marca diurna de veleiro usando motor (R.25e)"),
        ]),
    ])
    specs.append(("colregs-3d-023-rules11-12-sailing.png", "RIPEAM REGRAS 11 E 12 • EMBARCAÇÕES À VELA", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Amuras Diferentes, Mesmo Bordo e Barlavento", s023, c023))

    # 024: Rule 19 (Restricted Visibility)
    s024 = (
        '<circle cx="470" cy="450" r="260" fill="#07121E" stroke="#10B981" stroke-width="2" opacity="0.85"/>'
        '<circle cx="470" cy="450" r="175" fill="none" stroke="#10B981" stroke-width="1" stroke-dasharray="6 6" opacity="0.6"/>'
        '<circle cx="470" cy="450" r="85" fill="none" stroke="#10B981" stroke-width="1" opacity="0.6"/>'
        '<line x1="210" y1="450" x2="730" y2="450" stroke="#475569" stroke-width="1.5"/>'
        '<line x1="470" y1="190" x2="470" y2="710" stroke="#475569" stroke-width="1.5"/>'
        '<text x="470" y="175" fill="#EF4444" font-size="14" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">A VANTE DO TRAVÉS: EVITAR GUINAR PARA BOMBORDO (BB)</text>'
        '<text x="470" y="735" fill="#FACC15" font-size="14" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">NO TRAVÉS OU A RÉ: EVITAR GUINAR EM DIREÇÃO AO ALVO</text>'
        + draw_iso_ship(470, 450, scale=0.85, bow_dir="right", masts=1, label="NOSSO NAVIO (RADAR)")
        + box_panel(880, 125, 640, 210, "REGRA 19(a)-(c) • VISIBILIDADE RESTRITA (SEM PREFERÊNCIA!)", [
            "• 19(a): Aplica-se a embarcações NÃO À VISTA uma da outra.",
            "• 19(b): VELOCIDADE SEGURA adaptada às condições; propulsão mecânica",
            "  deve manter MÁQUINAS PRONTAS PARA MANOBRA IMEDIATA.",
            "• NÃO existe embarcação preferencial (Stand-on) na Regra 19:",
            "  AMBAS têm dever igual de evitar situação de grande proximidade!"
        ], "#38BDF8")
        + box_panel(880, 355, 640, 215, "REGRA 19(d) • DETECÇÃO APENAS PELO RADAR", [
            "• Determinar se há aproximação excessiva/risco; manobrar com ANTECEDÊNCIA.",
            "• Ao alterar o rumo, EVITAR tanto quanto possível:",
            "  (i) Guinar para BOMBORDO (BB) para alvo A VANTE DO TRAVÉS",
            "      (exceto se o alvo estiver sendo alcançado!);",
            "  (ii) Guinar EM DIREÇÃO a alvo NO TRAVÉS ou A RÉ DO TRAVÉS."
        ], "#EF4444")
        + box_panel(880, 585, 640, 190, "REGRA 19(e) • AO OUVIR APITO DE NEVOEIRO A VANTE DO TRAVÉS", [
            "• Salvo certeza de ausência de risco, REDUZIR A VELOCIDADE ao mínimo",
            "  necessário para manter o governo (steerageway).",
            "• Se necessário, TIRAR TODO O SEGUIMENTO (take all way off) e navegar",
            "  com extrema cautela até cessar o perigo de abalroamento."
        ], "#FACC15")
    )
    c024 = make_cards([
        ("1. REGRA 19(a)-(b)", "Princípio Fundamental", "#38BDF8", [
            ("N/V", "NÃO à vista", "Assim que avistar visualmente, vale Seção II"),
            ("MAQ", "Máquinas prontas", "Prontas para manobra imediata em propulsão"),
            ("IGU", "Sem preferencial", "Todas são obrigadas a evitar proximidade"),
        ]),
        ("2. REGRA 19(d)(i)", "Alvo a Vante do Través", "#EF4444", [
            ("PRO", "Evitar guinar p/ BB", "Regra geral para alvo a vante do través"),
            ("EXC", "Exceção expressa", "Exceto se o alvo estiver sendo ALCANÇADO"),
            ("REC", "Preferência", "Guinar para Boreste (BE) e/ou reduzir"),
        ]),
        ("3. REGRA 19(d)(ii)", "No Través ou a Ré", "#F59E0B", [
            ("PRO", "Não guinar EM DIREÇÃO", "Se alvo está a BE, evitar guinar p/ BE"),
            ("BB", "Se alvo está a BB", "Evitar guinar para BB em direção a ele"),
            ("OBJ", "Afastar-se", "Abrir distância do rumo do alvo"),
        ]),
        ("4. REGRA 19(e)", "Sinal Sonoro a Vante", "#10B981", [
            ("MIN", "Mínimo de governo", "Reduzir velocidade ao mínimo p/ governar"),
            ("PAR", "Tirar todo seguimento", "Se necessário, parar a embarcação"),
            ("EXC", "Certeza sem risco", "Só dispensa se provado que não há risco"),
        ]),
    ])
    specs.append(("colregs-3d-024-rule19-restricted-vis.png", "RIPEAM REGRA 19 • VISIBILIDADE RESTRITA", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Radar, Máquinas Prontas e Ouvir Apito a Vante", s024, c024))

    # 025: Rules 20 & 21 (Light Sectors & Definitions)
    s025 = (
        '<path d="M 480 420 L 210 150 A 380 380 0 0 1 750 150 Z" fill="#F8FAFC" opacity="0.12" stroke="#F8FAFC" stroke-width="2"/>'
        '<path d="M 480 420 L 750 150 A 380 380 0 0 1 750 610 Z" fill="#10B981" opacity="0.22" stroke="#10B981" stroke-width="2.5"/>'
        '<path d="M 480 420 L 210 610 A 380 380 0 0 1 210 150 Z" fill="#EF4444" opacity="0.22" stroke="#EF4444" stroke-width="2.5"/>'
        '<path d="M 480 420 L 750 610 A 380 380 0 0 1 210 610 Z" fill="#FACC15" opacity="0.14" stroke="#FACC15" stroke-width="2"/>'
        '<text x="480" y="135" fill="#F8FAFC" font-size="16" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">LUZ DE MASTRO • BRANCA 225° (112,5° BE + 112,5° BB)</text>'
        '<text x="790" y="400" fill="#10B981" font-size="16" font-weight="900" font-family="system-ui, sans-serif">BORESTE (BE)</text>'
        '<text x="790" y="422" fill="#6EE7B7" font-size="14" font-weight="700" font-family="system-ui, sans-serif">VERDE 112,5°</text>'
        '<text x="170" y="400" fill="#EF4444" font-size="16" font-weight="900" font-family="system-ui, sans-serif" text-anchor="end">BOMBORDO (BB)</text>'
        '<text x="170" y="422" fill="#FCA5A5" font-size="14" font-weight="700" font-family="system-ui, sans-serif" text-anchor="end">VERMELHA 112,5°</text>'
        '<text x="480" y="725" fill="#FDE047" font-size="15" font-weight="900" font-family="system-ui, sans-serif" text-anchor="middle">ALCANÇADO (Branca 135°) • REBOQUE (Amarela 135° sobre Alcançado)</text>'
        + draw_iso_ship(480, 420, scale=1.0, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108), ("#FACC15", "glowYellow", -120, 0, 32)],
                      label="ARCOS HORIZONTAIS (REGRA 21)")
        + box_panel(970, 125, 550, 260, "REGRA 20 • APLICAÇÃO DE LUZES E MARCAS", [
            "• 20(b) LUZES: Do PÔR ao NASCER DO SOL (e em visibilidade restrita",
            "  ou outras circunstâncias necessárias). Proibido exibir luzes que",
            "  prejudiquem ou sejam confundidas com as prescritas.",
            "• 20(c) MARCAS: Exibidas DURANTE O DIA (nascer ao pôr do sol)."
        ], "#38BDF8")
        + box_panel(970, 405, 550, 365, "REGRA 21 • DEFINIÇÕES E ARCOS EXATOS", [
            "• 21(a) Mastro: BRANCA • 225° (de direito a vante até 22,5° a ré do través).",
            "• 21(b) Bordos: BE VERDE / BB VERMELHA • 112,5° cada (combinada < 20m).",
            "• 21(c) Alcançado: BRANCA na popa • 135° (67,5° p/ cada bordo da popa).",
            "• 21(d) Reboque: AMARELA • 135° (mesmo arco do alcançado).",
            "• 21(e) Circular: 360° ininterrupto no horizonte.",
            "• 21(f) Lampejante: ≥ 120 lampejos por minuto (regulares)."
        ], "#FACC15")
    )
    c025 = make_cards([
        ("1. MASTRO — R.21(a)", "225° = 112,5° + 112,5°", "#475569", [
            ("COR", "Branca contínua", "Sobre o plano longitudinal de simetria"),
            ("ARC", "225 graus", "Da proa até 22,5° (2 quartas) a ré do través"),
            ("REG", "Soma dos bordos", "112,5° (BE) + 112,5° (BB) = 225°"),
        ]),
        ("2. BORDOS — R.21(b)", "BE Verde / BB Vermelha", "#10B981", [
            ("BE", "Boreste = VERDE", "112,5° (proa até 22,5° a ré do través BE)"),
            ("BB", "Bombordo = VERMELHA", "112,5° (proa até 22,5° a ré do través BB)"),
            ("<20m", "Lanterna combinada", "Permitida no plano diametral se < 20 metros"),
        ]),
        ("3. POPA — R.21(c)-(d)", "Alcançado & Reboque (135°)", "#F59E0B", [
            ("ALC", "Alcançado = BRANCA", "135° (67,5° de direito a ré p/ cada bordo)"),
            ("REB", "Reboque = AMARELA", "135° (67,5° de direito a ré p/ cada bordo)"),
            ("360", "Soma total", "225° (Mastro) + 135° (Alcançado) = 360°!"),
        ]),
        ("4. ESPECIAIS — R.21(e)-(f)", "Circular & Lampejante", "#A855F7", [
            ("360°", "Luz Circular", "Visível num arco contínuo de 360°"),
            ("≥120", "Luz Lampejante", "120 ou mais lampejos por minuto (ACV/WIG)"),
            ("R.20", "Horários", "Luzes: pôr ao nascer do sol; Marcas: dia"),
        ]),
    ])
    specs.append(("colregs-3d-025-rules20-21-light-sectors.png", "RIPEAM REGRAS 20 E 21 • SETORES E ARCOS DE LUZES", "RIPEAM-72 (DPC) / IMO COLREG 2018 — 225° Mastro, 112,5° Bordos (BE Verde / BB Vermelho), 135° Popa", s025, c025))

    # 026: Rule 22 (Visibility Ranges of Lights)
    s026 = (
        draw_iso_ship(260, 260, scale=1.1, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108), ("#FFFFFF", "glowWhite", 95, 0, 82)],
                      label="L ≥ 50 m (Mastro 6 MN)")
        + draw_iso_ship(260, 560, scale=0.85, bow_dir="right", masts=1,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108)],
                      label="12 m ≤ L < 50 m (Mastro 5 ou 3 MN)")
        + box_panel(560, 125, 960, 200, "REGRA 22(a) • EMBARCAÇÕES DE COMPRIMENTO ≥ 50 METROS", [
            "• Luz de Mastro: 6 milhas náuticas (MN)       • Luz de Reboque: 3 MN",
            "• Luzes de Bordo (BE Verde / BB Verm.): 3 MN   • Luz Circular (Br/Vm/Vd/Am): 3 MN",
            "• Luz de Alcançado: 3 MN"
        ], "#38BDF8")
        + box_panel(560, 345, 960, 200, "REGRA 22(b) • COMPRIMENTO ≥ 12 m E < 50 METROS", [
            "• Luz de Mastro: 5 MN (EXCETO se L < 20 metros -> 3 MN!)",
            "• Luzes de Bordo: 2 MN                        • Luz de Reboque: 2 MN",
            "• Luz de Alcançado: 2 MN                      • Luz Circular (Br/Vm/Vd/Am): 2 MN"
        ], "#10B981")
        + box_panel(560, 565, 960, 210, "REGRA 22(c) & 22(d) • MENORES QUE 12 m & OBJETOS PARCIALMENTE SUBMERSOS", [
            "• 22(c) L < 12 m: Mastro 2 MN • Bordo 1 MN • Alcançado 2 MN • Reboque 2 MN • Circular 2 MN.",
            "• 22(d) Embarcações ou objetos inconspícuos, parcialmente submersos e rebocados:",
            "  - Luz Circular Branca: 3 milhas náuticas (MN)!"
        ], "#FACC15")
    )
    c026 = make_cards([
        ("1. PORTE L ≥ 50 m", "Regra 22(a) — Alcances", "#38BDF8", [
            ("6 MN", "Luz de Mastro", "Única luz com alcance mínimo de 6 milhas"),
            ("3 MN", "Bordos / Alcançado", "Todas as demais luzes têm alcance de 3 MN"),
            ("3 MN", "Reboque & Circulares", "Branca, Vermelha, Verde ou Amarela: 3 MN"),
        ]),
        ("2. PORTE 12 m ≤ L < 50 m", "Regra 22(b) — Atenção a < 20m", "#10B981", [
            ("5 MN", "Mastro (20m ≤ L < 50m)", "Cai para 3 MN se comprimento < 20 metros!"),
            ("2 MN", "Bordos / Alcançado", "Todas as demais caem para 2 MN"),
            ("PEG", "Pegadinha 12–20m", "Mastro = 3 MN (não 5 MN) abaixo de 20m"),
        ]),
        ("3. PORTE L < 12 m", "Regra 22(c) — Pequeno porte", "#F59E0B", [
            ("2 MN", "Mastro / Alcançado / Circ.", "Alcançado e Circular permanecem em 2 MN"),
            ("1 MN", "Luzes de Bordo", "Única luz de 1 MN em toda a tabela!"),
            ("2 MN", "Reboque", "Mesmo em L < 12 m, reboque é 2 MN"),
        ]),
        ("4. OBJETOS SUBMERSOS", "Regra 22(d) — Inconspícuos", "#EF4444", [
            ("3 MN", "Luz Circular Branca", "Para objetos parcialmente submersos rebocados"),
            ("R.24", "Ligação com R.24(g)", "Boca < 25m: 1 vante/1 ré; ≥ 25m: +2 bordos"),
            ("MEM", "Resumo Mastro", "6 MN (≥50m) | 5 MN (20-50m) | 3 MN (12-20m) | 2 MN (<12m)"),
        ]),
    ])
    specs.append(("colregs-3d-026-rule22-visibility-ranges.png", "RIPEAM REGRA 22 • VISIBILIDADE DAS LUZES (MILHAS)", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Tabela Completa de Alcances Mínimos por Porte", s026, c026))

    # 027: Rule 23 (Power-driven Vessels Underway)
    s027 = (
        draw_iso_ship(310, 270, scale=1.0, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108), ("#FFFFFF", "glowWhite", 95, 0, 82)],
                      label="L ≥ 50 m: 2 MASTROS (RÉ MAIS ALTO)")
        + draw_iso_ship(310, 560, scale=0.85, bow_dir="right", masts=1,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108), ("#FACC15", "glowYellow", -40, 0, 90)],
                      label="< 50 m (1 MASTRO) / ACV (+ AMAR. LAMP.)")
        + box_panel(620, 125, 900, 210, "REGRA 23(a) • PROPULSÃO MECÂNICA EM MOVIMENTO", [
            "• (i) Uma luz de mastro a vante; (ii) Uma SEGUNDA luz de mastro a ré e MAIS ALTA",
            "  que a de vante (OBRIGATÓRIA se L ≥ 50 m; OPCIONAL se L < 50 m);",
            "• (iii) Luzes de bordo (BE Verde / BB Vermelha) e (iv) Luz de alcançado.",
            "• Nota: só acende as luzes quando em movimento (com seguimento para bordos? Não!",
            "  Propulsão mecânica em movimento mantém bordos e mastro mesmo parada sem seguimento!)."
        ], "#38BDF8")
        + box_panel(620, 355, 900, 195, "REGRA 23(b)-(c) • COLCHÃO DE AR (ACV) & WIG CRAFT", [
            "• 23(b) Colchão de Ar (Hovercraft) em modo sem deslocamento:",
            "  Luzes normais + uma luz circular AMARELA LAMPEJANTE (flashing yellow).",
            "• 23(c) Embarcação WIG (ao decolar, pousar e voar junto à superfície):",
            "  Luzes normais + luz circular VERMELHA LAMPEJANTE DE ALTA INTENSIDADE."
        ], "#FACC15")
        + box_panel(620, 570, 900, 205, "REGRA 23(d) • EMBARCAÇÕES DE MENOR PORTE (< 12 m e < 7 m)", [
            "• 23(d)(i) L < 12 m: pode exibir 1 luz circular BRANCA (360°) + luzes de bordo.",
            "• 23(d)(ii) L < 7 m e velocidade máxima ≤ 7 nós: pode exibir apenas 1 luz circular",
            "  BRANCA (e, se praticável, também luzes de bordo).",
            "• 23(d)(iii) L < 12 m: a luz de mastro ou circular branca pode ficar fora da linha de centro."
        ], "#10B981")
    )
    c027 = make_cards([
        ("1. REGRA 23(a) • PORTES", "1 ou 2 Luzes de Mastro", "#38BDF8", [
            ("≥50m", "2 Luzes de Mastro", "Obrigatório; mastro de ré sempre MAIS ALTO"),
            ("<50m", "1 Luz de Mastro", "2ª luz de mastro é facultativa abaixo de 50m"),
            ("PAR", "Parada em movimento", "NÃO apaga bordos/mastro se apenas parada!"),
        ]),
        ("2. REGRA 23(b) • ACV", "Air-Cushion Vehicle", "#F59E0B", [
            ("AMAR", "Amarela Lampejante", "Circular 360° (≥ 120 lampejos/min)"),
            ("MODO", "Sem deslocamento", "Quando operando sobre colchão de ar"),
            ("OBS", "Soma às normais", "Mantém mastro, bordos e alcançado"),
        ]),
        ("3. REGRA 23(c) • WIG", "Wing-In-Ground Craft", "#EF4444", [
            ("VERM", "Vermelha Lampejante", "Alta intensidade circular 360°"),
            ("FASE", "Decolagem/Pouso/Voo", "Junto à superfície da água"),
            ("R.18", "Prioridade inversa", "Deve manter-se bem safa de todas (R.18-f)"),
        ]),
        ("4. REGRA 23(d) • < 12 m / < 7 m", "Simplificações", "#10B981", [
            ("<12m", "Circular Branca + Bordos", "Dispensa mastro 225° + alcançado 135°"),
            ("<7m", "≤ 7 nós: só 1 Branca 360°", "Bordos apenas 'se praticável'"),
            ("SIM", "Fora da linha de centro", "Mastro/circular < 12m pode ser deslocada"),
        ]),
    ])
    specs.append(("colregs-3d-027-rule23-power-driven.png", "RIPEAM REGRA 23 • PROPULSÃO MECÂNICA EM MOVIMENTO", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Navios ≥50m, <50m, <12m, <7m, ACV e WIG", s027, c027))

    # 028: Rule 24 (Towing and Pushing)
    s028 = (
        draw_iso_ship(270, 310, scale=0.95, bow_dir="right", masts=1,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 114), ("#FFFFFF", "glowWhite", -40, 0, 96), ("#FFFFFF", "glowWhite", -40, 0, 78), ("#FACC15", "glowYellow", -125, 0, 36), ("#FFFFFF", "glowWhite", -125, 0, 22)],
                      shapes=[("diamond", -40, 0, 130)],
                      label="REBOCADOR (> 200 m: 3 MASTROS + LOSANGO)")
        + '<line x1="395" y1="325" x2="545" y2="365" stroke="#FACC15" stroke-width="3" stroke-dasharray="6 4"/>'
        + draw_iso_ship(660, 410, scale=0.8, bow_dir="right", masts=0,
                      shapes=[("diamond", 0, 0, 62)],
                      label="REBOCADO (> 200 m: LOSANGO + BORDOS/ALC.)")
        + box_panel(890, 125, 630, 225, "REGRA 24(a) • REBOCANDO PELA POPA", [
            "• Comprimento do reboque (popa do rebocador à popa do rebocado):",
            "  - ≤ 200 metros: 2 luzes de mastro em linha vertical.",
            "  - > 200 metros: 3 luzes de mastro em linha vertical + 1 LOSANGO de dia!",
            "• Luzes de bordo + Luz de alcançado + LUZ AMARELA DE REBOQUE (135°)",
            "  em linha vertical ACIMA da luz de alcançado (Yellow over White!)."
        ], "#FACC15")
        + box_panel(890, 370, 630, 195, "REGRA 24(b)-(c) • EMPURRA E REBOQUE A CONTRABORDO", [
            "• 24(b) Unidade composta rígida (empurrador + barcaça rígidos): exibe",
            "  luzes normais de propulsão mecânica (Regra 23).",
            "• 24(c) Empurrando a vante (não rígido) ou a contrabordo: 2 luzes de",
            "  mastro + bordos + alcançado (SEM luz amarela de reboque!)."
        ], "#38BDF8")
        + box_panel(890, 585, 630, 190, "REGRA 24(e)-(g) • REBOCADO & OBJETO PARCIALMENTE SUBMERSO", [
            "• 24(e) Rebocado: bordos + alcançado (+ losango se reboque > 200 m).",
            "• 24(g) Objeto inconspícuo parcialmente submerso:",
            "  - Boca < 25m: 1 luz circular branca a vante e 1 a ré (ou só ré se ≤ 25m).",
            "  - Boca ≥ 25m: + 2 circulares brancas nas extremidades da boca; L > 100m: +1.",
            "  - De dia: 1 losango a ré (+ 1 losango a vante se > 200m)."
        ], "#10B981")
    )
    c028 = make_cards([
        ("1. REGRA 24(a) • > 200 m", "Medido da POPA à POPA", "#F59E0B", [
            ("≤200", "2 Luzes de Mastro", "Sem marca diurna obrigatória"),
            (">200", "3 Luzes de Mastro", "+ 1 Losango preto no rebocador E no rebocado"),
            ("Y/W", "Amarela sobre Branca", "Luz amarela de reboque ACIMA do alcançado"),
        ]),
        ("2. REGRA 24(b)-(c)", "Empurra (Pushing)", "#38BDF8", [
            ("RÍG", "Unidade composta rígida", "Luzes normais da Regra 23 (1 mastro se <50m)"),
            ("EMP", "Empurra não-rígida", "2 luzes de mastro; SEM luz amarela de reboque"),
            ("C/B", "A contrabordo", "2 mastros + bordos + alcançado (sem amarela)"),
        ]),
        ("3. REGRA 24(d)-(f)", "Navio > 50m & Grupo", "#10B981", [
            ("50m", "Rebocador ≥ 50 m", "As 2 ou 3 luzes podem ir no mastro de vante ou ré"),
            ("GRP", "Vários a contrabordo", "Iluminados como se fossem uma só embarcação"),
            ("IMP", "Incapaz de exibir (24-h)", "Iluminar o cabo de reboque com holofote"),
        ]),
        ("4. REGRA 24(g) • DRACONE", "Objeto Submerso (3 MN)", "#EF4444", [
            ("<25m", "Boca < 25 metros", "1 branca a vante + 1 branca a ré (3 MN)"),
            ("≥25m", "Boca ≥ 25 metros", "+ 2 brancas nos bordos extremos da boca"),
            (">100", "Comprimento > 100m", "+ luzes brancas extras a intervalos ≤ 100m"),
        ]),
    ])
    specs.append(("colregs-3d-028-rule24-towing-pushing.png", "RIPEAM REGRA 24 • REBOQUE E EMPURRA", "RIPEAM-72 (DPC) / IMO COLREG 2018 — 2 vs 3 Mastros (>200m), Amarela sobre Alcançado e Empurra", s028, c028))

    # 029: Rules 25 & 26 (Sailing & Fishing)
    s029 = (
        draw_iso_ship(270, 270, scale=0.95, bow_dir="right", masts=1,
                      lights=[("#EF4444", "glowRed", -40, 0, 110), ("#10B981", "glowGreen", -40, 0, 90)],
                      shapes=[("cone_down", 20, 0, 75)],
                      label="VELEIRO (R.25) • MOTOR+VELA: CONE P/ BAIXO")
        + draw_iso_ship(270, 560, scale=0.95, bow_dir="right", masts=1,
                      lights=[("#10B981", "glowGreen", -40, 0, 110), ("#FFFFFF", "glowWhite", -40, 0, 90)],
                      shapes=[("hourglass", 20, 0, 75)],
                      label="ARRASTO (R.26-b): VERDE/BRANCA + AMPULHETA")
        + box_panel(620, 125, 900, 210, "REGRA 25 • EMBARCAÇÕES À VELA E A REMOS", [
            "• 25(a): Luzes de bordo + Luz de alcançado (L < 20m: podem ser combinadas em",
            "  lanterna TRICOLOR no tope do mastro!).",
            "• 25(c): Além disso, pode exibir no tope 2 circulares verticais: VERMELHA",
            "  sobre VERDE ('Red over Green, sailing machine') — nunca junto com tricolor!",
            "• 25(d) L < 7 m / A remos: lanterna elétrica branca pronta para mostrar.",
            "• 25(e) À vela usando propulsão mecânica: DE DIA exibe 1 CONE VÉRTICE P/ BAIXO."
        ], "#A855F7")
        + box_panel(620, 355, 900, 200, "REGRA 26(b) • PESCA DE ARRASTO (TRAWLING)", [
            "• 26(b)(i): 2 luzes circulares verticais — VERDE sobre BRANCA ('Green over White,",
            "  trawling at night'). De dia: 2 cones unidos pelos vértices (AMPULHETA).",
            "• 26(b)(ii): Luz de mastro a ré e mais alta que a verde (obrigatória se L ≥ 50m).",
            "• 26(b)(iii): Com seguimento na água: + luzes de bordo e alcançado."
        ], "#10B981")
        + box_panel(620, 575, 900, 200, "REGRA 26(c) • OUTRAS PESCAS (EXCETO ARRASTO)", [
            "• 26(c)(i): VERMELHA sobre BRANCA ('Red over White, fishing at night').",
            "  De dia: AMPULHETA (2 cones unidos pelos vértices).",
            "• 26(c)(ii): Aparelho de pesca estendido > 150 m horizontalmente: 1 luz circular",
            "  BRANCA (ou cone com vértice para CIMA de dia) na direção do aparelho!"
        ], "#EF4444")
    )
    c029 = make_cards([
        ("1. VELA — REGRA 25", "Mnemônico & Pegadinhas", "#A855F7", [
            ("R/G", "Red over Green", "Opcional no tope (nunca com lanterna tricolor)"),
            ("TRI", "Tricolor (< 20 m)", "Reúne bordos + alcançado no tope do mastro"),
            ("CON", "Vela + Motor (25-e)", "Dia: cone com vértice p/ BAIXO; Noite: motor!"),
        ]),
        ("2. ARRASTO — R.26(b)", "Green over White", "#10B981", [
            ("G/W", "Verde sobre Branca", "Arrasto de rede pelo fundo ou meia-água"),
            ("50m", "Mastro a ré + alto", "Obrigatório para pesqueiro de arrasto ≥ 50m"),
            ("AMP", "Ampulheta (Dia)", "Dois cones unidos pelos vértices (vertical)"),
        ]),
        ("3. OUTRAS PESCAS — R.26(c)", "Red over White", "#EF4444", [
            ("R/W", "Vermelha sobre Branca", "Qualquer pesca que NÃO seja arrasto"),
            ("150", "Apetrecho > 150 m", "Branca 360° (noite) / Cone vértice p/ CIMA (dia)"),
            ("M/W", "Com seguimento", "Acende bordos e alcançado só com seguimento"),
        ]),
        ("4. ANEXO II • FROTA", "Sinais adicionais (pesca)", "#38BDF8", [
            ("ARR", "Lançando redes", "2 brancas verticais (arrasto)"),
            ("REC", "Recolhendo redes", "Branca sobre vermelha (arrasto)"),
            ("ENC", "Rede presa no fundo", "2 vermelhas verticais (não confundir c/ NUC!)"),
        ]),
    ])
    specs.append(("colregs-3d-029-rules25-26-sailing-fishing.png", "RIPEAM REGRAS 25 E 26 • VELA, REMOS E PESCA", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Tricolor, Red/Green, Green/White (Arrasto) e Red/White", s029, c029))

    # 030: Rules 27(c),(e),(f), 30, 31 (Mineclearance, Anchored, Aground, Seaplane)
    s030 = (
        draw_iso_ship(270, 260, scale=0.95, bow_dir="right", masts=1,
                      lights=[("#10B981", "glowGreen", -40, 0, 114), ("#10B981", "glowGreen", -40, -18, 92), ("#10B981", "glowGreen", -40, 18, 92)],
                      shapes=[("ball", -40, 0, 130), ("ball", -40, -18, 108), ("ball", -40, 18, 108)],
                      label="VARREDURA DE MINAS (R.27-f): 3 VERDES / 3 ESFERAS")
        + draw_iso_ship(270, 560, scale=0.95, bow_dir="right", masts=1,
                      lights=[("#FFFFFF", "glowWhite", 95, 0, 58), ("#FFFFFF", "glowWhite", -115, 0, 34), ("#EF4444", "glowRed", -40, 0, 110), ("#EF4444", "glowRed", -40, 0, 90)],
                      shapes=[("ball", -40, 0, 128), ("ball", -40, 0, 108), ("ball", -40, 0, 88)],
                      label="ENCALHADA (R.30-d): FUNDEIO + 2 VERMELHAS / 3 ESFERAS")
        + box_panel(620, 125, 900, 195, "REGRA 27(c), (e) & (f) • REBOQUE RAM, MERGULHO & VARREDURA", [
            "• 27(c) Rebocando com severa restrição de desvio: luzes de REBOQUE (R.24) + RAM (Vm-Br-Vm).",
            "• 27(e) Mergulho (porte pequeno): se impraticável exibir marcas de RAM, exibe réplica",
            "  rígida da bandeira 'ALFA' (A) do CIS com altura mínima de 1 metro (visível 360°).",
            "• 27(f) Varredura de Minas: 3 luzes VERDES 360° (ou 3 ESFERAS) em cruz no mastro de vante!",
            "  Perigo aproximar-se a menos de 1.000 metros pela popa ou pelos bordos!"
        ], "#10B981")
        + box_panel(620, 340, 900, 210, "REGRA 30(a)-(c) • EMBARCAÇÕES FUNDEADAS", [
            "• 30(a) Fundeada (geral): A VANTE 1 luz circular BRANCA (ou 1 ESFERA de dia); A RÉ",
            "  e mais baixa 1 luz circular BRANCA (dispensável se L < 50 m).",
            "• 30(c) Iluminação de Convés: OBRIGATÓRIA para L ≥ 100 m (facultativa se L < 100 m).",
            "• 30(e) L < 7 m fundeada fora de canal/fundeadouro: dispensada de luzes e esfera."
        ], "#38BDF8")
        + box_panel(620, 570, 900, 205, "REGRA 30(d) & 31 • ENCALHADA & HIDROAVIÃO / WIG", [
            "• 30(d) Encalhada: Luzes de FUNDEIO (30-a/b) + 2 VERMELHAS 360° verticais (NUC).",
            "  De dia: 3 ESFERAS PRETAS em linha vertical! (Não exibe bordos nem mastro!).",
            "• 31 Hidroavião / WIG na água: cumprir Parte C o mais próximo possível das regras."
        ], "#EF4444")
    )
    c030 = make_cards([
        ("1. VARREDURA — R.27(f)", "1.000 metros de perigo", "#10B981", [
            ("3 VD", "3 Verdes em cruz", "1 no tope + 1 em cada lais da verga"),
            ("3 ES", "3 Esferas pretas (dia)", "Mesma disposição em cruz no mastro"),
            ("1KM", "Distância de segurança", "Proibido aproximar-se a < 1.000 metros"),
        ]),
        ("2. MERGULHO — R.27(e)", "Bandeira ALFA rígida", "#38BDF8", [
            ("1m", "Altura mínima ≥ 1 m", "Réplica rígida da bandeira 'A' do CIS"),
            ("360°", "Visível todo horizonte", "Para embarcações pequenas em mergulho"),
            ("NOI", "De noite", "Exibe Vermelha-Branca-Vermelha (RAM)"),
        ]),
        ("3. FUNDEADA — R.30(a)-(c)", "Portes 50 m e 100 m", "#F59E0B", [
            ("<50m", "1 Branca 360° (vante)", "Segunda luz a ré é facultativa abaixo de 50m"),
            ("≥50m", "2 Brancas 360°", "Vante mais alta que a de ré; 1 Esfera de dia"),
            ("≥100", "Luzes de convés", "Obrigatórias se L ≥ 100 metros!"),
        ]),
        ("4. ENCALHADA — R.30(d)", "Fundeio + 2 Vermelhas", "#EF4444", [
            ("NOI", "Fundeio + 2 Vermelhas", "NÃO confundir com NUC (NUC não tem fundeio)"),
            ("DIA", "3 Esferas pretas", "2 Esferas = NUC | 3 Esferas = Encalhada!"),
            ("<12m", "Isenção de L < 12m", "Não é obrigada a exibir 2 vermelhas/3 esferas"),
        ]),
    ])
    specs.append(("colregs-3d-030-rules27-30-31-mines-anchor-aground.png", "RIPEAM REGRAS 27(c/e/f), 30 E 31 • MINAS, FUNDEIO E ENCALHE", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Varredura, Bandeira Alfa, Fundeadas e Encalhadas", s030, c030))

    # 031: Rules 32, 33, 34 (Whistle Definitions, Equipment, Maneuvering Signals)
    s031 = (
        draw_iso_ship(310, 440, scale=1.15, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108)],
                      label="APITO + SINO (≥20m) + GONGO (≥100m)")
        + '<path d="M 300 280 Q 340 240 380 280" fill="none" stroke="#FACC15" stroke-width="4"/>'
        + '<path d="M 285 260 Q 340 205 395 260" fill="none" stroke="#FACC15" stroke-width="3" opacity="0.7"/>'
        + '<path d="M 270 240 Q 340 170 410 240" fill="none" stroke="#FACC15" stroke-width="2" opacity="0.45"/>'
        + box_panel(640, 125, 880, 195, "REGRAS 32 & 33 • DEFINIÇÕES & EQUIPAMENTOS SONOROS", [
            "• R.32: Apito CURTO (•): ~1 segundo  |  Apito LONGO (–): 4 a 6 segundos.",
            "• R.33(a): L ≥ 12 m: APITO  |  L ≥ 20 m: APITO + SINO  |  L ≥ 100 m: APITO + SINO + GONGO.",
            "  (Sino/gongo podem ser substituídos por equipamento eletrônico equivalente).",
            "• R.33(b): L < 12 m: dispensado de 33(a), mas deve ter algum meio de sinal sonoro eficaz."
        ], "#38BDF8")
        + box_panel(640, 340, 880, 210, "REGRA 34(a)-(b) • SINAIS DE MANOBRA (À VISTA)", [
            "• 1 apito curto (•): 'Estou guinando para BORESTE (starboard)'.",
            "• 2 apitos curtos (• •): 'Estou guinando para BOMBORDO (port)'.",
            "• 3 apitos curtos (• • •): 'Estou dando MÁQUINAS A RÉ (astern propulsion)'.",
            "• R.34(b): Opcionalmente, complementar com SINAL LUMINOSO (lampejos brancos",
            "  ou amarelos de ~1s, sincronizados com os apitos, visíveis a 5 MN)."
        ], "#10B981")
        + box_panel(640, 570, 880, 205, "REGRA 34(c)-(e) • CANAL ESTREITO, DÚVIDA & CURVA CEGA", [
            "• 34(c) Canal Estreito: (– – •) ultrapassar BE | (– – • •) ultrapassar BB | (– • – •) concordo.",
            "• 34(d) DÚVIDA / DESPERTAR ATENÇÃO: no mínimo 5 apitos curtos e rápidos (• • • • •).",
            "• 34(e) CURVA CEGA (obstáculo): 1 apito longo (–); resposta do outro lado: 1 longo (–).",
            "• 34(f) Se apitos distarem > 100 m entre si, usar apenas UM apito p/ sinais de manobra."
        ], "#FACC15")
    )
    c031 = make_cards([
        ("1. DURAÇÃO — R.32", "Tempos Oficiais do RIPEAM", "#38BDF8", [
            ("•", "Apito Curto (Short)", "Duração aproximada de 1 segundo"),
            ("–", "Apito Longo (Prolonged)", "Duração de 4 a 6 segundos"),
            ("5+", "Sinal de Dúvida", "No mínimo 5 apitos curtos e rápidos"),
        ]),
        ("2. EQUIPAMENTO — R.33", "Cortes de 12m, 20m e 100m", "#10B981", [
            ("≥12m", "Apito (Whistle)", "Obrigatório a partir de 12 metros"),
            ("≥20m", "+ Sino (Bell)", "Apito + Sino (de 20m a 99,9m)"),
            ("≥100", "+ Gongo (Gong)", "Apito + Sino + Gongo (a ré)"),
        ]),
        ("3. MANOBRA — R.34(a)", "Apenas À VISTA!", "#F59E0B", [
            ("•", "1 Curto", "Estou guinando para BORESTE"),
            ("••", "2 Curtos", "Estou guinando para BOMBORDO"),
            ("•••", "3 Curtos", "Estou dando MÁQUINAS A RÉ (não é 'estou andando a ré')"),
        ]),
        ("4. LUMINOSO — R.34(b)", "Luz de Manobra (5 MN)", "#A855F7", [
            ("COR", "Branca ou Amarela", "Circular 360°, alcance mínimo de 5 MN"),
            ("TEM", "Duração ~1 segundo", "Intervalo entre lampejos ≥ 1s; entre sinais ≥ 10s"),
            ("USO", "Sincronizada ou só luz", "Mesma significação de 1, 2 ou 3 apitos curtos"),
        ]),
    ])
    specs.append(("colregs-3d-031-rules32-34-sound-maneuver.png", "RIPEAM REGRAS 32, 33 E 34 • SINAIS DE MANOBRA E EQUIPAMENTOS", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Apito, Sino, Gongo, Manobras à Vista e Curva Cega", s031, c031))

    # 032: Rule 35 (Sound Signals in Restricted Visibility)
    s032 = (
        draw_iso_ship(310, 440, scale=1.1, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 108)],
                      label="VISIBILIDADE RESTRITA (≤ 2 MIN)")
        + box_panel(620, 120, 900, 210, "REGRA 35(a)-(b) • PROPULSÃO MECÂNICA EM VISIBILIDADE RESTRITA", [
            "• 35(a) Em movimento COM SEGUIMENTO na água: 1 apito longo (–) a cada ≤ 2 min.",
            "• 35(b) Em movimento SEM SEGUIMENTO (parada, making no way): 2 apitos longos",
            "  sucessivos (– –) separados por ~2 segundos, a intervalos não > 2 minutos."
        ], "#38BDF8")
        + box_panel(620, 345, 900, 215, "REGRA 35(c)-(e) • CATEGORIAS ESPECIAIS & REBOCADO", [
            "• 35(c) NUC, RAM, CBD, VELA, PESCA, REBOCANDO/EMPURRANDO:",
            "  1 apito longo + 2 curtos (– • •) a intervalos ≤ 2 min. (Mesmo se fundeado em pesca/RAM!).",
            "• 35(e) Rebocado (ou o último rebocado se tripulado): 1 longo + 3 curtos (– • • •)",
            "  imediatamente após o sinal do rebocador (se praticável)."
        ], "#10B981")
        + box_panel(620, 575, 900, 205, "REGRA 35(g)-(k) • FUNDEADA, ENCALHADA, < 12m & PRATICAGEM", [
            "• 35(g) Fundeada (≤ 1 min): repique rápido de SINO por ~5s (+ GONGO 5s a ré se L ≥ 100m).",
            "  Opcional: toque de atenção 1 curto, 1 longo, 1 curto (• – •).",
            "• 35(h) Encalhada (≤ 1 min): 3 BADALADAS distintas + SINO 5s + 3 BADALADAS (+ gongo ≥100m).",
            "• 35(i) Praticagem: além de (a)/(b)/(g), pode soar 4 APITOS CURTOS (• • • •)."
        ], "#FACC15")
    )
    c032 = make_cards([
        ("1. PROPULSÃO MECÂNICA", "Intervalo máximo: 2 min", "#38BDF8", [
            ("–", "Com seguimento — 35(a)", "1 apito longo a cada ≤ 2 minutos"),
            ("– –", "Sem seguimento — 35(b)", "2 apitos longos (~2s entre si) a cada ≤ 2 min"),
            ("–•–", "Atenção fundeada — 35(g)", "1 curto + 1 longo + 1 curto (• – •) opcional"),
        ]),
        ("2. ESPECIAIS — 35(c)-(e)", "Longos + Curtos (≤ 2 min)", "#10B981", [
            ("–••", "NUC/RAM/CBD/Vela/Pesca/Reb", "1 longo + 2 curtos (substitui 35-a/b!)"),
            ("–•••", "Navio rebocado — 35(e)", "1 longo + 3 curtos logo após o rebocador"),
            ("35(d)", "Pesca/RAM fundeado", "Mantém (– • •), NÃO toca sino de fundeio!"),
        ]),
        ("3. FUNDEIO & ENCALHE", "Intervalo máximo: 1 min!", "#EF4444", [
            ("≤1m", "Fundeada — 35(g)", "Sino ~5s (+ Gongo ~5s se L ≥ 100 m)"),
            ("3+S+3", "Encalhada — 35(h)", "3 badaladas + Sino 5s + 3 badaladas (+ Gongo)"),
            ("35(f)", "Empurradora rígida", "Conta como propulsão mecânica (35-a ou 35-b)"),
        ]),
        ("4. PILOTO & < 20m", "Regras 35(i), (j) e (k)", "#F59E0B", [
            ("••••", "Praticagem — 35(k)/(i)", "4 apitos curtos de identificação"),
            ("<12m", "L < 12 m — 35(j)", "Dispensada dos sinais acima, mas faz sinal eficaz"),
            ("12-20", "12 m ≤ L < 20 m", "Dispensada de sino (mas se não tiver, sinal ≤2m)"),
        ]),
    ])
    specs.append(("colregs-3d-032-rule35-fog-signals.png", "RIPEAM REGRA 35 • SINAIS SONOROS EM VISIBILIDADE RESTRITA", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Todos os Sinais de Neblina (≤ 2 min / ≤ 1 min)", s032, c032))

    # 033: Rules 36, 37 & Annex IV (Attention & Distress Signals)
    s033 = (
        draw_iso_ship(310, 450, scale=1.1, bow_dir="right", masts=2,
                      lights=[("#EF4444", "glowRed", -40, 0, 140), ("#FACC15", "glowYellow", 60, 0, 40)],
                      label="EMBARCAÇÃO EM PERIGO (ANEXO IV)")
        + '<line x1="270" y1="300" x2="270" y2="170" stroke="#EF4444" stroke-width="3" stroke-dasharray="6 4"/>'
        + '<circle cx="270" cy="155" r="14" fill="#EF4444" filter="url(#glowRed)"/>'
        + '<text x="270" y="132" fill="#FCA5A5" font-size="13" font-weight="800" font-family="system-ui, sans-serif" text-anchor="middle">FOGUETE ESTRELA VERMELHA</text>'
        + box_panel(620, 120, 900, 165, "REGRA 36 • SINAIS PARA CHAMAR ATENÇÃO", [
            "• Permitido usar sinal luminoso ou sonoro que NÃO se confunda com nenhum",
            "  sinal do RIPEAM, ou dirigir feixe de holofote na direção do perigo (sem",
            "  ofuscar!). Evitar luzes intermitentes de alta intensidade (estroboscópicas)."
        ], "#38BDF8")
        + box_panel(620, 300, 900, 475, "REGRA 37 & ANEXO IV • SINAIS DE PERIGO (DISTRESS SIGNALS)", [
            "• (a) Tiros de canhão ou sinais explosivos a intervalos de ~1 minuto;",
            "• (b) Som contínuo produzido por qualquer aparelho de sinalização de nevoeiro;",
            "• (c) Foguetes/granadas lançando estrelas VERMELHAS (um de cada vez, curtos interv.);",
            "• (d) Código Morse SOS (• • • – – – • • •) por radiotelegrafia ou qualquer método;",
            "• (e) Palavra 'MAYDAY' em radiotelefonia;   • (f) Código Internacional NC;",
            "• (g) Bandeira quadrada tendo acima ou abaixo uma esfera (ou algo semelhante);",
            "• (h) Chamas a bordo (barril de alcatrão/óleo queimando);",
            "• (i) Foguete de paraquedas ou facho manual de luz VERMELHA;",
            "• (j) Fumaça de cor LARANJA;   • (k) Movimento lento/repetido de braços estendidos;",
            "• (l)/(m) Alerta DSC (VHF Ch.70 / MF / HF) & Inmarsat;  • (n) EPIRB;  • (o) SART/AIS-SART.",
            "• PROIBIDO o uso de qualquer destes sinais salvo para indicar perigo real!"
        ], "#EF4444")
    )
    c033 = make_cards([
        ("1. REGRA 36 • ATENÇÃO", "Holofote & Limites", "#38BDF8", [
            ("SEM", "Sem confusão", "Não confundir com sinais prescritos no RIPEAM"),
            ("HOL", "Holofote no perigo", "Sem ofuscar/embaraçar outra embarcação"),
            ("EST", "Estroboscópicas", "Evitar luzes intermitentes de alta intensidade"),
        ]),
        ("2. ANEXO IV • VISUAIS", "Cores Oficiais de Perigo", "#EF4444", [
            ("VERM", "Estrelas / Facho / Paraquedas", "Luz de perigo é sempre VERMELHA"),
            ("LARA", "Fumaça densa", "Sinal fumígeno de perigo é LARANJA"),
            ("NC", "Bandeiras 'N' sobre 'C'", "November sobre Charlie no CIS"),
        ]),
        ("3. ANEXO IV • SONOROS/SIMP.", "Som Contínuo & Braços", "#F59E0B", [
            ("1m", "Tiros / Explosões", "Intervalos de aproximadamente 1 minuto"),
            ("CONT", "Apito contínuo", "Som contínuo de aparelho de nevoeiro"),
            ("BRAC", "Braços estendidos", "Elevar e abaixar lenta e repetidamente"),
        ]),
        ("4. ANEXO IV • GMDSS", "Comunicações & Anexo IV(2)", "#10B981", [
            ("DSC", "VHF Ch. 70 / MF / HF", "Alerta de socorro por Chamada Seletiva Digital"),
            ("SAR", "EPIRB & SART", "Radiobaliza (406 MHz) e Transponder Radar/AIS"),
            ("COR", "Corante na água", "Item 3: lona laranja + quadrado/círculo preto"),
        ]),
    ])
    specs.append(("colregs-3d-033-rules36-37-distress.png", "RIPEAM REGRAS 36, 37 E ANEXO IV • ATENÇÃO E PERIGO", "RIPEAM-72 (DPC) / IMO COLREG 2018 — Holofote, Foguetes Vermelhos, Fumaça Laranja, NC e GMDSS", s033, c033))

    # 034: Part E & Part F (Rules 38-41) + Annexes I & III
    s034 = (
        draw_iso_ship(380, 460, scale=1.1, bow_dir="right", masts=2,
                      lights=[("#FFFFFF", "glowWhite", -40, 0, 118), ("#FFFFFF", "glowWhite", 95, 0, 82)],
                      label="POSICIONAMENTO TÉCNICO (ANEXO I)")
        + '<line x1="345" y1="328" x2="495" y2="395" stroke="#FACC15" stroke-width="2" stroke-dasharray="5 5"/>'
        + '<text x="435" y="348" fill="#FACC15" font-size="13" font-weight="800" font-family="system-ui, sans-serif">Separação Horizontal ≥ ½ L (máx. 100m)</text>'
        + box_panel(770, 120, 750, 190, "PARTE E (REGRA 38) • ISENÇÕES (EXEMPTIONS)", [
            "• Embarcações cuja quilha foi batida ANTES da entrada em vigor (1977):",
            "  isenções permanentes ou temporárias (4 a 9 anos) para reposicionamento",
            "  de luzes (ex.: alcance Regra 22, cores Anexo I, altura luzes de mastro)."
        ], "#38BDF8")
        + box_panel(770, 325, 750, 210, "PARTE F (REGRAS 39, 40 E 41) • VERIFICAÇÃO DE CUMPRIMENTO (III CODE)", [
            "• Adicionada pela Resolução IMO A.1085(28) — Auditoria Obrigatória:",
            "  - R.39 Definições: Audit, Audit Scheme (Res. A.1067-28), III Code (A.1070-28).",
            "  - R.40 Aplicação: Estados Contratantes sujeitos a auditoria obrigatória.",
            "  - R.41 Verificação: Auditorias periódicas pela IMO para verificar o",
            "    cumprimento e implementação efetiva da Convenção COLREG 1972."
        ], "#10B981")
        + box_panel(770, 550, 750, 225, "ANEXO I & ANEXO III • PARÂMETROS TÉCNICOS COBRADOS", [
            "• Anexo I (Mastro vante L ≥ 20m): altura entre 6 m e 12 m (não > boca).",
            "• Separação horizontal entre 2 mastros (L ≥ 20m): ≥ ½ L (máx. exigido 100 m);",
            "  Mastro de vante a ≤ ¼ L da roda de proa; mastro de ré ≥ 4,5 m acima do de vante.",
            "• Telas das luzes de bordo: pintadas de PRETO FOSCO (matte black).",
            "• Anexo III (Apito L ≥ 200 m): frequência fundamental 70–200 Hz (alcance 2 MN)."
        ], "#FACC15")
    )
    c034 = make_cards([
        ("1. PARTE E — REGRA 38", "Isenções Históricas", "#38BDF8", [
            ("1977", "Quilha antes de 1977", "Entrada em vigor do RIPEAM-72 (15/07/1977)"),
            ("PERM", "Isenção permanente", "Reposicionamento de mastro ≥ 150m; bordos"),
            ("4/9a", "Temporárias", "4 anos (alcance/som) e 9 anos (cores Anexo I)"),
        ]),
        ("2. PARTE F — R.39 A 41", "Auditoria Obrigatória IMO", "#10B981", [
            ("R.39", "Código III (A.1070)", "IMO Instruments Implementation Code"),
            ("R.40", "Estados Contratantes", "Obrigados a usar o III Code na execução"),
            ("R.41", "Auditorias periódicas", "Verificação de cumprimento conduzida pela IMO"),
        ]),
        ("3. ANEXO I • MASTROS", "Geometria de Instalação", "#F59E0B", [
            ("6-12", "Altura vante (L ≥ 20m)", "≥ 6 m (ou boca, sem exceder 12 m)"),
            ("4,5m", "Diferença vertical", "Mastro de ré ≥ 4,5 m mais alto que o de vante"),
            ("1/4L", "Posição a vante", "A ≤ 1/4 L da proa; separação ≥ 1/2 L (≤100m)"),
        ]),
        ("4. ANEXO III • APITOS", "Frequência vs Porte", "#A855F7", [
            ("≥200", "70–200 Hz (2 MN)", "Som mais grave para navios de ≥ 200 metros"),
            ("75+", "130–350 Hz (1,5 MN)", "Navios entre 75 m e 200 metros"),
            ("20+", "250–700 Hz (1 MN)", "Navios entre 20 m e 75 metros"),
        ]),
    ])
    specs.append(("colregs-3d-034-rules38-41-annexes.png", "RIPEAM PARTES E & F (R.38–41) + ANEXOS I E III", "IMO COLREG 2018 — Isenções, Auditoria Obrigatória (III Code) e Especificações Técnicas", s034, c034))

    for fname, title, subtitle, stage_svg, cards_svg in specs:
        svg_str = wrap_svg(title, subtitle, stage_svg, cards_svg)
        out_png = OUT_DIR / fname
        render_svg_to_png(svg_str, out_png)
        print(f"Generated {fname} ({out_png.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    build_all()
