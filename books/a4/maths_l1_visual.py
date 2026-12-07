# -*- coding: utf-8 -*-
"""
books/a4/maths_l1_visual.py
=============================================================================
Website-style Visual Mathematics Learn & Worked Model pages for ALL 28 topics
of MasterFunctionalSkills_Maths_Level_1_Core_Guide.pdf.

Matches the approved Level 2 Core Guide visual standard using
maths_l2_visual_components (V) and a4_kit (K), strictly adhering to the
Pearson Edexcel Functional Skills Mathematics Level 1 curriculum.

Exports:
    build_l1_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        -> list[tuple[str, str]]
=============================================================================
"""

from __future__ import annotations

import a4_kit as K
import maths_l2_visual_components as V


# =============================================================================
# Shared Page Shells & Compact Level-1 SVG Helpers
# =============================================================================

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
    model1_html: str,
    bp_tone: str = "sky",
) -> tuple[str, str]:
    """Visual Page 1: Concept Banner + Visual Method Blueprint + Worked Model 1."""
    body = (
        K.page_title(title, kicker=kicker, badge=t_num)
        + V.concept_banner(photo_rel, caption, concept_html)
        + V.method_blueprint(bp_title, bp_badge, bp_body, tone=bp_tone)
        + model1_html
    )
    return ("Learn &bull; Visual Method", body)


def _p2(
    t_num: int,
    title: str,
    sub_kicker: str,
    model2_html: str,
    bad_title: str,
    bad_html: str,
    good_title: str,
    good_html: str,
    bottom_html: str,
    g_rule: str,
    w_rule: str,
    tutor_note: str,
) -> tuple[str, str]:
    """Visual Page 2: Worked Model 2 + Wrong/Right Exam Trap + Cheat Grid or Drills."""
    trap_block = V.trap_pair(bad_title, bad_html, good_title, good_html)
    rules_block = K.tip_pair(g_rule, w_rule, golden_title="Remember!", watch_title="Watch Out!")
    tutor_block = K.tutor_tip("Subi", tutor_note, kicker="STUDY TIP")
    body = (
        K.page_title(f"{title}: Worked Model &amp; Traps", kicker=f"Topic {t_num} &bull; {sub_kicker}", badge=f"W{t_num}")
        + model2_html
        + trap_block
        + bottom_html
        + rules_block
        + tutor_block
    )
    return ("Worked Model &amp; Traps", body)


def _rect_svg(w_lbl: str, h_lbl: str, area_lbl: str = "", fill: str = "#e0f2fe", stroke: str = "#0284c7", grid: bool = False, height_mm: float = 28, cols_split: float = 4.5, rows_split: int = 3) -> str:
    """Crisp dimensioned rectangle SVG, optional accurate square/fractional grid overlay."""
    lines = []
    if grid:
        col_w = 210.0 / cols_split
        c_i = 1
        while c_i * col_w < 209.5:
            gx = 45.0 + c_i * col_w
            lines.append(f'<line x1="{gx:.1f}" y1="30" x2="{gx:.1f}" y2="120" stroke="#16a34a" stroke-opacity="0.35" stroke-width="1.2"/>')
            c_i += 1
        row_h = 90.0 / rows_split
        for r_i in range(1, rows_split):
            gy = 30.0 + r_i * row_h
            lines.append(f'<line x1="45" y1="{gy:.1f}" x2="255" y2="{gy:.1f}" stroke="#16a34a" stroke-opacity="0.35" stroke-width="1.2"/>')
    if area_lbl:
        if len(area_lbl) > 22 and "=" in area_lbl:
            parts = area_lbl.rsplit("=", 1)
            mid_txt = (
                f'<rect x="64" y="56" width="172" height="38" rx="6" fill="#ffffff" fill-opacity="0.9"/>'
                f'<text x="150" y="72" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.8" font-weight="900" fill="#0369a1">{parts[0].strip()}</text>'
                f'<text x="150" y="88" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#0369a1">= {parts[1].strip()}</text>'
            )
        else:
            mid_txt = (
                f'<rect x="64" y="64" width="172" height="22" rx="6" fill="#ffffff" fill-opacity="0.9"/>'
                f'<text x="150" y="79" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#0369a1">{area_lbl}</text>'
            )
    else:
        mid_txt = ""
    svg = (
        f'<svg viewBox="0 0 300 155" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<rect x="45" y="30" width="210" height="90" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
        f'{"".join(lines)}{mid_txt}'
        f'<text x="150" y="21" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">{w_lbl}</text>'
        f'<text x="150" y="140" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="700" fill="#475569">{w_lbl}</text>'
        f'<text x="36" y="79" text-anchor="end" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{h_lbl}</text>'
        f'<text x="263" y="79" font-family="Lexend,sans-serif" font-size="11.5" font-weight="700" fill="#dc2626">{h_lbl}</text>'
        f'</svg>'
    )
    return V.svg_wrap(svg)


def _jug_svg(level_ml: int, max_ml: int = 1000, label: str = "1,000 ml = 1 litre", height_mm: float = 34) -> str:
    """Graduated measuring jug SVG for capacity conversions (handle on left, scale labels clean on right)."""
    fill_h = max(8.0, min(92.0, (level_ml / max_ml) * 92.0))
    fill_y = 128.0 - fill_h
    ticks = []
    for ml, txt in [(1000, "1,000 ml (1 L)"), (750, "750 ml"), (500, "500 ml (0.5 L)"), (250, "250 ml")]:
        ty = 128.0 - (ml / max_ml) * 92.0
        ticks.append(f'<line x1="125" y1="{ty:.1f}" x2="148" y2="{ty:.1f}" stroke="#0f172a" stroke-width="1.8"/>')
        ticks.append(f'<text x="154" y="{ty+4:.1f}" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">{txt}</text>')
    svg = (
        f'<svg viewBox="18 22 250 135" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<rect x="52" y="{fill_y:.1f}" width="96" height="{fill_h:.1f}" fill="#bae6fd"/>'
        f'<path d="M 44 28 L 52 34 L 52 128 L 148 128 L 148 34 L 154 28" fill="none" stroke="#0284c7" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="M 52 48 C 26 48 26 104 52 104" fill="none" stroke="#0284c7" stroke-width="3"/>'
        f'{"".join(ticks)}'
        f'<text x="100" y="148" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#0369a1">{label}</text>'
        f'</svg>'
    )
    return V.svg_wrap(svg)


def _angles_overview_svg(height_mm: float = 28) -> str:
    """Three core Level 1 angle types side-by-side: Acute, Right (90 deg), Obtuse."""
    svg = (
        f'<svg viewBox="0 0 460 135" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<line x1="28" y1="95" x2="122" y2="95" stroke="#0284c7" stroke-width="3"/>'
        f'<line x1="28" y1="95" x2="96" y2="38" stroke="#0284c7" stroke-width="3"/>'
        f'<path d="M 60 95 A 32 32 0 0 0 52 75" fill="none" stroke="#16a34a" stroke-width="2.5"/>'
        f'<text x="75" y="118" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#0369a1">Acute (&lt; 90&deg;)</text>'
        f'<line x1="185" y1="95" x2="275" y2="95" stroke="#0284c7" stroke-width="3"/>'
        f'<line x1="185" y1="95" x2="185" y2="25" stroke="#0284c7" stroke-width="3"/>'
        f'<rect x="185" y="79" width="16" height="16" fill="#fef3c7" stroke="#dc2626" stroke-width="2.2"/>'
        f'<text x="230" y="118" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#dc2626">Right (= 90&deg;)</text>'
        f'<line x1="365" y1="95" x2="438" y2="95" stroke="#0284c7" stroke-width="3"/>'
        f'<line x1="365" y1="95" x2="318" y2="40" stroke="#0284c7" stroke-width="3"/>'
        f'<path d="M 395 95 A 30 30 0 0 0 345 72" fill="none" stroke="#7e22ce" stroke-width="2.5"/>'
        f'<text x="378" y="118" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#7e22ce">Obtuse (90&deg;&ndash;180&deg;)</text>'
        f'</svg>'
    )
    return V.svg_wrap(svg)


def _straight_angle_svg(given_deg: int, missing_lbl: str = "x", height_mm: float = 30) -> str:
    """Straight line 180 degree angle diagram with missing angle x."""
    svg = (
        f'<svg viewBox="0 0 280 140" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<line x1="26" y1="104" x2="254" y2="104" stroke="#0f172a" stroke-width="3"/>'
        f'<line x1="140" y1="104" x2="195" y2="30" stroke="#0284c7" stroke-width="3"/>'
        f'<path d="M 105 104 A 35 35 0 0 1 161 76" fill="none" stroke="#dc2626" stroke-width="2.6"/>'
        f'<path d="M 161 76 A 35 35 0 0 1 175 104" fill="none" stroke="#16a34a" stroke-width="2.6"/>'
        f'<circle cx="140" cy="104" r="4" fill="#0f172a"/>'
        f'<text x="108" y="66" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13" font-weight="900" fill="#dc2626">{missing_lbl} = ?</text>'
        f'<text x="196" y="88" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13" font-weight="900" fill="#15803d">{given_deg}&deg;</text>'
        f'<text x="140" y="128" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#334155">Straight line = 180&deg;</text>'
        f'</svg>'
    )
    return V.svg_wrap(svg)


def _pictogram_svg(rows: list[tuple[str, float, str]], key_text: str, height_mm: float = 30) -> str:
    """Crisp SVG pictogram supporting whole, half, and quarter circles."""
    row_h = 30
    H = 32 + len(rows) * row_h + 24
    W = 360
    el = [f'<rect x="8" y="6" width="{W-16}" height="{H-12}" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>']
    for idx, (lbl, val, col) in enumerate(rows):
        cy = 24 + idx * row_h
        el.append(f'<text x="20" y="{cy+4}" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0f172a">{lbl}</text>')
        full = int(val)
        frac = val - full
        sx = 128
        r = 9.5
        for i in range(full):
            cx = sx + i * 26
            el.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="#0f172a" stroke-width="1.4"/>')
        if 0.45 <= frac < 0.65:
            cx = sx + full * 26
            el.append(f'<path d="M {cx} {cy-r} A {r} {r} 0 0 0 {cx} {cy+r} Z" fill="{col}" stroke="#0f172a" stroke-width="1.4"/>')
        elif 0.2 <= frac < 0.45:
            cx = sx + full * 26
            el.append(f'<path d="M {cx} {cy} L {cx} {cy-r} A {r} {r} 0 0 1 {cx+r} {cy} Z" fill="{col}" stroke="#0f172a" stroke-width="1.4"/>')
        elif frac >= 0.65:
            cx = sx + full * 26
            el.append(f'<path d="M {cx} {cy} L {cx} {cy-r} A {r} {r} 0 1 1 {cx-r} {cy} Z" fill="{col}" stroke="#0f172a" stroke-width="1.4"/>')
    ky = H - 17
    el.append(f'<circle cx="96" cy="{ky-4}" r="7.5" fill="#0284c7" stroke="#0f172a" stroke-width="1.4"/>')
    el.append(f'<text x="112" y="{ky}" font-family="Lexend,sans-serif" font-size="10.8" font-weight="900" fill="#0369a1">Key: {key_text}</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _tally_svg(count: int, label: str = "Tally", height_mm: float = 6.2) -> str:
    """Inline SVG five-bar gate tally marks for any count."""
    bundles = count // 5
    rem = count % 5
    W = max(90, bundles * 34 + rem * 7 + 16)
    el = []
    x = 8
    for _ in range(bundles):
        for j in range(4):
            el.append(f'<line x1="{x + j*6}" y1="6" x2="{x + j*6}" y2="26" stroke="#0f172a" stroke-width="2.2" stroke-linecap="round"/>')
        el.append(f'<line x1="{x-3}" y1="23" x2="{x+21}" y2="9" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>')
        x += 34
    for j in range(rem):
        el.append(f'<line x1="{x + j*6}" y1="6" x2="{x + j*6}" y2="26" stroke="#0284c7" stroke-width="2.2" stroke-linecap="round"/>')
    return f'<svg viewBox="0 0 {W} 32" style="height:{height_mm}mm;width:auto;vertical-align:middle;" xmlns="http://www.w3.org/2000/svg" aria-label="{label}">{"".join(el)}</svg>'


# =============================================================================
# Topic Builders 1..28
# =============================================================================

def _topic_1(title, kicker, photo_rel, g_rule, w_rule):
    pv_table = V.visual_table(
        ["HTh", "TTh", "Th", "H", "T", "U"],
        [
            ["&times;100,000", "&times;10,000", "&times;1,000", "&times;100", "&times;10", "&times;1"],
            [("7", "hl-sky"), ("0", "hl-amber"), ("4", "hl-sky"), ("0", "hl-amber"), ("9", "hl-emerald"), ("2", "hl-emerald")],
        ],
    )
    m1_table = V.visual_table(
        ["Value", "HTh", "TTh", "Th", "H", "T", "U", "Rank"],
        [
            ["48,210", "&minus;", "4", "8", ("2", "hl-purple"), "1", "0", ("3rd", "hl-purple")],
            ["40,890", "&minus;", "4", ("0", "hl-emerald"), "8", "9", "0", ("1st", "hl-emerald")],
            ["48,090", "&minus;", "4", "8", ("0", "hl-sky"), "9", "0", ("2nd", "hl-sky")],
            ["408,090", ("4", "hl-amber"), "0", "8", "0", "9", "0", ("4th", "hl-amber")],
        ],
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Ordering Warehouse Stock Counts",
        question_html="Order smallest to largest: <b>48,210; 40,890; 48,090; 408,090</b>.",
        visual_html=m1_table,
        steps=[
            "<b>408,090</b> has 6 digits (HTh column), so it is largest.",
            "In Th, <b>0 &lt; 8</b> puts <b>40,890</b> first; in H, <b>0 &lt; 2</b> puts <b>48,090</b> before <b>48,210</b>.",
        ],
        answer_str="40,890; 48,090; 48,210; 408,090",
        check_str="Digits increase left to right",
        tone="sky",
        layout="stack",
    )
    p1 = _p1(
        1, title, kicker, photo_rel,
        "Topic 1 Applied Context: Warehouse Stock &amp; Place Value",
        "<p>Numbers up to <b>1,000,000</b> use six place-value columns: Units (U), Tens (T), Hundreds (H), Thousands (Th), Ten Thousands (TTh), and Hundred Thousands (HTh).</p>"
        "<p>Commas separate digits into groups of <b>three from the right</b> for fast reading and comparison.</p>",
        "Place-Value Grid (704,092)", "HTh &rarr; U System",
        pv_table,
        m1,
    )

    sub_board = V.col_board(
        headers=["HTh", "TTh", "Th", "H", "T", "U"],
        borrows=["2", "10", "", "", "", ""],
        rows=[
            {"op": "", "cells": [{"val": "3", "slashed": True}, {"val": "0", "slashed": True}, "6", "4", "5", "0"]},
            {"op": "&minus;", "cells": ["2", "8", "5", "2", "0", "0"]},
        ],
        answer_row={"op": "", "cells": ["", "2", "1", "2", "5", "0"]},
        note="306,450 &minus; 285,200",
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Words to Figures &amp; Stock Difference",
        question_html="Write <b>&lsquo;three hundred and six thousand, four hundred and fifty&rsquo;</b> in figures, then subtract <b>285,200</b>.",
        visual_html=sub_board,
        steps=[
            "Split at &lsquo;thousand&rsquo;: <b>306</b> before the comma, <b>450</b> after &rarr; <b>306,450</b>.",
            "Line up under HTh &rarr; U and subtract right to left &rarr; <b>21,250</b>.",
        ],
        answer_str="306,450 &nbsp;|&nbsp; Difference = 21,250",
        check_str="285,200 + 21,250 = 306,450",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Zero Placeholders", "Every group after a comma needs 3 digits (e.g. &lsquo;ninety&rsquo; = <b>090</b>).", "sky"),
        ("Digit Count First", "A 6-digit number always beats a 5-digit number.", "emerald"),
        ("Reverse Check", "Add your difference back onto the smaller total.", "purple"),
    ], cols=3)
    p2 = _p2(
        1, title, "Words, Figures &amp; Differences", m2,
        "Confusing 40,890 with 408,090",
        "Writing &lsquo;four hundred and eight thousand, and ninety&rsquo; as <b>48,090</b> drops essential zero placeholders.",
        "Always Fill All 3 Slots After the Comma",
        "408 before the comma and <b>090</b> after it gives <b>408,090</b> (six digits).",
        cards, g_rule, w_rule,
        "Write HTh TTh Th | H T U headings at the top of your working space when comparing or writing large numbers.",
    )
    return [p1, p2]


