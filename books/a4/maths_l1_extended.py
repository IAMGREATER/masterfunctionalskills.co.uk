# -*- coding: utf-8 -*-
"""
books/a4/maths_l1_extended.py
=============================================================================
Website-style Visual Mathematics Learn & Worked Model pages for Extended
Statutory Level 1 Topics (Topics 29 to 37) of
MasterFunctionalSkills_Maths_Level_1_Core_Guide.pdf.

Matches maths_l1_visual.py (_p1 + _p2) with crisp inline SVGs:
  29. Square Numbers & Simple Interest                 [DfE L1.6, L1.18-19]
  30. Order of Operations (BIDMAS)                      [DfE L1.7]
  31. Formulas in Words (1- & 2-Step)                   [DfE L1.5]
  32. Equivalent, Simplifying & Mixed Fractions + FDP   [DfE L1.8-9, L1.16]
  33. Multiplying & Dividing by 10, 100 & 1,000 + Scales[DfE L1.3, L1.20]
  34. Volume of Cubes/Cuboids & Composite L-Shape Area  [DfE L1.22-23]
  35. 3D Nets, Plans & Elevations                       [DfE L1.25]
  36. Maps, Map Scales, Angles & 3-Figure Bearings      [DfE L1.21, L1.24, L1.26]
  37. Line Graphs, Pie Charts & Grouped Discrete Data   [DfE L1.27-28]
=============================================================================
"""

from __future__ import annotations

import math
import a4_kit as K
import maths_l2_visual_components as V
from maths_l1_visual import _p1, _p2


