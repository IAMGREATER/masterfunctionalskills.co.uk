# -*- coding: utf-8 -*-
"""
books/a4/maths_l2_extended.py
=============================================================================
Website-style Visual Mathematics pages for the four re-homed Level 2 topics
(Formulas, Coordinates, Plans & Elevations, Angles) plus the FDP Conversion &
Ordering Drill of MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf.

Topics:
  12. Formulas in Words & Letters (Substitution)          [DfE L2.3]
  23. 2D Coordinates (All 4 Quadrants, Midpoints & Shapes) [DfE L2.19]
  24. Plans, Elevations & 3D Nets                          [DfE L2.21]
  25. Angles in 2D Shapes & Parallel Lines                 [DfE L2.22]
=============================================================================
"""

from __future__ import annotations

import a4_kit as K
import maths_l2_visual_components as V


def _p1(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    caption: str,
    concept_html: str,
    bp_title: str,
    bp_badge: str,
    bp_body: str,
    bp_tone: str,
    g_rule: str,
    w_rule: str,
    extra_tip: str = "",
) -> tuple[str, str]:
    body = (
        K.page_title(title, kicker=kicker, badge=t_num)
        + V.concept_banner(photo_rel, caption, concept_html)
        + V.method_blueprint(bp_title, bp_badge, bp_body, tone=bp_tone)
        + K.tip_pair(g_rule, w_rule, golden_title="Examiner Golden Rule", watch_title="Watch Out!")
        + extra_tip
    )
    return ("Learn &bull; Method", body)


def _model_page(
    t_num: int,
    title: str,
    header_suffix: str,
    sub_kicker: str,
    model_html: str,
    extra_html: str = "",
    tutor_html: str = "",
) -> tuple[str, str]:
    body = (
        K.page_title(f"{title}: {header_suffix}", kicker=f"Topic {t_num} &bull; {sub_kicker}", badge=t_num)
        + model_html
        + extra_html
        + tutor_html
    )
    return (header_suffix, body)


