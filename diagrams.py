"""
Diagram helpers for the blueprint PDF.
Each function draws a self-contained visual on the current PDF page,
returning the height it consumed (cursor advance handled by caller).
"""

import math
from pdfgen import (
    PDF, MARGIN_L, MARGIN_R, CONTENT_W, PAGE_H, PAGE_W,
    INK, INK_SOFT, MUTED, HAIR, PAPER,
    NAVY, DEEP, CORAL, SUN, LEAF, SKY, SAND, LILAC, ROSE, TEAL, GOLD,
    text_width,
)


def _wrap_in_box(p, text, x, y_top, w, size, color, font="F1", leading=1.3):
    """Draw word-wrapped text inside a fixed-width region starting at y_top
    (top of text area). Returns y of last baseline."""
    lines = p.wrap(text, size, w, font)
    cy = y_top
    lh = size * leading
    for ln in lines:
        p.text(x, cy - size, ln, font, size, color)
        cy -= lh
    return cy


# -------------------------------------------------------------------- COVER
def draw_cover(p):
    """Full-page cover. Call right after a fresh new_page(draw_chrome=False)."""
    # Background
    p.rect(0, 0, PAGE_W, PAGE_H, fill=DEEP)
    # Layered abstract "mountains + sun" composition
    # Sun
    p.circle(PAGE_W * 0.78, PAGE_H * 0.78, 70, fill=SUN)
    p.circle(PAGE_W * 0.78, PAGE_H * 0.78, 90, stroke=(0.99, 0.78, 0.50), lw=0.8)
    p.circle(PAGE_W * 0.78, PAGE_H * 0.78, 115, stroke=(0.99, 0.78, 0.50), lw=0.4)
    # Distant mountain
    p.polygon(
        [(0, 360), (160, 540), (260, 460), (360, 560), (470, 480), (PAGE_W, 540), (PAGE_W, 360)],
        fill=(0.18, 0.28, 0.45),
    )
    # Mid mountain
    p.polygon(
        [(0, 280), (90, 420), (200, 320), (320, 460), (430, 340), (PAGE_W, 410), (PAGE_W, 280)],
        fill=(0.10, 0.20, 0.34),
    )
    # Foreground hill
    p.polygon(
        [(0, 0), (0, 240), (180, 320), (320, 240), (480, 320), (PAGE_W, 250), (PAGE_W, 0)],
        fill=(0.05, 0.12, 0.22),
    )
    # Path lines (route motif)
    p.line(60, 180, 200, 250, color=SUN, lw=1.3)
    p.line(200, 250, 320, 215, color=SUN, lw=1.3)
    p.line(320, 215, 470, 270, color=SUN, lw=1.3)
    # Route pins
    for cx, cy in [(60, 180), (200, 250), (320, 215), (470, 270)]:
        p.circle(cx, cy, 4, fill=SUN)
        p.circle(cx, cy, 7, stroke=SUN, lw=0.7)

    # Tiny stars
    for sx, sy in [(80, 720), (130, 760), (240, 700), (380, 740), (440, 720),
                   (520, 770), (60, 660), (300, 770), (180, 690)]:
        p.circle(sx, sy, 1.2, fill=(1, 1, 1))

    # Top kicker
    p.text(MARGIN_L, PAGE_H - 70, "PRODUCT BLUEPRINT  /  V1", "F2", 9.5, (0.96, 0.85, 0.65))
    # Title
    p.text(MARGIN_L, PAGE_H - 130, "Voyajo", "F2", 64, (1, 1, 1))
    # Working-title note
    p.text(MARGIN_L, PAGE_H - 152, "(working title)", "F3", 11, (0.85, 0.88, 0.94))
    # Promise
    p.text(MARGIN_L, PAGE_H - 200, "Find people to experience places with.", "F2", 19, (1, 1, 1))
    p.text(MARGIN_L, PAGE_H - 222, "Travel is the utility. Connection is the product.", "F3", 13, (0.82, 0.86, 0.92))

    # Sub-header strip
    p.rect(MARGIN_L, 110, 420, 1, fill=(0.96, 0.85, 0.65))
    p.text(MARGIN_L, 90, "A social travel coordination platform with a relationship", "F1", 11, (0.86, 0.90, 0.96))
    p.text(MARGIN_L, 76, "intent layer woven through every interaction.", "F1", 11, (0.86, 0.90, 0.96))

    p.text_right(PAGE_W - MARGIN_R, 50, "Prepared for the founding team", "F1", 9, (0.74, 0.79, 0.86))