def _topic_2(title, kicker, photo_rel, g_rule, w_rule):
    nl_p1 = V.number_line_svg(
        -20, 10, [-20, -15, -10, -5, 0, 5, 10],
        [(-18, "-18°C", "#0284c7"), (-11, "-11°C", "#15803d")],
        [(-18, -11, "+7°C rise", "#15803d")],
        title="Temperature Rise on a Number Line (-18°C + 7°C)",
        height_mm=31,
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Cold-Storage Freezer Temperature Rise",
        question_html="A cold store is at <b>&minus;18&deg;C</b>. Temperature rises by <b>7&deg;C</b>. Find the new reading.",
        visual_html=V.flow_boxes([
            ("Start", "&minus;18&deg;C", "sky"),
            ("Rise (+7)", "Move Right", "amber"),
            ("New Reading", "&minus;11&deg;C", "emerald"),
        ]),
        steps=[
            "Start at <b>&minus;18&deg;C</b> (18 degrees below zero).",
            "Rising moves right towards 0: count 7 right from &minus;18 to reach <b>&minus;11&deg;C</b>.",
        ],
        answer_str="&minus;11&deg;C",
        check_str="&minus;11 &minus; 7 = &minus;18",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        2, title, kicker, photo_rel,
        "Topic 2 Applied Context: Freezers &amp; Bank Overdrafts",
        "<p>Negative numbers show values <b>below zero</b>, such as cold-store temperatures (&minus;18&deg;C) or overdrawn bank balances (&minus;&pound;125).</p>"
        "<p>Further <b>left</b> means colder or deeper in debt; moving <b>right</b> towards 0 means warmer or paying money in.</p>",
        "Number Line Guide: Moving Right &amp; Left", "Zero Anchor",
        nl_p1,
        m1,
    )

    m2 = V.worked_model_box(
        badge="Model 2",
        title="Bank Overdraft Across Zero",
        question_html="Balance is <b>&minus;&pound;125</b>. Paid in <b>&pound;280</b>, then <b>&pound;190</b> bill paid. Closing balance?",
        visual_html=V.number_line_svg(
            -200, 200, [-200, -100, 0, 100, 200],
            [(-125, "-£125", "#dc2626"), (155, "+£155", "#15803d"), (-35, "-£35", "#7e22ce")],
            [(-125, 0, "+£125", "#0284c7"), (0, 155, "+£155", "#15803d"), (155, -35, "-£190", "#dc2626")],
            title="Crossing Zero: Bank Overdraft",
            height_mm=20,
        ),
        steps=[
            "Clear overdraft: 280 &minus; 125 = <b>+&pound;155</b>.",
            "Pay &pound;190: &pound;155 drops &pound;35 past zero &rarr; <b>&minus;&pound;35</b>.",
        ],
        answer_str="&minus;&pound;35",
        check_str="&minus;125 + 280 &minus; 190 = &minus;35",
        tone="emerald",
        layout="stack",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Negative Numbers",
        "No Calculator",
        [
            ("1", "New temp: &minus;14&deg;C rises by 9&deg;C."),
            ("2", "&pound;45 balance has &pound;80 withdrawn. New balance?"),
            ("3", "Gap between &minus;6&deg;C and +11&deg;C."),
            ("4", "Coldest first: &minus;3&deg;C, &minus;15&deg;C, 2&deg;C, &minus;9&deg;C."),
        ],
        cols=2, box_h_mm=10.5, tone="sky",
    )
    p2 = _p2(
        2, title, "Bank Balances &amp; Temperature Gaps", m2,
        "Thinking &minus;18&deg;C is warmer than &minus;4&deg;C",
        "Looking only at 18 &gt; 4 forgets the minus sign pushes &minus;18 further below zero.",
        "Bigger Negative = Colder / Smaller",
        "&minus;18&deg;C sits 14&deg;C further left from 0 than &minus;4&deg;C, so it is colder.",
        drills, g_rule, w_rule,
        "To find the gap across zero, jump to 0 first, then add the positive part.",
    )
    return [p1, p2]


def _topic_3(title, kicker, photo_rel, g_rule, w_rule):
    add_board = V.col_board(
        headers=["H", "T", "U", "t", "h"],
        dot_after=3,
        rows=[
            {"op": "", "cells": ["1", "4", "2", "5", "0"]},
            {"op": "", "cells": ["", "6", "8", "7", "5"]},
            {"op": "+", "cells": ["", "2", "9", "9", "9"]},
        ],
        answer_row={"op": "&pound;", "cells": ["2", "4", "1", "2", "4"]},
        carries=["1", "2", "2", "1", ""],
        note="Line up every decimal point vertically",
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Adding Supplier Invoices in Columns",
        question_html="A decorator buys supplies costing <b>&pound;142.50</b>, <b>&pound;68.75</b>, and <b>&pound;29.99</b>. Find the total cost.",
        visual_html=add_board,
        steps=[
            "Line up all decimal points in one vertical column.",
            "Add hundredths: 0+5+9 = 14 (write 4, carry 1); tenths: 5+7+9+1 = 22 (write 2, carry 2).",
            "Add Units, Tens, Hundreds with carries &rarr; <b>&pound;241.24</b>.",
        ],
        answer_str="&pound;241.24",
        check_str="140 + 70 + 30 = &pound;240",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        3, title, kicker, photo_rel,
        "Topic 3 Applied Context: Receipts &amp; Invoice Totals",
        "<p>In money calculations, digits show <b>pounds</b> left of the decimal point and <b>pence</b> (tenths and hundredths) on the right.</p>"
        "<p>Keep decimal points strictly in line and pad whole pounds with <b>.00</b> before subtracting.</p>",
        "Decimal Column Alignment Method", "Pounds . Pence",
        V.flow_boxes([
            ("Rule 1", "Align Decimal Points", "sky"),
            ("Rule 2", "Pad Zeros (.00)", "amber"),
            ("Rule 3", "Work Right to Left", "purple"),
            ("Rule 4", "Keep &pound; &amp; 2 d.p.", "emerald"),
        ]),
        m1,
    )

    sub_board = V.col_board(
        headers=["H", "T", "U", "t", "h"],
        dot_after=3,
        borrows=["4", "9", "9", "9", "10"],
        rows=[
            {"op": "&pound;", "cells": [
                {"val": "5", "slashed": True}, {"val": "0", "slashed": True},
                {"val": "0", "slashed": True}, {"val": "0", "slashed": True}, {"val": "0", "slashed": True},
            ]},
            {"op": "&minus;", "cells": ["2", "4", "1", "2", "4"]},
        ],
        answer_row={"op": "&pound;", "cells": ["2", "5", "8", "7", "6"]},
        note="Pad &pound;500 as 500.00 before borrowing",
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Subtracting Spend from a &pound;500 Budget",
        question_html="A decorator has a <b>&pound;500</b> budget and spends <b>&pound;241.24</b>. How much remains?",
        visual_html=sub_board,
        steps=[
            "Write &pound;500 as <b>500.00</b> so both values have 2 decimal places.",
            "Borrow across zeros from 5 hundreds (4, 9, 9, 9, 10) and subtract right to left.",
        ],
        answer_str="&pound;258.76",
        check_str="&pound;258.76 + &pound;241.24 = &pound;500.00",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("2 Decimal Places", "Write <b>&pound;12.50</b>, never &pound;12.5 or mixed pence.", "sky"),
        ("Whole Pounds", "Append <b>.00</b> to whole pounds when subtracting pence.", "amber"),
        ("Inverse Check", "Add your answer back to the smaller bill.", "emerald"),
    ], cols=3)
    p2 = _p2(
        3, title, "Budget Subtraction &amp; Checking", m2,
        "Writing &pound;6.5 as &pound;6.05",
        "Putting 5 in hundredths turns 50p into 5p, causing a 45p mistake.",
        "Pad Trailing Zeros First",
        "Half a pound is 5 tenths = <b>&pound;6.50</b>; align decimal points before adding.",
        cards, g_rule, w_rule,
        "Use a quick rounding estimate (&pound;500 &minus; &pound;240 = &pound;260) to catch decimal-point slips immediately.",
    )
    return [p1, p2]


def _topic_4(title, kicker, photo_rel, g_rule, w_rule):
    grid_tbl = V.visual_table(
        ["&times;", "100", "20", "5", "Row Sum"],
        [
            ["<b>20</b>", ("2,000", "hl-sky"), ("400", "hl-sky"), ("100", "hl-sky"), ("2,500", "hl-emerald")],
            ["<b>4</b>", ("400", "hl-purple"), ("80", "hl-purple"), ("20", "hl-purple"), ("500", "hl-emerald")],
        ],
        footer_row=["Total", "2,400", "480", "120", ("3,000", "hl-amber")],
    )
    mul_board = V.col_board(
        headers=["Th", "H", "T", "U"],
        rows=[
            {"op": "", "cells": ["", "1", "2", "5"]},
            {"op": "&times;", "cells": ["", "", "2", "4"]},
        ],
        answer_row={"op": "", "cells": ["3", "0", "0", "0"]},
        note="125 &times; 4 = 500 &nbsp;|&nbsp; 125 &times; 20 = 2,500",
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Ordering Boxes of Gloves (125 &times; 24)",
        question_html="A clinic orders <b>24 boxes</b> of gloves, each with <b>125 pairs</b>. Find the total pairs.",
        visual_html=mul_board,
        steps=[
            "Multiply by Units (4): 125 &times; 4 = <b>500</b>.",
            "Write a <b>0 placeholder</b>, then multiply by Tens (20): 125 &times; 20 = <b>2,500</b>.",
            "Add both rows: 500 + 2,500 = <b>3,000 pairs</b>.",
        ],
        answer_str="3,000 pairs",
        check_str="Estimate: 25 &times; 120 = 3,000",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        4, title, kicker, photo_rel,
        "Topic 4 Applied Context: Bulk Purchasing &amp; Stock Orders",
        "<p>Multiplying 2-digit and 3-digit numbers works cleanly via <b>long multiplication</b> or splitting into place-value parts in a <b>grid</b>.</p>"
        "<p>Always multiply by Units first, then Tens (keeping the <b>0 placeholder</b>).</p>",
        "Area-Grid Method: 125 &times; 24", "Split &amp; Multiply",
        grid_tbl,
        m1,
    )

    m2_grid = V.visual_table(
        ["&times;", "100", "40", "5", "Row"],
        [
            ["<b>30</b>", "3,000", "1,200", "150", ("4,350", "hl-sky")],
            ["<b>6</b>", "600", "240", "30", ("870", "hl-purple")],
        ],
        footer_row=["Sum", "3,600", "1,440", "180", ("5,220", "hl-emerald")],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Bulk Event Catering Order (145 &times; 36)",
        question_html="An events team orders <b>36 crates</b> with <b>145 napkins</b> each. Find the total napkins.",
        visual_html=m2_grid,
        steps=[
            "Multiply the 30-row: 3,000 + 1,200 + 150 = <b>4,350</b>.",
            "Multiply the 6-row: 600 + 240 + 30 = <b>870</b>, then add &rarr; <b>5,220</b>.",
        ],
        answer_str="5,220 napkins",
        check_str="Estimate: 35 &times; 150 = 5,250",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Multi-Digit Multiplication",
        "No Calculator",
        [
            ("1", "Calculate 134 &times; 23."),
            ("2", "Calculate 215 &times; 18."),
            ("3", "26 pallets of 150 tins. Total tins?"),
            ("4", "Estimate first, then find 42 &times; 109."),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        4, title, "Grid Multiplication &amp; Estimation", m2,
        "Multiplying 145 &times; 3 instead of 145 &times; 30",
        "Forgetting the tens placeholder gives 870 + 435 = <b>1,305</b> &mdash; far too small!",
        "Write the Zero Placeholder First",
        "Put <b>0</b> in the Units column of row 2 before multiplying by 3, giving <b>4,350</b>.",
        drills, g_rule, w_rule,
        "If long multiplication carries feel messy, draw a quick 3&times;2 grid &mdash; both earn full method marks.",
    )
    return [p1, p2]


def _topic_5(title, kicker, photo_rel, g_rule, w_rule):
    rem_cards = V.cheat_grid([
        ("1. Divide Cleanly", "Use short division to find whole quotient and remainder.", "sky"),
        ("2. Round UP", "Crates, vans, buses: everything must fit &rarr; <b>add 1 extra</b>.", "emerald"),
        ("3. Round DOWN", "Shelves cut, tickets bought: leftovers cannot make a full item &rarr; <b>drop remainder</b>.", "amber"),
    ], cols=3)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Packing Shipping Crates (Round UP)",
        question_html="Pack <b>148 components</b> into crates holding <b>12 each</b>. How many crates are needed?",
        visual_html=V.flow_boxes([
            ("Divide", "148 &divide; 12 = 12 r 4", "sky"),
            ("4 Left Over", "Need 1 More", "purple"),
            ("Answer", "13 Crates", "emerald"),
        ]),
        steps=[
            "148 &divide; 12 = 12 remainder <b>4 components</b> (12 &times; 12 = 144).",
            "Round <b>UP</b> so the final 4 components are packed: <b>13 crates</b>.",
        ],
        answer_str="13 crates",
        check_str="12 &times; 12 = 144; 13 &times; 12 = 156",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        5, title, kicker, photo_rel,
        "Topic 5 Applied Context: Crates, Offcuts &amp; Remainder Decisions",
        "<p>Division splits a total into equal groups. When items do not divide evenly, a <b>remainder</b> is left over.</p>"
        "<p>Level 1 exams test whether you <b>round up</b> (to fit everyone/everything) or <b>round down</b> (complete items only).</p>",
        "Remainder Decision Matrix", "Round UP vs DOWN",
        rem_cards,
        m1,
    )

    bar_timber = V.bar_model(
        [("35", "sky"), ("35", "sky"), ("35", "sky"), ("35", "sky"), ("35", "sky"), ("35", "sky"), ("35", "sky"), ("5", "amber")],
        total_label="Plank = 250 cm &rarr; 7 shelves (245 cm) + 5 cm offcut",
        legend="5 cm offcut cannot make an eighth 35 cm shelf",
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Cutting Timber Shelves (Round DOWN)",
        question_html="A <b>250 cm</b> plank is cut into <b>35 cm</b> shelves. How many full shelves can be cut?",
        visual_html=bar_timber,
        steps=[
            "Divide 250 &divide; 35: 7 &times; 35 = <b>245 cm</b>, leaving <b>5 cm</b> offcut.",
            "5 cm cannot make a full shelf, so round <b>DOWN</b> to <b>7 shelves</b>.",
        ],
        answer_str="7 full shelves (5 cm left over)",
        check_str="7 &times; 35 + 5 = 250 cm",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Multiply Check", "Verify: <b>Quotient &times; Divisor + Remainder = Start</b>.", "sky"),
        ("Transport &amp; Boxes", "Extra items still need space &rarr; <b>round UP</b>.", "emerald"),
        ("Money &amp; Offcuts", "Leftover pence or wood cannot buy/make a whole item &rarr; <b>round DOWN</b>.", "purple"),
    ], cols=3)
    p2 = _p2(
        5, title, "Context Decisions &amp; Leftovers", m2,
        "Leaving &lsquo;12 r 4 crates&rsquo; as Final Answer",
        "In the exam you must give a whole number of crates instead of leaving &lsquo;r 4&rsquo;.",
        "Always Match the Real Scenario",
        "Ask: &lsquo;Can 4 items be left unpacked?&rsquo; No &rarr; <b>13 crates</b>. &lsquo;Can 5 cm make a 35 cm shelf?&rsquo; No &rarr; <b>7 shelves</b>.",
        cards, g_rule, w_rule,
        "Write multiples (e.g. 35, 70, 140, 210, 245) in the margin when dividing by a 2-digit number.",
    )
    return [p1, p2]