# =============================================================================
# Custom Level 1 Vector SVGs
# =============================================================================
def _scale_reading_svg(height_mm: float = 28) -> str:
    """Graduated dial/bar scale showing unlabelled intermediate divisions."""
    el = [
        '<rect x="16" y="18" width="388" height="72" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<line x1="36" y1="62" x2="384" y2="62" stroke="#0f172a" stroke-width="2.5"/>',
    ]
    # 0 to 400 in 20 steps of 20 (major every 100)
    for i in range(21):
        x = 36 + i * 17.4
        maj = (i % 5 == 0)
        y_top = 42 if maj else 50
        el.append(f'<line x1="{x:.1f}" y1="{y_top}" x2="{x:.1f}" y2="62" stroke="{"#0f172a" if maj else "#64748b"}" stroke-width="{"2.2" if maj else "1.3"}"/>')
        if maj:
            el.append(f'<text x="{x:.1f}" y="80" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">{i*20}</text>')
    # Pointer at 160 (i=8)
    px = 36 + 8 * 17.4
    el.append(f'<polygon points="{px:.1f},44 {px-5:.1f},32 {px+5:.1f},32" fill="#dc2626"/>')
    el.append(f'<text x="{px:.1f}" y="27" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="900" fill="#dc2626">160 (5 gaps = 20 per tick)</text>')
    svg = f'<svg viewBox="0 0 420 100" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _lshape_volume_svg(height_mm: float = 28) -> str:
    """Cuboid volume (5 x 3 x 2) alongside Composite L-Shape area split."""
    el = [
        # Cuboid on left
        '<polygon points="24,48 104,48 104,96 24,96" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        '<polygon points="24,48 50,28 130,28 104,48" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<polygon points="104,48 130,28 130,76 104,96" fill="#7dd3fc" stroke="#0284c7" stroke-width="2"/>',
        '<text x="64" y="112" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">Cuboid: 5m &times; 3m &times; 2m = 30 m&sup3;</text>',
        # L-shape on right
        '<polygon points="220,24 276,24 276,58 340,58 340,98 220,98" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>',
        '<line x1="276" y1="58" x2="276" y2="98" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>',
        '<text x="248" y="64" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#15803d">A</text>',
        '<text x="308" y="82" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#15803d">B</text>',
        '<text x="280" y="112" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#15803d">Split L-shape into A + B</text>',
    ]
    svg = f'<svg viewBox="0 0 380 122" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _l1_nets_elev_svg(height_mm: float = 28) -> str:
    """Cube net + Triangular Prism / Square Pyramid nets."""
    el = [
        '<text x="78" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">Cube Net (6 Squares)</text>',
        '<rect x="64" y="24" width="24" height="24" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>',
        '<rect x="40" y="48" width="24" height="24" fill="#bae6fd" stroke="#0284c7" stroke-width="1.8"/>',
        '<rect x="64" y="48" width="24" height="24" fill="#7dd3fc" stroke="#0284c7" stroke-width="1.8"/>',
        '<rect x="88" y="48" width="24" height="24" fill="#bae6fd" stroke="#0284c7" stroke-width="1.8"/>',
        '<rect x="112" y="48" width="24" height="24" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>',
        '<rect x="64" y="72" width="24" height="24" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>',
        # Triangular prism net
        '<text x="275" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#15803d">Triangular Prism Net</text>',
        '<rect x="215" y="34" width="38" height="44" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>',
        '<rect x="253" y="34" width="38" height="44" fill="#bbf7d0" stroke="#16a34a" stroke-width="1.8"/>',
        '<rect x="291" y="34" width="38" height="44" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>',
        '<polygon points="253,34 291,34 272,18" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>',
        '<polygon points="253,78 291,78 272,94" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>',
        '<text x="272" y="101" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.5" font-weight="800" fill="#15803d">2 Triangles + 3 Rectangles</text>',
    ]
    svg = f'<svg viewBox="0 0 380 104" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _map_bearing_svg(height_mm: float = 28) -> str:
    """Scale map 1 cm : 5 km alongside 8 Compass Directions & Angles."""
    el = [
        '<rect x="12" y="10" width="356" height="96" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        # Scale bar on left
        '<text x="26" y="30" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0369a1">Map Scale: 1 cm = 5 km</text>',
        '<line x1="30" y1="54" x2="150" y2="54" stroke="#0284c7" stroke-width="3"/>',
        '<circle cx="30" cy="54" r="4" fill="#0f172a"/><circle cx="150" cy="54" r="4" fill="#0f172a"/>',
        '<text x="90" y="47" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">4 cm on map</text>',
        '<text x="90" y="74" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#15803d">= 4 &times; 5 = 20 km real</text>',
        # Compass & Angle on right
        '<line x1="255" y1="86" x2="255" y2="26" stroke="#0f172a" stroke-width="2"/>',
        '<line x1="225" y1="56" x2="285" y2="56" stroke="#94a3b8" stroke-width="1.5"/>',
        '<text x="255" y="21" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="900" fill="#0f172a">N</text>',
        '<text x="294" y="59" text-anchor="start" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#475569">E</text>',
        '<text x="255" y="98" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#475569">S</text>',
        '<line x1="255" y1="56" x2="285" y2="86" stroke="#dc2626" stroke-width="2.5"/>',
        '<path d="M 255 38 A 18 18 0 0 1 271 71" fill="none" stroke="#dc2626" stroke-width="2"/>',
        '<text x="305" y="42" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#dc2626">Turn 135&deg; Clockwise</text>',
        '<text x="305" y="88" font-family="Lexend,sans-serif" font-size="9" font-weight="700" fill="#15803d">= South-East (SE)</text>',
    ]
    svg = f'<svg viewBox="0 0 380 112" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _line_pie_svg(height_mm: float = 28) -> str:
    """Temperature Line Graph alongside a 4-sector Pie Chart."""
    el = [
        # Line graph on left
        '<line x1="36" y1="86" x2="176" y2="86" stroke="#0f172a" stroke-width="2"/>',
        '<line x1="36" y1="86" x2="36" y2="22" stroke="#0f172a" stroke-width="2"/>',
        '<polyline points="48,72 78,60 108,42 138,34 168,48" fill="none" stroke="#0284c7" stroke-width="2.5"/>',
        '<circle cx="48" cy="72" r="3.5" fill="#dc2626"/><circle cx="78" cy="60" r="3.5" fill="#dc2626"/>',
        '<circle cx="108" cy="42" r="3.5" fill="#dc2626"/><circle cx="138" cy="34" r="3.5" fill="#dc2626"/><circle cx="168" cy="48" r="3.5" fill="#dc2626"/>',
        '<text x="106" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">Line Graph (Trend Over Time)</text>',
        # Pie chart on right (Half 50%, Quarter 25%, Quarter 25%)
        '<circle cx="272" cy="54" r="34" fill="#bae6fd" stroke="#0f172a" stroke-width="2"/>',
        '<path d="M 272 54 L 272 20 A 34 34 0 0 1 306 54 Z" fill="#86efac" stroke="#0f172a" stroke-width="1.8"/>',
        '<path d="M 272 54 L 306 54 A 34 34 0 0 1 272 88 Z" fill="#fde68a" stroke="#0f172a" stroke-width="1.8"/>',
        '<text x="252" y="58" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#0369a1">50%</text>',
        '<text x="288" y="44" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.5" font-weight="800" fill="#15803d">25%</text>',
        '<text x="288" y="70" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.5" font-weight="800" fill="#b45309">25%</text>',
        '<text x="272" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#15803d">Pie Chart (360&deg; Total)</text>',
    ]
    svg = f'<svg viewBox="0 0 380 110" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