# -------------------------------------------------------------------- PAGE CHROME
def page_chrome(p):
    """Header rule + footer with page number, on every non-cover page."""
    # Top mark
    p.rect(MARGIN_L, PAGE_H - 36, 18, 2.4, fill=CORAL)
    p.text(MARGIN_L + 24, PAGE_H - 38, "Voyajo  /  Blueprint", "F2", 8.5, NAVY)
    p.text_right(PAGE_W - MARGIN_R, PAGE_H - 38, "Find people to experience places with.", "F3", 8.5, MUTED)
    # Footer
    p.line(MARGIN_L, 38, PAGE_W - MARGIN_R, 38, color=HAIR, lw=0.5)
    p.text(MARGIN_L, 24, "Voyajo internal", "F1", 8, MUTED)
    p.text_right(PAGE_W - MARGIN_R, 24, f"{p.page_no:02d}", "F2", 8.5, NAVY)


# -------------------------------------------------------------------- 5 LAYERS STACK
def diagram_five_layers(p):
    """Stacked architecture diagram of the 5 layers."""
    h_total = 280
    p.ensure_space(h_total + 20)
    top = p.y
    bottom = top - h_total

    layers = [
        ("Community Layer",  "Sub-tribes, voice rooms, stories, identity",  LILAC),
        ("Commerce Layer",   "Hotels, hostels, flights, experiences, premium", GOLD),
        ("Trust & Safety",   "Verification, reputation, SOS, women-only modes", CORAL),
        ("Trip Layer",       "Trips, applications, splits, itinerary, live share", TEAL),
        ("Match Layer",      "Compatibility-driven discovery across modes", NAVY),
    ]
    layer_h = h_total / len(layers)
    x = MARGIN_L + 20
    w = CONTENT_W - 40

    for i, (title, sub, color) in enumerate(layers):
        ly = bottom + i * layer_h
        # Slight inset on top layers (pyramid feel)
        inset = i * 6
        p.rounded_rect(x + inset, ly + 4, w - 2 * inset, layer_h - 8, 6, fill=color)
        # subtle inner highlight
        p.rect(x + inset + 8, ly + layer_h - 14, w - 2 * inset - 16, 1, fill=(1, 1, 1, ))
        p.text(x + inset + 16, ly + layer_h - 22, title, "F2", 12.5, (1, 1, 1))
        p.text(x + inset + 16, ly + layer_h - 38, sub, "F1", 9.5, (0.95, 0.95, 0.97))

    # Foundation label
    p.text_centered(MARGIN_L + CONTENT_W / 2, bottom - 14, "Foundation: Match Layer  >  Above it sits coordination, trust, money, and finally identity.",
                    "F3", 9, MUTED)
    p.y = bottom - 26


# -------------------------------------------------------------------- COMPATIBILITY WHEEL
def diagram_compat_wheel(p):
    """Concentric ring with 10 compatibility dimensions as petals."""
    h_total = 320
    p.ensure_space(h_total + 20)
    cx = MARGIN_L + CONTENT_W / 2
    cy = p.y - h_total / 2 - 8
    R_outer = 130
    R_inner = 50

    dims = [
        ("Budget", CORAL),
        ("Pace", SUN),
        ("Energy", GOLD),
        ("Sleep", LEAF),
        ("Food", TEAL),
        ("Planning", SKY),
        ("Safety", NAVY),
        ("Style", LILAC),
        ("Intent", ROSE),
        ("Comms", (0.45, 0.55, 0.65)),
    ]
    n = len(dims)
    # Slices
    for i, (label, color) in enumerate(dims):
        a0 = 2 * math.pi * i / n - math.pi / 2
        a1 = 2 * math.pi * (i + 1) / n - math.pi / 2
        # Approximate slice as a polygon fan
        steps = 14
        pts = []
        for k in range(steps + 1):
            a = a0 + (a1 - a0) * k / steps
            pts.append((cx + R_outer * math.cos(a), cy + R_outer * math.sin(a)))
        for k in range(steps, -1, -1):
            a = a0 + (a1 - a0) * k / steps
            pts.append((cx + R_inner * math.cos(a), cy + R_inner * math.sin(a)))
        p.polygon(pts, fill=color)
        # divider
        p.line(cx + R_inner * math.cos(a0), cy + R_inner * math.sin(a0),
               cx + R_outer * math.cos(a0), cy + R_outer * math.sin(a0),
               color=(1, 1, 1), lw=1.5)
        # Label outside
        am = (a0 + a1) / 2
        lx = cx + (R_outer + 18) * math.cos(am)
        ly = cy + (R_outer + 18) * math.sin(am)
        # Center label horizontally
        tw = text_width(label, 9.5)
        p.text(lx - tw / 2, ly - 4, label, "F2", 9.5, INK)

    # Center disc
    p.circle(cx, cy, R_inner - 4, fill=(1, 1, 1), stroke=HAIR, lw=0.8)
    p.text_centered(cx, cy + 6, "Trip", "F2", 12, NAVY)
    p.text_centered(cx, cy - 8, "Chemistry", "F2", 12, NAVY)

    p.y = cy - R_outer - 22