def _topic_6(title, kicker, photo_rel, g_rule, w_rule):
    frac_rule = V.frac_equation_board(
        V.stacked_frac("3", "4")
        + "<span>of &pound;360</span><span>&rArr;</span>"
        + "<span>&pound;360 &divide; 4 = &pound;90</span><span>&rArr;</span>"
        + "<span>&pound;90 &times; 3 = <b style='color:#15803d;'>&pound;270</b></span>"
    )
    bar_3_4 = V.bar_model(
        [("&pound;90", "sky"), ("&pound;90", "sky"), ("&pound;90", "sky"), ("&pound;90", "amber")],
        total_label="Whole = &pound;360 (4 equal quarters)",
        legend="3 blue quarters = &pound;270 (3/4)",
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Equipment Deposit: 3/4 of &pound;360",
        question_html="A caterer pays a deposit of <b>3/4 of &pound;360</b> for an oven. Calculate the deposit paid.",
        visual_html=bar_3_4,
        steps=[
            "Divide by the bottom (denominator): &pound;360 &divide; 4 = <b>&pound;90</b>.",
            "Multiply by the top (numerator): &pound;90 &times; 3 = <b>&pound;270</b>.",
        ],
        answer_str="&pound;270",
        check_str="&pound;270 + &pound;90 = &pound;360",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        6, title, kicker, photo_rel,
        "Topic 6 Applied Context: Deposits, Discounts &amp; Portions",
        "<p>A fraction gives two steps: the <b>denominator (bottom)</b> splits the whole into equal parts; the <b>numerator (top)</b> selects how many parts to take.</p>"
        "<p>Key rule: <b>Divide by the bottom, multiply by the top.</b></p>",
        "Stacked Fraction Method", "&divide; Bottom &bull; &times; Top",
        frac_rule,
        m1,
    )

    bar_2_5 = V.bar_model(
        [("130", "emerald"), ("130", "emerald"), ("130", "sky"), ("130", "sky"), ("130", "sky")],
        total_label="650 kg total",
        legend="2/5 = 260 kg &bull; 3/5 left = 390 kg",
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Fraction Delivery (2/5 Arrived)",
        question_html="<b>650 kg</b> topsoil ordered; <b>2/5</b> arrives Monday. How many kg are left to arrive?",
        visual_html=bar_2_5,
        steps=[
            "1/5 = 650 &divide; 5 = <b>130 kg</b>; 2/5 arrived = <b>260 kg</b>.",
            "Remaining 3/5 = 650 &minus; 260 = <b>390 kg</b>.",
        ],
        answer_str="390 kg left",
        check_str="260 + 390 = 650 kg",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Fractions of Amounts",
        "Practice",
        [
            ("1", "Find 1/5 of &pound;250."),
            ("2", "Find 2/3 of 96 metres."),
            ("3", "Find 3/8 of 160 kg."),
            ("4", "&pound;120 coat has 1/4 off. Sale price?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        6, title, "Remaining Fractions &amp; Multi-Step", m2,
        "Dividing 360 by 3 then multiplying by 4",
        "360 &divide; 3 &times; 4 = <b>&pound;480</b> (bigger than the whole!). Proper fractions must shrink.",
        "Divide by Bottom, Times by Top",
        "Split by denominator (360 &divide; 4 = 90), then scale (&times; 3 = <b>&pound;270</b>).",
        drills, g_rule, w_rule,
        "Draw a quick bar to see whether you need the part taken or the part left.",
    )
    return [p1, p2]


def _topic_7(title, kicker, photo_rel, g_rule, w_rule):
    dec_tbl = V.visual_table(
        ["Measure", "U", ".", "t", "h", "Padded", "Order"],
        [
            ["3.4 m", "3", ".", ("4", "hl-sky"), ("0", "hl-amber"), "3.40 m", "3rd"],
            ["3.08 m", "3", ".", ("0", "hl-emerald"), "8", "3.08 m", ("1st", "hl-emerald")],
            ["3.25 m", "3", ".", ("2", "hl-purple"), "5", "3.25 m", "2nd"],
            ["3.45 m", "3", ".", ("4", "hl-sky"), ("5", "hl-amber"), "3.45 m", ("4th", "hl-amber")],
        ],
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Ordering Decimals of Different Lengths",
        question_html="Order shortest to longest: <b>3.4 m, 3.08 m, 3.25 m, 3.45 m</b>.",
        visual_html=dec_tbl,
        steps=[
            "Pad 3.4 m with a trailing zero &rarr; <b>3.40 m</b> so all have 2 d.p.",
            "Compare Tenths (0 &lt; 2 &lt; 4) then Hundredths (3.4<b>0</b> &lt; 3.4<b>5</b>).",
        ],
        answer_str="3.08 m; 3.25 m; 3.4 m; 3.45 m",
        check_str="08 &lt; 25 &lt; 40 &lt; 45 hundredths",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        7, title, kicker, photo_rel,
        "Topic 7 Applied Context: Precision Measurements &amp; Rounding",
        "<p>Decimal places step down moving right: <b>tenths (0.1)</b>, <b>hundredths (0.01)</b>, and <b>thousandths (0.001)</b>.</p>"
        "<p>Pad shorter decimals with trailing zeros so every number has equal decimal places before comparing.</p>",
        "Decimal Rounding Rule", "5 or More Rounds UP",
        V.flow_boxes([
            ("Step 1", "Find Target Digit", "sky"),
            ("Step 2", "Check Next Right", "purple"),
            ("0 to 4", "Stay Same", "amber"),
            ("5 to 9", "Round UP +1", "emerald"),
        ]),
        m1,
    )

    rnd_nl = V.number_line_svg(
        14.7, 15.0, [14.7, 14.8, 14.85, 14.9, 15.0],
        [(14.86, "14.86 m", "#dc2626"), (14.9, "14.9 m", "#15803d")],
        [(14.86, 14.9, "Closer to 14.9", "#15803d")],
        title="Rounding 14.86 m to 1 d.p.",
        height_mm=31,
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Rounding Lengths (1 d.p.) &amp; Money (2 d.p.)",
        question_html="Round <b>14.86 m</b> to 1 decimal place and <b>&pound;18.476</b> to 2 decimal places (nearest penny).",
        visual_html=rnd_nl,
        steps=[
            "14.8<b>6</b> m (1 d.p.): decider is <b>6 (&ge; 5)</b> &rarr; round 8 up to 9 &rarr; <b>14.9 m</b>.",
            "&pound;18.47<b>6</b> (2 d.p.): decider is <b>6 (&ge; 5)</b> &rarr; round 7 up to 8 &rarr; <b>&pound;18.48</b>.",
        ],
        answer_str="14.9 m &nbsp;|&nbsp; &pound;18.48",
        check_str="14.86 is past the 14.85 midpoint",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Trailing Zeros", "<b>3.4 = 3.40 = 3.400</b> &mdash; trailing zeros keep value identical.", "sky"),
        ("Money = 2 d.p.", "Always round UK currency answers to 2 decimal places.", "emerald"),
        ("Check Decider", "Never chop extra digits off without checking the 5-or-more rule.", "purple"),
    ], cols=3)
    p2 = _p2(
        7, title, "Rounding to 1 d.p. &amp; 2 d.p.", m2,
        "Thinking 3.25 &gt; 3.4 (Comparing 25 vs 4)",
        "Reading decimals as whole numbers ignores that 4 is in tenths (40 hundredths).",
        "Pad to Equal Length First",
        "Write <b>3.40</b> next to <b>3.25</b>: 40 hundredths &gt; 25 hundredths, so <b>3.4 &gt; 3.25</b>.",
        cards, g_rule, w_rule,
        "Draw a vertical cut-line right after the decimal place you need, then underline the single decider digit immediately to its right.",
    )
    return [p1, p2]


def _topic_8(title, kicker, photo_rel, g_rule, w_rule):
    pct_grid = V.cheat_grid([
        ("50% = &divide; 2", "Half (50% of &pound;80 = &pound;40)", "sky"),
        ("25% = &divide; 4", "Quarter (25% of &pound;80 = &pound;20)", "emerald"),
        ("10% = &divide; 10", "Tenth (10% of &pound;80 = &pound;8)", "purple"),
        ("5% &amp; 75%", "5% = half of 10% | 75% = 3 &times; 25%", "amber"),
    ], cols=2)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Seasonal Sale: 25% Off a &pound;480 Sofa",
        question_html="A sofa costs <b>&pound;480</b> and is reduced by <b>25%</b>. Find the sale price.",
        visual_html=V.flow_boxes([
            ("Start", "&pound;480", "sky"),
            ("25% (&divide; 4)", "&pound;120 off", "amber"),
            ("Sale Price", "&pound;360.00", "emerald"),
        ]),
        steps=[
            "25% = one quarter: &pound;480 &divide; 4 = <b>&pound;120</b> discount.",
            "Subtract discount: &pound;480 &minus; &pound;120 = <b>&pound;360.00</b>.",
        ],
        answer_str="&pound;360.00",
        check_str="75% of &pound;480 = 3 &times; &pound;120 = &pound;360",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        8, title, kicker, photo_rel,
        "Topic 8 Applied Context: Sales, VAT, Bills &amp; Simple Interest",
        "<p>Percent (%) means <b>out of 100</b>. Every Level 1 percentage builds quickly from <b>50%, 25%, 10%, and 5%</b>.</p>"
        "<p>Always check whether you need the <b>discount/increase</b> alone, or the <b>final total</b>.</p>",
        "Percentage Building Blocks", "Key Chunks",
        pct_grid,
        m1,
    )

    bar_15 = V.bar_model(
        [("100% = &pound;320", "sky"), ("10% = &pound;32", "amber"), ("5% = &pound;16", "emerald")],
        total_label="New Bill = &pound;320 + &pound;48 = &pound;368.00",
        legend="15% = 10% (&pound;32) + half of 10% (&pound;16) = &pound;48",
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Building a 15% Increase (10% + 5%)",
        question_html="A <b>&pound;320</b> energy bill increases by <b>15%</b>. Find the new bill.",
        visual_html=bar_15,
        steps=[
            "10% = &pound;320 &divide; 10 = <b>&pound;32</b>; 5% = half of 10% = <b>&pound;16</b>.",
            "15% increase = &pound;32 + &pound;16 = <b>&pound;48</b>; new bill = &pound;320 + &pound;48 = <b>&pound;368.00</b>.",
        ],
        answer_str="&pound;368.00",
        check_str="&pound;368 &minus; &pound;48 = &pound;320",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Level 1 Percentages",
        "No Calculator",
        [
            ("1", "Find 10% and 5% of &pound;240."),
            ("2", "Find 75% of 80 litres."),
            ("3", "A &pound;60 jacket has 20% off. Sale price?"),
            ("4", "&pound;500 earns 10% simple interest in 1 year. Total?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        8, title, "Percentage Increase &amp; Decrease", m2,
        "Giving &pound;120 as the Sale Price",
        "25% = &pound;120 is only the <b>discount</b>, not the final amount paid!",
        "Check the Final Question Words",
        "For <b>sale price</b>, subtract (&pound;480 &minus; &pound;120 = &pound;360). For an <b>increase</b>, add it on.",
        drills, g_rule, w_rule,
        "10% (&divide; 10) is your master key: once you know 10%, you can build 5%, 15%, 20%, or 30% in seconds.",
    )
    return [p1, p2]


def _topic_9(title, kicker, photo_rel, g_rule, w_rule):
    bar_3_1 = V.bar_model(
        [("1 part", "sky"), ("1 part", "sky"), ("1 part", "sky"), ("1 part", "emerald")],
        total_label="3 : 1 &rarr; 4 equal parts total",
        legend="Branch A = 3 blocks &bull; Branch B = 1 block",
    )
    ratio_flow = V.flow_boxes([
        ("1. Add Parts", "3 + 1 = 4", "sky"),
        ("2. Divide Total", "&pound;240 &divide; 4 = &pound;60", "purple"),
        ("3. Multiply", "3&times;&pound;60 | 1&times;&pound;60", "emerald"),
    ])
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Sharing &pound;240 in Ratio 3 : 1",
        question_html="Share <b>&pound;240</b> between Branch A and Branch B in the ratio <b>3 : 1</b>.",
        visual_html=bar_3_1,
        steps=[
            "Total parts: 3 + 1 = <b>4</b>; 1 part = &pound;240 &divide; 4 = <b>&pound;60</b>.",
            "Branch A = 3 &times; &pound;60 = <b>&pound;180</b>; Branch B = 1 &times; &pound;60 = <b>&pound;60</b>.",
        ],
        answer_str="&pound;180 and &pound;60",
        check_str="&pound;180 + &pound;60 = &pound;240",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        9, title, kicker, photo_rel,
        "Topic 9 Applied Context: Sharing Profits &amp; Mixing Solutions",
        "<p>A <b>ratio</b> splits a total into equal parts. <b>3 : 1</b> means 3 parts for the first share and 1 part for the second.</p>"
        "<p>Always keep shares in the <b>exact order</b> named in the question.</p>",
        "3-Step Ratio Bar Method", "Add &rarr; Divide &rarr; Multiply",
        ratio_flow,
        m1,
    )

    bar_mix = V.bar_model(
        [("7 L", "sky"), ("7 L", "sky"), ("7 L", "amber"), ("7 L", "amber"), ("7 L", "amber")],
        total_label="35 litres total in ratio 2 : 3 (5 parts)",
        legend="Concentrate = 14 L &bull; Water = 21 L",
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Mixing Screenwash in Ratio 2 : 3",
        question_html="Make <b>35 litres</b> of screenwash using concentrate and water in ratio <b>2 : 3</b>.",
        visual_html=bar_mix,
        steps=[
            "Total parts = 2 + 3 = <b>5</b>; 1 part = 35 &divide; 5 = <b>7 litres</b>.",
            "Concentrate = 2 &times; 7 = <b>14 L</b>; Water = 3 &times; 7 = <b>21 L</b>.",
        ],
        answer_str="14 litres concentrate, 21 litres water",
        check_str="14 + 21 = 35 litres",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Add Parts First", "Always sum the ratio numbers before dividing.", "sky"),
        ("Sum Check", "Final shares must add back to the starting total.", "emerald"),
        ("Keep Order", "First label matches first number in the ratio.", "purple"),
    ], cols=3)
    p2 = _p2(
        9, title, "Mixing &amp; Checking Shares", m2,
        "Calculating &pound;240 &divide; 3 = &pound;80",
        "Dividing by 3 forgets there are <b>4 parts altogether</b> (3 + 1), giving shares that fail the total check.",
        "Divide by the Sum of Parts",
        "Add 3 + 1 = <b>4 parts</b> first, find 1 part (&pound;60), then multiply.",
        cards, g_rule, w_rule,
        "Draw the ratio boxes side-by-side and write the value of 1 part inside every box.",
    )
    return [p1, p2]