# =============================================================================
# Topics 29 to 37 Builders (Level 1 Extra Exam Topics Curriculum)
# =============================================================================
def _topic_12(title, kicker, photo_rel, g_rule, w_rule):
    bp = V.cheat_grid([
        ("Square Numbers (n&sup2;)", "Multiply a number by ITSELF:<br>1&sup2;=1, 2&sup2;=4, 3&sup2;=9, 4&sup2;=16, 5&sup2;=25, 10&sup2;=100.", "sky"),
        ("Square Area", "A square tile with side 6 cm has area <b>6&sup2; = 6 &times; 6 = 36 cm&sup2;</b>.", "purple"),
        ("Simple Interest", "<b>Interest = Amount &times; Rate (%) &times; Years</b><br>(Use 5% / 10% blocks in non-calc).", "emerald"),
    ], cols=3)
    m1 = V.worked_model_box(
        badge="Section A &bull; Non-Calc",
        title="Worked Model 1: Square Numbers &amp; Simple Interest",
        question_html="(a) Work out <b>7&sup2; + 4&sup2;</b>. &emsp; (b) &pound;800 is invested at <b>5% simple interest per year</b> for <b>3 years</b>. Find total interest.",
        visual_html=V.flow_boxes([("1 Year (5%)", "&pound;800 &times; 0.05 = &pound;40", "sky"), ("3 Years", "&pound;40 &times; 3 = &pound;120", "emerald")]),
        steps=[
            "(a) Square each number first: <b>7&sup2; = 7 &times; 7 = 49</b> and <b>4&sup2; = 4 &times; 4 = 16</b> &rarr; <b>49 + 16 = 65</b>.",
            "(b) 10% of &pound;800 = &pound;80, so <b>5% = &pound;40 per year</b>. Over 3 years: <b>&pound;40 &times; 3 = &pound;120 interest</b>.",
        ],
        answer_str="65 &nbsp;|&nbsp; &pound;120 interest (&pound;920 total)",
        check_str="Never multiply 7 x 2 (that is 14, not 49!)",
        tone="sky", layout="stack",
    )
    p1 = _p1(12, title, kicker, photo_rel, "Topic 29: Square Tiles &amp; Savings Interest",
             "<p><b>Square numbers (n&sup2;)</b> multiply a whole number by itself (DfE L1.6). <b>Simple interest</b> adds the same fixed percentage of the starting amount each year (L1.18&ndash;19).</p>",
             "Square Numbers (1&sup2;–12&sup2;) &amp; Simple Interest", "DfE L1.6 &bull; L1.18", bp, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Calculator",
        title="Worked Model 2: Square Patio Paving &amp; 15% Loan Interest",
        question_html="A square patio has side length <b>9 m</b>. What is its area? Also calculate <b>15%</b> simple interest for <b>2 years</b> on a <b>&pound;1,200</b> loan.",
        visual_html="",
        steps=[
            "Square area = 9&sup2; = <b>9 &times; 9 = 81 m&sup2;</b>.",
            "10% of &pound;1,200 = &pound;120; 5% = &pound;60 &rarr; 15% per year = <b>&pound;180</b>. For 2 years = <b>&pound;360 interest</b>.",
        ],
        answer_str="81 m&sup2; &nbsp;|&nbsp; &pound;360 interest", check_str="1,200 x 0.15 x 2 = 360", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("6&sup2; to 12&sup2;", "6&sup2;=36, 7&sup2;=49, 8&sup2;=64, 9&sup2;=81, 10&sup2;=100, 11&sup2;=121, 12&sup2;=144", "sky"),
                           ("Multiples of 5%", "Find 10% (&divide;10) and 5% (half of 10%), then build 15%, 35%, etc.", "emerald")], cols=2)
    p2 = _p2(12, title, "Squares &amp; Interest", m2, "Multiplying Base by 2", "Writing 7&sup2; = 7 &times; 2 = 14.", "Multiply Number by Itself", "7&sup2; = 7 &times; 7 = 49.", bottom, g_rule, w_rule, "Always check whether the question asks for just the interest (&pound;120) or the final balance (&pound;920).")
    return [p1, p2]