# -------------------------------------------------------------------- TRIP CARD MOCK
def diagram_trip_card(p):
    """Mock of a public trip card."""
    h_total = 220
    p.ensure_space(h_total + 20)
    top = p.y
    x = MARGIN_L + 30
    w = CONTENT_W - 60
    h = h_total

    # Card body
    p.rounded_rect(x, top - h, w, h, 10, fill=(1, 1, 1), stroke=HAIR, lw=0.8)
    # Banner
    p.rounded_rect(x, top - 78, w, 78, 10, fill=NAVY)
    # cover bottom corners (so top is rounded but bottom is straight where it meets card)
    p.rect(x, top - 78, w, 12, fill=NAVY)

    # Sun on banner
    p.circle(x + w - 60, top - 30, 18, fill=SUN)
    # Mountain silhouette on banner
    p.polygon([(x, top - 78), (x + 80, top - 40), (x + 140, top - 64),
               (x + 220, top - 30), (x + 320, top - 60), (x + w, top - 50),
               (x + w, top - 78)], fill=(0.05, 0.12, 0.22))

    p.text(x + 18, top - 28, "Goa  -  Beaches & Sunsets", "F2", 16, (1, 1, 1))
    p.text(x + 18, top - 46, "Public trip  -  hosted by Aarav K.", "F1", 9.5, (0.85, 0.90, 0.96))

    # Stats row
    rowy = top - 100
    stats = [
        ("Dates", "Jun 12  -  Jun 16"),
        ("Budget", "Rs. 18,000 / person"),
        ("Slots", "3 of 6 filled"),
        ("Vibe", "Slow + social"),
    ]
    cw = w / len(stats)
    for i, (k, v) in enumerate(stats):
        sx = x + i * cw + 16
        p.text(sx, rowy, k.upper(), "F2", 8, MUTED)
        p.text(sx, rowy - 14, v, "F2", 11, INK)

    # Tag chips
    tagy = top - 145
    tags = ["Backpacking", "Hostels", "Beach", "Cafe-hopping", "No party"]
    cx = x + 16
    for t in tags:
        tw = text_width(t, 9) + 16
        p.rounded_rect(cx, tagy - 14, tw, 18, 9, fill=SAND)
        p.text(cx + 8, tagy - 10, t, "F2", 9, NAVY)
        cx += tw + 6

    # Member avatars
    avy = top - 178
    p.text(x + 16, avy, "TRAVELLERS", "F2", 8, MUTED)
    avx = x + 16
    avcolors = [CORAL, TEAL, GOLD, (0.85, 0.85, 0.88), (0.85, 0.85, 0.88), (0.85, 0.85, 0.88)]
    for i, c in enumerate(avcolors):
        p.circle(avx + 12 + i * 20, avy - 22, 10, fill=c, stroke=(1, 1, 1), lw=1.5)

    # CTA
    btn_w = 110
    btn_x = x + w - btn_w - 16
    p.rounded_rect(btn_x, top - h + 14, btn_w, 30, 6, fill=CORAL)
    p.text_centered(btn_x + btn_w / 2, top - h + 24, "Apply to join", "F2", 11, (1, 1, 1))

    p.y = top - h - 14