def _topic_10(title, kicker, photo_rel, g_rule, w_rule):
    prop_tbl = V.visual_table(
        ["Ingredient", "4 People", "1 Person (&divide; 4)", "6 People (&times; 6)"],
        [
            ["Stock", ("600 ml", "hl-sky"), ("150 ml", "hl-purple"), ("900 ml", "hl-emerald")],
            ["Carrots", "200 g", "50 g", ("300 g", "hl-emerald")],
        ],
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Scaling a Soup Recipe (4 &rarr; 6 People)",
        question_html="A recipe for <b>4 people</b> uses <b>600 ml</b> stock. How much stock for <b>6 people</b>?",
        visual_html=V.flow_boxes([
            ("4 People", "600 ml", "sky"),
            ("1 Person", "150 ml", "purple"),
            ("6 People", "900 ml", "emerald"),
        ]),
        steps=[
            "Find <b>1 person</b> (&divide; 4): 600 &divide; 4 = <b>150 ml</b>.",
            "Multiply by 6: 150 &times; 6 = <b>900 ml</b>.",
        ],
        answer_str="900 ml",
        check_str="1.5 &times; 600 = 900 ml",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        10, title, kicker, photo_rel,
        "Topic 10 Applied Context: Recipes, Tiling &amp; Unit Costs",
        "<p>In <b>direct proportion</b>, quantities scale by multiplying or dividing by the same factor.</p>"
        "<p>Use the <b>One-Item Step</b> (unitary method): divide down to <b>1 item or person</b> first, then multiply up to the target.</p>",
        "Step-by-Step Scaling (4 &rarr; 1 &rarr; 6)", "1 Item First",
        prop_tbl,
        m1,
    )

    m2 = V.worked_model_box(
        badge="Model 2",
        title="Scaling Floor Tiles for a Larger Room",
        question_html="<b>4 packs</b> of tiles cover <b>12 m&sup2;</b>. How many packs cover <b>21 m&sup2;</b>?",
        visual_html=V.flow_boxes([
            ("4 Packs", "12 m&sup2;", "sky"),
            ("1 Pack", "3 m&sup2;", "amber"),
            ("For 21 m&sup2;", "7 packs", "emerald"),
        ]),
        steps=[
            "Area per pack: 12 &divide; 4 = <b>3 m&sup2;</b>.",
            "Packs for 21 m&sup2;: 21 &divide; 3 = <b>7 packs</b>.",
        ],
        answer_str="7 packs",
        check_str="7 &times; 3 m&sup2; = 21 m&sup2;",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Proportion &amp; Recipes",
        "Practice",
        [
            ("1", "3 pens cost &pound;2.40. Cost of 5 pens?"),
            ("2", "Recipe for 5 cakes needs 250 g flour. For 8 cakes?"),
            ("3", "6 bottles hold 3 L. How much do 10 bottles hold?"),
            ("4", "2 tins cover 16 m&sup2;. Tins for 40 m&sup2;?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        10, title, "Scaling Up &amp; Down in Context", m2,
        "Adding +2 Instead of Multiplying",
        "Thinking 4 &rarr; 6 people means adding 200 ml. Proportion always uses <b>&times; and &divide;</b>, never +!",
        "Divide to 1, Multiply to Target",
        "Find 1 person first (600 &divide; 4 = 150 ml), then multiply by 6 (<b>900 ml</b>).",
        drills, g_rule, w_rule,
        "Check units at the end: if a recipe answer is 1,500 ml, convert to 1.5 litres if asked for litres.",
    )
    return [p1, p2]


def _topic_11(title, kicker, photo_rel, g_rule, w_rule):
    est_cards = V.cheat_grid([
        ("1. Round First", "Round inputs to nearest 10, 100, or whole &pound; <b>before</b> calculating.", "sky"),
        ("2. Mental Check", "Multiply or add the rounded values quickly.", "emerald"),
        ("3. Inverse Check", "Reverse &minus; with +, and reverse &times; with &divide;.", "purple"),
    ], cols=3)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Estimating Safety Helmet Cost",
        question_html="Estimate the cost of <b>19 safety helmets</b> at <b>&pound;11.85</b> each.",
        visual_html=V.flow_boxes([
            ("Round 19", "20", "sky"),
            ("Round &pound;11.85", "&pound;12", "amber"),
            ("Estimate", "20 &times; &pound;12 = &pound;240", "emerald"),
        ]),
        steps=[
            "Round 19 &rarr; <b>20</b> and &pound;11.85 &rarr; <b>&pound;12</b>.",
            "Multiply rounded values: 20 &times; &pound;12 = <b>&pound;240</b>.",
        ],
        answer_str="&pound;240 (estimated)",
        check_str="Exact = &pound;225.15 (sensible!)",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        11, title, kicker, photo_rel,
        "Topic 11 Applied Context: Budgeting &amp; Checking Work",
        "<p><b>Estimation</b> rounds numbers beforehand to check whether an exact answer is sensible.</p>"
        "<p>Exams award a separate mark when you show an <b>estimated check</b> or a <b>reverse check</b>.</p>",
        "Estimation &amp; Reverse-Check Toolkit", "Sensible Rounding",
        est_cards,
        m1,
    )

    chk_tbl = V.visual_table(
        ["Check Type", "Calculation", "Result"],
        [
            ["Exact Total", "48 &times; &pound;19.90", ("&pound;955.20", "hl-sky")],
            ["Estimated Check", "50 &times; &pound;20", ("&pound;1,000", "hl-amber")],
            ["Reverse Check", "&pound;955.20 &divide; 48", ("&pound;19.90", "hl-emerald")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Checking a &pound;955.20 Invoice",
        question_html="A caterer finds <b>48 &times; &pound;19.90 = &pound;955.20</b>. Show an estimate check and a reverse check.",
        visual_html=chk_tbl,
        steps=[
            "<b>Estimate:</b> 50 &times; &pound;20 = <b>&pound;1,000</b> (close to &pound;955.20).",
            "<b>Reverse:</b> &pound;955.20 &divide; 48 = <b>&pound;19.90</b> (confirms exact accuracy).",
        ],
        answer_str="50 &times; &pound;20 = &pound;1,000 &nbsp;|&nbsp; 955.20 &divide; 48 = &pound;19.90",
        check_str="Both checks confirm &pound;955.20",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Write Rounded Numbers", "Show 50 &times; 20 = 1,000 clearly in the box.", "sky"),
        ("Opposite Operation", "Check + with &minus;; check &times; with &divide;.", "emerald"),
        ("Never Re-Do Same Sum", "Repeating the exact same sum earns 0 marks for a check!", "amber"),
    ], cols=3)
    p2 = _p2(
        11, title, "Reverse Checks &amp; Estimates", m2,
        "Rounding Exact Answer Instead of Inputs",
        "Writing &lsquo;48 &times; 19.90 = 955.20 &approx; 960&rsquo; does NOT show an estimate check.",
        "Round Inputs Before Calculating",
        "Write <b>50 &times; &pound;20 = &pound;1,000</b> clearly so your rounded check is easy to mark.",
        cards, g_rule, w_rule,
        "An inverse sum (e.g. &pound;145 + &pound;55 = &pound;200) is fast and always earns the check mark.",
    )
    return [p1, p2]


def _topic_17(title, kicker, photo_rel, g_rule, w_rule):
    chg_board = V.col_board(
        headers=["T", "U", "t", "h"],
        dot_after=2,
        borrows=["1", "9", "10", "0"],
        rows=[
            {"op": "&pound;", "cells": [{"val": "2", "slashed": True}, {"val": "0", "slashed": True}, {"val": "0", "slashed": True}, "0"]},
            {"op": "&minus;", "cells": ["1", "2", "4", "0"]},
        ],
        answer_row={"op": "&pound;", "cells": ["", "7", "6", "0"]},
        note="&pound;20.00 &minus; &pound;12.40",
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Giving Change from a &pound;20 Note",
        question_html="Items cost <b>&pound;3.45, &pound;2.80, and &pound;6.15</b>. Paid with <b>&pound;20</b>. Find the change.",
        visual_html=chg_board,
        steps=[
            "Total spend: 3.45 + 2.80 + 6.15 = <b>&pound;12.40</b>.",
            "Subtract from &pound;20.00 &rarr; <b>&pound;7.60</b>.",
        ],
        answer_str="&pound;7.60",
        check_str="12.40 + 0.60 + 7.00 = &pound;20.00",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        17, title, kicker, photo_rel,
        "Topic 17 Applied Context: Shop Tills &amp; Giving Change",
        "<p>Giving change takes two steps: <b>total the spend</b> (including any multiples), then <b>subtract from the note paid</b> (&pound;10, &pound;20, or &pound;50).</p>"
        "<p>Double-check by <b>counting up</b> from the bill to the note.</p>",
        "Till &amp; Change Method", "Sum &rarr; Subtract",
        V.flow_boxes([
            ("1. Multiples", "Qty &times; Price", "sky"),
            ("2. Total", "Sum Items", "amber"),
            ("3. Change", "Note &minus; Total", "purple"),
            ("4. Format", "&pound; &amp; 2 d.p.", "emerald"),
        ]),
        m1,
    )

    rec_tbl = V.visual_table(
        ["Item", "Qty", "Price", "Total"],
        [
            ["Notebooks", "3", "&pound;1.75", ("&pound;5.25", "hl-sky")],
            ["Gel Pens", "2", "&pound;1.40", ("&pound;2.80", "hl-sky")],
        ],
        footer_row=["Spend", "", "&pound;8.05", ("Change: &pound;1.95", "hl-emerald")],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Multi-Item Receipt &amp; &pound;10 Note",
        question_html="Buy <b>3 notebooks (&pound;1.75 each)</b> and <b>2 pens (&pound;1.40 each)</b>, paying with <b>&pound;10</b>. Find change.",
        visual_html=rec_tbl,
        steps=[
            "Line totals: 3 &times; 1.75 = <b>&pound;5.25</b>; 2 &times; 1.40 = <b>&pound;2.80</b> &rarr; Sum = <b>&pound;8.05</b>.",
            "Change from &pound;10.00: 10.00 &minus; 8.05 = <b>&pound;1.95</b>.",
        ],
        answer_str="&pound;1.95",
        check_str="&pound;8.05 + &pound;1.95 = &pound;10.00",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Money &amp; Change",
        "Practice",
        [
            ("1", "Change from &pound;10 spending &pound;4.35 and &pound;2.90."),
            ("2", "Change from &pound;50 for 4 tickets at &pound;8.50."),
            ("3", "Pay &pound;20 for &pound;11.65 total. Change?"),
            ("4", "Convert 475 pence into pounds."),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        17, title, "Multi-Item Bills &amp; Till Checks", m2,
        "Writing Change as &pound;7.6",
        "Calculators drop the trailing zero on 7.60, losing money-format marks.",
        "Always Use 2 Decimal Places",
        "Write <b>&pound;7.60</b> with the &pound; sign and two digits after the decimal point.",
        drills, g_rule, w_rule,
        "Count up from &pound;8.05 to &pound;10.00: +95p reaches &pound;9.00, +&pound;1.00 reaches &pound;10.00 &rarr; &pound;1.95.",
    )
    return [p1, p2]


def _topic_18(title, kicker, photo_rel, g_rule, w_rule):
    clk = V.clock_svg(4, 45, label="4:45 pm = 16:45 (24h)", digital_str="16:45", height_mm=29)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Shift Duration (08:30 to 16:45)",
        question_html="A shift starts at <b>08:30</b> and finishes at <b>16:45</b>. How long is the shift?",
        visual_html=V.flow_boxes([
            ("Start", "08:30", "sky"),
            ("+8 Hours", "16:30", "purple"),
            ("+15 Mins", "16:45", "amber"),
            ("Total", "8 h 15 min", "emerald"),
        ]),
        steps=[
            "Hours from 08:30 to 16:30 = <b>8 hours</b>.",
            "Minutes from 16:30 to 16:45 = <b>15 minutes</b> &rarr; <b>8 hours 15 minutes</b>.",
        ],
        answer_str="8 hours 15 minutes",
        check_str="16:45 = 4:45 pm",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        18, title, kicker, photo_rel,
        "Topic 18 Applied Context: Work Shifts &amp; Digital Clocks",
        "<p>The <b>24-hour clock</b> uses 4 digits from <b>00:00</b> to <b>23:59</b>. Afternoon hours add <b>12</b> (4:45 pm = 16:45).</p>"
        "<p><b>1 hour = 60 minutes</b>, never 100 minutes!</p>",
        "12-Hour &harr; 24-Hour Clock Reference", "+12 / &minus;12 Rule",
        clk,
        m1,
    )

    m2 = V.worked_model_box(
        badge="Model 2",
        title="Bridging Across the Hour (24h Time)",
        question_html="A train leaves at <b>2:35 pm</b> for a <b>1 hour 45 minute</b> trip. Give arrival in 24h time.",
        visual_html=V.flow_boxes([
            ("2:35 pm", "14:35", "sky"),
            ("+1 Hour", "15:35", "purple"),
            ("+25 Min", "16:00", "amber"),
            ("+20 Min", "16:20", "emerald"),
        ]),
        steps=[
            "Convert 2:35 pm (+12) &rarr; <b>14:35</b>, then add 1 hour &rarr; <b>15:35</b>.",
            "Split 45 mins: +25 mins reaches <b>16:00</b>, +20 mins left &rarr; <b>16:20</b>.",
        ],
        answer_str="16:20 (4:20 pm)",
        check_str="25 + 20 = 45 minutes added",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("am &rarr; 24h", "Pad 4 digits: <b>8:15 am = 08:15</b> (12:20 am = 00:20).", "sky"),
        ("pm &rarr; 24h", "Add 12 from 1 pm: <b>3:40 pm = 15:40</b> (12:30 pm stays 12:30).", "purple"),
        ("60-Min Hour", "Bridge to the next o&rsquo;clock instead of decimal subtraction.", "emerald"),
    ], cols=3)
    p2 = _p2(
        18, title, "Bridging Hours &amp; 24h Time", m2,
        "Writing 8 hours 15 mins as 8.15 hours",
        "8.15 hours is NOT 8 h 15 min, and calculator subtraction fails across 60-minute hours.",
        "Bridge Step-by-Step Through Whole Hours",
        "Count minutes to the next o&rsquo;clock first, then add full hours and remaining minutes.",
        cards, g_rule, w_rule,
        "To find 16:20 &minus; 14:35, count up: 14:35 &rarr; 15:00 (25 min) + 15:00 &rarr; 16:20 (1 h 20 min) = 1 h 45 min.",
    )
    return [p1, p2]


def _topic_19(title, kicker, photo_rel, g_rule, w_rule):
    tt_tbl = V.visual_table(
        ["Stop", "Bus A", "Bus B", "Bus C (Sat)"],
        [
            ["Station Sq", "13:50", ("14:15", "hl-sky"), "14:40"],
            ["High Street", "13:57", ("14:22", "hl-amber"), "14:47"],
            ["Civic Centre", "14:33", ("14:58", "hl-emerald"), "15:23"],
        ],
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Bus B Journey Time",
        question_html="<b>Bus B</b> leaves High Street at <b>14:22</b> and reaches Civic Centre at <b>14:58</b>. How long is the trip?",
        visual_html=V.flow_boxes([
            ("High Street", "14:22", "amber"),
            ("Civic Centre", "14:58", "emerald"),
            ("Duration", "36 min", "sky"),
        ]),
        steps=[
            "Read down Bus B column: <b>14:22</b> to <b>14:58</b>.",
            "Both are in hour 14, so subtract minutes: 58 &minus; 22 = <b>36 minutes</b>.",
        ],
        answer_str="36 minutes",
        check_str="14:22 + 36 min = 14:58",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        19, title, kicker, photo_rel,
        "Topic 19 Applied Context: Public Transport &amp; Scheduling",
        "<p>In timetables, each <b>column</b> tracks one vehicle and each <b>row</b> shows departures from one stop.</p>"
        "<p>Check footnotes like <i>&lsquo;Sat only&rsquo;</i> or <i>&lsquo;&mdash; (does not stop)&rsquo;</i> carefully.</p>",
        "Live Bus Timetable Guide", "Read Down Columns",
        tt_tbl,
        m1,
    )

    tr_tbl = V.visual_table(
        ["Stop", "Tr 1", "Tr 2 (M&ndash;F)", "Tr 3"],
        [
            ["Northgate", "09:12", ("09:42", "hl-sky"), "10:15"],
            ["Central Hub", "10:05", ("10:35", "hl-emerald"), "11:08"],
        ],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Latest Train for 11:00 Deadline",
        question_html="Travel <b>Northgate to Central Hub</b> on Tuesday before <b>11:00</b>. Which train, and how long?",
        visual_html=tr_tbl,
        steps=[
            "Train 3 arrives 11:08 (late). <b>Train 2</b> (M&ndash;F) arrives <b>10:35</b>.",
            "09:42 &rarr; 10:00 (18 min) + 35 min = <b>53 minutes</b>.",
        ],
        answer_str="09:42 Train 2 &nbsp;|&nbsp; 53 min",
        check_str="09:42 + 53 min = 10:35",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Timetables",
        "Use Tables Above",
        [
            ("1", "When does Bus A leave High Street?"),
            ("2", "Bus A duration Station Sq to Civic Centre?"),
            ("3", "Train 1 duration Northgate to Central Hub?"),
            ("4", "If a stop shows &lsquo;&mdash;&rsquo;, what does it mean?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        19, title, "Checking Footnotes &amp; Deadlines", m2,
        "Ignoring &lsquo;Sat only&rsquo; or &lsquo;&mdash;&rsquo; Dashes",
        "Picking a weekend-only service on a weekday or a non-stopping train causes invalid travel plans.",
        "Scan Headers &amp; Footnotes First",
        "Confirm the day rule, check for &lsquo;&mdash;&rsquo;, and pick arrival before the deadline.",
        drills, g_rule, w_rule,
        "Use a ruler along the row and down the column so your eye never slips.",
    )
    return [p1, p2]


def _topic_20(title, kicker, photo_rel, g_rule, w_rule):
    len_ladder = V.flow_boxes([
        ("mm &harr; cm", "&times;10 / &divide;10", "sky"),
        ("cm &harr; m", "&times;100 / &divide;100", "purple"),
        ("m &harr; km", "&times;1,000 / &divide;1,000", "emerald"),
        ("Rule", "Big&rarr;Small: &times; | Small&rarr;Big: &divide;", "amber"),
    ], with_arrows=False)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Converting Joinery Lengths",
        question_html="Convert a <b>2.4 m</b> skirting board and a <b>350 mm</b> trim into <b>centimetres (cm)</b>.",
        visual_html=V.flow_boxes([
            ("2.4 m &rarr; cm", "2.4 &times; 100 = 240 cm", "sky"),
            ("350 mm &rarr; cm", "350 &divide; 10 = 35 cm", "emerald"),
        ]),
        steps=[
            "1 m = 100 cm (multiply): 2.4 &times; 100 = <b>240 cm</b>.",
            "1 cm = 10 mm (divide): 350 &divide; 10 = <b>35 cm</b>.",
        ],
        answer_str="240 cm and 35 cm",
        check_str="240 &divide; 100 = 2.4 m; 35 &times; 10 = 350 mm",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        20, title, kicker, photo_rel,
        "Topic 20 Applied Context: Carpentry, Flooring &amp; Distances",
        "<p>Metric length steps: <b>10 mm = 1 cm</b>, <b>100 cm = 1 m</b>, and <b>1,000 m = 1 km</b>.</p>"
        "<p>Converting to a <b>smaller</b> unit uses <b>&times;</b>; converting to a <b>larger</b> unit uses <b>&divide;</b>.</p>",
        "Metric Length Conversion Ladder", "10 &bull; 100 &bull; 1,000",
        len_ladder,
        m1,
    )

    m2_tbl = V.visual_table(
        ["Item", "Given", "In cm", "Verdict"],
        [
            ["Doorway", "1.85 m", ("185 cm", "hl-sky"), "Gap width"],
            ["Cabinet", "182 cm", ("182 cm", "hl-emerald"), "Fits (3 cm spare)"],
        ],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Clearance Check &amp; km &rarr; m",
        question_html="Will a <b>182 cm</b> cabinet fit a <b>1.85 m</b> doorway? Also convert <b>2.5 km</b> into metres.",
        visual_html=m2_tbl,
        steps=[
            "Convert 1.85 m &rarr; 1.85 &times; 100 = <b>185 cm</b>. Since 182 &lt; 185, <b>Yes (3 cm gap)</b>.",
            "2.5 km &times; 1,000 = <b>2,500 m</b>.",
        ],
        answer_str="Yes (3 cm gap) &nbsp;|&nbsp; 2,500 m",
        check_str="182 + 3 = 185 cm",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("10 mm = 1 cm", "Coin thickness (mm) vs finger width (cm).", "sky"),
        ("100 cm = 1 m", "Centi- means 1/100th (like 100p in &pound;1).", "purple"),
        ("1,000 m = 1 km", "Kilo- always means <b>1,000</b>.", "emerald"),
    ], cols=3)
    p2 = _p2(
        20, title, "Matching Mixed Units", m2,
        "Writing 2.4 m = 24 cm",
        "Confusing 10 mm/cm with 100 cm/m shrinks a 2.4 m board down to ruler size!",
        "Remember &lsquo;Century = 100&rsquo;",
        "1 metre = <b>100 centimetres</b>, so 2.4 &times; 100 = <b>240 cm</b>.",
        cards, g_rule, w_rule,
        "Never add or compare lengths in different units &mdash; convert both into cm or m first.",
    )
    return [p1, p2]


def _topic_21(title, kicker, photo_rel, g_rule, w_rule):
    mass_flow = V.flow_boxes([
        ("1 kg", "1,000 g", "sky"),
        ("kg &rarr; g", "&times; 1,000", "emerald"),
        ("g &rarr; kg", "&divide; 1,000", "purple"),
        ("Key Weights", "0.5 kg = 500 g | 0.25 kg = 250 g", "amber"),
    ], with_arrows=False)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Converting Parcel Weights (g &harr; kg)",
        question_html="Convert <b>1,750 g</b> into <b>kg</b>, and <b>2.4 kg</b> of flour into <b>grams</b>.",
        visual_html=V.flow_boxes([
            ("1,750 g &rarr; kg", "1,750 &divide; 1,000 = 1.75 kg", "sky"),
            ("2.4 kg &rarr; g", "2.4 &times; 1,000 = 2,400 g", "emerald"),
        ]),
        steps=[
            "g &rarr; kg (divide by 1,000): 1,750 &divide; 1,000 = <b>1.75 kg</b>.",
            "kg &rarr; g (multiply by 1,000): 2.4 &times; 1,000 = <b>2,400 g</b>.",
        ],
        answer_str="1.75 kg &nbsp;|&nbsp; 2,400 g",
        check_str="1.75 &times; 1,000 = 1,750 g",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        21, title, kicker, photo_rel,
        "Topic 21 Applied Context: Parcels, Scales &amp; Ingredients",
        "<p>Metric weight uses <b>grams (g)</b> and <b>kilograms (kg)</b>, where <b>1 kg = 1,000 g</b>.</p>"
        "<p>Shift digits <b>3 places</b> left (&times; 1,000) for kg &rarr; g, or <b>3 places</b> right (&divide; 1,000) for g &rarr; kg.</p>",
        "Kilograms &harr; Grams Conversion Bridge", "1 kg = 1,000 g",
        mass_flow,
        m1,
    )

    p_tbl = V.visual_table(
        ["Item", "Given", "In kg"],
        [
            ["Box A", "1.8 kg", "1.80 kg"],
            ["Box B", "950 g", "0.95 kg"],
            ["Box C", "1,600 g", "1.60 kg"],
        ],
        footer_row=["Sum", "Max 5 kg", ("4.35 kg", "hl-emerald")],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Courier 5 kg Weight Limit Check",
        question_html="Limit is <b>5 kg</b>. Combine <b>1.8 kg, 950 g, 1,600 g</b>. How far under limit?",
        visual_html=p_tbl,
        steps=[
            "Convert: 950 g = 0.95 kg; 1,600 g = 1.60 kg &rarr; Sum = <b>4.35 kg</b>.",
            "5.00 &minus; 4.35 = <b>0.65 kg (650 g)</b> under.",
        ],
        answer_str="0.65 kg (650 g) under",
        check_str="4,350 + 650 = 5,000 g",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Grams &amp; Kilograms",
        "Practice",
        [
            ("1", "Convert 3,250 g into kg."),
            ("2", "Convert 0.85 kg into grams."),
            ("3", "Total in kg: 750 g + 1.4 kg."),
            ("4", "How many 250 g bags from 3 kg?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        21, title, "Combining Mixed Weights", m2,
        "Adding 1.8 + 950 = 951.8",
        "Adding kg directly to g treats 950 grams as 950 kilograms!",
        "Convert to the Same Unit First",
        "Write 1.8 kg = <b>1,800 g</b> (or 950 g = <b>0.95 kg</b>) before adding.",
        drills, g_rule, w_rule,
        "On scales, 0.9 kg means 900 g, whereas 0.09 kg means only 90 g.",
    )
    return [p1, p2]


def _topic_22(title, kicker, photo_rel, g_rule, w_rule):
    jug = _jug_svg(500, 1000, "1,000 ml = 1 litre", height_mm=27)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Mixing Cleaning Solution (L &rarr; ml)",
        question_html="Mix <b>250 ml</b> disinfectant into <b>4.5 litres</b> water. Find total in <b>ml</b> and <b>litres</b>.",
        visual_html=V.flow_boxes([
            ("4.5 L &rarr; ml", "4,500 ml", "sky"),
            ("+ 250 ml", "4,750 ml", "amber"),
            ("In Litres", "4.75 L", "emerald"),
        ]),
        steps=[
            "Convert 4.5 L: 4.5 &times; 1,000 = <b>4,500 ml</b>.",
            "Add 250 ml &rarr; <b>4,750 ml</b> (divide by 1,000 &rarr; <b>4.75 litres</b>).",
        ],
        answer_str="4,750 ml (4.75 litres)",
        check_str="4.5 + 0.25 = 4.75 L",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        22, title, kicker, photo_rel,
        "Topic 22 Applied Context: Measuring Jugs &amp; Mixing Liquids",
        "<p>Liquid capacity uses <b>millilitres (ml)</b> and <b>litres (l)</b>, where <b>1 litre = 1,000 ml</b>.</p>"
        "<p>Multiply by <b>1,000</b> for L &rarr; ml and divide by <b>1,000</b> for ml &rarr; L.</p>",
        "Measuring Jug Guide", "1 L = 1,000 ml",
        jug,
        m1,
    )

    m2 = V.worked_model_box(
        badge="Model 2",
        title="Pouring 300 ml Cups from 3.6 Litres",
        question_html="A dispenser holds <b>3.6 litres</b> of juice. How many <b>300 ml</b> cups can be filled?",
        visual_html=V.flow_boxes([
            ("3.6 L &rarr; ml", "3,600 ml", "sky"),
            ("Divide", "3,600 &divide; 300", "purple"),
            ("Full Cups", "12 cups", "emerald"),
        ]),
        steps=[
            "Convert 3.6 L to ml: 3.6 &times; 1,000 = <b>3,600 ml</b>.",
            "Divide by cup size: 3,600 &divide; 300 = 36 &divide; 3 = <b>12 cups</b>.",
        ],
        answer_str="12 cups",
        check_str="12 &times; 300 = 3,600 ml = 3.6 L",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("0.5 L = 500 ml", "Half litre = 500 ml; quarter litre = <b>250 ml</b>.", "sky"),
        ("Cancel Zeros", "3,600 &divide; 300 = <b>36 &divide; 3 = 12</b>.", "emerald"),
        ("Same-Unit Rule", "Always convert L &rarr; ml before dividing.", "purple"),
    ], cols=3)
    p2 = _p2(
        22, title, "Pouring &amp; Division Checks", m2,
        "Dividing 3.6 &divide; 300 = 0.012",
        "Dividing litres directly by millilitres mixes units and produces a tiny impossible decimal.",
        "Match Units Before Dividing",
        "Turn 3.6 L into <b>3,600 ml</b> first, then 3,600 &divide; 300 = <b>12 cups</b>.",
        cards, g_rule, w_rule,
        "A 1-litre bottle of water weighs about 1 kg (handy for checking estimates).",
    )
    return [p1, p2]


