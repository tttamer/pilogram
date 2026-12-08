#!/usr/bin/env python3
"""
Generate high-precision vector SVG (Light Editorial & Dark Pilogram editions)
for 'NOMENCLATURA DO NAVIO' (Maurílio M. Fonseca - Arte Naval, Cap. 1, Fig. 1-3, p. 25),
upgraded with:
1. Official RIPEAM-72 (COLREGs) color coding:
   - Boreste (BE - Starboard, right side looking toward AV) = GREEN (#16A34A / #10B981)
   - Bombordo (BB - Port, left side looking toward AV) = RED (#DC2626 / #EF4444)
   - Masthead (225°) & Sternlight (135°) = WHITE (#FFFFFF)
   * Also fixes the classic book illustration inversion where 06 (Boreste) and 08 (Bombordo)
     arrows were swapped relative to AV (right) and AR (left).
2. Clean, color-coded 4-card thematic legend layout with micro-definitions & exam relations.
"""
import os

OUT_DIR_MEDIA = "/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/posts/media"
OUT_DIR_IMAGES = "/Users/ttamer/Documents/PSCPP/images"
os.makedirs(OUT_DIR_MEDIA, exist_ok=True)
os.makedirs(OUT_DIR_IMAGES, exist_ok=True)


def T(x: float, y: float) -> tuple[float, float]:
    """Transform original 1024x823 ship-space coordinates into 1600x1260 SVG canvas."""
    s = 1.32
    nx = 275.0 + (x - 165.0) * s
    ny = 122.0 + (y - 125.0) * s
    return round(nx, 1), round(ny, 1)


def pts_str(pts: list[tuple[float, float]]) -> str:
    return " ".join(f"{T(x, y)[0]},{T(x, y)[1]}" for x, y in pts)