# -------------------------------------------------------------------- TRUST PYRAMID
def diagram_trust_pyramid(p):
    h_total = 280
    p.ensure_space(h_total + 20)
    top = p.y - 10
    bottom = top - h_total
    cx = MARGIN_L + CONTENT_W / 2

    levels = [
        ("Trusted Host",      "Hosts paid trips, vetted by community", GOLD,  60),
        ("Verified Traveller", "ID + selfie + 2 trip reviews", CORAL,        110),
        ("Community Verified", "Phone + selfie + social link", TEAL,         170),
        ("Identity Verified",  "Govt ID + liveness check", NAVY,             230),
        ("Account Created",    "Phone, email, basic profile", (0.70, 0.74, 0.80), 300),
    ]
    levels.reverse()  # build from bottom up
    layer_h = (h_total - 20) / len(levels)
    for i, (title, sub, color, base_w) in enumerate(levels):
        ly = bottom + i * layer_h
        w = base_w
        # Trapezoid getting narrower upward
        next_w = levels[i + 1][3] if i + 1 < len(levels) else 30
        pts = [
            (cx - w / 2, ly),
            (cx + w / 2, ly),
            (cx + next_w / 2, ly + layer_h),
            (cx - next_w / 2, ly + layer_h),
        ]
        p.polygon(pts, fill=color)
        # label to the right of the trapezoid
        label_x = cx + max(w, next_w) / 2 + 14
        p.text(label_x, ly + layer_h / 2 + 2, title, "F2", 10.5, INK)
        p.text(label_x, ly + layer_h / 2 - 10, sub, "F1", 8.5, MUTED)

    # Title
    p.text_centered(cx, top, "Trust Stack", "F2", 11, NAVY)
    p.y = bottom - 20


# -------------------------------------------------------------------- COMPATIBILITY GAUGE
def diagram_compat_score(p):
    """Big circular score with sub-bars on the right."""
    h_total = 230
    p.ensure_space(h_total + 20)
    top = p.y - 10
    cy = top - 110
    cx = MARGIN_L + 110
    R = 80

    # Background ring
    p.circle(cx, cy, R, stroke=(0.93, 0.94, 0.96), lw=14)
    # Foreground arc as a series of small line segments approximating 84%
    pct = 0.84
    start = math.pi / 2  # top
    end = start - 2 * math.pi * pct
    steps = 60
    prev = (cx + R * math.cos(start), cy + R * math.sin(start))
    p._set_stroke(CORAL)
    p._op("14 w")
    p._op("1 J")  # round caps
    for k in range(1, steps + 1):
        a = start + (end - start) * k / steps
        nx = cx + R * math.cos(a)
        ny = cy + R * math.sin(a)
        p._op(f"{prev[0]:.2f} {prev[1]:.2f} m {nx:.2f} {ny:.2f} l S")
        prev = (nx, ny)
    p._op("0 J")  # restore caps

    # Center number
    p.text_centered(cx, cy + 4, "84%", "F2", 28, NAVY)
    p.text_centered(cx, cy - 14, "Trip compatibility", "F1", 9, MUTED)

    # Sub-bars on the right
    bx = MARGIN_L + 240
    bw = CONTENT_W - 240
    by = top - 30
    bars = [
        ("Budget sync", 0.92, CORAL),
        ("Energy sync", 0.78, SUN),
        ("Planning sync", 0.71, SKY),
        ("Safety sync", 0.95, LEAF),
        ("Social intent", 0.68, LILAC),
    ]
    p.text(bx, by, "Sub-scores", "F2", 10, NAVY)
    by -= 18
    for label, val, color in bars:
        p.text(bx, by, label, "F1", 9.5, INK)
        p.text_right(bx + bw, by, f"{int(val*100)}%", "F2", 9.5, INK)
        # Track
        p.rounded_rect(bx, by - 10, bw, 6, 3, fill=(0.93, 0.94, 0.96))
        # Fill
        p.rounded_rect(bx, by - 10, bw * val, 6, 3, fill=color)
        by -= 26

    p.y = top - h_total - 6