def _topic_13(title, kicker, photo_rel, g_rule, w_rule):
    bp = V.flow_boxes([("B: Brackets", "( ... ) first", "sky"), ("I: Indices", "Squares e.g. 4&sup2;", "purple"), ("DM: Div/Mult", "Left to right", "amber"), ("AS: Add/Sub", "Left to right", "emerald")])
    m1 = V.worked_model_box(
        badge="Section A &bull; BIDMAS",
        title="Worked Model 1: Evaluating Multi-Step Expressions",
        question_html="Work out without a calculator: <b>(a) 6 + 4 &times; 5</b> &emsp; <b>(b) 30 &minus; (3 + 2)&sup2;</b>",
        visual_html="",
        steps=[
            "(a) Multiply BEFORE adding: <b>4 &times; 5 = 20</b>, then <b>6 + 20 = 26</b> (NOT 10 &times; 5 = 50!).",
            "(b) Brackets first: <b>3 + 2 = 5</b>; Indices next: <b>5&sup2; = 25</b>; Subtract last: <b>30 &minus; 25 = 5</b>.",
        ],
        answer_str="(a) 26 &nbsp;|&nbsp; (b) 5", check_str="Follow B-I-DM-AS strictly", tone="sky", layout="stack",
    )
    p1 = _p1(13, title, kicker, photo_rel, "Topic 30: Order of Operations (BIDMAS)",
             "<p><b>BIDMAS</b> sets the universal order for calculations (DfE L1.7): <b>B</b>rackets, <b>I</b>ndices, <b>D</b>ivision &amp; <b>M</b>ultiplication (left to right), <b>A</b>ddition &amp; <b>S</b>ubtraction (left to right).</p>",
             "BIDMAS Priority Ladder", "DfE L1.7", bp, m1)
    m2 = V.worked_model_box(
        badge="Section A &bull; Challenge",
        title="Worked Model 2: Left-to-Right Equal Rank Rule",
        question_html="Calculate: <b>24 &divide; 4 &times; 3 + 7</b>",
        visual_html="",
        steps=[
            "Division and Multiplication rank equally &mdash; work left to right: <b>24 &divide; 4 = 6</b>, then <b>6 &times; 3 = 18</b>.",
            "Add last: <b>18 + 7 = 25</b>.",
        ],
        answer_str="25", check_str="(24 / 4) x 3 + 7 = 18 + 7 = 25", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("Equal Rank: D &amp; M", "Do whichever comes first from LEFT to RIGHT.", "sky"),
                           ("Equal Rank: A &amp; S", "For 20 &minus; 8 + 3, do 20 &minus; 8 = 12, then 12 + 3 = 15.", "amber")], cols=2)
    p2 = _p2(13, title, "BIDMAS Priority", m2, "Adding Before Dividing", "Doing 18 &minus; 6 &divide; 2 as 12 &divide; 2 = 6.", "Divide Before Subtracting", "6 &divide; 2 = 3, then 18 &minus; 3 = 15.", bottom, g_rule, w_rule, "Underline the operation you are doing on each line so you never lose your place.")
    return [p1, p2]


def _topic_14(title, kicker, photo_rel, g_rule, w_rule):
    bp = V.flow_boxes([("1. Read Rule", "Pay = 30 + 14 &times; hrs", "sky"), ("2. Swap Words", "Pay = 30 + 14 &times; 5", "purple"), ("3. BIDMAS", "30 + 70 = &pound;100", "emerald")])
    m1 = V.worked_model_box(
        badge="Section B &bull; 1- & 2-Step",
        title="Worked Model 1: Catering Roast Time Word Formula",
        question_html="A kitchen guide gives the cooking time rule: <b>Minutes = (40 &times; weight in kg) + 25</b>. Find the cooking time for a <b>3.5 kg</b> joint.",
        visual_html="",
        steps=[
            "Substitute weight = 3.5 kg: <b>40 &times; 3.5 = 140 minutes</b>.",
            "Add the extra 25 minutes: <b>140 + 25 = 165 minutes (2 hrs 45 mins)</b>.",
        ],
        answer_str="165 minutes (2 h 45 m)", check_str="40 x 3 = 120; 40 x 0.5 = 20; 120+20+25 = 165", tone="sky", layout="stack",
    )
    p1 = _p1(14, title, kicker, photo_rel, "Topic 31: Everyday Workplace Word Formulae",
             "<p>Level 1 tests <b>1-step and 2-step formulas written in words</b> (DfE L1.5). Replace each word label with its number and follow BIDMAS.</p>",
             "3-Step Word Formula Method", "DfE L1.5", bp, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Reverse Formula",
        title="Worked Model 2: Van Hire Charge &amp; Working Backwards",
        question_html="Van hire costs: <b>Total (&pound;) = 45 + (30 &times; days)</b>. A customer pays <b>&pound;195</b>. How many days did they hire the van?",
        visual_html="",
        steps=[
            "Subtract the fixed &pound;45 fee first: <b>195 &minus; 45 = &pound;150</b>.",
            "Divide by the &pound;30 daily rate: <b>150 &divide; 30 = 5 days</b>.",
        ],
        answer_str="5 days", check_str="45 + (30 x 5) = 45 + 150 = £195", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("2-Step Forward", "Multiply first, then add/subtract fixed fee.", "sky"),
                           ("Working Backwards", "Undo in reverse: subtract fixed fee first, then divide.", "purple")], cols=2)
    p2 = _p2(14, title, "1- &amp; 2-Step Formulae", m2, "Dividing Before Subtracting Fee", "Calculating 195 &divide; 30 first when reversing.", "Subtract Fixed Fee First", "195 &minus; 45 = 150, then 150 &divide; 30 = 5 days.", bottom, g_rule, w_rule, "Always state units (e.g. &pound;, minutes, days) in your final answer.")
    return [p1, p2]