def build_svg(theme: str = "light") -> str:
    is_dark = theme == "dark"

    # Theme palette
    bg_canvas = "#090D16" if is_dark else "#F8FAFC"
    bg_stage = "#0F172A" if is_dark else "#FFFFFF"
    stage_border = "#1E293B" if is_dark else "#CBD5E1"
    text_primary = "#F8FAFC" if is_dark else "#0F172A"
    text_secondary = "#94A3B8" if is_dark else "#475569"
    text_muted = "#64748B" if is_dark else "#64748B"

    # Hull & structure colors
    hull_stroke = "#E2E8F0" if is_dark else "#1E293B"
    obras_mortas_start = "#64748B" if is_dark else "#94A3B8"
    obras_mortas_end = "#475569" if is_dark else "#64748B"
    obras_vivas_start = "#1E3A5F" if is_dark else "#1E3A5F"
    obras_vivas_end = "#0C1E35" if is_dark else "#0F2540"

    # RIPEAM Port (BB - Red) & Starboard (BE - Green) deck & rail colors
    be_deck_fill = "#065F46" if is_dark else "#BBF7D0"
    be_deck_fill_strong = "#047857" if is_dark else "#86EFAC"
    be_rail = "#10B981" if is_dark else "#15803D"
    be_badge = "#059669" if is_dark else "#16A34A"

    bb_deck_fill = "#7F1D1D" if is_dark else "#FECACA"
    bb_deck_fill_strong = "#991B1B" if is_dark else "#FCA5A5"
    bb_rail = "#EF4444" if is_dark else "#B91C1C"
    bb_badge = "#DC2626" if is_dark else "#DC2626"

    # Superstructure 3D shading
    sup_front = "#CBD5E1" if is_dark else "#E2E8F0"
    sup_side = "#E2E8F0" if is_dark else "#F8FAFC"
    sup_top = "#F8FAFC" if is_dark else "#FFFFFF"
    sup_stroke = "#475569" if is_dark else "#334155"

    # Category colors for callout badges & 4 legend cards
    cat_nav = "#334155" if not is_dark else "#475569"       # Card 1: Bordos & Extremidades (plus Green/Red)
    cat_hull = "#1D4ED8" if not is_dark else "#2563EB"      # Card 2: Conveses & Regiões
    cat_water = "#0284C7" if not is_dark else "#0EA5E9"     # Card 3: Flutuação & Zonas
    cat_dim = "#D97706" if not is_dark else "#F59E0B"       # Card 4: Dimensões & Calados
    dim_line_col = "#B45309" if not is_dark else "#FBBF24"
    ext_line_col = "#64748B" if not is_dark else "#64748B"

    card_bg = "#111827" if is_dark else "#FFFFFF"
    card_border = "#1F2937" if is_dark else "#E2E8F0"

    # Helper for transformed SVG path commands
    def M(x, y):
        tx, ty = T(x, y)
        return f"M {tx} {ty}"

    def L(x, y):
        tx, ty = T(x, y)
        return f"L {tx} {ty}"

    def Q(cx, cy, x, y):
        tcx, tcy = T(cx, cy)
        tx, ty = T(x, y)
        return f"Q {tcx} {tcy} {tx} {ty}"

    def C(c1x, c1y, c2x, c2y, x, y):
        p1 = T(c1x, c1y)
        p2 = T(c2x, c2y)
        p = T(x, y)
        return f"C {p1[0]} {p1[1]}, {p2[0]} {p2[1]}, {p[0]} {p[1]}"

    # =========================================================================
    # EXACT ISOMETRIC SHIP PATHS (mapped from Fig. 1-3 coordinates)
    # =========================================================================

    # 1. Rudder & Propeller at AR (left)
    rudder_path = " ".join([
        M(224, 375), L(246, 385), L(249, 418), L(228, 407), "Z"
    ])
    skeg_path = " ".join([
        M(234, 421), L(272, 430), L(272, 435), L(234, 426), "Z"
    ])
    prop_cx, prop_cy = T(255, 415)

    # 2. Submerged Hull: 11 - OBRAS VIVAS (below waterline)
    obras_vivas_path = " ".join([
        M(245, 404),
        # Waterline curve from AR to AV
        C(320, 422, 520, 466, 752, 518),
        C(815, 531, 868, 522, 890, 495),
        # Lower bow stem down to forefoot
        C(892, 528, 895, 558, 895, 571),
        C(893, 583, 868, 586, 825, 581),
        # Flat keel baseline back to stern skeg
        L(750, 567),
        L(451, 498),
        L(274, 456),
        # Stern aperture arch up to counter waterline
        C(272, 436, 263, 418, 245, 404),
        "Z"
    ])

    # 3. Emerged Near Hull Side: 15 - OBRAS MORTAS (Starboard / Boreste outer hull!)
    obras_mortas_path = " ".join([
        # Start at stern tip (02 - POPA)
        M(187, 305),
        # Poop deck (18 - Tombadilho) near edge (BE)
        C(187, 319, 215, 331, 248, 337),
        # Vertical step down from poop deck to main deck
        L(249, 362),
        # Main deck (07 - Convés) near sheer line (BE)
        L(446, 406),
        L(655, 453),
        # Smooth sheer curve up to forecastle (03 - Castelo)
        C(678, 457, 692, 448, 700, 434),
        # Forecastle near edge (BE) forward to bow tip (01 - PROA)
        C(765, 449, 848, 456, 907, 437),
        # Raked bow stem down to waterline
        C(896, 458, 891, 476, 890, 495),
        # Back along waterline to stern counter
        C(868, 522, 815, 531, 752, 518),
        C(520, 466, 320, 422, 245, 404),
        # Cruiser stern overhang up to stern tip
        C(208, 382, 188, 348, 187, 305),
        "Z"
    ])

    # Waterline crisp boot-top stripe (10 - LINHA-D'ÁGUA)
    waterline_curve = " ".join([
        M(245, 404),
        C(320, 422, 520, 466, 752, 518),
        C(815, 531, 868, 522, 890, 495),
    ])

    # 4. DECKS SPLIT ALONG 05 - PLANO DIAMETRAL (Centerline)!
    # Centerline points:
    # Stern tip centerline: (196, 294) -> Poop break centerline: (283, 314)
    # Poop step down centerline: (284, 339) -> Main deck centerline forward to Forecastle break: (732, 440)
    # Forecastle step up centerline: (732, 415) -> Bow tip (01): (907, 437)

    # 4a. Poop Deck (18 - TOMBADILHO): Port (BB - Far/Red) & Starboard (BE - Near/Green)
    poop_bb_path = " ".join([
        M(196, 294),
        C(222, 285, 272, 289, 318, 299),
        L(283, 317),
        L(196, 294),
        "Z"
    ])
    poop_be_path = " ".join([
        M(196, 294),
        L(283, 317),
        L(248, 337),
        C(215, 331, 187, 319, 187, 305),
        C(187, 299, 191, 296, 196, 294),
        "Z"
    ])
    # Poop deck step bulkhead (riser at x=248..318)
    poop_riser_be = " ".join([M(248, 337), L(283, 317), L(284, 342), L(249, 362), "Z"])
    poop_riser_bb = " ".join([M(283, 317), L(318, 299), L(319, 324), L(284, 342), "Z"])

    # 4b. Main Weather Deck (07 - CONVÉS): Port (BB - Far/Red) & Starboard (BE - Near/Green)
    main_deck_bb_path = " ".join([
        M(284, 342),
        L(319, 324),
        L(766, 423),
        L(731, 442),
        "Z"
    ])
    main_deck_be_path = " ".join([
        M(249, 362),
        L(284, 342),
        L(731, 442),
        L(692, 461),
        L(446, 406),
        "Z"
    ])

    # 4c. Forecastle Deck (03 - CASTELO): Port (BB - Far/Red) & Starboard (BE - Near/Green)
    # Forecastle break rises from main deck to (700, 434) [BE], (733, 415) [Center], (767, 396) [BB]
    castelo_bb_path = " ".join([
        M(733, 415),
        L(767, 396),
        C(832, 406, 885, 420, 907, 437),
        L(733, 415),
        "Z"
    ])
    castelo_be_path = " ".join([
        M(700, 434),
        L(733, 415),
        L(907, 437),
        C(848, 456, 765, 449, 700, 434),
        "Z"
    ])
    # Forecastle aft step risers (BB Red & BE Green vertical bulkheads)
    castelo_riser_bb = " ".join([
        M(733, 415), L(767, 396), L(766, 423), L(731, 442), "Z"
    ])
    castelo_riser_be = " ".join([
        M(700, 434), L(733, 415), L(731, 442), L(685, 456), "Z"
    ])

    # Boreste & Bombordo colored sheer rails (trincaniz/borda)
    be_sheer_rail = " ".join([
        M(187, 305),
        C(187, 319, 215, 331, 248, 337),
        L(249, 362),
        L(446, 406),
        L(655, 453),
        C(678, 457, 692, 448, 700, 434),
        C(765, 449, 848, 456, 907, 437),
    ])
    bb_sheer_rail = " ".join([
        M(196, 294),
        C(222, 285, 272, 289, 318, 299),
        L(319, 324),
        L(766, 423),
        L(767, 396),
        C(832, 406, 885, 420, 907, 437),
    ])

    # 5. SUPERESTRUTURA (3D Isometric Deckhouse + Elevated Wheelhouse/Bridge)
    # Base footprint on deck:
    # Aft-BE: (382, 378), Fwd-BE: (522, 410), Fwd-BB: (590, 371), Aft-BB: (450, 339)
    # Main block height = 56 units up; Wheelhouse (forward section) height = +32 units up
    sup_be_wall = pts_str([(382, 378), (522, 410), (520, 352), (482, 343), (481, 315), (519, 324), (522, 410)])
    # Let's build crisp individual faces for Main Superstructure + Bridge Tier:
    # Lower block (aft + full length):
    sup_side_be = pts_str([(382, 378), (522, 410), (520, 352), (380, 320)])
    sup_front_av = pts_str([(522, 410), (590, 371), (588, 313), (520, 352)])
    sup_aft_roof = pts_str([(380, 320), (476, 342), (544, 303), (448, 281)])

    # Upper Wheelhouse / Passadiço block (sitting on forward portion of roof: x=476..520):
    brg_side_be = pts_str([(476, 342), (520, 352), (519, 314), (475, 304)])
    brg_front_av = pts_str([(520, 352), (588, 313), (587, 275), (519, 314)])
    brg_roof = pts_str([(475, 304), (519, 314), (587, 275), (543, 265)])

    # Centerline seam on superstructure roof & front face (Plano Diametral trace)
    sup_center_line = " ".join([
        M(414, 300), L(510, 322), L(509, 284), L(553, 294), L(556, 390)
    ])

    # 6. 05 - PLANO DIAMETRAL (Longitudinal Symmetry Plane + Centerline Axis)
    diametral_deck_line = " ".join([
        M(196, 294), L(283, 317), L(284, 342), L(398, 368),
        M(556, 390), L(731, 442), L(733, 415), L(907, 437)
    ])
    # Translucent vertical glass plane rising above the ship along centerline (from stern to bow)
    diametral_glass_plane = pts_str([
        (196, 294), (907, 437), (892, 345), (195, 198)
    ])

    # Midship transverse section trace (for 14 - PONTAL & 19 - BOCA)
    midship_section_line = " ".join([
        M(446, 406), L(451, 498),
        M(446, 406), L(456, 400)
    ])

    # Bridge wing sidelight coordinates (RIPEAM Rule 21)
    be_light_x, be_light_y = T(512, 347)  # Starboard (Green 112.5°)
    bb_light_x, bb_light_y = T(592, 308)  # Port (Red 112.5°)
    mast_top_x, mast_top_y = T(532, 252)  # Masthead White Light (225°), cleanly below line 13
    mast_base_x, mast_base_y = T(532, 288)
    stern_light_x, stern_light_y = T(191, 300)  # Sternlight White (135°)

    # =========================================================================
    # CALLOUT BADGE & DIMENSION HELPERS
    # =========================================================================
    callouts_svg = []

    def add_badge(num_str: str, bx: float, by: float, color: str, ring_color: str = "#FFFFFF"):
        tx, ty = T(bx, by)
        w, h = 42, 30
        callouts_svg.append(f'''
        <g>
          <rect x="{tx - w/2}" y="{ty - h/2 + 2}" width="{w}" height="{h}" rx="8" fill="#000000" opacity="0.18"/>
          <rect x="{tx - w/2}" y="{ty - h/2}" width="{w}" height="{h}" rx="8" fill="{color}" stroke="{ring_color}" stroke-width="2"/>
          <text x="{tx}" y="{ty + 5.5}" fill="#FFFFFF" font-size="15.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{num_str}</text>
        </g>''')

    def add_pointer(num_str: str, bx: float, by: float, px: float, py: float, color: str, ctrl_dx: float = 0, ctrl_dy: float = 18):
        tbx, tby = T(bx, by)
        tpx, tpy = T(px, py)
        cx = (tbx + tpx) / 2 + ctrl_dx
        cy = (tby + tpy) / 2 + ctrl_dy
        callouts_svg.append(f'''
        <g>
          <path d="M {tbx} {tby} Q {cx:.1f} {cy:.1f} {tpx} {tpy}" fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="{tpx}" cy="{tpy}" r="5.5" fill="#FFFFFF" stroke="{color}" stroke-width="2.5"/>
          <circle cx="{tpx}" cy="{tpy}" r="2.3" fill="{color}"/>
        </g>''')
        add_badge(num_str, bx, by, color)

    def add_dim_arrow(x1: float, y1: float, x2: float, y2: float, col: str = dim_line_col):
        import math
        p1 = T(x1, y1)
        p2 = T(x2, y2)
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        dist = math.hypot(dx, dy)
        if dist < 1:
            return
        ux, uy = dx / dist, dy / dist
        px, py = -uy, ux
        al, aw = 10.5, 4.8
        # Arrowhead 1 at p1
        a1 = f"{p1[0]:.1f},{p1[1]:.1f} {p1[0] + ux*al + px*aw:.1f},{p1[1] + uy*al + py*aw:.1f} {p1[0] + ux*al - px*aw:.1f},{p1[1] + uy*al - py*aw:.1f}"
        # Arrowhead 2 at p2
        a2 = f"{p2[0]:.1f},{p2[1]:.1f} {p2[0] - ux*al + px*aw:.1f},{p2[1] - uy*al + py*aw:.1f} {p2[0] - ux*al - px*aw:.1f},{p2[1] - uy*al - py*aw:.1f}"
        callouts_svg.append(f'''
        <g>
          <line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="{col}" stroke-width="2.4"/>
          <polygon points="{a1}" fill="{col}"/>
          <polygon points="{a2}" fill="{col}"/>
        </g>''')

    def add_ext_line(x1: float, y1: float, x2: float, y2: float, col: str = ext_line_col, dashed: bool = True):
        p1 = T(x1, y1)
        p2 = T(x2, y2)
        dash = 'stroke-dasharray="5,4"' if dashed else ''
        callouts_svg.append(
            f'<line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="{col}" stroke-width="1.5" {dash} opacity="0.85"/>'
        )

    # =========================================================================
    # DIMENSION EXTENSION LINES & ARROWS (09, 12, 13, 14, 17, 19)
    # =========================================================================

    # 13 - COMPRIMENTO (Overall length between AR stern tip & AV bow tip)
    add_ext_line(187, 305, 195, 165)
    add_ext_line(907, 437, 882, 308)
    add_dim_arrow(195, 178, 884, 323)
    add_pointer("13", 622, 224, 616, 267, cat_dim, ctrl_dx=10, ctrl_dy=8)

    # 19 - BOCA (Extreme transverse width between BB far gunwale & BE near gunwale)
    add_ext_line(446, 406, 430, 176)
    add_ext_line(516, 367, 500, 137)
    add_dim_arrow(431, 188, 501, 149)
    add_pointer("19", 418, 138, 466, 168, cat_dim, ctrl_dx=-10, ctrl_dy=12)

    # 14 - PONTAL (Vertical molded depth at midship from keel baseline to main deck edge)
    add_ext_line(446, 406, 384, 444)
    add_ext_line(451, 498, 389, 536)
    add_dim_arrow(390, 441, 395, 533)
    add_pointer("14", 345, 488, 392, 488, cat_dim, ctrl_dx=0, ctrl_dy=14)

    # 12 - BORDA-LIVRE (Vertical freeboard on hull side from waterline to main deck sheer)
    add_dim_arrow(505, 421, 506, 463)
    add_pointer("12", 542, 443, 506, 442, cat_dim, ctrl_dx=0, ctrl_dy=-8)

    # 17 - CALADO AR (Aft draft from keel baseline projection to aft waterline)
    add_ext_line(245, 404, 185, 442)
    add_ext_line(274, 456, 188, 511)
    add_dim_arrow(194, 437, 197, 505)
    add_pointer("17", 150, 472, 195, 471, cat_dim, ctrl_dx=0, ctrl_dy=12)

    # 09 - CALADO AV (Forward draft from keel baseline projection to forward waterline)
    add_ext_line(752, 518, 690, 557)
    add_ext_line(750, 567, 692, 606)
    add_dim_arrow(699, 552, 701, 601)
    add_pointer("09", 652, 578, 700, 577, cat_dim, ctrl_dx=0, ctrl_dy=12)

    # =========================================================================
    # NUMBERED CALLOUT POINTERS (01..18)
    # =========================================================================

    # Card 1 Group: Bordos, Eixo e Extremidades (RIPEAM)
    add_pointer("01", 955, 404, 909, 436, cat_nav, ctrl_dx=14, ctrl_dy=18)
    add_pointer("02", 145, 276, 186, 304, cat_nav, ctrl_dx=-12, ctrl_dy=18)
    add_pointer("05", 772, 286, 742, 344, cat_nav, ctrl_dx=16, ctrl_dy=10)

    # CRITICAL RIPEAM FIX:
    # 06 - BORESTE (BE = Starboard = Near/Right side looking from AR to AV = VERDE!)
    add_pointer("06", 650, 535, 650, 453, be_badge, ctrl_dx=12, ctrl_dy=0)
    # 08 - BOMBORDO (BB = Port = Far/Left side looking from AR to AV = VERMELHO!)
    add_pointer("08", 666, 348, 695, 405, bb_badge, ctrl_dx=14, ctrl_dy=-10)

    # Card 2 Group: Conveses e Regiões do Casco
    add_pointer("03", 826, 376, 804, 428, cat_hull, ctrl_dx=14, ctrl_dy=8)
    add_pointer("04", 776, 486, 818, 492, cat_hull, ctrl_dx=0, ctrl_dy=18)
    add_pointer("07", 608, 382, 642, 434, cat_hull, ctrl_dx=10, ctrl_dy=-8)
    add_pointer("16", 304, 344, 274, 382, cat_hull, ctrl_dx=10, ctrl_dy=14)
    add_pointer("18", 244, 252, 238, 310, cat_hull, ctrl_dx=-12, ctrl_dy=6)

    # Card 3 Group: Flutuação e Zonas do Costado
    # Transverse white waterline indicator bar + pointer 10
    wl_p1 = T(614, 488)
    wl_p2 = T(562, 521)
    callouts_svg.append(
        f'<line x1="{wl_p1[0]}" y1="{wl_p1[1]}" x2="{wl_p2[0]}" y2="{wl_p2[1]}" stroke="#0EA5E9" stroke-width="4.5" stroke-linecap="round"/>'
    )
    callouts_svg.append(
        f'<line x1="{wl_p1[0]}" y1="{wl_p1[1]}" x2="{wl_p2[0]}" y2="{wl_p2[1]}" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>'
    )
    add_pointer("10", 536, 550, 575, 515, cat_water, ctrl_dx=8, ctrl_dy=14)
    add_pointer("11", 464, 546, 514, 492, cat_water, ctrl_dx=12, ctrl_dy=16)
    add_pointer("15", 328, 396, 368, 406, cat_water, ctrl_dx=-4, ctrl_dy=10)

    # AV / AR Badges & SUPERESTRUTURA label
    av_x, av_y = T(932, 495)
    ar_x, ar_y = T(154, 350)
    sup_lbl_x, sup_lbl_y = T(450, 368)
    be_lbl_x, be_lbl_y = T(338, 369)
    bb_lbl_x, bb_lbl_y = T(354, 344)

    # =========================================================================
    # STRUCTURED 4-CARD THEMATIC LEGEND (y = 832..1230)
    # =========================================================================
    legend_cards = [
        {
            "title": "1. BORDOS, EIXO &amp; EXTREMOS",
            "subtitle": "Referencial RIPEAM-72 (olhando p/ AV)",
            "accent": cat_nav,
            "items": [
                ("01", "PROA (AV)", "Extremidade de vante do navio", cat_nav),
                ("02", "POPA (AR)", "Extremidade de ré (leme e hélice)", cat_nav),
                ("05", "PLANO DIAMETRAL", "Plano longitudinal de simetria", cat_nav),
                ("06", "BORESTE (BE)", "Bordo direito • Luz Verde (112,5°)", be_badge),
                ("08", "BOMBORDO (BB)", "Bordo esquerdo • Luz Vermelha (112,5°)", bb_badge),
            ],
        },
        {
            "title": "2. CONVESES &amp; REGIÕES",
            "subtitle": "Divisões longitudinais do casco",
            "accent": cat_hull,
            "items": [
                ("03", "CASTELO", "Convés parcial elevado a vante", cat_hull),
                ("04", "BOCHECHA", "Costado curvo junto à proa (BE/BB)", cat_hull),
                ("07", "CONVÉS", "Pavimento principal contínuo", cat_hull),
                ("16", "ALHETA", "Costado curvo junto à popa (BE/BB)", cat_hull),
                ("18", "TOMBADILHO", "Convés parcial elevado a ré", cat_hull),
            ],
        },
        {
            "title": "3. FLUTUAÇÃO &amp; COSTADO",
            "subtitle": "Separação entre parte imersa e emersa",
            "accent": cat_water,
            "items": [
                ("10", "LINHA-D'ÁGUA", "Faixa entre obras vivas e mortas", cat_water),
                ("11", "OBRAS VIVAS", "Carena • Parte imersa do casco", cat_water),
                ("15", "OBRAS MORTAS", "Parte emersa acima da flutuação", cat_water),
            ],
            "footer_box": (
                "SUPERESTRUTURA &amp; AV/AR",
                "Construção acima do convés (passadiço c/ luzes BE verde e BB vermelha). AV = A Vante | AR = A Ré.",
            ),
        },
        {
            "title": "4. DIMENSÕES &amp; CALADOS",
            "subtitle": "Pontal (14) = Calado + Borda-Livre (12)",
            "accent": cat_dim,
            "items": [
                ("09", "CALADO AV", "Imersão da quilha à linha-d'água AV", cat_dim),
                ("12", "BORDA-LIVRE", "Da linha-d'água à borda do convés", cat_dim),
                ("13", "COMPRIMENTO", "Distância longitudinal entre AV e AR", cat_dim),
                ("14", "PONTAL", "Altura vertical da quilha ao convés", cat_dim),
                ("17", "CALADO AR", "Imersão da quilha à linha-d'água AR", cat_dim),
                ("19", "BOCA", "Maior largura transversal do casco", cat_dim),
            ],
        },
    ]

    cards_svg = []
    card_w = 366
    card_gap = 18
    start_x = 40
    card_y = 838
    card_h = 382

    for idx, card in enumerate(legend_cards):
        cx = start_x + idx * (card_w + card_gap)
        accent = card["accent"]
        cards_svg.append(f'''
        <g>
          <rect x="{cx}" y="{card_y}" width="{card_w}" height="{card_h}" rx="16" fill="{card_bg}" stroke="{card_border}" stroke-width="1.5"/>
          <path d="M {cx} {card_y + 16} Q {cx} {card_y} {cx + 16} {card_y} L {cx + card_w - 16} {card_y} Q {cx + card_w} {card_y} {cx + card_w} {card_y + 16} L {cx + card_w} {card_y + 62} L {cx} {card_y + 62} Z" fill="{accent}" opacity="{0.18 if is_dark else 0.10}"/>
          <line x1="{cx}" y1="{card_y + 62}" x2="{cx + card_w}" y2="{card_y + 62}" stroke="{accent}" stroke-width="2" opacity="0.5"/>
          <text x="{cx + 18}" y="{card_y + 28}" fill="{text_primary}" font-size="14.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{card["title"]}</text>
          <text x="{cx + 18}" y="{card_y + 48}" fill="{text_secondary}" font-size="12" font-weight="600" font-family="system-ui, -apple-system, sans-serif">{card["subtitle"]}</text>
        </g>''')

        row_y = card_y + 82
        row_step = 50 if len(card["items"]) <= 5 else 48
        for num, label, desc, bcol in card["items"]:
            cards_svg.append(f'''
            <g>
              <rect x="{cx + 16}" y="{row_y - 14}" width="36" height="26" rx="7" fill="{bcol}"/>
              <text x="{cx + 34}" y="{row_y + 4}" fill="#FFFFFF" font-size="13.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">{num}</text>
              <text x="{cx + 64}" y="{row_y - 1}" fill="{text_primary}" font-size="14" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{label}</text>
              <text x="{cx + 64}" y="{row_y + 16}" fill="{text_secondary}" font-size="11.8" font-weight="500" font-family="system-ui, -apple-system, sans-serif">{desc}</text>
            </g>''')
            row_y += row_step

        if "footer_box" in card:
            ft_title, ft_body = card["footer_box"]
            box_bg = "#1E293B" if is_dark else "#F1F5F9"
            box_stroke = "#334155" if is_dark else "#CBD5E1"
            # Split ft_body into 3 tidy lines
            cards_svg.append(f'''
            <g>
              <rect x="{cx + 16}" y="{card_y + 242}" width="{card_w - 32}" height="122" rx="12" fill="{box_bg}" stroke="{box_stroke}" stroke-width="1.2"/>
              <text x="{cx + 28}" y="{card_y + 266}" fill="{text_primary}" font-size="12.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif">{ft_title}</text>
              <text x="{cx + 28}" y="{card_y + 288}" fill="{text_secondary}" font-size="11.5" font-family="system-ui, -apple-system, sans-serif">• Passadiço c/ luzes de bordo RIPEAM:</text>
              <text x="{cx + 36}" y="{card_y + 307}" fill="{be_rail}" font-size="11.5" font-weight="700" font-family="system-ui, -apple-system, sans-serif">BE = Verde (112,5°)</text>
              <text x="{cx + 165}" y="{card_y + 307}" fill="{bb_rail}" font-size="11.5" font-weight="700" font-family="system-ui, -apple-system, sans-serif">BB = Vermelha (112,5°)</text>
              <text x="{cx + 28}" y="{card_y + 329}" fill="{text_secondary}" font-size="11.5" font-family="system-ui, -apple-system, sans-serif">• Mastro (225°) e Alcançado (135°): Brancas</text>
              <text x="{cx + 28}" y="{card_y + 349}" fill="{text_secondary}" font-size="11.5" font-weight="600" font-family="system-ui, -apple-system, sans-serif">• AV = A Vante (Proa)  |  AR = A Ré (Popa)</text>
            </g>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1250" width="1600" height="1250">
  <defs>
    <linearGradient id="obrasMortasGrad" x1="0%" y1="0%" x2="100%" y2="20%">
      <stop offset="0%" stop-color="{obras_mortas_end}"/>
      <stop offset="55%" stop-color="{obras_mortas_start}"/>
      <stop offset="100%" stop-color="{obras_mortas_end}"/>
    </linearGradient>
    <linearGradient id="obrasVivasGrad" x1="0%" y1="0%" x2="100%" y2="30%">
      <stop offset="0%" stop-color="{obras_vivas_end}"/>
      <stop offset="50%" stop-color="{obras_vivas_start}"/>
      <stop offset="100%" stop-color="{obras_vivas_end}"/>
    </linearGradient>
    <linearGradient id="planeGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="{0.18 if is_dark else 0.16}"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.02"/>
    </linearGradient>
  </defs>

  <!-- Canvas Background -->
  <rect width="1600" height="1250" fill="{bg_canvas}"/>

  <!-- Top Header Banner -->
  <g>
    <text x="44" y="54" fill="{text_primary}" font-size="30" font-weight="900" letter-spacing="0.5" font-family="system-ui, -apple-system, sans-serif">NOMENCLATURA DO NAVIO</text>
    <text x="44" y="80" fill="{text_secondary}" font-size="14.5" font-weight="600" font-family="system-ui, -apple-system, sans-serif">Arte Naval (Maurílio M. Fonseca • Fig. 1-3, p. 25) — Cores de Bordos e Luzes conforme RIPEAM-72</text>

    <!-- RIPEAM Legend Pills in Header -->
    <rect x="855" y="26" width="236" height="36" rx="18" fill="{be_deck_fill}" stroke="{be_rail}" stroke-width="1.8"/>
    <circle cx="877" cy="44" r="7" fill="#10B981"/>
    <text x="893" y="49" fill="{text_primary}" font-size="13" font-weight="800" font-family="system-ui, -apple-system, sans-serif">BORESTE (BE) • Verde 112,5°</text>

    <rect x="1105" y="26" width="256" height="36" rx="18" fill="{bb_deck_fill}" stroke="{bb_rail}" stroke-width="1.8"/>
    <circle cx="1127" cy="44" r="7" fill="#EF4444"/>
    <text x="1143" y="49" fill="{text_primary}" font-size="13" font-weight="800" font-family="system-ui, -apple-system, sans-serif">BOMBORDO (BB) • Vermelho 112,5°</text>

    <rect x="1375" y="26" width="185" height="36" rx="18" fill="{bg_stage}" stroke="{stage_border}" stroke-width="1.8"/>
    <circle cx="1396" cy="44" r="7" fill="#FACC15" stroke="#94A3B8" stroke-width="1.2"/>
    <text x="1411" y="49" fill="{text_primary}" font-size="12.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif">Mastro / Popa • Branca</text>
  </g>

  <!-- Main Isometric Diagram Stage -->
  <rect x="40" y="100" width="1520" height="718" rx="20" fill="{bg_stage}" stroke="{stage_border}" stroke-width="1.5"/>

  <!-- Subtle Orientation Compass Note inside Stage Top-Right -->
  <g>
    <rect x="1220" y="120" width="318" height="58" rx="12" fill="{bg_canvas}" stroke="{stage_border}" stroke-width="1.2"/>
    <text x="1238" y="143" fill="{text_primary}" font-size="12.5" font-weight="800" font-family="system-ui, -apple-system, sans-serif">SENTIDO DE MARCHA: AR (Popa) ➔ AV (Proa)</text>
    <text x="1238" y="163" fill="{text_secondary}" font-size="11.5" font-weight="600" font-family="system-ui, -apple-system, sans-serif">Observador olhando p/ AV: Direita = BE | Esquerda = BB</text>
  </g>

  <!-- 05 - Plano Diametral Vertical Symmetry Plane (Back translucent sheet) -->
  <polygon points="{diametral_glass_plane}" fill="url(#planeGrad)" stroke="#0284C7" stroke-width="1.3" stroke-dasharray="7,5"/>

  <!-- Rudder & Skeg at AR -->
  <path d="{rudder_path}" fill="#334155" stroke="{hull_stroke}" stroke-width="2"/>
  <path d="{skeg_path}" fill="#1E293B" stroke="{hull_stroke}" stroke-width="1.8"/>

  <!-- 11 - OBRAS VIVAS (Submerged Carena) -->
  <path d="{obras_vivas_path}" fill="url(#obrasVivasGrad)" stroke="{hull_stroke}" stroke-width="2.2" stroke-linejoin="round"/>

  <!-- Bronze Propeller inside Stern Aperture -->
  <g>
    <ellipse cx="{prop_cx}" cy="{prop_cy - 7}" rx="4.2" ry="8" fill="#F59E0B" stroke="#78350F" stroke-width="1.2"/>
    <ellipse cx="{prop_cx}" cy="{prop_cy + 7}" rx="4.2" ry="8" fill="#D97706" stroke="#78350F" stroke-width="1.2"/>
    <circle cx="{prop_cx}" cy="{prop_cy}" r="4.2" fill="#FBBF24" stroke="#78350F" stroke-width="1.2"/>
  </g>

  <!-- Decks Split by 05 - PLANO DIAMETRAL (Red = Bombordo/Far, Green = Boreste/Near) -->
  <!-- Poop Deck (18 - Tombadilho) -->
  <path d="{poop_bb_path}" fill="{bb_deck_fill}" stroke="{hull_stroke}" stroke-width="1.6"/>
  <path d="{poop_be_path}" fill="{be_deck_fill}" stroke="{hull_stroke}" stroke-width="1.6"/>
  <path d="{poop_riser_bb}" fill="{bb_deck_fill_strong}" stroke="{hull_stroke}" stroke-width="1.6"/>
  <path d="{poop_riser_be}" fill="{be_deck_fill_strong}" stroke="{hull_stroke}" stroke-width="1.6"/>

  <!-- Main Weather Deck (07 - Convés) -->
  <path d="{main_deck_bb_path}" fill="{bb_deck_fill}" stroke="{hull_stroke}" stroke-width="1.6"/>
  <path d="{main_deck_be_path}" fill="{be_deck_fill}" stroke="{hull_stroke}" stroke-width="1.6"/>

  <!-- Forecastle Deck (03 - Castelo) & Bulkhead Risers -->
  <path d="{castelo_riser_bb}" fill="{bb_deck_fill_strong}" stroke="{hull_stroke}" stroke-width="1.6"/>
  <path d="{castelo_riser_be}" fill="{be_deck_fill_strong}" stroke="{hull_stroke}" stroke-width="1.6"/>
  <path d="{castelo_bb_path}" fill="{bb_deck_fill_strong}" stroke="{hull_stroke}" stroke-width="1.8"/>
  <path d="{castelo_be_path}" fill="{be_deck_fill_strong}" stroke="{hull_stroke}" stroke-width="1.8"/>

  <!-- BB / BE Deck Watermark Labels on Aft Deck -->
  <text x="{bb_lbl_x}" y="{bb_lbl_y}" fill="{bb_rail}" font-size="13" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle" opacity="0.9">BB</text>
  <text x="{be_lbl_x}" y="{be_lbl_y}" fill="{be_rail}" font-size="13" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle" opacity="0.9">BE</text>

  <!-- 15 - OBRAS MORTAS (Near/Starboard Emerged Hull Side) -->
  <path d="{obras_mortas_path}" fill="url(#obrasMortasGrad)" stroke="{hull_stroke}" stroke-width="2.2" stroke-linejoin="round"/>

  <!-- Midship Transverse Cross-Section Trace -->
  <path d="{midship_section_line}" fill="none" stroke="{hull_stroke}" stroke-width="1.8" stroke-dasharray="5,4" opacity="0.75"/>

  <!-- 10 - LINHA-D'ÁGUA (Crisp White + Ocean-Cyan Waterline Boot-Top) -->
  <path d="{waterline_curve}" fill="none" stroke="#0284C7" stroke-width="6.5" stroke-linecap="round"/>
  <path d="{waterline_curve}" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round"/>

  <!-- RIPEAM Colored Sheer Rails (Bombordo Red & Boreste Green) -->
  <path d="{bb_sheer_rail}" fill="none" stroke="{bb_rail}" stroke-width="4" stroke-linecap="round"/>
  <path d="{be_sheer_rail}" fill="none" stroke="{be_rail}" stroke-width="4.5" stroke-linecap="round"/>

  <!-- 05 - PLANO DIAMETRAL Centerline Trace on Decks -->
  <path d="{diametral_deck_line}" fill="none" stroke="#0284C7" stroke-width="2.6" stroke-dasharray="8,5"/>

  <!-- SUPERESTRUTURA & Bridge (3D Isometric Block) -->
  <g>
    <polygon points="{sup_side_be}" fill="{sup_side}" stroke="{sup_stroke}" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="{sup_front_av}" fill="{sup_front}" stroke="{sup_stroke}" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="{sup_aft_roof}" fill="{sup_top}" stroke="{sup_stroke}" stroke-width="2" stroke-linejoin="round"/>

    <polygon points="{brg_side_be}" fill="{sup_side}" stroke="{sup_stroke}" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="{brg_front_av}" fill="{sup_front}" stroke="{sup_stroke}" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="{brg_roof}" fill="{sup_top}" stroke="{sup_stroke}" stroke-width="2" stroke-linejoin="round"/>

    <!-- Centerline trace over Superstructure -->
    <path d="{sup_center_line}" fill="none" stroke="#0284C7" stroke-width="1.6" stroke-dasharray="5,4" opacity="0.75"/>

    <!-- SUPERESTRUTURA Label aligned with isometric hull slope -->
    <text x="{sup_lbl_x}" y="{sup_lbl_y}" fill="#1E293B" font-size="14.5" font-weight="900" letter-spacing="0.6" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle" transform="rotate(13, {sup_lbl_x}, {sup_lbl_y})">SUPERESTRUTURA</text>

    <!-- Mast & RIPEAM White Masthead Light (225°) -->
    <line x1="{mast_base_x}" y1="{mast_base_y}" x2="{mast_top_x}" y2="{mast_top_y}" stroke="{sup_stroke}" stroke-width="3.2" stroke-linecap="round"/>
    <line x1="{mast_top_x - 12}" y1="{mast_top_y + 14}" x2="{mast_top_x + 12}" y2="{mast_top_y + 14}" stroke="{sup_stroke}" stroke-width="2.2" stroke-linecap="round"/>
    <circle cx="{mast_top_x}" cy="{mast_top_y}" r="11" fill="#FACC15" opacity="0.28"/>
    <circle cx="{mast_top_x}" cy="{mast_top_y}" r="6" fill="#FFFFFF" stroke="#EAB308" stroke-width="2"/>

    <!-- RIPEAM Bridge-Wing Sidelights (BE = Green 112.5°, BB = Red 112.5°) -->
    <!-- Bombordo (Far/Port) Red Light -->
    <circle cx="{bb_light_x}" cy="{bb_light_y}" r="14" fill="#EF4444" opacity="0.30"/>
    <circle cx="{bb_light_x}" cy="{bb_light_y}" r="7.5" fill="#EF4444" stroke="#FFFFFF" stroke-width="2"/>

    <!-- Boreste (Near/Starboard) Green Light -->
    <circle cx="{be_light_x}" cy="{be_light_y}" r="15" fill="#10B981" opacity="0.32"/>
    <circle cx="{be_light_x}" cy="{be_light_y}" r="8" fill="#10B981" stroke="#FFFFFF" stroke-width="2"/>
  </g>

  <!-- RIPEAM White Sternlight (Luz de Alcançado 135°) at AR -->
  <circle cx="{stern_light_x}" cy="{stern_light_y}" r="11" fill="#FACC15" opacity="0.26"/>
  <circle cx="{stern_light_x}" cy="{stern_light_y}" r="5.5" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.8"/>

  <!-- AV & AR Reference Tags -->
  <g>
    <rect x="{av_x - 24}" y="{av_y - 16}" width="48" height="32" rx="7" fill="#0F172A" stroke="#38BDF8" stroke-width="2"/>
    <text x="{av_x}" y="{av_y + 6}" fill="#F8FAFC" font-size="16" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">AV</text>

    <rect x="{ar_x - 24}" y="{ar_y - 16}" width="48" height="32" rx="7" fill="#0F172A" stroke="#38BDF8" stroke-width="2"/>
    <text x="{ar_x}" y="{ar_y + 6}" fill="#F8FAFC" font-size="16" font-weight="900" font-family="system-ui, -apple-system, sans-serif" text-anchor="middle">AR</text>
  </g>

  <!-- All Dimension Lines & Numbered Callouts (01..19) -->
  {"".join(callouts_svg)}

  <!-- 4-Card Color-Coded Thematic Legend -->
  {"".join(cards_svg)}
</svg>
'''
    return svg


if __name__ == "__main__":
    for mode, suffix in [("light", ""), ("dark", "-dark")]:
        svg_content = build_svg(mode)
        out_svg_1 = os.path.join(OUT_DIR_IMAGES, f"nomenclatura-do-navio-ripeam{suffix}.svg")
        out_svg_2 = os.path.join(OUT_DIR_MEDIA, f"nomenclatura-do-navio-ripeam{suffix}.svg")
        for p in (out_svg_1, out_svg_2):
            with open(p, "w", encoding="utf-8") as f:
                f.write(svg_content)
        print(f"Wrote {out_svg_1} and {out_svg_2}")