def _topic_23(title, kicker, photo_rel, g_rule, w_rule):
    rect_diag = _rect_svg("Length = 9 m", "Width = 6 m", "Perimeter = 9 + 6 + 9 + 6 = 30 m", height_mm=27)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Fencing a Rectangular Garden (9 m &times; 6 m)",
        question_html="A garden measures <b>9 m by 6 m</b>. How many metres of fencing enclose all 4 sides?",
        visual_html=V.flow_boxes([
            ("Length + Width", "9 + 6 = 15 m", "sky"),
            ("Double for 4 Sides", "2 &times; 15 = 30 m", "emerald"),
        ]),
        steps=[
            "Opposite sides are equal: two lengths of 9 m and two widths of 6 m.",
            "2 &times; (9 + 6) = 2 &times; 15 = <b>30 m</b>.",
        ],
        answer_str="30 metres",
        check_str="9 + 6 + 9 + 6 = 30 m",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        23, title, kicker, photo_rel,
        "Topic 23 Applied Context: Fencing, Skirting &amp; Borders",
        "<p><b>Perimeter</b> is the total distance all the way around the <b>outside edge</b> of a 2D shape.</p>"
        "<p>For a rectangle, add all 4 sides or use <b>2 &times; (length + width)</b>. Units stay linear (<b>m, cm</b>).</p>",
        "Rectangle Boundary Method", "Outside Distance",
        rect_diag,
        m1,
    )

    l_diag = V.l_shape_svg("10 m", "8 m", "4 m", "5 m", "? h = 3 m", "? w = 6 m", split_mode=False, height_mm=33)
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Compound L-Shape Perimeter",
        question_html="Find the two missing sides and calculate the perimeter of this L-shaped patio.",
        visual_html=l_diag,
        steps=[
            "Missing vertical = 8 &minus; 5 = <b>3 m</b>; missing horizontal = 10 &minus; 4 = <b>6 m</b>.",
            "Walk around all 6 edges: 4 + 3 + 6 + 5 + 10 + 8 = <b>36 m</b>.",
        ],
        answer_str="36 m",
        check_str="2 &times; (10 + 8) = 36 m",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Perimeter",
        "Practice",
        [
            ("1", "Perimeter of a 12 cm &times; 5 cm card."),
            ("2", "Perimeter of a square with side 7.5 m."),
            ("3", "10 m &times; 4 m pen with a 2 m gate gap. Fencing?"),
            ("4", "Triangle sides 6 cm, 8 cm, 10 cm. Perimeter?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        23, title, "L-Shapes &amp; Missing Edges", m2,
        "Writing 9 + 6 = 15 m (or 30 m&sup2;)",
        "Forgetting opposite sides halves the fencing, and writing m&sup2; confuses perimeter with area!",
        "Tick Off Every Edge Around the Shape",
        "Count all 4 sides of a rectangle (or all 6 sides of an L-shape) and keep units as <b>m</b> or <b>cm</b>.",
        drills, g_rule, w_rule,
        "Subtract any doorway or gate width at the end when a gap is left open.",
    )
    return [p1, p2]


def _topic_24(title, kicker, photo_rel, g_rule, w_rule):
    area_grid = _rect_svg("Length = 4.5 m", "Width = 3 m", "Area = 4.5 &times; 3 = 13.5 m&sup2;", fill="#dcfce7", stroke="#15803d", grid=True, height_mm=27)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Carpeting a Bedroom Floor (4.5 m &times; 3 m)",
        question_html="A floor is <b>4.5 m by 3 m</b>. Find its area and carpet cost at <b>&pound;14 per m&sup2;</b>.",
        visual_html=V.flow_boxes([
            ("Area", "4.5 &times; 3 = 13.5 m&sup2;", "sky"),
            ("Cost", "13.5 &times; &pound;14 = &pound;189", "emerald"),
        ]),
        steps=[
            "Multiply length &times; width: 4.5 &times; 3 = <b>13.5 m&sup2;</b>.",
            "Multiply by price per m&sup2;: 13.5 &times; &pound;14 = <b>&pound;189.00</b>.",
        ],
        answer_str="13.5 m&sup2; &nbsp;|&nbsp; &pound;189.00",
        check_str="13 &times; 14 = 182; + 7 = 189",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        24, title, kicker, photo_rel,
        "Topic 24 Applied Context: Flooring, Turfing &amp; Painting Walls",
        "<p><b>Area</b> measures flat surface space inside a 2D shape in <b>square units (m&sup2;, cm&sup2;)</b>.</p>"
        "<p>Use <b>Area = length &times; width</b>. Split compound L-shapes into two rectangles and add their areas.</p>",
        "Area = Length &times; Width Guide", "Square Units (m&sup2;)",
        area_grid,
        m1,
    )

    l_split = V.l_shape_svg("10 m", "8 m", "4 m", "5 m", "3 m", "6 m", split_mode=True, height_mm=33)
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Compound L-Shape Area (Split A + B)",
        question_html="Find total area of this L-shaped office by splitting into <b>Shape A</b> and <b>Shape B</b>.",
        visual_html=l_split,
        steps=[
            "Shape A: 4 m &times; 8 m = <b>32 m&sup2;</b>; Shape B: (10 &minus; 4) &times; 5 = 6 &times; 5 = <b>30 m&sup2;</b>.",
            "Total area = 32 + 30 = <b>62 m&sup2;</b>.",
        ],
        answer_str="62 m&sup2;",
        check_str="(10 &times; 8) &minus; (6 &times; 3) = 80 &minus; 18 = 62 m&sup2;",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Area = l &times; w", "Covers surface: carpet, tiles, turf, paint.", "sky"),
        ("Perimeter = Edge", "Around outside: fencing, skirting, borders.", "amber"),
        ("Square Units", "Always end area answers in <b>m&sup2; or cm&sup2;</b>.", "emerald"),
    ], cols=3)
    p2 = _p2(
        24, title, "Compound L-Shape Areas", m2,
        "Doing 2 &times; (4.5 + 3) = 15 m for Area",
        "Doubling length + width gives the <b>perimeter</b> around the edge, not the carpet area inside!",
        "Multiply Length &times; Width for Area",
        "Multiply 4.5 &times; 3 = <b>13.5 m&sup2;</b> and include the square unit symbol.",
        cards, g_rule, w_rule,
        "Ensure both length and width are in the same unit (both m or both cm) before multiplying.",
    )
    return [p1, p2]