def _topic_15(title, kicker, photo_rel, g_rule, w_rule):
    tbl = V.visual_table(
        ["Fraction", "Decimal", "Percentage"],
        [["1/2", "0.5", "50%"], ["1/4 &nbsp;|&nbsp; 3/4", "0.25 &nbsp;|&nbsp; 0.75", "25% &nbsp;|&nbsp; 75%"],
         ["1/5 &nbsp;|&nbsp; 2/5", "0.2 &nbsp;|&nbsp; 0.4", "20% &nbsp;|&nbsp; 40%"], ["1/10 &nbsp;|&nbsp; 3/10", "0.1 &nbsp;|&nbsp; 0.3", "10% &nbsp;|&nbsp; 30%"]],
    )
    m1 = V.worked_model_box(
        badge="Section A &bull; L1.8–L1.16",
        title="Worked Model 1: Simplifying, Mixed Numbers &amp; FDP Ordering",
        question_html="(a) Write <b>14/4</b> as a mixed number in simplest form. &emsp; (b) Order smallest first: <b>3/5, &nbsp; 0.58, &nbsp; 62%</b>.",
        visual_html="",
        steps=[
            "(a) 14 &divide; 4 = 3 remainder 2 &rarr; <b>3 2/4</b>, simplify 2/4 &divide; 2 = <b>3 1/2</b>.",
            "(b) Convert all to percentages: <b>3/5 = 60%</b>, <b>0.58 = 58%</b>, <b>62% = 62%</b> &rarr; Order: <b>0.58, 3/5, 62%</b>.",
        ],
        answer_str="3 1/2 &nbsp;|&nbsp; 0.58, 3/5, 62%", check_str="3/5 = 6/10 = 60%", tone="sky", layout="stack",
    )
    p1 = _p1(15, title, kicker, photo_rel, "Topic 32: Equivalent Fractions &amp; FDP",
             "<p>Equivalent fractions multiply/divide top and bottom by the same number. Convert mixed fractions, decimals, and percentages into <b>one matching format</b> (usually %) to compare them (DfE L1.16).</p>",
             "Core Level 1 FDP Equivalence Table", "DfE L1.8 &bull; L1.16", tbl, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Equivalent",
        title="Worked Model 2: Expressing One Quantity as a Fraction &amp; %",
        question_html="In a warehouse shift, <b>18 out of 40</b> parcels are express priority. Write this as a simplified fraction and a percentage.",
        visual_html="",
        steps=[
            "Write as fraction and divide top &amp; bottom by 2: <b>18/40 = 9/20</b>.",
            "Scale denominator to 100 (&times; 5): <b>(9 &times; 5) / (20 &times; 5) = 45/100 = 45%</b>.",
        ],
        answer_str="9/20 and 45%", check_str="18 / 40 = 0.45 = 45%", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("Mixed &harr; Improper", "2 3/4 = (2&times;4+3)/4 = 11/4.", "sky"),
                           ("FDP Rule", "Fraction &rarr; %: Top &divide; Bottom &times; 100.", "purple")], cols=2)
    p2 = _p2(15, title, "FDP Equivalence", m2, "Comparing Different Formats", "Guessing 0.58 &gt; 3/5 because 58 &gt; 3.", "Convert All to Percentages", "0.58 = 58% and 3/5 = 60%, so 3/5 is larger.", bottom, g_rule, w_rule, "Write your ordered list using the ORIGINAL numbers from the question.")
    return [p1, p2]