# =============================================================================
# Custom Vector SVGs (Coordinates, Plans/Elevations/Nets, Angles & Parallel)
# =============================================================================
def coords_quad_svg(
    points: list[tuple[float, float, str, str]],
    poly: list[tuple[float, float]] | None = None,
    segment: tuple[tuple[float, float], tuple[float, float]] | None = None,
    midpoint: tuple[float, float, str] | None = None,
    height_mm: float = 48,
) -> str:
    """4-quadrant coordinate grid from -5 to +5 on both axes."""
    W, H = 260, 220
    cx, cy, step = 130.0, 110.0, 18.0

    def _p(x, y):
        return cx + x * step, cy - y * step

    el = [f'<rect x="20" y="10" width="220" height="200" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>']
    for v in range(-5, 6):
        gx, _ = _p(v, 0)
        _, gy = _p(0, v)
        sw = "1.8" if v == 0 else "0.9"
        col = "#0f172a" if v == 0 else "#e2e8f0"
        el.append(f'<line x1="{gx:.1f}" y1="20" x2="{gx:.1f}" y2="200" stroke="{col}" stroke-width="{sw}"/>')
        el.append(f'<line x1="40" y1="{gy:.1f}" x2="220" y2="{gy:.1f}" stroke="{col}" stroke-width="{sw}"/>')
        if v != 0:
            el.append(f'<text x="{gx:.1f}" y="{cy+11:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.5" font-weight="700" fill="#475569">{v}</text>')
            el.append(f'<text x="{cx-6:.1f}" y="{gy+3:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="8.5" font-weight="700" fill="#475569">{v}</text>')
    el.append(f'<text x="{cx-6:.1f}" y="{cy+11:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="8.5" font-weight="800" fill="#0f172a">0</text>')
    el.append(f'<text x="226" y="{cy+4:.1f}" font-family="Lexend,sans-serif" font-size="10" font-weight="900" fill="#0284c7">x</text>')
    el.append(f'<text x="{cx+5:.1f}" y="22" font-family="Lexend,sans-serif" font-size="10" font-weight="900" fill="#0284c7">y</text>')

    if poly:
        pts_str = " ".join(f"{_p(x, y)[0]:.1f},{_p(x, y)[1]:.1f}" for x, y in poly)
        el.append(f'<polygon points="{pts_str}" fill="#bae6fd" fill-opacity="0.35" stroke="#0284c7" stroke-width="2.2" stroke-dasharray="4,2"/>')
    if segment:
        (x1, y1), (x2, y2) = segment
        sx1, sy1 = _p(x1, y1)
        sx2, sy2 = _p(x2, y2)
        el.append(f'<line x1="{sx1:.1f}" y1="{sy1:.1f}" x2="{sx2:.1f}" y2="{sy2:.1f}" stroke="#7e22ce" stroke-width="2.6"/>')
    if midpoint:
        mx, my, mlbl = midpoint
        px, py = _p(mx, my)
        el.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="#16a34a" stroke="#fff" stroke-width="1.5"/>')
        el.append(f'<text x="{px+7:.1f}" y="{py-5:.1f}" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#15803d">{mlbl}</text>')
    for x, y, lbl, col in points:
        px, py = _p(x, y)
        el.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{col}" stroke="#fff" stroke-width="1.3"/>')
        dx = -7 if x < 0 else 7
        anch = "end" if x < 0 else "start"
        el.append(f'<text x="{px+dx:.1f}" y="{py-5:.1f}" text-anchor="{anch}" font-family="Lexend,sans-serif" font-size="8.8" font-weight="800" fill="{col}">{lbl}</text>')

    svg = f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _ortho_views_svg(height_mm: float = 46) -> str:
    """3D stepped L-block alongside its Plan, Front Elevation & Side Elevation on grids."""
    el = [
        # Left panel: 3D Stepped Block
        '<rect x="6" y="6" width="150" height="148" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<text x="81" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">3D Solid (3 &times; 2 &times; 2)</text>',
        # Lower base (front)
        '<polygon points="28,96 100,96 100,122 28,122" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        # Upper left stack
        '<polygon points="28,70 64,70 64,96 28,96" fill="#7dd3fc" stroke="#0284c7" stroke-width="2"/>',
        '<polygon points="28,70 46,56 82,56 64,70" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<polygon points="64,70 82,56 82,82 64,96" fill="#38bdf8" stroke="#0284c7" stroke-width="2"/>',
        # Lower right top + side
        '<polygon points="64,96 82,82 118,82 100,96" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<polygon points="100,96 118,82 118,108 100,122" fill="#38bdf8" stroke="#0284c7" stroke-width="2"/>',
        '<text x="64" y="142" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#dc2626">Front &#8593;</text>',
        '<text x="132" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#7e22ce">&#8592; Side</text>',
        '<text x="64" y="46" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#15803d">&#8595; Plan (Top)</text>',
    ]

    def _draw_grid(ox, oy, title, col, filled_cells):
        el.append(f'<text x="{ox+42}" y="{oy-6}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="{col}">{title}</text>')
        for r in range(3):
            for c in range(3):
                fill = "#dcfce7" if (r, c) in filled_cells and col == "#15803d" else (
                    "#fee2e2" if (r, c) in filled_cells and col == "#dc2626" else (
                        "#f3e8ff" if (r, c) in filled_cells else "#ffffff"
                    )
                )
                el.append(f'<rect x="{ox+c*26}" y="{oy+r*26}" width="26" height="26" fill="{fill}" stroke="#64748b" stroke-width="1.2"/>')
                if (r, c) in filled_cells:
                    el.append(f'<rect x="{ox+c*26}" y="{oy+r*26}" width="26" height="26" fill="none" stroke="{col}" stroke-width="2.2"/>')

    # Plan (top view): 2x1 footprint -> rows 1..2, cols 0..1 with divider line
    _draw_grid(174, 34, "Plan (From Above)", "#15803d", {(1, 0), (1, 1)})
    # Front elevation: 2 high on left, 1 high on right
    _draw_grid(282, 34, "Front Elevation", "#dc2626", {(1, 0), (2, 0), (2, 1)})
    # Side elevation (from right): 2 high x 1 wide
    _draw_grid(390, 34, "Side Elevation", "#7e22ce", {(1, 1), (2, 1)})

    el.append('<text x="330" y="136" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="700" fill="#334155">Plan = bird&rsquo;s-eye view | Front = straight ahead | Side = from right/left</text>')
    svg = f'<svg viewBox="0 0 490 158" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _nets_svg(height_mm: float = 42) -> str:
    """Cuboid net (6 faces), Triangular Prism net, and Cylinder net."""
    el = [
        # Cuboid cross net (4x3x2 style)
        '<text x="95" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0369a1">Cuboid Net (6 Faces)</text>',
        '<rect x="65" y="24" width="60" height="22" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="35" y="46" width="30" height="36" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="65" y="46" width="60" height="36" fill="#7dd3fc" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="125" y="46" width="30" height="36" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="65" y="82" width="60" height="22" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="65" y="104" width="60" height="36" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        '<text x="95" y="68" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#0f172a">Base</text>',

        # Triangular Prism net
        '<text x="255" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#15803d">Triangular Prism Net</text>',
        '<rect x="210" y="34" width="90" height="26" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>',
        '<rect x="210" y="60" width="90" height="26" fill="#bbf7d0" stroke="#16a34a" stroke-width="2"/>',
        '<rect x="210" y="86" width="90" height="26" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>',
        '<polygon points="210,60 184,73 210,86" fill="#86efac" stroke="#16a34a" stroke-width="2"/>',
        '<polygon points="300,60 326,73 300,86" fill="#86efac" stroke="#16a34a" stroke-width="2"/>',

        # Cylinder net
        '<text x="415" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#7e22ce">Cylinder Net</text>',
        '<circle cx="415" cy="38" r="16" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2"/>',
        '<rect x="368" y="56" width="94" height="44" fill="#e9d5ff" stroke="#7e22ce" stroke-width="2"/>',
        '<text x="415" y="81" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#581c87">Width = &pi;d</text>',
        '<circle cx="415" cy="118" r="16" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2"/>',
    ]
    svg = f'<svg viewBox="0 0 490 146" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _angles_parallel_svg(height_mm: float = 42) -> str:
    """Visual reference for Straight Line (180), Triangle (180), F/Z/C Parallel Angles."""
    el = [
        # Panel 1: Straight line + Triangle
        '<rect x="6" y="6" width="150" height="134" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<text x="81" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">Line = 180&deg; | Point = 360&deg;</text>',
        '<line x1="20" y1="62" x2="142" y2="62" stroke="#0f172a" stroke-width="2.2"/>',
        '<line x1="81" y1="62" x2="112" y2="30" stroke="#0284c7" stroke-width="2.2"/>',
        '<text x="58" y="54" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">130&deg;</text>',
        '<text x="98" y="54" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#dc2626">50&deg;</text>',
        '<polygon points="34,126 128,126 92,80" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>',
        '<text x="82" y="118" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#15803d">Triangle = 180&deg;</text>',

        # Panel 2: F & Z Angles on Parallel Lines
        '<rect x="166" y="6" width="160" height="134" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<text x="246" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#7e22ce">Parallel: F &amp; Z = Equal</text>',
        '<line x1="180" y1="54" x2="312" y2="54" stroke="#0f172a" stroke-width="2.2"/>',
        '<line x1="180" y1="104" x2="312" y2="104" stroke="#0f172a" stroke-width="2.2"/>',
        '<line x1="212" y1="126" x2="278" y2="32" stroke="#7e22ce" stroke-width="2.4"/>',
        '<text x="268" y="48" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#dc2626">a = 65&deg;</text>',
        '<text x="234" y="98" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#dc2626">a = 65&deg;</text>',
        '<text x="218" y="68" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0284c7">b = 65&deg;</text>',
        '<text x="246" y="134" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.2" font-weight="700" fill="#475569">F = Corresponding | Z = Alternate</text>',

        # Panel 3: C Co-interior + Polygons
        '<rect x="336" y="6" width="150" height="134" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<text x="411" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#b45309">C-Angle = 180&deg; | Polygon</text>',
        '<line x1="350" y1="48" x2="466" y2="48" stroke="#0f172a" stroke-width="2.2"/>',
        '<line x1="350" y1="88" x2="466" y2="88" stroke="#0f172a" stroke-width="2.2"/>',
        '<line x1="382" y1="100" x2="404" y2="36" stroke="#d97706" stroke-width="2.4"/>',
        '<text x="406" y="62" font-family="Lexend,sans-serif" font-size="9.2" font-weight="800" fill="#b45309">x + y = 180&deg;</text>',
        '<text x="411" y="114" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.8" font-weight="800" fill="#0f172a">Quadrilateral = 360&deg;</text>',
        '<text x="411" y="129" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.5" font-weight="700" fill="#475569">Exterior angle = 360&deg; &divide; n</text>',
    ]
    svg = f'<svg viewBox="0 0 492 146" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