def _symmetry_shapes_svg(height_mm: float = 29) -> str:
    """2D Shapes & Lines of Symmetry SVG (Square=4, Rectangle=2, Equilateral Triangle=3, Parallelogram=0)."""
    el = [
        # Square (4 lines)
        '<rect x="20" y="22" width="54" height="54" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.2"/>',
        '<line x1="47" y1="15" x2="47" y2="83" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,2"/>',
        '<line x1="13" y1="49" x2="81" y2="49" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,2"/>',
        '<line x1="15" y1="17" x2="79" y2="81" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,2"/>',
        '<line x1="79" y1="17" x2="15" y2="81" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,2"/>',
        '<text x="47" y="99" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0369a1">Square: 4 lines</text>',
        # Rectangle (2 lines)
        '<rect x="114" y="28" width="76" height="42" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>',
        '<line x1="152" y1="20" x2="152" y2="78" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,2"/>',
        '<line x1="106" y1="49" x2="198" y2="49" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,2"/>',
        '<text x="152" y="99" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#15803d">Rectangle: 2 lines</text>',
        # Equilateral triangle (3 lines)
        '<polygon points="256,20 222,76 290,76" fill="#fef3c7" stroke="#d97706" stroke-width="2.2"/>',
        '<line x1="256" y1="14" x2="256" y2="82" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,2"/>',
        '<line x1="219" y1="79" x2="276" y2="45" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,2"/>',
        '<line x1="293" y1="79" x2="236" y2="45" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,2"/>',
        '<text x="256" y="99" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#b45309">Eq. Triangle: 3</text>',
        # Parallelogram (0 lines)
        '<polygon points="342,26 398,26 384,76 328,76" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2.2"/>',
        '<text x="363" y="99" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#7e22ce">Parallelogram: 0</text>',
    ]
    svg = f'<svg viewBox="0 0 422 112" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _topic_25(title, kicker, photo_rel, g_rule, w_rule):
    sym_svg = _symmetry_shapes_svg(height_mm=28)
    ang_svg = _angles_overview_svg(height_mm=28)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Lines of Symmetry &amp; Drawing 2D Shapes",
        question_html="How many lines of symmetry does a <b>rectangle</b> have, and why do its corners stay at <b>90&deg;</b> when you draw one on a grid?",
        visual_html=ang_svg,
        steps=[
            "A rectangle folds onto itself along <b>2 mirror lines</b> (one vertical, one horizontal; diagonals do NOT match).",
            "To draw a 2D rectangle accurately, make opposite sides equal and use grid lines for <b>90&deg; right-angle corners</b>.",
        ],
        answer_str="2 lines of symmetry &nbsp;|&nbsp; 4 right angles (90&deg;)",
        check_str="A square has 4 lines of symmetry; a rectangle has 2",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        25, title, kicker, photo_rel,
        "Topic 25 Applied Context: Floor Tiling, Symmetry &amp; Shape Plans",
        "<p>A <b>line of symmetry</b> (mirror line) splits a 2D shape into two identical halves that fold flat onto each other.</p>"
        "<p>Angles: <b>Right = 90&deg;</b> (square corner), <b>Acute = &lt; 90&deg;</b>, <b>Obtuse = 90&deg;&ndash;180&deg;</b>, <b>Straight line = 180&deg;</b>.</p>",
        "Lines of Symmetry &amp; 2D Shapes", "Mirror Lines &bull; Corners",
        sym_svg,
        m1,
    )

    ang_m2 = _straight_angle_svg(65, "x", height_mm=30)
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Missing Angle on a Straight Line",
        question_html="Two angles sit on a straight line. One is <b>65&deg;</b>. Find <b>x</b> and name its angle type.",
        visual_html=ang_m2,
        steps=[
            "Angles on a straight line add up to <b>180&deg;</b>.",
            "x = 180&deg; &minus; 65&deg; = <b>115&deg;</b> (between 90&deg; and 180&deg; &rarr; <b>obtuse</b>).",
        ],
        answer_str="115&deg; (Obtuse angle)",
        check_str="115&deg; + 65&deg; = 180&deg;",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Symmetry, 2D Shapes &amp; Angles",
        "Practice",
        [
            ("1", "How many lines of symmetry has a square?"),
            ("2", "Right angle (90&deg;) split into 35&deg; and y. Find y."),
            ("3", "How many sides has a regular hexagon?"),
            ("4", "How many lines of symmetry has an equilateral triangle?"),
        ],
        cols=2, box_h_mm=13.0, tone="sky",
    )
    p2 = _p2(
        25, title, "Symmetry, 2D Shapes &amp; Angles", m2,
        "Drawing Diagonal Symmetry on a Rectangle",
        "Folding a non-square rectangle along a diagonal does <b>not</b> line up the corners.",
        "Fold Straight Horizontally &amp; Vertically",
        "A rectangle has only <b>2 lines of symmetry</b> (across the middle of opposite sides).",
        drills, g_rule, w_rule,
        "A small square drawn in a corner always means exactly 90&deg; (right angle).",
    )
    return [p1, p2]