def _topic_16(title, kicker, photo_rel, g_rule, w_rule):
    bp = (
        V.flow_boxes([("&times; 10 / 100 / 1,000", "Shift LEFT 1, 2, 3 places", "sky"),
                      ("&divide; 10 / 100 / 1,000", "Shift RIGHT 1, 2, 3 places", "emerald")])
        + '<div style="margin-top:2mm;">' + _scale_reading_svg(height_mm=24) + "</div>"
    )
    m1 = V.worked_model_box(
        badge="Section A &bull; Place Value",
        title="Worked Model 1: Powers of 10 &amp; Intermediate Scale Ticks",
        question_html="(a) Calculate <b>0.65 &times; 1,000</b> and <b>4,200 &divide; 100</b>. &emsp; (b) On the scale above (0 to 100 in 5 gaps), find the value of 3 ticks past 100.",
        visual_html="",
        steps=[
            "(a) Shift 3 places left: <b>0.65 &times; 1,000 = 650</b>; shift 2 places right: <b>4,200 &divide; 100 = 42</b>.",
            "(b) Step per tick = 100 &divide; 5 gaps = <b>20 per tick</b>. 3 ticks past 100 = 100 + (3 &times; 20) = <b>160</b>.",
        ],
        answer_str="650, 42 &nbsp;|&nbsp; 160", check_str="5 ticks x 20 = 100 gap", tone="sky", layout="stack",
    )
    p1 = _p1(16, title, kicker, photo_rel, "Topic 33: Powers of 10 &amp; Unnumbered Scales",
             "<p>Multiplying/dividing by <b>10, 100, and 1,000</b> shifts digits 1, 2, or 3 columns (DfE L1.3). To read unnumbered scales (L1.20), divide the labelled jump by the number of equal gaps.</p>",
             "Powers of 10 Shift &amp; Scale-Division Gauge", "DfE L1.3 &bull; L1.20", bp, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Scales",
        title="Worked Model 2: Reading a Thermometer with 2&deg;C Ticks",
        question_html="Between <b>10&deg;C</b> and <b>20&deg;C</b> on a fridge thermometer there are <b>5 equal spaces</b>. The pointer sits <b>2 ticks below 20&deg;C</b>. What is the temperature?",
        visual_html="",
        steps=[
            "Jump = 20 &minus; 10 = 10&deg;C. Divide by 5 spaces: <b>10 &divide; 5 = 2&deg;C per tick</b>.",
            "Two ticks below 20&deg;C: <b>20 &minus; (2 &times; 2) = 16&deg;C</b>.",
        ],
        answer_str="16&deg;C", check_str="10 + 2 + 2 + 2 = 16°C", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("Zero Rule (&times;1,000)", "3.4 &times; 1,000 = 3,400 (NOT 3.4000!).", "sky"),
                           ("Gap Formula", "1 Tick = (Big Jump) &divide; (Number of Gaps).", "purple")], cols=2)
    p2 = _p2(16, title, "10/100/1,000 &amp; Scales", m2, "Assuming Every Tick Is 1", "Reading 2 ticks below 20&deg;C as 18&deg;C without checking gaps.", "Count Gaps Between Labels", "10 &divide; 5 gaps = 2&deg;C per tick &rarr; 20 &minus; 4 = 16&deg;C.", bottom, g_rule, w_rule, "Count the SPACES between labelled numbers, not the lines!")
    return [p1, p2]


def _topic_27(title, kicker, photo_rel, g_rule, w_rule):
    bp = _lshape_volume_svg(height_mm=27)
    m1 = V.worked_model_box(
        badge="Section B &bull; L1.22–23",
        title="Worked Model 1: Cuboid Aquarium Volume &amp; Capacity",
        question_html="A rectangular aquarium measures <b>80 cm</b> long, <b>30 cm</b> wide, and <b>40 cm</b> high. Calculate its volume in <b>cm&sup3;</b> and in <b>litres</b> (1,000 cm&sup3; = 1 litre).",
        visual_html="",
        steps=[
            "Volume = length &times; width &times; height = <b>80 &times; 30 &times; 40 = 96,000 cm&sup3;</b>.",
            "Convert to litres: <b>96,000 &divide; 1,000 = 96 litres</b>.",
        ],
        answer_str="96,000 cm&sup3; (96 litres)", check_str="8 x 3 x 4 = 96", tone="sky", layout="stack",
    )
    p1 = _p1(27, title, kicker, photo_rel, "Topic 34: Volume &amp; Composite L-Shapes",
             "<p><b>Volume</b> measures 3D space inside a cube or cuboid: <b>V = length &times; width &times; height</b> (cm&sup3; or m&sup3;, DfE L1.23). For <b>L-shapes</b>, split into two clean rectangles A and B, then add their areas.</p>",
             "Cuboid Volume &amp; L-Shape Split Blueprint", "DfE L1.22 &bull; L1.23", bp, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Composite Area",
        title="Worked Model 2: Composite L-Shape Office Floor Area",
        question_html="An L-shaped office has outer sides <b>10 m</b> and <b>7 m</b>, with a missing corner cutout measuring <b>4 m</b> by <b>3 m</b>. Calculate the floor area.",
        visual_html="",
        steps=[
            "Full rectangle area = <b>10 &times; 7 = 70 m&sup2;</b>.",
            "Subtract cutout rectangle = <b>4 &times; 3 = 12 m&sup2;</b> &rarr; Net area = <b>70 &minus; 12 = 58 m&sup2;</b>.",
        ],
        answer_str="58 m&sup2;", check_str="Split check: (6x7)+(4x4) = 42+16 = 58 m²", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("Volume Units", "1,000 cm&sup3; = 1 litre | 1 m&sup3; = 1,000 litres.", "sky"),
                           ("L-Shape Check", "Check missing lengths before multiplying.", "emerald")], cols=2)
    p2 = _p2(27, title, "Volume &amp; L-Shapes", m2, "Adding Sides Instead of Multiplying", "Computing volume as 80 + 30 + 40.", "Multiply All 3 Dimensions", "V = 80 &times; 30 &times; 40 = 96,000 cm&sup3;.", bottom, g_rule, w_rule, "All 3 dimensions MUST be in the same unit (all cm or all m) before multiplying.")
    return [p1, p2]