# -------------------------------------------------------------------- GROUP-TO-RELATIONSHIP FUNNEL
def diagram_funnel(p):
    h_total = 200
    p.ensure_space(h_total + 20)
    top = p.y - 10
    bottom = top - h_total
    x0 = MARGIN_L + 10
    x1 = MARGIN_L + CONTENT_W - 10

    stages = [
        ("Group activity",      "Strangers join an experience", LILAC),
        ("Small group talk",    "Sub-conversations form",       SKY),
        ("Private DM",          "Two people pair off",          TEAL),
        ("Real-world meet",     "Public, then private",         SUN),
        ("Shared trip",         "Plan something together",      CORAL),
    ]
    n = len(stages)
    band_w = (x1 - x0) / n
    # Funnel shape: each block narrower vertically as we go right
    for i, (title, sub, color) in enumerate(stages):
        sx = x0 + i * band_w
        ratio = (n - i) / n
        h = (h_total - 20) * ratio + 30
        cy = (top + bottom) / 2
        bx = sx + 4
        bw = band_w - 8
        p.rounded_rect(bx, cy - h / 2, bw, h, 6, fill=color)
        p.text_centered(sx + band_w / 2, cy - h / 2 + 14, title, "F2", 9.5, (1, 1, 1))
        p.text_centered(sx + band_w / 2, cy - h / 2 + 2, sub, "F1", 7.8, (0.95, 0.95, 0.98))
        # Arrow connector
        if i < n - 1:
            p.arrow(sx + band_w - 2, cy, sx + band_w + 6, cy, color=MUTED, lw=1.0, head=5)

    p.text_centered((x0 + x1) / 2, top, "Group  ->  Relationship Funnel", "F2", 11, NAVY)
    p.y = bottom - 16


# -------------------------------------------------------------------- REVENUE MIX
def diagram_revenue(p):
    h_total = 220
    p.ensure_space(h_total + 20)
    top = p.y - 10
    cx = MARGIN_L + CONTENT_W / 2

    # Horizontal stacked bar
    bar_y = top - 50
    bar_h = 36
    bar_w = CONTENT_W - 40
    bar_x = MARGIN_L + 20
    parts = [
        ("Booking commissions",    0.42, NAVY),
        ("Premium subscriptions",  0.22, CORAL),
        ("Trip-host take-rate",    0.12, GOLD),
        ("Trip insurance",         0.08, TEAL),
        ("Sponsored destinations", 0.08, LILAC),
        ("Marketplace + concierge",0.08, SKY),
    ]
    cx0 = bar_x
    for label, frac, color in parts:
        w = bar_w * frac
        p.rect(cx0, bar_y, w, bar_h, fill=color)
        # inline percent if wide enough
        if w > 50:
            p.text_centered(cx0 + w / 2, bar_y + bar_h / 2 - 4, f"{int(frac*100)}%", "F2", 10, (1, 1, 1))
        cx0 += w
    # Outline
    p.rect(bar_x, bar_y, bar_w, bar_h, stroke=HAIR, lw=0.5)

    # Legend (two columns of three)
    leg_top = bar_y - 30
    col_w = (CONTENT_W - 40) / 2
    for i, (label, frac, color) in enumerate(parts):
        col = i // 3
        row = i % 3
        lx = MARGIN_L + 20 + col * col_w
        ly = leg_top - row * 22
        p.rect(lx, ly - 9, 12, 12, fill=color)
        p.text(lx + 18, ly - 7, f"{label}  -  {int(frac*100)}%", "F1", 9.5, INK)

    p.text(MARGIN_L + 20, top - 16, "Indicative revenue mix at maturity", "F2", 11, NAVY)
    p.text_right(PAGE_W - MARGIN_R - 20, top - 16, "Margins skew premium on subscriptions and host take-rate", "F3", 9, MUTED)
    p.y = top - h_total - 6


# -------------------------------------------------------------------- LAUNCH STAIRCASE
def diagram_staircase(p):
    h_total = 240
    p.ensure_space(h_total + 20)
    top = p.y - 10
    bottom = top - h_total
    x0 = MARGIN_L + 20
    x1 = MARGIN_L + CONTENT_W - 20
    n = 5
    step_w = (x1 - x0) / n
    step_h = (h_total - 30) / n

    stages = [
        ("Solo travelers",     "Wedge: belonging + safety", NAVY),
        ("Travel-buddy match", "1:1 pairing for shared plans", TEAL),
        ("Group trips",        "Multi-person coordination", SUN),
        ("In-app bookings",    "Hotels, hostels, experiences", GOLD),
        ("Dating overlay",     "Emergent, opt-in, contextual", CORAL),
    ]
    for i, (title, sub, color) in enumerate(stages):
        sx = x0 + i * step_w
        sy = bottom + i * step_h
        h = step_h + 30
        p.rounded_rect(sx, sy, step_w - 8, h, 6, fill=color)
        p.text(sx + 12, sy + h - 18, f"Step {i+1}", "F2", 9, (0.95, 0.95, 0.98))
        p.text(sx + 12, sy + h - 34, title, "F2", 11, (1, 1, 1))
        # word-wrap sub into two lines max
        lines = p.wrap(sub, 8.5, step_w - 24, "F1")
        cy = sy + h - 50
        for ln in lines[:2]:
            p.text(sx + 12, cy, ln, "F1", 8.5, (0.95, 0.95, 0.98))
            cy -= 11

    # Direction arrow at top
    p.arrow(x0, top - 4, x1, top - 4, color=MUTED, lw=1.0, head=6)
    p.text(x0, top + 4, "Launch order", "F2", 9, MUTED)

    p.y = bottom - 16