def _topic_26(title, kicker, photo_rel, g_rule, w_rule):
    rose = V.compass_rose_svg(highlight="E", turn_lbl="N + 90° Clockwise = E", height_mm=28)
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Compass Turns: Clockwise &amp; Half Turns",
        question_html="A van faces <b>North</b>, turns <b>90&deg; clockwise</b>, then turns <b>180&deg;</b>. New heading?",
        visual_html=V.flow_boxes([
            ("Start", "North", "sky"),
            ("+90&deg; CW", "East", "amber"),
            ("+180&deg;", "West", "emerald"),
        ]),
        steps=[
            "From North, 90&deg; clockwise points <b>East</b>.",
            "A 180&deg; half turn reverses directly across from East to <b>West</b>.",
        ],
        answer_str="West",
        check_str="90&deg; + 180&deg; = 270&deg; CW = West",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        26, title, kicker, photo_rel,
        "Topic 26 Applied Context: Delivery Routes &amp; Map Grids",
        "<p>Main compass points clockwise: <b>North, East, South, West</b> (<i>&lsquo;Naughty Elephants Squirt Water&rsquo;</i>), <b>90&deg;</b> apart.</p>"
        "<p>Halfway points (<b>NE, SE, SW, NW</b>) sit at <b>45&deg;</b> between them.</p>",
        "8-Point Compass Rose Guide", "N-E-S-W Clockwise",
        rose,
        m1,
    )

    grid_svg = V.grid_ref_svg(
        highlight_cell=("D", 4),
        label="D4 End",
        cols=5, rows=5,
        markers=[("B", 2, "B2 Start", "#dc2626")],
        height_mm=33,
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Following Steps on a Map Grid",
        question_html="Start at <b>B2</b>, move <b>2 squares North</b>, then <b>2 squares East</b>. Final grid reference?",
        visual_html=grid_svg,
        steps=[
            "From B2, move 2 North (up): row 2 &rarr; row 4 (B4).",
            "Move 2 East (right): column B &rarr; C &rarr; D &rarr; <b>D4</b>.",
        ],
        answer_str="D4",
        check_str="Letter across first, number up second",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Clockwise", "Turns right: N &rarr; E &rarr; S &rarr; W.", "sky"),
        ("Anti-Clockwise", "Turns left: N &rarr; W &rarr; S &rarr; E.", "amber"),
        ("Grid Order", "Read column letter <b>across</b> first, row number <b>up</b>.", "emerald"),
    ], cols=3)
    p2 = _p2(
        26, title, "Map Grids &amp; Turns", m2,
        "Turning Left for Clockwise",
        "Turning 90&deg; left from North lands on <b>West</b>, which is anti-clockwise.",
        "Picture a Clock Face",
        "12 is North, 3 is East, 6 is South, 9 is West &mdash; clockwise moves 12 &rarr; 3 (North &rarr; East).",
        cards, g_rule, w_rule,
        "Remember &lsquo;WE&rsquo; horizontally: West is on the LEFT and East is on the RIGHT.",
    )
    return [p1, p2]