def _topic_28(title, kicker, photo_rel, g_rule, w_rule):
    bp = _l1_nets_elev_svg(height_mm=27)
    m1 = V.worked_model_box(
        badge="Section B &bull; L1.25",
        title="Worked Model 1: Matching 2D Nets to 3D Solids",
        question_html="A packaging factory cuts flat nets: Net A has <b>6 equal squares</b>; Net B has <b>2 triangles and 3 rectangles</b>. Name Solids A and B.",
        visual_html="",
        steps=[
            "Net A has 6 identical squares &rarr; <b>Cube</b>.",
            "Net B has 2 triangular ends joined by 3 rectangular faces &rarr; <b>Triangular prism</b>.",
        ],
        answer_str="Net A = Cube &nbsp;|&nbsp; Net B = Triangular Prism", check_str="Count total faces on the net first", tone="sky", layout="stack",
    )
    p1 = _p1(28, title, kicker, photo_rel, "Topic 35: 2D Nets &amp; Recognising 3D Shapes",
             "<p>A <b>net</b> is a flat 2D pattern that folds up into a 3D shape (DfE L1.25). Count the flat <b>faces</b>, straight <b>edges</b>, and corners (<b>vertices</b>) to recognise any 3D solid.</p>",
             "2D Nets &amp; 3D Shape Properties", "DfE L1.25", bp, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Faces &amp; Edges",
        title="Worked Model 2: Counting Faces, Edges &amp; Vertices of a Gift Box",
        question_html="A cardboard gift box net has <b>2 squares (6 cm &times; 6 cm)</b> and <b>4 rectangles (12 cm &times; 6 cm)</b>. Name the 3D shape and state how many faces, edges, and vertices it has.",
        visual_html="",
        steps=[
            "2 square ends + 4 rectangular sides fold into a <b>Cuboid</b>.",
            "Every cuboid has <b>6 faces</b>, <b>12 edges</b>, and <b>8 vertices (corners)</b>.",
        ],
        answer_str="Cuboid | 6 faces, 12 edges, 8 vertices", check_str="Opposite faces on a cuboid are identical", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("Common Nets", "Cube = 6 squares | Cuboid = 6 rectangles | Pyramid = 1 sq + 4 tri.", "sky"),
                           ("Faces, Edges, Vertices", "Faces = flat sides &bull; Edges = straight lines &bull; Vertices = corners.", "purple")], cols=2)
    p2 = _p2(28, title, "2D Nets &amp; 3D Shapes", m2, "Mixing Up Faces and Edges", "Counting corners instead of flat sides when identifying a net.", "Count Every Flat Face First", "Match the exact 2D shapes in the net (squares, rectangles, triangles) to the 3D solid.", bottom, g_rule, w_rule, "Check that opposite faces in a cuboid net are separated by one face so they do not overlap when folded.")
    return [p1, p2]


def _topic_29(title, kicker, photo_rel, g_rule, w_rule):
    bp = _map_bearing_svg(height_mm=27)
    m1 = V.worked_model_box(
        badge="Section B &bull; L1.21 &amp; L1.26",
        title="Worked Model 1: Map Scales &amp; Compass Directions",
        question_html="(a) On a <b>1 cm : 5 km</b> map, two clinics are <b>4.5 cm</b> apart. Find the real distance. &emsp; (b) A walker faces North, turns clockwise to East, then turns halfway to South (135&deg; total). Which compass direction are they facing?",
        visual_html="",
        steps=[
            "(a) Multiply map cm by 5 km: <b>4.5 &times; 5 = 22.5 km</b>.",
            "(b) North to East = 90&deg;; halfway to South (+45&deg;) = <b>South-East (SE)</b>.",
        ],
        answer_str="22.5 km &nbsp;|&nbsp; South-East (SE)", check_str="SE is halfway between East and South", tone="sky", layout="stack",
    )
    p1 = _p1(29, title, kicker, photo_rel, "Topic 36: Maps, Scale Drawings, Angles &amp; Compass Directions",
             "<p><b>Map scales</b> convert paper centimetres into real metres or kilometres (DfE L1.21). Use the <b>8 compass points</b> (N, NE, E, SE, S, SW, W, NW) and angles in degrees (90&deg; quarter turn, 180&deg; half turn) to describe direction (L1.26).</p>",
             "Map Scale &amp; Compass Turn Guide", "DfE L1.21 &bull; L1.24 &bull; L1.26", bp, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Ratio Scale",
        title="Worked Model 2: Scale Ratio 1 : 200 &amp; Straight-Line Angles",
        question_html="(a) On a <b>1 : 200</b> building plan, a hallway is <b>6.5 cm</b> long. Find the real length in metres. &emsp; (b) Two angles on a straight line are 124&deg; and x. Find x.",
        visual_html="",
        steps=[
            "(a) Real cm = 6.5 &times; 200 = 1,300 cm &rarr; divide by 100 = <b>13 m</b>.",
            "(b) Straight line = 180&deg; &rarr; <b>x = 180&deg; &minus; 124&deg; = 56&deg;</b>.",
        ],
        answer_str="13 m &nbsp;|&nbsp; x = 56&deg;", check_str="13 m = 1,300 cm; 1,300 / 200 = 6.5 cm", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("Compass Turns", "90&deg; = quarter turn &bull; 180&deg; = half turn &bull; 45&deg; = eighth turn.", "sky"),
                           ("Protractor Tip", "Put centre crosshair on corner; read from the 0&deg; line.", "amber")], cols=2)
    p2 = _p2(29, title, "Scales &amp; Compass", m2, "Turning the Wrong Way", "Confusing clockwise (right, N &rarr; E) with anti-clockwise (left, N &rarr; W).", "Follow a Clock Face", "12 is North, 3 is East, 6 is South, 9 is West &mdash; clockwise turns right.", bottom, g_rule, w_rule, "For 1 : N scale ratios, 1 cm on paper = N cm in real life (divide by 100 to convert cm to metres).")
    return [p1, p2]