# -------------------------------------------------------------------- MOAT FLYWHEEL
def diagram_flywheel(p):
    h_total = 300
    p.ensure_space(h_total + 20)
    top = p.y - 10
    cy = top - h_total / 2
    cx = MARGIN_L + CONTENT_W / 2
    R = 110

    nodes = [
        ("More verified travellers", NAVY),
        ("Better trip outcomes",     TEAL),
        ("Stronger trust graph",     CORAL),
        ("Higher-quality matches",   SUN),
    ]
    n = len(nodes)
    coords = []
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        coords.append((cx + R * math.cos(a), cy + R * math.sin(a)))

    # Curved arrows around the circle
    for i in range(n):
        x1, y1 = coords[i]
        x2, y2 = coords[(i + 1) % n]
        # midpoint pulled outward
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        # vector outward
        vx, vy = mx - cx, my - cy
        ll = math.hypot(vx, vy) or 1
        ox, oy = mx + vx / ll * 18, my + vy / ll * 18
        # quadratic-ish: emulate with two short segments
        p.line(x1, y1, ox, oy, color=MUTED, lw=1.1)
        p.arrow(ox, oy, x2, y2, color=MUTED, lw=1.1, head=6)

    # Nodes
    for (px, py), (label, color) in zip(coords, nodes):
        p.circle(px, py, 38, fill=color)
        # split label into 2 lines
        words = label.split(" ")
        if len(words) > 2:
            l1 = " ".join(words[:2])
            l2 = " ".join(words[2:])
        else:
            l1 = label
            l2 = ""
        p.text_centered(px, py + 2, l1, "F2", 9, (1, 1, 1))
        if l2:
            p.text_centered(px, py - 10, l2, "F2", 9, (1, 1, 1))

    # Center label
    p.circle(cx, cy, 30, fill=(1, 1, 1), stroke=HAIR, lw=0.8)
    p.text_centered(cx, cy + 3, "The", "F2", 9, MUTED)
    p.text_centered(cx, cy - 9, "Moat", "F2", 12, NAVY)

    p.y = top - h_total - 6


# -------------------------------------------------------------------- PROBLEM QUADRANT
def diagram_problem_quadrant(p):
    h_total = 230
    p.ensure_space(h_total + 20)
    top = p.y - 10
    bottom = top - h_total
    x0 = MARGIN_L + 30
    x1 = MARGIN_L + CONTENT_W - 30
    cx = (x0 + x1) / 2
    cy = (top + bottom) / 2

    # Frame
    p.rect(x0, bottom, x1 - x0, top - bottom, stroke=HAIR, lw=0.6)
    p.line(cx, bottom, cx, top, color=HAIR, lw=0.6)
    p.line(x0, cy, x1, cy, color=HAIR, lw=0.6)

    quads = [
        ("Loneliness",       "Solo travel feels heavy. Memories without people fade fast.",   CORAL, x0, cy, cx, top),
        ("Safety",           "Women, first-time travellers, queer travellers all need a floor.", NAVY, cx, cy, x1, top),
        ("Planning friction","Group chats, spreadsheets, half-planned trips that die.",       TEAL, x0, bottom, cx, cy),
        ("Cost sharing",     "Splitting hostels, fuel, food across people is genuinely painful.", GOLD, cx, bottom, x1, cy),
    ]
    for title, sub, color, qx0, qy0, qx1, qy1 in quads:
        # accent block
        p.rect(qx0 + 6, qy1 - 14, 32, 4, fill=color)
        p.text(qx0 + 14, qy1 - 30, title, "F2", 12, INK)
        # body wrap
        lines = p.wrap(sub, 9.5, qx1 - qx0 - 24, "F1")
        cy0 = qy1 - 46
        for ln in lines:
            p.text(qx0 + 14, cy0, ln, "F1", 9.5, INK_SOFT)
            cy0 -= 13

    p.text_centered(cx, top + 8, "Four problems we solve simultaneously", "F2", 11, NAVY)
    p.y = bottom - 16