def _topic_30(title, kicker, photo_rel, g_rule, w_rule):
    tally_tbl = V.visual_table(
        ["Travel Type", "Tally Marks", "Frequency"],
        [
            ["Car", _tally_svg(14, "14"), ("14", "hl-sky")],
            ["Bus", _tally_svg(9, "9"), ("9", "hl-emerald")],
            ["Walk", _tally_svg(7, "7"), ("7", "hl-purple")],
        ],
        footer_row=["Total", "30 responses", ("30", "hl-amber")],
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Recording 14 Tallies &amp; Checking Total",
        question_html="A survey logs <b>14 cars</b>, <b>9 buses</b>, and <b>7 walkers</b>. Show the 14 tally and total.",
        visual_html=V.flow_boxes([
            ("Two 5-Gates", "5 + 5 = 10", "sky"),
            ("Four Singles", "10 + 4 = 14", "purple"),
            ("Total", "14 + 9 + 7 = 30", "emerald"),
        ]),
        steps=[
            "Draw 4 vertical lines crossed by a 5th diagonal line for each 5.",
            "14 = two 5-gates + 4 single lines; sum frequencies = <b>30</b>.",
        ],
        answer_str="14 = 5 + 5 + 4 &nbsp;|&nbsp; Total = 30",
        check_str="14 + 9 + 7 = 30",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        30, title, kicker, photo_rel,
        "Topic 30 Applied Context: Surveys, Stock Counts &amp; Tallies",
        "<p><b>Tally charts</b> record counts quickly in groups of <b>5</b> (4 vertical strokes crossed by the 5th).</p>"
        "<p>A <b>frequency table</b> turns tally bundles into numbers with a <b>Total</b> check at the bottom.</p>",
        "5-Bar Gate Tally &amp; Frequency Table", "Groups of 5",
        tally_tbl,
        m1,
    )

    lunch_tbl = V.visual_table(
        ["Meal", "Tally", "Freq"],
        [
            ["Sandwich", _tally_svg(12, height_mm=5.2), "12"],
            ["Hot Meal", _tally_svg(20, height_mm=5.2), "20"],
            ["Soup", _tally_svg(8, height_mm=5.2), ("? (8)", "hl-emerald")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Missing Frequency (40 Staff)",
        question_html="<b>40 staff</b> chose a meal. Find missing <b>Soup</b> frequency and top choice.",
        visual_html=lunch_tbl,
        steps=[
            "Known = 12 + 20 = <b>32</b>; Soup = 40 &minus; 32 = <b>8</b>.",
            "Highest is 20 &rarr; <b>Hot Meal</b> is top.",
        ],
        answer_str="Soup = 8 &nbsp;|&nbsp; Hot Meal top",
        check_str="12 + 20 + 8 = 40",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Tally &amp; Frequency Tables",
        "Practice",
        [
            ("1", "Value of 3 five-gates + 2 lines?"),
            ("2", "Show 19 as 5-gates and singles."),
            ("3", "Tally shows 5 + 5 + 5 + 3. Frequency?"),
            ("4", "25 votes, 18 Tea. How many Coffee?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        30, title, "Missing Totals &amp; Checks", m2,
        "Drawing 5 Lines Before Crossing (Bundles of 6)",
        "Crossing 5 upright lines creates groups of 6, breaking every multiple of 5.",
        "4 Upright + 1 Diagonal = 5",
        "Count &lsquo;1, 2, 3, 4, cross on 5&rsquo; so every bundle equals 5.",
        drills, g_rule, w_rule,
        "Cross off each item from the raw list as you mark its tally.",
    )
    return [p1, p2]


def _topic_31(title, kicker, photo_rel, g_rule, w_rule):
    bc1 = V.bar_chart_svg(
        "Daily Shop Sales (Units)",
        "Sales",
        [("Mon", 25, "#0284c7"), ("Tue", 30, "#7e22ce"), ("Wed", 40, "#16a34a"), ("Thu", 20, "#d97706"), ("Fri", 35, "#0d9488")],
        max_y=50, step_y=10, height_mm=29,
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Comparing Sales Bars &amp; Finding Totals",
        question_html="How many <b>more sales</b> on <b>Wednesday</b> than <b>Monday</b>, and what is the 5-day total?",
        visual_html=V.flow_boxes([
            ("Wed &minus; Mon", "40 &minus; 25 = 15", "emerald"),
            ("5-Day Sum", "25 + 30 + 40 + 20<br>+ 35 = 150", "purple"),
        ], with_arrows=False),
        steps=[
            "Wed = <b>40</b>, Mon = <b>25</b> &rarr; difference = 40 &minus; 25 = <b>15 more sales</b>.",
            "Sum all 5 bars: 25 + 30 + 40 + 20 + 35 = <b>150 sales</b>.",
        ],
        answer_str="15 more sales &nbsp;|&nbsp; Total = 150",
        check_str="25 + 15 = 40",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        31, title, kicker, photo_rel,
        "Topic 31 Applied Context: Sales Reports &amp; Visual Comparisons",
        "<p><b>Bar charts</b> compare categories with equal-width bars separated by equal gaps.</p>"
        "<p>Always check the <b>vertical axis scale</b> first (e.g. steps of 2, 5, 10, or 20) before reading values.</p>",
        "Annotated Bar Chart Guide", "Check Scale First",
        bc1,
        m1,
    )

    bc2 = V.bar_chart_svg(
        "Weekly Parcels Dispatched",
        "Parcels",
        [("Wk 1", 45, "#0284c7"), ("Wk 2", 30, "#dc2626"), ("Wk 3", 55, "#16a34a"), ("Wk 4", 50, "#7e22ce")],
        max_y=60, step_y=10, height_mm=31,
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Half-Grid Values &amp; Target Check",
        question_html="Find the difference between the <b>busiest</b> and <b>quietest</b> weeks, and check if total &gt; <b>175</b>.",
        visual_html=bc2,
        steps=[
            "Halfway between 10s = +5: Wk 1 = 45, Wk 2 = 30, Wk 3 = 55, Wk 4 = 50.",
            "Difference = 55 &minus; 30 = <b>25</b>; Total = 45 + 30 + 55 + 50 = <b>180 (&gt; 175, Yes)</b>.",
        ],
        answer_str="Difference = 25 &nbsp;|&nbsp; Yes (180 &gt; 175)",
        check_str="180 &minus; 175 = 5 over target",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Title &amp; Axes", "Include chart <b>title</b> and labelled <b>x and y axes</b>.", "sky"),
        ("Equal Gaps", "Leave equal spaces between bars of equal width.", "amber"),
        ("Start at Zero", "Begin vertical axis at <b>0</b> with equal scale steps.", "emerald"),
    ], cols=3)
    p2 = _p2(
        31, title, "Scales, Drawing Rules &amp; Totals", m2,
        "Reading Halfway Between 20 and 30 as 21",
        "Assuming 1 grid square = 1 ignores the vertical axis step (half of 10 is 5, giving 25).",
        "Divide the Step by Sub-Divisions",
        "10 &divide; 2 halves = <b>5 per half-square</b>; check every tick mark carefully.",
        cards, g_rule, w_rule,
        "When drawing a bar chart, pick a clean vertical scale (2s, 5s, or 10s) that uses most of the grid height.",
    )
    return [p1, p2]


def _topic_32(title, kicker, photo_rel, g_rule, w_rule):
    pic1 = _pictogram_svg(
        [("Mon Cars", 3.5, "#0284c7"), ("Tue Vans", 2.0, "#16a34a"), ("Wed Lorries", 1.25, "#d97706")],
        "1 full circle = 8 vehicles",
        height_mm=28,
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Whole, Half &amp; Quarter Symbols",
        question_html="Key: <b>1 circle = 8 vehicles</b>. Find Monday (<b>3.5 circles</b>) and Wednesday (<b>1.25 circles</b>).",
        visual_html=V.flow_boxes([
            ("Mon (3.5)", "24 + 4 = 28", "sky"),
            ("Wed (1.25)", "8 + 2 = 10", "emerald"),
        ]),
        steps=[
            "Monday: 3 &times; 8 = 24, plus half circle (8 &divide; 2 = 4) &rarr; <b>28 vehicles</b>.",
            "Wednesday: 1 &times; 8 = 8, plus quarter circle (8 &divide; 4 = 2) &rarr; <b>10 lorries</b>.",
        ],
        answer_str="28 vehicles (Mon) &nbsp;|&nbsp; 10 lorries (Wed)",
        check_str="Half of 8 = 4; quarter of 8 = 2",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        32, title, kicker, photo_rel,
        "Topic 32 Applied Context: Pictograms &amp; Visual Keys",
        "<p>A <b>pictogram</b> uses repeating symbols where the <b>Key</b> tells you what one full symbol represents.</p>"
        "<p>Half symbol = <b>&divide; 2</b>; quarter symbol = <b>&divide; 4</b>.</p>",
        "Pictogram with Key-Fraction Breakdown", "Check Key First",
        pic1,
        m1,
    )

    pic2 = _pictogram_svg(
        [("Morning", 2.5, "#7e22ce"), ("Afternoon", 3.25, "#0284c7"), ("Evening", 1.75, "#16a34a")],
        "1 full circle = 12 parcels",
        height_mm=24,
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Courier Pictogram (1 Circle = 12 Parcels)",
        question_html="With <b>1 circle = 12 parcels</b>, find total parcels delivered.",
        visual_html=pic2,
        steps=[
            "2.5 &times; 12 = <b>30</b>; 3.25 &times; 12 = <b>39</b>; 1.75 &times; 12 = <b>21</b>.",
            "Total = 30 + 39 + 21 = <b>90 parcels</b>.",
        ],
        answer_str="90 parcels",
        check_str="7.5 &times; 12 = 90",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Pictograms",
        "Practice",
        [
            ("1", "Key: 1 star = 10 books. 4.5 stars?"),
            ("2", "Key: 1 mug = 4 coffees. Symbols for 18?"),
            ("3", "Key: 1 icon = 16 tickets. 3/4 icon?"),
            ("4", "Key: 1 box = 20 tins. How many more tins in 4 boxes than 2.5 boxes?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        32, title, "Half &amp; Quarter Key Symbols", m2,
        "Counting 3.5 Symbols as &lsquo;3.5 Vehicles&rsquo;",
        "Ignoring the Key misses multiplying by 8 and gives impossible fractional vehicles.",
        "Circle the Key Before Counting",
        "Note what <b>1 whole, 1/2, and 1/4</b> symbol equal beside the key first.",
        drills, g_rule, w_rule,
        "When drawing a pictogram, choose a key like 4, 8, or 10 that divides neatly.",
    )
    return [p1, p2]


def _topic_33(title, kicker, photo_rel, g_rule, w_rule):
    mean_flow = V.flow_boxes([
        ("1. Sum Values", "7+8+8+9+8 = 40", "sky"),
        ("2. Count", "5 days", "purple"),
        ("3. Divide", "40 &divide; 5 = 8 h", "emerald"),
    ])
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Mean Daily Working Hours",
        question_html="Daily hours over 5 days are <b>7, 8, 8, 9, 8</b>. Calculate the <b>mean</b>.",
        visual_html=V.bar_model(
            [("7 h", "sky"), ("8 h", "sky"), ("8 h", "sky"), ("9 h", "amber"), ("8 h", "sky")],
            total_label="Sum = 40 h &divide; 5 days = 8 h",
            legend="Levelling 9 down to 8 raises 7 up to 8",
        ),
        steps=[
            "Sum all values: 7 + 8 + 8 + 9 + 8 = <b>40 hours</b>.",
            "Divide by count (5): 40 &divide; 5 = <b>8 hours</b>.",
        ],
        answer_str="8 hours",
        check_str="Mean (8) lies between Min (7) and Max (9)",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        33, title, kicker, photo_rel,
        "Topic 33 Applied Context: Daily Averages &amp; Performance Targets",
        "<p>The <b>mean</b> shares a total equally: <b>Mean = Sum of all values &divide; Number of values</b>.</p>"
        "<p>The mean must always lie between the <b>smallest</b> and <b>largest</b> values in your list.</p>",
        "3-Step Mean Average Method", "Total &divide; Count",
        mean_flow,
        m1,
    )

    drv_tbl = V.visual_table(
        ["Driver", "4-Day Parcels", "Total &divide; 4"],
        [
            ["Driver A", "24, 30, 28, 38", ("120 &divide; 4 = 30", "hl-emerald")],
            ["Driver B", "32, 26, 34, 36", ("128 &divide; 4 = 32", "hl-sky")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Comparing Drivers Using the Mean",
        question_html="Compare the 4-day mean parcel deliveries of <b>Driver A</b> and <b>Driver B</b>.",
        visual_html=drv_tbl,
        steps=[
            "Driver A: 120 &divide; 4 = <b>30</b>; Driver B: 128 &divide; 4 = <b>32</b>.",
            "Driver B is higher by 32 &minus; 30 = <b>2 parcels/day</b>.",
        ],
        answer_str="Driver B (32 vs 30, higher by 2)",
        check_str="30 &times; 4 = 120; 32 &times; 4 = 128",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Total &divide; Count", "Add every value (including zeros!) and divide by the count.", "sky"),
        ("Boundary Sanity", "Mean bigger than Max? You forgot to divide!", "amber"),
        ("Reverse Check", "<b>Mean &times; Count = Starting Sum</b>.", "emerald"),
    ], cols=3)
    p2 = _p2(
        33, title, "Comparing Means &amp; Reverse Checks", m2,
        "Dividing by 4 When 5 Days Recorded (One Was 0)",
        "Dropping a zero day reduces the divisor incorrectly and inflates the mean.",
        "Count Every Entry Including Zeros",
        "Divide the total by the <b>full count of entries</b> and check your sum first.",
        cards, g_rule, w_rule,
        "If given a target mean (e.g. mean of 5 tests is 12), multiply 12 &times; 5 = 60 to find the required total first.",
    )
    return [p1, p2]


def _topic_34(title, kicker, photo_rel, g_rule, w_rule):
    rng_nl = V.number_line_svg(
        35, 75, [35, 40, 45, 50, 55, 60, 65, 70, 75],
        [(38, "Min 38", "#0284c7"), (71, "Max 71", "#dc2626")],
        [(38, 71, "Range = 71 - 38 = 33", "#15803d")],
        title="Range = Spread Between Lowest (38) and Highest (71)",
        height_mm=31,
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Spread of Daily Call Volumes",
        question_html="Call volumes: <b>45, 62, 38, 55, 71, 49</b>. Calculate the <b>range</b>.",
        visual_html=V.flow_boxes([
            ("Max", "71", "amber"),
            ("Min", "38", "sky"),
            ("Range", "71 &minus; 38 = 33", "emerald"),
        ]),
        steps=[
            "Scan for highest (<b>71</b>) and lowest (<b>38</b>).",
            "Range = 71 &minus; 38 = <b>33 calls</b>.",
        ],
        answer_str="33 calls",
        check_str="38 + 33 = 71",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        34, title, kicker, photo_rel,
        "Topic 34 Applied Context: Quality Control &amp; Consistency",
        "<p><b>Range = Highest value &minus; Lowest value</b>. It measures spread, not average.</p>"
        "<p>A <b>smaller range</b> means results are steadier and <b>more consistent</b>.</p>",
        "Visual Spread Guide", "High &minus; Low",
        rng_nl,
        m1,
    )

    cons_tbl = V.visual_table(
        ["Machine", "Samples (g)", "Range"],
        [
            ["Machine A", "49, 51, 50, 52", ("52 &minus; 49 = 3 g", "hl-emerald")],
            ["Machine B", "42, 58, 45, 55", ("58 &minus; 42 = 16 g", "hl-amber")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Machine Consistency Using Range",
        question_html="Compare the ranges of <b>Machine A</b> and <b>Machine B</b>. Which is more consistent?",
        visual_html=cons_tbl,
        steps=[
            "Machine A range = 52 &minus; 49 = <b>3 g</b>; Machine B range = 58 &minus; 42 = <b>16 g</b>.",
            "<b>Machine A is more consistent</b> because its range (3 g) is smaller.",
        ],
        answer_str="Machine A (Range 3 g vs 16 g)",
        check_str="Smaller range = tighter spread",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Range &amp; Spread",
        "Practice",
        [
            ("1", "Range of: 14, 29, 8, 22, 19."),
            ("2", "Range of prices: &pound;4.50, &pound;6.20, &pound;3.85, &pound;5.10."),
            ("3", "Temperatures: &minus;4&deg;C to +9&deg;C. Find range."),
            ("4", "Team X range 12, Team Y range 5. Who is steadier?"),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        34, title, "Consistency &amp; Spread", m2,
        "Doing 49 &minus; 45 = 4 Without Scanning",
        "First and last numbers in an unsorted list are rarely the true minimum and maximum!",
        "Circle Highest &amp; Underline Lowest",
        "Mark the true <b>Max (71)</b> and <b>Min (38)</b> before subtracting.",
        drills, g_rule, w_rule,
        "With negative temperatures like &minus;4&deg;C to +9&deg;C, the range is 9 &minus; (&minus;4) = 13&deg;C, not 5&deg;C.",
    )
    return [p1, p2]


def _topic_35(title, kicker, photo_rel, g_rule, w_rule):
    post_tbl = V.visual_table(
        ["Service", "Max Wt", "1st Class", "2nd Class"],
        [
            ["Letter", "100 g", "&pound;1.35", "&pound;0.85"],
            ["Large Letter", "250 g", ("&pound;1.55", "hl-sky"), "&pound;1.15"],
            ["Small Parcel", "2 kg", ("&pound;3.29", "hl-emerald"), "&pound;2.85"],
        ],
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Postage from a Multi-Column Table",
        question_html="Find <b>1st Class</b> total for <b>3 Small Parcels</b> and <b>1 Large Letter</b>.",
        visual_html=V.flow_boxes([
            ("3 Parcels", "3 &times; &pound;3.29 = &pound;9.87", "emerald"),
            ("+ Large Letter", "&pound;9.87 + &pound;1.55 = &pound;11.42", "purple"),
        ]),
        steps=[
            "Small Parcel 1st Class = <b>&pound;3.29</b>; Large Letter = <b>&pound;1.55</b>.",
            "3 &times; &pound;3.29 + &pound;1.55 = &pound;9.87 + &pound;1.55 = <b>&pound;11.42</b>.",
        ],
        answer_str="&pound;11.42",
        check_str="3 &times; 3.30 + 1.55 = 11.45 (3p below!)",
        tone="sky",
        layout="side",
    )
    p1 = _p1(
        35, title, kicker, photo_rel,
        "Topic 35 Applied Context: Tariffs, Price Lists &amp; Booking Tables",
        "<p>Data tables organise rates into labelled <b>rows</b> and <b>columns</b>.</p>"
        "<p>Check both row and column headers &mdash; plus <b>weight bands or daily fees</b> &mdash; before multiplying.</p>",
        "Cross-Reference Postage Table", "Row &times; Column",
        post_tbl,
        m1,
    )

    hire_tbl = V.visual_table(
        ["Vehicle", "Daily Rate", "Ins / Day"],
        [
            ["Small Van", "&pound;48.00", "&pound;10.00"],
            ["Medium Van", ("&pound;65.00", "hl-sky"), ("&pound;12.00", "hl-amber")],
            ["Large Van", "&pound;85.00", "&pound;15.00"],
        ],
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Van Hire Table with Daily Insurance",
        question_html="Hire a <b>Medium Van for 3 days</b> with daily insurance. Find total hire charge.",
        visual_html=hire_tbl,
        steps=[
            "Daily cost = &pound;65.00 + &pound;12.00 = <b>&pound;77.00/day</b>.",
            "3 days = 3 &times; &pound;77.00 = <b>&pound;231.00</b>.",
        ],
        answer_str="&pound;231.00",
        check_str="(3&times;65 = 195) + (3&times;12 = 36) = &pound;231",
        tone="emerald",
        layout="side",
    )
    cards = V.cheat_grid([
        ("Check Units", "Verify if prices are <b>per day, per item, or per kg</b>.", "sky"),
        ("Weight Bands", "300 g exceeds 250 g &rarr; moves up to the next band!", "amber"),
        ("Read Footnotes", "Check notes on deposits, VAT, or weekend rates.", "emerald"),
    ], cols=3)
    p2 = _p2(
        35, title, "Multi-Column Rates &amp; Conditions", m2,
        "Calculating (3 &times; &pound;65) + &pound;12 = &pound;207",
        "The header says <b>Ins / Day</b>, so insurance must be multiplied by all 3 days, not added once!",
        "Multiply Every Daily Fee",
        "Add daily fees first (&pound;65 + &pound;12 = &pound;77/day), then multiply by 3 days (<b>&pound;231.00</b>).",
        cards, g_rule, w_rule,
        "Underline the exact row and column on the exam paper so you never copy from a neighbouring row.",
    )
    return [p1, p2]


def _topic_36(title, kicker, photo_rel, g_rule, w_rule):
    p_scale = V.prob_scale_svg(
        [(0.0, "Roll 7 (0)", "#dc2626"), (0.5, "Even (0.5)", "#d97706"), (1.0, "1 to 6 (1)", "#15803d")],
        height_mm=31,
    )
    m1 = V.worked_model_box(
        badge="Model 1",
        title="Fair Dice on the 0 to 1 Scale",
        question_html="On a fair 1&ndash;6 dice, describe: <b>(a)</b> rolling 1&ndash;6, <b>(b)</b> rolling even, <b>(c)</b> rolling 7.",
        visual_html=V.flow_boxes([
            ("(a) 1 to 6", "1 (Certain)", "emerald"),
            ("(b) Even", "0.5 (Evens)", "sky"),
            ("(c) Roll 7", "0 (Impossible)", "crimson"),
        ], with_arrows=False),
        steps=[
            "(a) 6/6 faces match &rarr; <b>Certain (1)</b>; (b) 3/6 = 0.5 &rarr; <b>Evens</b>; (c) 0/6 &rarr; <b>Impossible (0)</b>.",
        ],
        answer_str="(a) Certain (1) | (b) Evens (0.5) | (c) Impossible (0)",
        check_str="All probabilities sit from 0 to 1",
        tone="sky",
        layout="stack",
    )
    p1 = _p1(
        36, title, kicker, photo_rel,
        "Topic 36 Applied Context: Risk, Raffles &amp; Fair Games",
        "<p><b>Probability</b> sits on a scale from <b>0 (Impossible)</b> to <b>1 (Certain)</b>, using words (Impossible, Unlikely, Evens, Likely, Certain), fractions, or decimals.</p>"
        "<p><b>Probability = Favourable outcomes &divide; Total outcomes</b>.</p>",
        "0 to 1 Probability Scale", "0 &rarr; 1 Scale",
        p_scale,
        m1,
    )

    raffle_bar = V.bar_model(
        [("Red (3)", "rose"), ("Blue (5)", "sky"), ("Green (2)", "emerald")],
        total_label="10 Tickets (3 Red, 5 Blue, 2 Green)",
        legend="",
    )
    m2 = V.worked_model_box(
        badge="Model 2",
        title="Raffle Bag Probabilities",
        question_html="Bag has <b>3 red, 5 blue, 2 green</b> tickets. Find P(Red), P(Blue), and P(Not Green).",
        visual_html=raffle_bar,
        steps=[
            "Total = 10. Red = 3/10 (<b>Unlikely</b>); Blue = 1/2 (<b>Evens</b>).",
            "Not Green = 8/10 = 4/5 = 0.8 (<b>Likely</b>).",
        ],
        answer_str="Red: 3/10 | Blue: 1/2 | Not Green: 4/5",
        check_str="",
        tone="emerald",
        layout="side",
    )
    drills = V.fluency_drill_grid(
        "Quick Fluency Check: Level 1 Probability",
        "Practice",
        [
            ("1", "Which word describes 0.5 (50%) chance?"),
            ("2", "Spinner has 4 equal parts (1&ndash;4). P(3)?"),
            ("3", "Bag has 7 white, 3 black balls. P(black)?"),
            ("4", "If P(rain) = 0.2, find P(no rain)."),
        ],
        cols=2, box_h_mm=15.0, tone="sky",
    )
    p2 = _p2(
        36, title, "Probability Fractions &amp; Scales", m2,
        "Using &lsquo;Evens&rsquo; When Chances Are Not Equal",
        "Saying &lsquo;win or lose is Evens&rsquo; ignores unequal chances (3 out of 10 is <b>Unlikely</b>!).",
        "Evens Strictly Means 50&ndash;50 (0.5)",
        "Use <b>Evens</b> only when half the outcomes match (5 out of 10).",
        drills, g_rule, w_rule,
        "Probability is never negative and never &gt; 1. All outcomes sum to 1.",
    )
    return [p1, p2]


_TOPIC_BUILDERS = {
    1: _topic_1, 2: _topic_2, 3: _topic_3, 4: _topic_4,
    5: _topic_5, 6: _topic_6, 7: _topic_7, 8: _topic_8,
    9: _topic_9, 10: _topic_10, 11: _topic_11, 17: _topic_17,
    18: _topic_18, 19: _topic_19, 20: _topic_20, 21: _topic_21,
    22: _topic_22, 23: _topic_23, 24: _topic_24, 25: _topic_25,
    26: _topic_26, 30: _topic_30, 31: _topic_31, 32: _topic_32,
    33: _topic_33, 34: _topic_34, 35: _topic_35, 36: _topic_36,
}


def build_l1_topic_pages(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    g_rule: str,
    w_rule: str,
) -> list[tuple[str, str]]:
    """Build website-style visual Learn + Worked Model pages for Level 1 topic t_num (1..28)."""
    fn = _TOPIC_BUILDERS.get(int(t_num))
    if fn is None:
        raise KeyError(f"Unsupported Level 1 topic number: {t_num} (expected 1..28)")
    return fn(title, kicker, photo_rel, g_rule, w_rule)