def _topic_37(title, kicker, photo_rel, g_rule, w_rule):
    bp = _line_pie_svg(height_mm=27)
    m1 = V.worked_model_box(
        badge="Section B &bull; L1.27–28",
        title="Worked Model 1: Line Graphs &amp; Pie Chart Proportions",
        question_html="(a) On a pie chart of <b>80 staff</b>, the Walk sector is a <b>90&deg; quarter circle (25%)</b>. How many staff walk? &emsp; (b) A clinic grouped waiting times: <b>0&ndash;9 mins: 12</b>, <b>10&ndash;19 mins: 18</b>, <b>20&ndash;29 mins: 10</b>. How many waited under 20 mins?",
        visual_html="",
        steps=[
            "(a) Quarter of 80 = <b>80 &divide; 4 = 20 staff</b>.",
            "(b) Combine the first two discrete groups (0&ndash;9 and 10&ndash;19): <b>12 + 18 = 30 patients</b>.",
        ],
        answer_str="20 staff &nbsp;|&nbsp; 30 patients", check_str="Total patients = 12+18+10 = 40", tone="sky", layout="stack",
    )
    p1 = _p1(37, title, kicker, photo_rel, "Topic 37: Line Graphs, Pie Charts &amp; Grouped Data",
             "<p><b>Line graphs</b> track continuous changes over time (DfE L1.27). <b>Pie charts</b> show proportions of a 360&deg; circle. <b>Grouped discrete tables</b> (L1.28) sort counts into non-overlapping intervals like 0&ndash;9, 10&ndash;19.</p>",
             "Line Graphs, Pie Charts &amp; Grouped Data", "DfE L1.27 &bull; L1.28", bp, m1)
    m2 = V.worked_model_box(
        badge="Section B &bull; Pie &amp; Line",
        title="Worked Model 2: Calculating Pie Angles &amp; Reading Line Trends",
        question_html="In a survey of <b>60 customers</b>, <b>15</b> chose Online, <b>30</b> chose In-Store, and <b>15</b> chose Phone. Calculate each pie chart sector angle.",
        visual_html="",
        steps=[
            "Find degrees per customer: <b>360&deg; &divide; 60 = 6&deg; per customer</b>.",
            "Online = 15 &times; 6&deg; = <b>90&deg;</b>; In-Store = 30 &times; 6&deg; = <b>180&deg;</b>; Phone = 15 &times; 6&deg; = <b>90&deg;</b>.",
        ],
        answer_str="Online 90&deg;, In-Store 180&deg;, Phone 90&deg;", check_str="90 + 180 + 90 = 360°", tone="emerald", layout="stack",
    )
    bottom = V.cheat_grid([("Pie Chart Check", "All sector angles must sum to <b>360&deg;</b>.", "sky"),
                           ("Discrete Intervals", "Groups must not overlap: use 0&ndash;9, 10&ndash;19 (not 0&ndash;10, 10&ndash;20).", "emerald")], cols=2)
    p2 = _p2(37, title, "Charts &amp; Grouped Data", m2, "Leaving Pie Angles Unchecked", "Forgetting to check that calculated sector angles add up to 360&deg;.", "Always Check Total = 360&deg;", "Divide 360&deg; by total frequency first to get degrees per item.", bottom, g_rule, w_rule, "On a line graph, use straight ruled drop-down lines to read values between axis labels.")
    return [p1, p2]


def build_extended_l1_topic_pages(
    t_num: int, title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str
) -> list[tuple[str, str]]:
    """Build Learn & Worked Model pages for extended Level 1 Topics 29–37."""
    builders = {
        12: _topic_12, 13: _topic_13, 14: _topic_14,
        15: _topic_15, 16: _topic_16, 27: _topic_27,
        28: _topic_28, 29: _topic_29, 37: _topic_37,
    }
    return builders[t_num](title, kicker, photo_rel, g_rule, w_rule)