# =============================================================================
# Topic 12: Formulas in Words & Letters (Substitution)
# =============================================================================
def _topic_12(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp = (
        V.flow_boxes([
            ("1. Write Formula", "C = 25h + 40", "sky"),
            ("2. Substitute", "C = 25(3) + 40", "purple"),
            ("3. Apply BIDMAS", "75 + 40 = £115", "emerald"),
        ])
        + '<div style="margin-top:2.2mm;">'
        + V.cheat_grid([
            ("Hidden Multiply", "<b>3n</b> means 3 &times; n<br><b>2(l + w)</b> means 2 &times; (l + w)", "sky"),
            ("Fraction = Divide", "<b>n / 4</b> means n &divide; 4<br>Work out top line first!", "purple"),
            ("Powers (Indices)", "<b>t&sup2;</b> means t &times; t<br>Square BEFORE multiplying!", "emerald"),
        ], cols=3)
        + "</div>"
    )
    p1 = _p1(
        12, title, kicker, photo_rel,
        caption="Topic 12 Applied Context: Call-Out Charges &amp; Workplace Formulae",
        concept_html=(
            "<p>In Functional Skills Level 2, <b>formulae</b> are written either in <b>words</b> (such as "
            "<i>Total Cost = £45 + £32 &times; hours</i>) or using <b>letters</b> (such as <i>C = 25h + 40</i>).</p>"
            "<p>To evaluate a formula, <b>substitute</b> each letter with its given number, put invisible "
            "multiplication signs back in, and strictly follow <b>BIDMAS</b>.</p>"
        ),
        bp_title="3-Step Substitution Blueprint &amp; Formula Shorthand",
        bp_badge="DfE L2.3",
        bp_tone="sky",
        bp_body=bp,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Abdul", "Wrap negative or squared numbers in brackets when substituting, e.g. if t = 4 in 5t², write 5 × (4²) = 5 × 16 = 80, NOT (5 × 4)² = 400!"),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Model 1: Multi-Step Word Formula (Heating Engineer)",
        question_html="A heating engineer calculates call-out invoices using the word formula:<br><b>Total Cost (&pound;) = 45 + (32 &times; Hours Worked) + Parts Cost</b>.<br>A boiler repair takes <b>2.5 hours</b> and uses <b>&pound;68</b> of parts. Calculate the total invoice.",
        visual_html=V.flow_boxes([
            ("Fixed Call-Out", "&pound;45", "sky"),
            ("Labour (32 &times; 2.5)", "&pound;80", "purple"),
            ("Parts Cost", "&pound;68", "amber"),
            ("Total Invoice", "&pound;193.00", "emerald"),
        ]),
        steps=[
            "Identify each value from the question: Hours Worked = <b>2.5</b>; Parts Cost = <b>68</b>.",
            "Multiply labour rate first (BIDMAS): <b>32 &times; 2.5 = &pound;80</b>.",
            "Add the fixed fee and parts: <b>45 + 80 + 68 = &pound;193.00</b>.",
        ],
        answer_str="&pound;193.00",
        check_str="193 - 68 - 45 = 80; 80 / 32 = 2.5 hrs",
        tone="sky",
        layout="stack",
    )
    trap29 = V.trap_pair(
        "Adding Before Multiplying",
        "Calculating <b>(45 + 32) &times; 2.5 = &pound;192.50</b> multiplies the call-out fee by the hours!",
        "BIDMAS Inside Formulae",
        "Always multiply <b>32 &times; hours</b> first, then add the fixed call-out fee once at the end.",
    )
    p2 = _model_page(12, title, "Worked Model 1", "Word Formulae", m1, extra_html=trap29)

    m2 = V.worked_model_box(
        badge="Section B &bull; 4 Marks",
        title="Worked Model 2: Symbolic Formula with Brackets &amp; Squares",
        question_html="A warehouse safety team uses the stopping-distance formula <b>D = 0.5v + 0.02v&sup2;</b> and perimeter formula <b>P = 2(l + w)</b>.<br>(a) Find <b>D</b> when <b>v = 30</b>. &emsp; (b) Find <b>P</b> when <b>l = 12.5</b> and <b>w = 7.5</b>.",
        visual_html=V.visual_table(
            ["Formula", "Substitute Values", "BIDMAS Step", "Result"],
            [
                ["D = 0.5v + 0.02v&sup2;", "0.5(30) + 0.02(30&sup2;)", "15 + 0.02(900) = 15 + 18", ("33 metres", "hl-emerald")],
                ["P = 2(l + w)", "2 &times; (12.5 + 7.5)", "2 &times; (20)", ("40 metres", "hl-sky")],
            ],
        ),
        steps=[
            "For D: evaluate the index first: <b>v&sup2; = 30 &times; 30 = 900</b>.",
            "Multiply both terms: <b>0.5 &times; 30 = 15</b> and <b>0.02 &times; 900 = 18</b>; add: <b>15 + 18 = 33 m</b>.",
            "For P: evaluate inside brackets first: <b>12.5 + 7.5 = 20</b>, then multiply by 2: <b>2 &times; 20 = 40 m</b>.",
        ],
        answer_str="D = 33 m &nbsp;|&nbsp; P = 40 m",
        check_str="30² = 900; 2(12.5)+2(7.5)=25+15=40",
        tone="emerald",
        layout="stack",
    )
    p3 = _model_page(
        12, title, "Worked Model 2", "Symbolic Substitution",
        m2,
        tutor_html=K.tutor_tip("Abdul", "When substituting into a fraction formula like M = (a + b) / 2, work out the ENTIRE top numerator before dividing by 2."),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 23: 2D Coordinates (All 4 Quadrants, Midpoints & Shapes)
# =============================================================================
def _topic_23(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    grid_learn = coords_quad_svg(
        points=[(3, 4, "A(3, 4)", "#0284c7"), (-4, 2, "B(-4, 2)", "#7e22ce"), (-3, -3, "C(-3, -3)", "#dc2626"), (4, -2, "D(4, -2)", "#15803d")],
        height_mm=47,
    )
    bp = (
        f'<div style="display:grid;grid-template-columns:1.05fr 1fr;gap:3mm;align-items:center;">'
        f'{grid_learn}'
        f'<div>'
        + V.cheat_grid([
            ("Order (x, y)", "<b>x first</b> (left/right), then <b>y second</b> (up/down).<br><i>&ldquo;Along the corridor, up/down the stairs.&rdquo;</i>", "sky"),
            ("Negative Signs", "<b>&minus;x</b> moves left of 0.<br><b>&minus;y</b> moves down below 0.", "crimson"),
            ("Midpoint Formula", "Average each pair:<br><b>((x<sub>1</sub>+x<sub>2</sub>)&divide;2, (y<sub>1</sub>+y<sub>2</sub>)&divide;2)</b>", "emerald"),
        ], cols=1)
        + "</div></div>"
    )
    p1 = _p1(
        23, title, kicker, photo_rel,
        caption="Topic 23 Applied Context: Site Grids &amp; 4-Quadrant Mapping",
        concept_html=(
            "<p>A <b>2D coordinate grid</b> uses two perpendicular axes crossing at the <b>origin (0, 0)</b> "
            "to locate any point exactly across four quadrants using positive and negative numbers.</p>"
            "<p>Coordinates are always written in brackets as <b>(x, y)</b>, where x is horizontal position and y is vertical height.</p>"
        ),
        bp_title="Four-Quadrant Grid &amp; Coordinate Rules",
        bp_badge="DfE L2.19",
        bp_tone="sky",
        bp_body=bp,
        g_rule=g_rule,
        w_rule=w_rule,
    )

    rect_svg = coords_quad_svg(
        points=[(-3, 2, "A(-3, 2)", "#0284c7"), (4, 2, "B(4, 2)", "#0284c7"), (4, -3, "C(4, -3)", "#0284c7"), (-3, -3, "D(-3, -3)", "#dc2626")],
        poly=[(-3, 2), (4, 2), (4, -3), (-3, -3)],
        height_mm=48,
    )
    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Model 1: Completing a Rectangle Across All 4 Quadrants",
        question_html="Three corners of a warehouse floor plan are plotted at <b>A(&minus;3, 2)</b>, <b>B(4, 2)</b>, and <b>C(4, &minus;3)</b>. Find the coordinates of the fourth corner <b>D</b> so ABCD forms a rectangle.",
        visual_html=rect_svg,
        steps=[
            "Opposite horizontal sides of a rectangle match: A and D share the same x-value: <b>x = &minus;3</b>.",
            "Opposite vertical sides match: C and D share the same y-value: <b>y = &minus;3</b>.",
            "Combine into <b>D(&minus;3, &minus;3)</b> and check side lengths: width = 7 units, height = 5 units.",
        ],
        answer_str="D(&minus;3, &minus;3)",
        check_str="AB = 4 - (-3) = 7; DC = 4 - (-3) = 7",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        23, title, "Worked Model 1", "Plotting Polygons",
        m1,
        tutor_html=K.tutor_tip("Abdul", "Watch points sitting ON an axis: (0, 4) sits on the y-axis (0 across, 4 up), whereas (4, 0) sits on the x-axis (4 across, 0 up)!"),
    )

    mid_svg = coords_quad_svg(
        points=[(-4, -2, "P(-4, -2)", "#7e22ce"), (2, 4, "Q(2, 4)", "#7e22ce")],
        segment=((-4, -2), (2, 4)),
        midpoint=(-1, 1, "M(-1, 1)"),
        height_mm=48,
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Model 2: Midpoint of a Line Segment with Negatives",
        question_html="A delivery cable runs in a straight line from junction <b>P(&minus;4, &minus;2)</b> to <b>Q(2, 4)</b>. Calculate the coordinates of the exact midpoint <b>M</b>.",
        visual_html=mid_svg,
        steps=[
            "Find the mean of the x-coordinates: <b>(&minus;4 + 2) &divide; 2 = &minus;2 &divide; 2 = &minus;1</b>.",
            "Find the mean of the y-coordinates: <b>(&minus;2 + 4) &divide; 2 = 2 &divide; 2 = 1</b>.",
            "Write the midpoint coordinate: <b>M(&minus;1, 1)</b>.",
        ],
        answer_str="M(&minus;1, 1)",
        check_str="From P(-4,-2) to M(-1,1) is (+3,+3); M to Q(2,4) is (+3,+3)",
        tone="emerald",
        layout="side",
    )
    p3 = _model_page(23, title, "Worked Model 2", "Midpoints &amp; Axes", m2)
    return [p1, p2, p3]


# =============================================================================
# Topic 24: Plans, Elevations & 3D Nets
# =============================================================================
def _topic_24(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    p1 = _p1(
        24, title, kicker, photo_rel,
        caption="Topic 24 Applied Context: Architectural Plans &amp; Packaging Nets",
        concept_html=(
            "<p>Builders and designers represent 3D buildings and crates using three flat 2D grid views: the "
            "<b>Plan</b> (looking straight down from above), the <b>Front Elevation</b>, and the <b>Side Elevation</b>.</p>"
            "<p>A <b>3D net</b> is a flat 2D cardboard pattern that folds up along its edges to build a 3D solid.</p>"
        ),
        bp_title="Orthographic Views (Plan, Front, Side) &amp; 3D Nets",
        bp_badge="DfE L2.21",
        bp_tone="sky",
        bp_body=_ortho_views_svg(height_mm=45),
        g_rule=g_rule,
        w_rule=w_rule,
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Model 1: Interpreting Plans &amp; Elevations of a Warehouse Stack",
        question_html="A warehouse stacks <b>1 m &times; 1 m &times; 1 m</b> crates as shown in the 3D sketch above (2 crates wide, 1 crate deep, 2 crates high on the left, 1 high on the right). Describe the dimensions of its <b>Plan</b>, <b>Front Elevation</b>, and <b>Side Elevation</b>.",
        visual_html=_ortho_views_svg(height_mm=43),
        steps=[
            "<b>Plan (Bird&rsquo;s-Eye View):</b> Looking straight down shows a <b>2 m &times; 1 m</b> rectangle split into two 1 m squares.",
            "<b>Front Elevation:</b> Looking straight at the front shows an L-shape: <b>2 m tall</b> on the left column and <b>1 m tall</b> on the right.",
            "<b>Side Elevation (from right):</b> Looking from the right shows a <b>1 m wide &times; 2 m tall</b> column with a horizontal step line at 1 m.",
        ],
        answer_str="Plan: 2&times;1 | Front: L-shape (2 high, 1 high) | Side: 1&times;2",
        check_str="Every hidden step edge is drawn as a solid line when visible from that side",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        24, title, "Worked Model 1", "Plans &amp; Elevations",
        m1,
        tutor_html=K.tutor_tip("Abdul", "On squared exam paper, ALWAYS check the scale (e.g. '1 square = 1 m' or '1 square = 20 cm') before counting grid squares!"),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Model 2: Identifying &amp; Sizing 3D Packaging Nets",
        question_html="A packaging designer needs flat cardboard sheets for three solids: a <b>cuboid (60 &times; 36 &times; 22 cm)</b>, a <b>triangular prism</b>, and a <b>cylinder (diameter 20 cm, height 15 cm)</b>. Identify each net and find the width of the cylinder&rsquo;s curved rectangular panel (&pi; = 3.14).",
        visual_html=_nets_svg(height_mm=42),
        steps=[
            "<b>Cuboid Net:</b> Must have <b>6 rectangular faces</b> arranged so opposite faces are equal and do not overlap when folded.",
            "<b>Triangular Prism Net:</b> Has <b>3 rectangular side faces</b> and <b>2 identical triangular ends</b> on opposite sides.",
            "<b>Cylinder Curved Panel:</b> Wraps tightly around the circular end, so its width equals the circle circumference: <b>&pi; &times; d = 3.14 &times; 20 = 62.8 cm</b>.",
        ],
        answer_str="Cuboid (6 rect) | Prism (3 rect, 2 tri) | Cylinder width = 62.8 cm",
        check_str="Count faces first: Cube/Cuboid = 6, Triangular Prism = 5, Cylinder = 3",
        tone="emerald",
        layout="stack",
    )
    p3 = _model_page(24, title, "Worked Model 2", "3D Nets", m2)
    return [p1, p2, p3]


# =============================================================================
# Topic 25: Angles in 2D Shapes & Parallel Lines
# =============================================================================
def _topic_25(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    p1 = _p1(
        25, title, kicker, photo_rel,
        caption="Topic 25 Applied Context: Roof Trusses, Fencing &amp; Parallel Beams",
        concept_html=(
            "<p>Angle calculations in Level 2 exams test core 2D geometric rules: angles on a <b>straight line (180&deg;)</b>, "
            "angles <b>around a point (360&deg;)</b>, inside <b>triangles (180&deg;)</b> and <b>quadrilaterals (360&deg;)</b>.</p>"
            "<p>When a straight line crosses <b>parallel lines</b>, spot the <b>F</b> (corresponding), <b>Z</b> (alternate), "
            "and <b>C</b> (co-interior) angle patterns.</p>"
        ),
        bp_title="2D Shapes &amp; Parallel Line Angle Rules",
        bp_badge="DfE L2.22",
        bp_tone="sky",
        bp_body=_angles_parallel_svg(height_mm=43),
        g_rule=g_rule,
        w_rule=w_rule,
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Model 1: Roof Truss Triangle &amp; Straight-Line Angles",
        question_html="An isosceles roof truss has two equal base angles. One exterior straight-line angle at the base measures <b>128&deg;</b>. Calculate the top apex angle <b>x</b> of the triangle and state your geometric reasons.",
        visual_html=V.flow_boxes([
            ("Straight Line", "180 &minus; 128 = 52&deg;", "sky"),
            ("Isosceles Base", "Both base angles = 52&deg;", "purple"),
            ("Triangle Sum", "180 &minus; (52 + 52) = 76&deg;", "emerald"),
        ]),
        steps=[
            "Angles on a straight line add to 180&deg;: interior base angle = <b>180&deg; &minus; 128&deg; = 52&deg;</b>.",
            "Because the roof triangle is isosceles, the second base angle is also <b>52&deg;</b>.",
            "Angles in a triangle total 180&deg;: top angle <b>x = 180&deg; &minus; (52&deg; + 52&deg;) = 76&deg;</b>.",
        ],
        answer_str="x = 76&deg;",
        check_str="52 + 52 + 76 = 180°",
        tone="sky",
        layout="stack",
    )
    trap32 = V.trap_pair(
        "Guessing Angles Without Reasons",
        "Writing <b>76&deg;</b> with no reason or assuming an isosceles triangle has all 3 angles equal (60&deg;).",
        "State Each Rule Clearly",
        "Write short reasons: <i>'Straight line = 180&deg;'</i>, <i>'Isosceles base angles equal'</i>, <i>'Triangle = 180&deg;'</i>.",
    )
    p2 = _model_page(25, title, "Worked Model 1", "Triangles &amp; Lines", m1, extra_html=trap32)

    m2 = V.worked_model_box(
        badge="Section B &bull; 4 Marks",
        title="Worked Model 2: Parallel Support Beams &amp; Regular Polygons",
        question_html="(a) Two parallel steel beams are crossed by a diagonal brace making an angle of <b>65&deg;</b>. Find the co-interior (<b>C-angle</b>) partner <b>y</b>.<br>(b) A gazebo roof is a <b>regular octagon (8 sides)</b>. Calculate each exterior and interior angle.",
        visual_html=V.visual_table(
            ["Shape Part", "Rule Applied", "Calculation", "Angle"],
            [
                ["(a) Parallel C-angle", "Co-interior angles sum to 180&deg;", "180&deg; &minus; 65&deg;", ("y = 115&deg;", "hl-sky")],
                ["(b) Octagon exterior", "Exterior angles sum to 360&deg;", "360&deg; &divide; 8", ("45&deg;", "hl-purple")],
                ["(b) Octagon interior", "Straight line (180&deg; &minus; exterior)", "180&deg; &minus; 45&deg;", ("135&deg;", "hl-emerald")],
            ],
        ),
        steps=[
            "Co-interior (C-shaped) angles between parallel lines sum to 180&deg;: <b>y = 180&deg; &minus; 65&deg; = 115&deg;</b>.",
            "Exterior angle of any regular n-sided polygon = <b>360&deg; &divide; n</b> &rarr; <b>360&deg; &divide; 8 = 45&deg;</b>.",
            "Interior + exterior sit on a straight line (180&deg;): <b>180&deg; &minus; 45&deg; = 135&deg;</b>.",
        ],
        answer_str="y = 115&deg; &nbsp;|&nbsp; Exterior = 45&deg;, Interior = 135&deg;",
        check_str="8 × 135° = 1,080°; (8-2)×180° = 1,080°",
        tone="emerald",
        layout="stack",
    )
    p3 = _model_page(25, title, "Worked Model 2", "Parallel Lines &amp; Polygons", m2)
    return [p1, p2, p3]


def build_extended_l2_topic_pages(
    t_num: int, title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str
) -> list[tuple[str, str]]:
    """Build Learn & Worked Model pages for the re-homed Level 2 topics (12, 23–25)."""
    builders = {
        12: _topic_12,
        23: _topic_23,
        24: _topic_24,
        25: _topic_25,
    }
    return builders[t_num](title, kicker, photo_rel, g_rule, w_rule)


def build_fdp_conversion_drill_page() -> tuple[str, str]:
    """Concise 1-page FDP Conversion & Ordering Drill connecting Topics 3 & 4."""
    tbl = V.visual_table(
        ["Fraction (Simplest)", "Decimal", "Percentage", "Quick Mental Method"],
        [
            [("1/2", "hl-sky"), "0.5", "50%", "Divide by 2 (1 &divide; 2)"],
            [("1/4 &nbsp;|&nbsp; 3/4", "hl-sky"), "0.25 &nbsp;|&nbsp; 0.75", "25% &nbsp;|&nbsp; 75%", "Halve and halve again"],
            [("1/5 &nbsp;|&nbsp; 2/5", "hl-emerald"), "0.2 &nbsp;|&nbsp; 0.4", "20% &nbsp;|&nbsp; 40%", "1/5 = 1 &divide; 5 = 0.2"],
            [("1/8 &nbsp;|&nbsp; 3/8", "hl-purple"), "0.125 &nbsp;|&nbsp; 0.375", "12.5% &nbsp;|&nbsp; 37.5%", "Half of 1/4 = 0.125"],
            [("1/10 &nbsp;|&nbsp; 1/3", "hl-amber"), "0.1 &nbsp;|&nbsp; 0.333...", "10% &nbsp;|&nbsp; 33.3%", "1/3 = 1 &divide; 3 recurring"],
        ],
    )
    bp = V.method_blueprint(
        "FDP Benchmark Equivalence Table (Level 2 Core)",
        "Topics 3 &amp; 4 Bridge",
        tbl
        + '<div style="margin-top:2mm;">'
        + V.flow_boxes([
            ("Fraction &rarr; Dec", "Top &divide; Bottom", "sky"),
            ("Dec &rarr; Percent", "&times; 100", "purple"),
            ("Compare Mixed", "Convert all to % or 3 d.p.", "emerald"),
        ])
        + "</div>",
        tone="sky",
    )
    qs = [
        {"q": "<b>FDP Drill 1:</b> Order from smallest to largest: <b>0.38, &nbsp; 3/8, &nbsp; 35%, &nbsp; 2/5</b>. Show all values converted to percentages or 3 d.p.", "marks": 3},
        {"q": "<b>FDP Drill 2:</b> A stock clearance sells <b>18 out of 40</b> jackets before noon. Express this proportion as a simplified fraction, a decimal, and a percentage.", "marks": 3},
    ]
    body = (
        K.page_title("FDP Equivalence &amp; Ordering Drill", kicker="Topics 3 &amp; 4 Bridge &bull; Fractions, Decimals &amp; Percentages", badge="FDP")
        + bp
        + K.practice_stack(qs, start=1, answer_label=None)
    )
    return ("FDP Drill", body)
