# -*- coding: utf-8 -*-
"""
books/a4/maths_l2_strand1.py
=============================================================================
Website-style Visual Mathematics Learn & Worked Model pages for Strand 1
(Topics 1 to 11: Number & Number Systems) of
MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf.
=============================================================================
"""

from __future__ import annotations

import a4_kit as K
import maths_l2_visual_components as V


def _learn_page(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    caption: str,
    concept_html: str,
    bp_title: str,
    bp_badge: str,
    bp_body: str,
    g_rule: str,
    w_rule: str,
    bp_tone: str = "sky",
    tutor_note: str = "",
) -> tuple[str, str]:
    tip_block = (
        K.tutor_tip("Subi", tutor_note, kicker="EXAM TECHNIQUE")
        if tutor_note
        else ""
    )
    body = (
        K.page_title(title, kicker=kicker, badge=t_num)
        + V.concept_banner(photo_rel, caption, concept_html)
        + V.method_blueprint(bp_title, bp_badge, bp_body, tone=bp_tone)
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
        + tip_block
    )
    return ("Learn &bull; Method", body)


# =============================================================================
# Topic 1: Place Value, Ordering & Large Numbers
# =============================================================================
def _topic_1(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    pv_table = V.visual_table(
        ["HTh", "TTh", "Th", "H", "T", "U"],
        [
            ["&times;100,000", "&times;10,000", "&times;1,000", "&times;100", "&times;10", "&times;1"],
            [("7", "hl-sky"), ("0", "hl-amber"), ("4", "hl-sky"), ("0", "hl-amber"), ("9", "hl-emerald"), ("2", "hl-emerald")],
        ],
    )
    pv_flow = V.flow_boxes([
        ("Step 1", "Count Total Digits", "sky"),
        ("Step 2", "Group in 3s from Right", "purple"),
        ("Step 3", "Compare Left to Right", "emerald"),
    ])
    p1 = _learn_page(
        1, title, kicker, photo_rel,
        "Topic 1 Applied Context: Warehouse Stock &amp; Place Value",
        "<p>Large whole numbers up to <b>1,000,000</b> (one million) are built from six place-value columns: "
        "Units (U), Tens (T), Hundreds (H), Thousands (Th), Ten Thousands (TTh), and Hundred Thousands (HTh).</p>"
        "<p>Each column to the left is <b>10 times larger</b> than the column beside it. Breaking digits into "
        "groups of three from the right with commas makes large totals quick to read and compare.</p>",
        "Place-Value Grid &amp; Comparing Large Numbers", "HTh &rarr; U System",
        f'<div style="display:flex;flex-direction:column;gap:2.4mm;">{pv_table}{pv_flow}</div>',
        g_rule, w_rule,
        tutor_note="When writing numbers from words, always count 3 digits after each comma. "
                   "'Seven hundred and four thousand, and ninety-two' needs a 0 in Hundreds &rarr; <b>704,092</b>.",
    )

    sub_board = V.col_board(
        headers=["HTh", "TTh", "Th", "H", "T", "U"],
        borrows=["3", "11", "14", "17", "10", ""],
        rows=[
            {"op": "", "cells": [
                {"val": "4", "slashed": True},
                {"val": "2", "slashed": True},
                {"val": "5", "slashed": True},
                {"val": "8", "slashed": True},
                {"val": "0", "slashed": True},
                "0",
            ]},
            {"op": "&minus;", "cells": ["3", "8", "9", "9", "5", "0"]},
        ],
        answer_row={"op": "", "cells": ["", "3", "5", "8", "5", "0"]},
        note="Align Units on right &bull; Crimson numbers show borrowed 10s",
    )
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Subtracting Large Warehouse Totals",
        question_html="A warehouse records <b>425,800</b> units in Q1 and <b>389,950</b> units in Q2. How many more units were recorded in Q1?",
        visual_html=sub_board,
        steps=[
            "Line up both 6-digit totals under <b>HTh &rarr; U</b> so the Units digits sit directly above each other.",
            "Units: 0 &minus; 0 = 0. Tens: borrow 1 hundred from 8 (leaving 7), giving 10 &minus; 5 = 5.",
            "Continue borrowing leftwards: 17 &minus; 9 = 8, 14 &minus; 9 = 5, 11 &minus; 8 = 3, and 3 &minus; 3 = 0.",
        ],
        answer_str="35,850 more units in Q1",
        check_str="389,950 + 35,850 = 425,800",
        tone="sky",
        layout="side",
    )
    mini_chk1 = V.method_blueprint(
        "Spot-the-Mistake: Borrowing Across Zeros",
        "Mini-Check",
        V.trap_pair(
            "Forgetting to Reduce the Neighbour",
            "Borrowing 1 from 8 to make 10 in the Tens column, then still subtracting 8 &minus; 9 instead of 7 &minus; 9 (or flipping to 9 &minus; 8 = 1).",
            "Slash &amp; Rewrite Every Borrow",
            "Slash the neighbour first and write its reduced digit in red above (<b>7</b>, then borrow from Th to make <b>17</b>) before subtracting.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "In Section A (non-calculator), always verify large column subtractions by adding your answer "
        "back onto the bottom number from right to left.",
        kicker="NON-CALC CHECK",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 1 &bull; Column Subtraction", badge="W1")
        + m1 + mini_chk1 + tip_p2,
    )

    words_flow = V.flow_boxes([
        ("Thousands Group", "704 &times; 1,000", "sky"),
        ("Hundreds Slot", "0 (Placeholder)", "amber"),
        ("Tens &amp; Units", "92", "purple"),
        ("Written in Figures", "704,092", "emerald"),
    ])
    cmp_table = V.visual_table(
        ["Number", "HTh", "TTh", "Th", "H", "T", "U", "Order (Smallest First)"],
        [
            ["642,900", "6", "4", ("2", "hl-sky"), ("9", "hl-amber"), "0", "0", ("2nd", "hl-sky")],
            ["649,200", "6", "4", ("9", "hl-purple"), "2", "0", "0", ("3rd (Largest)", "hl-purple")],
            ["642,090", "6", "4", ("2", "hl-sky"), ("0", "hl-emerald"), "9", "0", ("1st (Smallest)", "hl-emerald")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Words to Figures &amp; Column-by-Column Ordering",
        question_html="Write <b>'seven hundred and four thousand, and ninety-two'</b> in figures, then order smallest first: <b>642,900; 649,200; 642,090</b>.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{words_flow}{cmp_table}</div>',
        steps=[
            "Split words at 'thousand': <b>704</b> before the comma and <b>092</b> after it (keep the <b>0</b> in Hundreds) &rarr; <b>704,092</b>.",
            "All three comparison values start with <b>64</b>, so check Thousands: 2 &lt; 9 makes <b>649,200</b> the largest.",
            "Compare 642,<b>0</b>90 and 642,<b>9</b>00 in Hundreds: 0 &lt; 9, so <b>642,090</b> is smallest.",
        ],
        answer_str="704,092 &nbsp;|&nbsp; Order: 642,090; 642,900; 649,200",
        check_str="3 digits after every comma",
        tone="emerald",
        layout="stack",
    )
    recap1 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 1",
        "Quick Reference",
        V.cheat_grid([
            ("Zero Placeholders", "Every group to the right of a comma needs 3 digits (e.g. 'ninety-two' = <b>092</b>).", "sky"),
            ("Left-to-Right Scan", "Compare HTh first, then TTh, Th, H, T, U until a pair of digits differs.", "emerald"),
            ("Reverse Check", "Add your subtraction answer back onto the smaller number to check.", "purple"),
        ], cols=3),
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 1 &bull; Words &amp; Ordering", badge="W2")
        + m2 + recap1,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 2: Negative Numbers & Financial Balances
# =============================================================================
def _topic_2(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    sign_cards = V.cheat_grid([
        ("Adding a Negative (+ &minus;)", "5 + (&minus;3) = 5 &minus; 3 = <b>2</b><br>Adding a debt moves <b>left</b>.", "sky"),
        ("Subtracting a Negative (&minus; &minus;)", "5 &minus; (&minus;3) = 5 + 3 = <b>8</b><br>Two minus signs together make <b>+</b>.", "purple"),
        ("Crossing Zero Strategy", "Step from your start value <b>to 0 first</b>, then use the rest of the jump past 0.", "emerald"),
    ], cols=3)
    zero_svg = (
        '<div style="display:flex;flex-direction:column;gap:1mm;">'
        '<div class="mv-board-note" style="margin:0;">Zero-Crossing Method: From &minus;6&deg;C to +4&deg;C = +10&deg;C total rise</div>'
        + V.number_line_svg(
            -10, 10, [-10, -5, 0, 5, 10],
            [(-6, "-6°C Start", "#0284c7"), (4, "+4°C End", "#15803d")],
            [(-6, 0, "+6 to zero", "#0284c7"), (0, 4, "+4 past 0", "#15803d")],
            title="",
            height_mm=29,
        )
        + '</div>'
    )
    p1 = _learn_page(
        2, title, kicker, photo_rel,
        "Topic 2 Applied Context: Overdrafts &amp; Freezer Temperatures",
        "<p>Negative numbers measure values below zero, such as bank overdrafts, depths below sea level, "
        "or cold-store temperatures.</p>"
        "<p>On a number line, numbers get <b>smaller</b> further left and <b>larger</b> further right &mdash; "
        "so &minus;18&deg;C is colder and smaller than &minus;4&deg;C. Always sketch <b>0</b> as your anchor point.</p>",
        "Sign Rules &amp; Zero-Crossing Thermometer", "Number Line Method",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{sign_cards}{zero_svg}</div>',
        g_rule, w_rule,
        tutor_note="Think of <b>0</b> as ground level or a cleared bank balance. Always count the distance to 0 "
                   "first, then add the distance on the other side.",
    )

    bank_svg = (
        '<div style="display:flex;flex-direction:column;gap:1mm;">'
        '<div class="mv-board-note" style="margin:0;">Bank Balance Movements Across Zero (&pound;)</div>'
        + V.number_line_svg(
            -1600, 1950,
            [-1500, -1000, -500, 0, 500, 1000, 1500],
            [(-1450, "Start -£1,450", "#dc2626"), (1750, "+£1,750", "#15803d"), (900, "+£900", "#d97706"), (-220, "End -£220", "#7e22ce")],
            [(-1450, 0, "+£1,450", "#15803d"), (0, 1750, "+£1,750", "#16a34a"), (1750, 900, "-£850", "#d97706"), (900, -220, "-£1,120", "#dc2626")],
            title="",
            height_mm=31,
        )
        + '</div>'
    )
    bank_flow = V.flow_boxes([
        ("Start", "&minus;&pound;1,450", "crimson"),
        ("+&pound;3,200 Paid In", "+&pound;1,750", "emerald"),
        ("&minus;&pound;850 Bill 1", "+&pound;900", "amber"),
        ("&minus;&pound;1,120 Bill 2", "&minus;&pound;220", "purple"),
    ])
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Business Bank Overdraft &amp; Multiple Debits",
        question_html="A business account is at <b>&minus;&pound;1,450</b>. A client pays <b>&pound;3,200</b>, then bills of <b>&pound;850</b> and <b>&pound;1,120</b> are debited.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{bank_svg}{bank_flow}</div>',
        steps=[
            "Cross zero with the deposit: &pound;1,450 clears the overdraft to &pound;0, leaving 3,200 &minus; 1,450 = <b>+&pound;1,750</b>.",
            "Deduct the first bill: &pound;1,750 &minus; &pound;850 = <b>+&pound;900</b>.",
            "Deduct the second bill: &pound;900 &minus; &pound;1,120 drops &pound;220 past zero to <b>&minus;&pound;220</b>.",
        ],
        answer_str="-£220 (Overdraft)",
        check_str="3,200 - 1,450 - 850 - 1,120 = -220",
        tone="sky",
        layout="stack",
    )
    mini_chk2 = V.method_blueprint(
        "Spot-the-Mistake: Comparing Two Negative Values",
        "Mini-Check",
        V.trap_pair(
            "Bigger Digit = Higher Value",
            "Thinking &minus;20&deg;C is warmer than &minus;14.5&deg;C because 20 &gt; 14.5. <b>Wrong!</b>",
            "Further Left = Colder / Smaller",
            "&minus;20&deg;C sits 5.5&deg;C further left of zero than &minus;14.5&deg;C, so <b>&minus;14.5&deg;C is 5.5&deg;C warmer</b>.",
        ),
        tone="amber",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 2 &bull; Financial Balances", badge="W1")
        + m1 + mini_chk2,
    )

    temp_svg = (
        '<div style="display:flex;flex-direction:column;gap:1mm;">'
        '<div class="mv-board-note" style="margin:0;">Cold-Store 19&deg;C Cooling Drop &amp; Distance from &minus;20&deg;C</div>'
        + V.number_line_svg(
            -22, 8, [-20, -15, -10, -5, 0, 5],
            [(-20, "-20°C Target", "#7e22ce"), (-14.5, "-14.5°C New", "#dc2626"), (4.5, "+4.5°C Start", "#0284c7")],
            [(4.5, 0, "-4.5°C", "#0284c7"), (0, -14.5, "-14.5°C", "#dc2626"), (-20, -14.5, "5.5°C gap", "#15803d")],
            title="",
            height_mm=33,
        )
        + '</div>'
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Cold-Store Temperature Drop Across Zero",
        question_html="A cold-store unit is at <b>+4.5&deg;C</b>. A cooling cycle lowers the temperature by <b>19&deg;C</b>. Find the new temperature and how far it is from <b>&minus;20&deg;C</b>.",
        visual_html=temp_svg,
        steps=[
            "Drop to zero first: moving from +4.5&deg;C to 0&deg;C uses <b>4.5&deg;C</b> of the 19&deg;C drop.",
            "Remaining drop below zero: 19 &minus; 4.5 = 14.5&deg;C below zero &rarr; <b>&minus;14.5&deg;C</b>.",
            "Gap from &minus;20&deg;C: 20 &minus; 14.5 = <b>5.5&deg;C warmer</b> than &minus;20&deg;C.",
        ],
        answer_str="-14.5°C (5.5°C warmer than -20°C)",
        check_str="+4.5 - 19 = -14.5; -14.5 - (-20) = +5.5°C",
        tone="emerald",
        layout="stack",
    )
    recap2 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 2",
        "Quick Reference",
        V.cheat_grid([
            ("Credits vs Debits", "Payments in (+) move right; bills and withdrawals (&minus;) move left.", "sky"),
            ("Two-Hop Zero Rule", "Reach 0 first, subtract what you used, then continue into the opposite sign.", "emerald"),
            ("Gap Between Negatives", "&minus;14.5 &minus; (&minus;20) = &minus;14.5 + 20 = <b>+5.5&deg;C</b>.", "purple"),
        ], cols=3),
    )
    tip_p3 = K.tutor_tip(
        "Subi",
        "On bank statement questions, group all credits (+) together and all debits (&minus;) together to double-check "
        "your running balance: &pound;3,200 &minus; (&pound;1,450 + &pound;850 + &pound;1,120) = &pound;3,200 &minus; &pound;3,420 = &minus;&pound;220.",
        kicker="DOUBLE-CHECK TRICK",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 2 &bull; Temperature Scales", badge="W2")
        + m2 + recap2 + tip_p3,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 3: Fraction Operations & Mixed Numbers
# =============================================================================
def _topic_3(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    frac_cards = V.cheat_grid([
        ("Mixed &rarr; Improper", f"(Whole &times; Bottom + Top) &divide; Bottom.<br>Example: {V.stacked_frac('1', '4', '2')} = {V.stacked_frac('9', '4')}", "sky"),
        ("Add &amp; Subtract", "Bottom numbers <b>must match</b> first! Scale both fractions to a common denominator, then add/subtract tops.", "purple"),
        ("Divide: Keep-Change-Flip", "<b>Keep</b> 1st fraction, <b>Change</b> &divide; to &times;, <b>Flip</b> 2nd fraction upside down, then multiply straight across.", "emerald"),
    ], cols=3)
    kcf_demo = V.frac_equation_board(
        f'<span>Divide Rule:</span>'
        f'{V.stacked_frac("3", "4")} <span>&divide;</span> {V.stacked_frac("3", "8")}'
        f'<span>=</span> {V.stacked_frac("3", "4")} <span>&times;</span> {V.stacked_frac("8", "3")}'
        f'<span>=</span> {V.stacked_frac("24", "12")} <span>= 2</span>'
    )
    add_demo = V.frac_equation_board(
        f'<span>Add Rule (Common Bottom):</span>'
        f'{V.stacked_frac("1", "4")} <span>+</span> {V.stacked_frac("2", "3")}'
        f'<span>=</span> {V.stacked_frac("3", "12")} <span>+</span> {V.stacked_frac("8", "12")}'
        f'<span>=</span> {V.stacked_frac("11", "12")}'
    )
    p1 = _learn_page(
        3, title, kicker, photo_rel,
        "Topic 3 Applied Context: Recipe Weights &amp; Portions",
        "<p>A fraction compares equal parts of a whole: the denominator (bottom) gives the piece size, "
        "and the numerator (top) counts how many pieces you have.</p>"
        "<p>You can only add or subtract fractions when denominators match. Turn mixed numbers into "
        "<b>improper (top-heavy)</b> fractions before multiplying or dividing.</p>",
        "Mixed-to-Improper &amp; Keep-Change-Flip Cheat Sheet", "4 Operations",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{frac_cards}{add_demo}{kcf_demo}</div>',
        g_rule, w_rule,
        tutor_note="When turning an improper fraction like 47/12 back into a mixed number, ask: "
                   "'How many 12s fit in 47?' (3 &times; 12 = 36, with 11 left over &rarr; <b>3 11/12</b>).",
    )

    eq1 = V.frac_equation_board(
        f'{V.stacked_frac("1", "4", "2")} <span>+</span> {V.stacked_frac("2", "3", "1")}'
        f'<span>=</span> {V.stacked_frac("9", "4")} <span>+</span> {V.stacked_frac("5", "3")}'
        f'<span>=</span> {V.stacked_frac("27", "12")} <span>+</span> {V.stacked_frac("20", "12")}'
        f'<span>=</span> {V.stacked_frac("47", "12")}'
        f'<span>=</span> <span style="color:#15803d;">{V.stacked_frac("11", "12", "3")}</span>'
    )
    eq1_flow = V.flow_boxes([
        ("1. Improper", "9/4 + 5/3", "sky"),
        ("2. Common Bottom 12", "27/12 + 20/12", "purple"),
        ("3. Add Tops", "47/12", "amber"),
        ("4. Mixed Answer", "3 11/12", "emerald"),
    ])
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Adding Mixed Numbers for a Catering Recipe",
        question_html=f"Calculate {V.stacked_frac('1', '4', '2')} + {V.stacked_frac('2', '3', '1')} for a catering recipe calculation.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{eq1}{eq1_flow}</div>',
        steps=[
            "Convert both mixed numbers to improper fractions: (2 &times; 4 + 1)/4 = <b>9/4</b> and (1 &times; 3 + 2)/3 = <b>5/3</b>.",
            "Find a common denominator of <b>12</b>: 9/4 = <b>27/12</b> (&times;3) and 5/3 = <b>20/12</b> (&times;4).",
            "Add tops only: (27 + 20)/12 = <b>47/12</b>. Convert back: 47 &divide; 12 = 3 remainder 11 &rarr; <b>3 11/12</b>.",
        ],
        answer_str="3 11/12",
        check_str="2 + 1 = 3; 3/12 + 8/12 = 11/12",
        tone="sky",
        layout="stack",
    )
    mini_chk3 = V.method_blueprint(
        "Spot-the-Mistake: Adding Denominators",
        "Mini-Check",
        V.trap_pair(
            "Adding Straight Across",
            "Writing 1/4 + 2/3 = 3/7 by adding tops and bottoms together. <b>Wrong!</b>",
            "Keep Matching Denominators",
            "1/4 = 3/12 and 2/3 = 8/12. Keep 12 on the bottom: 3/12 + 8/12 = <b>11/12</b>.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "Check your mixed-number addition by adding the whole parts separately: 2 + 1 = 3, then 3/12 + 8/12 = 11/12!",
        kicker="MENTAL CHECK",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 3 &bull; Adding Mixed Numbers", badge="W1")
        + m1 + mini_chk3 + tip_p2,
    )

    kcf_flow = V.flow_boxes([
        ("1. Improper", "3 &frac34; = 15/4", "sky"),
        ("2. Keep 1st", "15/4", "purple"),
        ("3. Change Sign", "&times;", "amber"),
        ("4. Flip 2nd", "8/3", "emerald"),
        ("5. Simplify", "120/12 = 10", "navy"),
    ])
    eq2 = V.frac_equation_board(
        f'{V.stacked_frac("3", "4", "3")} <span>&divide;</span> {V.stacked_frac("3", "8")}'
        f'<span>=</span> {V.stacked_frac("15", "4")} <span>&times;</span> {V.stacked_frac("8", "3")}'
        f'<span>=</span> {V.stacked_frac("120", "12")}'
        f'<span>=</span> <span style="color:#15803d;">10 cakes</span>'
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Dividing Mixed Weights into Cake Portions",
        question_html=f"A baker has {V.stacked_frac('3', '4', '3')} kg of icing and needs {V.stacked_frac('3', '8')} kg per cake. How many whole cakes can be iced?",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{kcf_flow}{eq2}</div>',
        steps=[
            "Convert 3 &frac34; to an improper fraction: (3 &times; 4 + 3)/4 = <b>15/4 kg</b>.",
            "Apply Keep-Change-Flip: keep 15/4, change &divide; to &times;, flip 3/8 to <b>8/3</b>.",
            "Multiply straight across: (15 &times; 8) / (4 &times; 3) = 120/12 = <b>10 whole cakes</b>.",
        ],
        answer_str="10 whole cakes",
        check_str="10 × 3/8 = 30/8 = 3 3/4 kg",
        tone="emerald",
        layout="stack",
    )
    recap3 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 3",
        "Quick Reference",
        V.cheat_grid([
            ("Always Simplify Last", "Divide top and bottom by their highest common factor (e.g. 120/12 = 10).", "sky"),
            ("Improper Check", "Multiply whole &times; bottom + top to confirm your conversion back to a mixed number.", "emerald"),
        ], cols=2),
    )
    tip_p3 = K.tutor_tip(
        "Subi",
        "In a 'how many whole cakes / boxes / lengths' question, always round <b>down</b> to the nearest whole item if there is a remainder.",
        kicker="WHOLE-PORTION RULE",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 3 &bull; Keep-Change-Flip", badge="W2")
        + m2 + recap3 + tip_p3,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 4: Percentages of Amounts & Multipliers
# =============================================================================
def _topic_4(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    mult_cards = V.cheat_grid([
        ("Increase (+%)", "+4.5% &rarr; 1 + 0.045 = <b>&times;1.045</b><br>+20% VAT &rarr; 1 + 0.20 = <b>&times;1.20</b>", "emerald"),
        ("Decrease (&minus;%)", "&minus;15% off &rarr; 1 &minus; 0.15 = <b>&times;0.85</b><br>&minus;20% off &rarr; 1 &minus; 0.20 = <b>&times;0.80</b>", "crimson"),
        ("% Change Formula", "<b>% Change = (Change &divide; Original) &times; 100</b><br>Always divide by the <b>Original</b>.", "sky"),
    ], cols=3)
    mental_flow = V.flow_boxes([
        ("Non-Calc: 10%", "&divide; 10", "sky"),
        ("5%", "Half of 10%", "purple"),
        ("1%", "&divide; 100", "amber"),
        ("25%", "&divide; 4", "emerald"),
    ], with_arrows=False)
    pct_demo = V.flow_boxes([
        ("Quick Demo", "&pound;200 + 15%", "sky"),
        ("Multiplier", "&times; 1.15", "purple"),
        ("Result", "&pound;230.00", "emerald"),
    ])
    p1 = _learn_page(
        4, title, kicker, photo_rel,
        "Topic 4 Applied Context: Pay Rises, Discounts &amp; Growth",
        "<p>Percent means <b>out of 100</b>, so 100% is the full starting amount (multiplier 1.00). "
        "A decimal multiplier combines a percentage change and addition/subtraction into one clean step.</p>"
        "<p>In Section A (non-calculator), build percentages mentally from 10%, 5%, 1%, and 25%.</p>",
        "Multiplier &amp; Percentage Change Cheat Sheet", "Single-Step Multipliers",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{mult_cards}{mental_flow}{pct_demo}</div>',
        g_rule, w_rule,
        tutor_note="A 4.5% multiplier is <b>1.045</b>, NOT 1.45 (which would add 45%!). Always divide the percentage by 100 carefully.",
    )

    sal_flow = V.flow_boxes([
        ("Original Salary", "&pound;24,500", "sky"),
        ("Rate (+4.5%)", "1 + 0.045", "purple"),
        ("Multiplier", "&times; 1.045", "amber"),
        ("New Salary", "&pound;25,602.50", "emerald"),
    ])
    sal_tbl = V.visual_table(
        ["Non-Calc Check", "1% (&divide;100)", "4% (4 &times; 1%)", "0.5% (half 1%)", "Total Rise"],
        [["&pound;24,500", "&pound;245.00", "&pound;980.00", "&pound;122.50", ("&pound;1,102.50", "hl-emerald")]],
    )
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Salary Percentage Increase Using a Multiplier",
        question_html="An operative earns <b>&pound;24,500</b>. They receive a <b>4.5%</b> cost-of-living pay rise. What is the new salary?",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{sal_flow}{sal_tbl}</div>',
        steps=[
            "Turn 4.5% into a decimal: 4.5 &divide; 100 = <b>0.045</b>.",
            "Add to 1 for an increase multiplier: 1 + 0.045 = <b>1.045</b>.",
            "Multiply: &pound;24,500 &times; 1.045 = <b>&pound;25,602.50</b>.",
        ],
        answer_str="£25,602.50",
        check_str="1% = £245; 4.5% = £1,102.50; £24,500 + £1,102.50 = £25,602.50",
        tone="sky",
        layout="stack",
    )
    mini_chk4 = V.method_blueprint(
        "Spot-the-Mistake: 4.5% vs 45% Multiplier",
        "Mini-Check",
        V.trap_pair(
            "Using 1.45 Instead of 1.045",
            "Multiplying &pound;24,500 &times; 1.45 adds <b>45%</b> (&pound;35,525) &mdash; ten times too much increase!",
            "Divide % by 100 First",
            "4.5 &divide; 100 = <b>0.045</b>, so the correct increase multiplier is <b>1.045</b>.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "If an exam question asks only for the <b>pay rise amount</b> (not the new salary), stop after multiplying by 0.045 (&pound;1,102.50).",
        kicker="READ THE QUESTION",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 4 &bull; Multiplier Method", badge="W1")
        + m1 + mini_chk4 + tip_p2,
    )

    chg_flow = V.flow_boxes([
        ("Original", "320 parcels", "sky"),
        ("Change", "400 &minus; 320 = +80", "amber"),
        ("Divide by Original", "80 &divide; 320 = 0.25", "purple"),
        ("&times; 100", "+25%", "emerald"),
    ])
    chg_eq = V.frac_equation_board(
        f'<span>% Increase =</span> {V.stacked_frac("80", "320")} <span>&times; 100 = 0.25 &times; 100 =</span> '
        f'<span style="color:#15803d;">25%</span>'
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Percentage Change Between Two Values",
        question_html="Weekly orders at a depot grew from <b>320</b> parcels to <b>400</b> parcels. Calculate the percentage increase.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{chg_flow}{chg_eq}</div>',
        steps=[
            "Find the actual increase: 400 &minus; 320 = <b>80 extra parcels</b>.",
            "Divide the change by the <b>original</b> amount (320): 80 &divide; 320 = <b>0.25</b>.",
            "Multiply by 100 to convert to a percentage: 0.25 &times; 100 = <b>25% increase</b>.",
        ],
        answer_str="25% increase",
        check_str="320 × 1.25 = 400 parcels",
        tone="emerald",
        layout="stack",
    )
    recap4 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 4",
        "Quick Reference",
        V.cheat_grid([
            ("Original on Bottom", "For % profit, loss, or growth, always put the <b>starting</b> value as the denominator.", "sky"),
            ("Quick Multiplier Table", "+15% &rarr; &times;1.15 &nbsp;|&nbsp; &minus;15% &rarr; &times;0.85 &nbsp;|&nbsp; +2.5% &rarr; &times;1.025", "emerald"),
        ], cols=2),
    )
    tip_p3_t4 = K.tutor_tip(
        "Subi",
        "Watch out for % decrease wording: if prices drop from &pound;400 to &pound;320, the change is 80, "
        "and the denominator is <b>400</b> (the original!), giving 80 &divide; 400 = <b>20% decrease</b>.",
        kicker="ORIGINAL IS ALWAYS THE BASE",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 4 &bull; Percentage Change", badge="W2")
        + m2 + recap4 + tip_p3_t4,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 5: Reverse Percentages & Original Value
# =============================================================================
def _topic_5(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    trap = V.trap_pair(
        "Adding 20% of the Sale Price",
        "A laptop costs &pound;468 after 20% off. Adding 20% of &pound;468 (&pound;93.60) gives <b>&pound;561.60</b> &mdash; <b>WRONG!</b> &pound;468 is 80%, not 100%.",
        "Divide by the Multiplier (0.80)",
        "&pound;468 already represents <b>80%</b> of the original price. Divide backwards: &pound;468 &divide; 0.80 = <b>&pound;585.00</b> &mdash; <b>RIGHT!</b>",
    )
    rev_flow = V.flow_boxes([
        ("1. Find % Held", "100% &minus; 20% = 80%", "amber"),
        ("2. Multiplier", "0.80", "purple"),
        ("3. Work Backwards", "Final &divide; 0.80", "sky"),
        ("4. Original 100%", "&pound;585.00", "emerald"),
    ])
    rev_mini = V.cheat_grid([
        ("Discount Held", "100% &minus; % off &rarr; e.g. 15% off leaves <b>0.85</b>.", "sky"),
        ("VAT / Markup Held", "100% + % added &rarr; e.g. +20% VAT gives <b>1.20</b>.", "emerald"),
    ], cols=2)
    p1 = _learn_page(
        5, title, kicker, photo_rel,
        "Topic 5 Applied Context: Recovering Pre-Sale &amp; Pre-VAT Prices",
        "<p>In reverse percentage questions, a discount or VAT has <b>already</b> been applied, and you must "
        "recover the original <b>100%</b> price.</p>"
        "<p>Never take the percentage of the new figure! Identify what percentage of the original you hold, "
        "then <b>divide</b> by that decimal multiplier.</p>",
        "Why Dividing Backwards Works (Trap vs Right Method)", "Reverse Multiplier",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{trap}{rev_flow}{rev_mini}</div>',
        g_rule, w_rule,
        bp_tone="amber",
        tutor_note="Spot reverse percentage questions by words like <b>'original price'</b>, <b>'before discount'</b>, or <b>'excluding VAT'</b>.",
    )

    bar1 = V.bar_model(
        [("&pound;117", "sky"), ("&pound;117", "sky"), ("&pound;117", "sky"), ("&pound;117", "sky"), ("&pound;117 (20% off)", "amber")],
        total_label="Original 100% = 5 equal 20% blocks = &pound;585.00",
        legend="4 blue blocks (80%) = &pound;468 &rarr; 1 block (20%) = &pound;117 &rarr; 5 blocks (100%) = &pound;585",
    )
    flow1 = V.flow_boxes([
        ("Sale Price (80%)", "&pound;468.00", "sky"),
        ("Divide by 0.80", "&divide; 0.80", "purple"),
        ("Original Price (100%)", "&pound;585.00", "emerald"),
    ])
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Original Price After a 20% Sale Discount",
        question_html="A laptop is on sale for <b>&pound;468</b> after a <b>20% discount</b>. What was the original price before the sale?",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{bar1}{flow1}</div>',
        steps=[
            "After 20% off, &pound;468 represents 100% &minus; 20% = <b>80%</b> of the original price (multiplier <b>0.80</b>).",
            "Divide backwards to recover 100%: &pound;468 &divide; 0.80 (or bar check: 4 blocks = &pound;468 &rarr; 1 block = &pound;117).",
            "Original price = <b>&pound;585.00</b>.",
        ],
        answer_str="£585.00",
        check_str="£585.00 × 0.80 = £468.00",
        tone="sky",
        layout="stack",
    )
    recap5a = V.method_blueprint(
        "Exam Check Rule &bull; Topic 5",
        "Reverse Verification",
        "Always test your answer forwards! Multiply your recovered 100% value by the original multiplier "
        "(<b>&pound;585 &times; 0.80 = &pound;468</b>) to prove you get the exact exam figure.",
        tone="purple",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "In Section A without a calculator, the bar method is magic: divide &pound;468 by 8 to find 10% (&pound;58.50), then &times; 10 = <b>&pound;585</b>!",
        kicker="NON-CALC BAR TRICK",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 5 &bull; Discount Reversal", badge="W1")
        + m1 + recap5a + tip_p2,
    )

    bar2 = V.bar_model(
        [("&pound;33", "sky"), ("&pound;33", "sky"), ("&pound;33", "sky"), ("&pound;33", "sky"), ("&pound;33", "sky"), ("&pound;33 (+VAT)", "emerald")],
        total_label="Price Inc. 20% VAT = 120% = 6 equal 20% blocks = &pound;198.00",
        legend="6 blocks (120%) = &pound;198 &rarr; 1 block (20%) = &pound;33 &rarr; 5 blocks (100% Net) = &pound;165",
    )
    flow2 = V.flow_boxes([
        ("Inc. VAT (120%)", "&pound;198.00", "sky"),
        ("Divide by 1.20", "&divide; 1.20", "purple"),
        ("Net Pre-VAT (100%)", "&pound;165.00", "emerald"),
    ])
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Removing 20% VAT to Find Net Pre-VAT Cost",
        question_html="A tradesperson buys an extractor fan for <b>&pound;198.00</b> including <b>20% VAT</b>. What was the net cost before VAT?",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{bar2}{flow2}</div>',
        steps=[
            "A price including 20% VAT equals 100% + 20% = <b>120%</b> of the net cost (multiplier <b>1.20</b>).",
            "Work backwards by dividing (never subtract 20% of &pound;198!): &pound;198.00 &divide; 1.20.",
            "Net pre-VAT cost = <b>&pound;165.00</b>.",
        ],
        answer_str="£165.00",
        check_str="£165.00 × 1.20 = £198.00",
        tone="emerald",
        layout="stack",
    )
    recap5b = V.method_blueprint(
        "Quick Multiplier Table for Reverse %",
        "Cheat Sheet",
        V.cheat_grid([
            ("After 15% Discount", "Divide by <b>0.85</b> (85% left)", "sky"),
            ("After 25% Discount", "Divide by <b>0.75</b> (75% left)", "amber"),
            ("Inc. 20% VAT", "Divide by <b>1.20</b> (120% total)", "emerald"),
        ], cols=3),
    )
    tip_p3_t5 = K.tutor_tip(
        "Subi",
        "Remember: the net cost before VAT (<b>&pound;165</b>) must ALWAYS be <b>smaller</b> than the VAT-inclusive total (<b>&pound;198</b>).",
        kicker="SANITY CHECK",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 5 &bull; Removing VAT", badge="W2")
        + m2 + recap5b + tip_p3_t5,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 6: Compound Interest & Depreciation
# =============================================================================
def _topic_6(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    comp_cards = V.cheat_grid([
        ("Simple Interest &amp; Tax", "Simple interest: <b>Start &times; rate &times; years</b>.<br>Tax/NI: only charge % on earnings <b>above</b> the tax-free allowance.", "amber"),
        ("Compound Growth", "Interest earns interest each year:<br><b>Final = Start &times; (1 + r)<sup>n</sup></b><br>+3.2% for 3 yrs &rarr; &times; 1.032&sup3;", "emerald"),
        ("Compound Depreciation", "Value drops by a % each year:<br><b>Final = Start &times; (1 &minus; r)<sup>n</sup></b><br>&minus;15% for 2 yrs &rarr; &times; 0.85&sup2;", "crimson"),
    ], cols=3)
    comp_flow = V.flow_boxes([
        ("1. Rate Decimal", "r = % &divide; 100", "sky"),
        ("2. Multiplier", "1 + r or 1 &minus; r", "purple"),
        ("3. Power Years", "Raise to power n", "amber"),
        ("4. Round Last", "2 decimal places", "emerald"),
    ])
    p1 = _learn_page(
        6, title, kicker, photo_rel,
        "Topic 6 Applied Context: Savings, Tax, Budgeting &amp; Asset Value",
        "<p><b>Compound interest</b> recalculates the percentage on the updated balance every year. "
        "<b>Depreciation</b> uses a multiplier below 1 (1 &minus; r) as an item loses value each year.</p>"
        "<p>In <b>tax and budgeting</b>, subtract the tax-free personal allowance first before calculating 20% Income Tax and National Insurance, then subtract deductions from gross pay to get <b>net take-home pay</b>.</p>",
        "Growth, Depreciation &amp; Tax Basics", "Power Formula",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{comp_cards}{comp_flow}</div>',
        g_rule, w_rule,
        tutor_note="Always check whether the exam asks for the <b>final balance</b> (&pound;5,495.52) "
                   "or only the <b>interest earned</b> (&pound;5,495.52 &minus; &pound;5,000 = &pound;495.52).",
    )

    yr_flow1 = V.flow_boxes([
        ("Start", "&pound;5,000.00", "navy"),
        ("Yr 1 (&times;1.032)", "&pound;5,160.00", "sky"),
        ("Yr 2 (&times;1.032)", "&pound;5,325.12", "purple"),
        ("Yr 3 (&times;1.032)", "&pound;5,495.52", "emerald"),
    ])
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Compound Savings Bond Over 3 Years",
        question_html="An investor puts <b>&pound;5,000</b> into a savings bond paying <b>3.2% compound interest</b> per year for <b>3 years</b>. Find the final balance.",
        visual_html=yr_flow1,
        steps=[
            "Multiplier for +3.2%: 1 + 0.032 = <b>1.032</b>.",
            "Apply power formula: &pound;5,000 &times; 1.032&sup3; = &pound;5,000 &times; 1.099104768 = &pound;5,495.52384.",
            "Round at the final step to 2 decimal places: <b>&pound;5,495.52</b> (interest earned = &pound;495.52).",
        ],
        answer_str="£5,495.52",
        check_str="Yr1 £5,160 → Yr2 £5,325.12 → Yr3 £5,495.52",
        tone="sky",
        layout="stack",
    )

    yr_flow2 = V.flow_boxes([
        ("Gross Salary", "&pound;32,570", "navy"),
        ("Taxable (&minus;&pound;12,570)", "&pound;20,000", "amber"),
        ("Tax 20% + NI 8%", "&pound;4,000 + &pound;1,600", "crimson"),
        ("Monthly Net Pay", "&pound;26,970 &divide; 12 = &pound;2,247.50", "emerald"),
    ])
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Income Tax, National Insurance &amp; Monthly Budget",
        question_html="A care worker earns <b>&pound;32,570</b> per year. The tax-free allowance is <b>&pound;12,570</b>. Income Tax is <b>20%</b> and National Insurance is <b>8%</b> on pay above &pound;12,570. Find her <b>monthly take-home pay</b>.",
        visual_html=yr_flow2,
        steps=[
            "Find taxable pay above the allowance: &pound;32,570 &minus; &pound;12,570 = <b>&pound;20,000</b>.",
            "Calculate deductions: Tax = 20% of &pound;20,000 = <b>&pound;4,000</b>; NI = 8% of &pound;20,000 = <b>&pound;1,600</b> (Total = &pound;5,600).",
            "Annual net pay = &pound;32,570 &minus; &pound;5,600 = &pound;26,970. Monthly net = &pound;26,970 &divide; 12 = <b>&pound;2,247.50</b>.",
        ],
        answer_str="£2,247.50 per month",
        check_str="£2,247.50 × 12 + £5,600 = £32,570",
        tone="emerald",
        layout="stack",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Models", kicker="Topic 6 &bull; Compound Growth &amp; Depreciation", badge="W")
        + m1 + m2,
    )
    return [p1, p2]


# =============================================================================
# Topic 7: Ratio Division in 2 & 3 Parts
# =============================================================================
def _topic_7(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    bar_steps = V.flow_boxes([
        ("Step 1", "Add / Match Parts", "sky"),
        ("Step 2", "Divide &rarr; 1 Part", "purple"),
        ("Step 3", "Multiply Wanted Parts", "emerald"),
    ])
    ratio_modes = V.cheat_grid([
        ("Given Combined Total", "Add every ratio number together, then divide the grand total by total parts to find <b>1 part</b>.", "sky"),
        ("Given One Share or Difference", "Divide the known figure ONLY by its matching ratio part(s) &mdash; never by the sum of all parts!", "emerald"),
    ], cols=2)
    ratio_bar_preview = V.bar_model(
        [("1 part", "sky"), ("1 part", "sky"), ("1 part", "emerald"), ("1 part", "emerald"), ("1 part", "emerald")],
        total_label="Example Bar: Ratio 2 : 3 = 5 Equal Parts",
    )
    p1 = _learn_page(
        7, title, kicker, photo_rel,
        "Topic 7 Applied Context: Concrete Mixes &amp; Profit Sharing",
        "<p>A ratio compares quantities part-for-part (such as <b>1 : 2 : 4</b>) using equal-sized blocks.</p>"
        "<p>Always read carefully whether the question gives you the <b>combined total</b> of all parts, "
        "just <b>one person's share</b>, or the <b>difference</b> between two shares.</p>",
        "3-Step Bar Method for Ratios", "Part-for-Part",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{bar_steps}{ratio_modes}{ratio_bar_preview}</div>',
        g_rule, w_rule,
        tutor_note="Draw one equal box per ratio part. Seeing the blocks immediately stops you from dividing by the wrong total!",
    )

    bar1 = V.bar_model(
        [("120", "sky"), ("120", "amber"), ("120", "amber"), ("120", "emerald"), ("120", "emerald"), ("120", "emerald"), ("120", "emerald")],
        total_label="840 kg Concrete Mix &divide; 7 equal parts = 120 kg per part",
        legend="Blue = Cement (1 part: 120 kg) &bull; Amber = Sand (2 parts: 240 kg) &bull; Green = Gravel (4 parts: 480 kg)",
    )
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Splitting a Total Into a 3-Part Ratio",
        question_html="Concrete is mixed in the ratio <b>cement : sand : gravel = 1 : 2 : 4</b>. How much sand is needed for <b>840 kg</b> of mix?",
        visual_html=bar1,
        steps=[
            "Add all ratio parts: 1 + 2 + 4 = <b>7 total parts</b>.",
            "Find 1 part: 840 kg &divide; 7 = <b>120 kg per part</b>.",
            "Sand is the middle term (2 parts): 2 &times; 120 kg = <b>240 kg of sand</b>.",
        ],
        answer_str="240 kg of sand",
        check_str="120 + 240 + 480 = 840 kg",
        tone="sky",
        layout="stack",
    )
    mini_chk7 = V.method_blueprint(
        "Spot-the-Mistake: Mixing Up Ratio Order",
        "Mini-Check",
        V.trap_pair(
            "Multiplying by the Wrong Part",
            "Taking 4 &times; 120 = 480 kg for sand when the order was <b>cement : sand : gravel = 1 : 2 : 4</b>.",
            "Label Every Number First",
            "Write <b>C=1, S=2, G=4</b> right above the ratio numbers before multiplying 2 &times; 120 = <b>240 kg</b>.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "When asked to <b>simplify</b> a ratio like 240 : 400, cancel matching zeros first (24 : 40), then divide by 8 &rarr; <b>3 : 5</b>.",
        kicker="SIMPLIFYING RATIOS",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 7 &bull; 3-Part Ratio Division", badge="W1")
        + m1 + mini_chk7 + tip_p2,
    )

    bar2 = V.bar_model(
        [("80", "sky"), ("80", "sky"), ("80", "sky"), ("80", "emerald"), ("80", "emerald"), ("80", "emerald"), ("80", "emerald"), ("80", "emerald")],
        total_label="Ratio 3 : 5 &bull; Small Share (3 parts = 240 m) &rarr; Combined Total (8 parts) = 640 m",
        legend="Blue (3 parts) = 240 m &rarr; 1 part = 80 m &rarr; Green (5 parts) = 400 m &rarr; Total = 640 m",
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Missing-Total Ratio From One Known Share",
        question_html="Two lengths of cable are cut in the ratio <b>3 : 5</b>. The shorter length is <b>240 m</b>. Find the longer length and the total cable length.",
        visual_html=bar2,
        steps=[
            "Match 240 m to the smaller ratio share (<b>3 parts</b>): 240 m &divide; 3 = <b>80 m per part</b>.",
            "Longer length (5 parts): 5 &times; 80 m = <b>400 m</b>.",
            "Combined total (3 + 5 = 8 parts): 240 + 400 = <b>640 m</b>.",
        ],
        answer_str="Longer = 400 m; Total = 640 m",
        check_str="240 : 400 simplifies (÷80) to 3 : 5",
        tone="emerald",
        layout="stack",
    )
    recap7 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 7",
        "Quick Reference",
        V.cheat_grid([
            ("Given Total", "Sum all parts &rarr; Divide total by sum &rarr; Multiply.", "sky"),
            ("Given One Share", "Divide that share by its own part count &rarr; Multiply.", "purple"),
            ("Given Difference", "Subtract the two part counts &rarr; Divide difference by part gap.", "emerald"),
        ], cols=3),
    )
    tip_p3_t7 = K.tutor_tip(
        "Subi",
        "Check if the ratio is given as a <b>difference</b>: e.g. in 5 : 2, 'the larger share is &pound;1,800 more' means "
        "5 &minus; 2 = 3 parts = &pound;1,800, so 1 part = &pound;600 and total = 7 &times; &pound;600 = &pound;4,200!",
        kicker="DIFFERENCE RATIOS",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 7 &bull; Missing-Total Ratio", badge="W2")
        + m2 + recap7 + tip_p3_t7,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 8: Direct & Inverse Proportion
# =============================================================================
def _topic_8(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    prop_cards = V.cheat_grid([
        ("Direct Proportion (Scale Together)", "Both values move in the <b>same direction</b> (more items = higher cost).<br><b>Method:</b> Find <b>1 unit first (&divide;)</b>, then multiply (&times;) by the target quantity.", "sky"),
        ("Inverse Proportion (Constant Effort)", "Values move in <b>opposite directions</b> (more workers = fewer days).<br><b>Method:</b> Multiply to find <b>Total Effort</b> (workers &times; days), then divide (&divide;) by new workers.", "purple"),
    ], cols=2)
    prop_flow = V.flow_boxes([
        ("Direct", "Quantity &divide; then &times;", "sky"),
        ("Inverse", "Multiply (&times;) then &divide;", "purple"),
    ], with_arrows=False)
    p1 = _learn_page(
        8, title, kicker, photo_rel,
        "Topic 8 Applied Context: Staffing Schedules &amp; Bulk Pricing",
        "<p>Proportion describes how two linked quantities change together. In <b>direct proportion</b> "
        "(recipes, unit pricing), doubling one doubles the other.</p>"
        "<p>In <b>inverse proportion</b> (workers on a fixed job, or speed and time), doubling the workforce "
        "halves the time required because total effort stays constant.</p>",
        "Direct vs Inverse Proportion Cheat Sheet", "Unitary vs Constant",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{prop_cards}{prop_flow}</div>',
        g_rule, w_rule,
        tutor_note="Before writing a single sum, ask: <b>'If I have more workers/speed, should the time go UP or DOWN?'</b> "
                   "If down, it is inverse proportion!",
    )

    inv_flow = V.flow_boxes([
        ("Original Team", "4 decorators &times; 6 days", "sky"),
        ("Total Effort", "24 worker-days", "purple"),
        ("New Team", "&divide; 3 decorators", "amber"),
        ("Time Needed", "8 days", "emerald"),
    ])
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Inverse Proportion: Workers &amp; Job Time",
        question_html="It takes <b>4 decorators 6 days</b> to paint an office block. Working at the same rate, how long would it take <b>3 decorators</b>?",
        visual_html=inv_flow,
        steps=[
            "Recognise inverse proportion: fewer decorators need <b>more</b> days for the same fixed job.",
            "Multiply to find total effort: 4 decorators &times; 6 days = <b>24 worker-days</b>.",
            "Divide by the new team size: 24 &divide; 3 = <b>8 days</b>.",
        ],
        answer_str="8 days",
        check_str="3 decorators × 8 days = 24 worker-days",
        tone="purple",
        layout="stack",
    )
    mini_chk8 = V.method_blueprint(
        "Spot-the-Mistake: Using Direct Method on Workers",
        "Mini-Check",
        V.trap_pair(
            "Scaling Days Down With Fewer Workers",
            "Writing 6 &divide; 4 &times; 3 = <b>4.5 days</b> makes 3 decorators faster than 4 decorators &mdash; impossible!",
            "Total Effort Stays Constant",
            "4 &times; 6 = 24 worker-days stays fixed. Fewer workers always means <b>more</b> days: 24 &divide; 3 = <b>8 days</b>.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "Inverse proportion also applies to <b>speed &amp; journey time</b>: Distance = Speed &times; Time stays constant!",
        kicker="COMMON CONTEXT",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 8 &bull; Inverse Proportion", badge="W1")
        + m1 + mini_chk8 + tip_p2,
    )

    dir_flow = V.flow_boxes([
        ("Given Pack", "6 items = &pound;45.00", "sky"),
        ("Unitary (&divide; 6)", "1 item = &pound;7.50", "purple"),
        ("Target (&times; 14)", "14 items = &pound;105.00", "emerald"),
    ])
    dir_tbl = V.visual_table(
        ["Quantity", "Unitary Step", "Total Cost"],
        [
            ["6 items", "Given pack price", "&pound;45.00"],
            ["1 item (Unit price)", "&pound;45.00 &divide; 6", ("&pound;7.50", "hl-purple")],
            ["14 items", "14 &times; &pound;7.50", ("&pound;105.00", "hl-emerald")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Direct Proportion: Unitary Pricing Method",
        question_html="A supplier charges <b>&pound;45.00 for 6 safety helmets</b>. At the same rate, how much will <b>14 helmets</b> cost?",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{dir_flow}{dir_tbl}</div>',
        steps=[
            "Find the unitary cost for 1 helmet: &pound;45.00 &divide; 6 = <b>&pound;7.50 per helmet</b>.",
            "Scale up for 14 helmets: 14 &times; &pound;7.50 = <b>&pound;105.00</b>.",
        ],
        answer_str="£105.00",
        check_str="£105.00 ÷ 14 = £7.50 per item",
        tone="emerald",
        layout="stack",
    )
    recap8 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 8",
        "Quick Reference",
        V.cheat_grid([
            ("Best-Buy Questions", "Always divide Price &divide; Size (e.g. &pound; per litre or &pound; per 100 g) so you compare equal units.", "sky"),
            ("Recipe Scaling", "Divide ingredient by original servings to get 1 serving, then multiply by new servings.", "emerald"),
        ], cols=2),
    )
    tip_p3_t8 = K.tutor_tip(
        "Subi",
        "Check best-buy packs cleanly: e.g. 2.5 L for &pound;18.50 (&pound;7.40/L) vs 4 L for &pound;28.80 (&pound;7.20/L). "
        "Lower cost per 1 litre wins!",
        kicker="BEST-BUY CHECK",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 8 &bull; Direct Proportion", badge="W2")
        + m2 + recap8 + tip_p3_t8,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 9: Decimals & Money Calculations
# =============================================================================
def _topic_9(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    dec_cards = V.cheat_grid([
        ("Align Points &amp; Pad Zeros", "Line up decimal points vertically. Write &pound;240 as <b>&pound;240.00</b> so tenths and hundredths match.", "sky"),
        ("Non-Calc Multiplication", "Ignore decimal points to multiply whole numbers, then count total decimal places back from the right.", "purple"),
        ("Currency Rounding (2 d.p.)", "Keep extra digits during working (&pound;45.936) and round to <b>2 decimal places</b> only at the end.", "emerald"),
    ], cols=3)
    dec_tbl = V.visual_table(
        ["Digit Position", "Hundreds", "Tens", "Units", ".", "Tenths (0.1)", "Hundredths (0.01)"],
        [["&pound;240.00", "2", "4", "0", ".", ("0", "hl-emerald"), ("0", "hl-emerald")],
         ["&pound;38.75", "", "3", "8", ".", "7", "5"]],
        footer_row=["Balance (&pound;240 &minus; &pound;38.75)", "2", "0", "1", ".", "2", "5"],
    )
    p1 = _learn_page(
        9, title, kicker, photo_rel,
        "Topic 9 Applied Context: Invoices, Discounts &amp; VAT",
        "<p>Decimal place values continue past the decimal point into <b>tenths</b> (0.1) and <b>hundredths</b> (0.01 = 1p).</p>"
        "<p>Always align decimal points when adding or subtracting money, and write two decimal places in final "
        "currency answers (e.g. <b>&pound;45.90</b>, never &pound;45.9).</p>",
        "Decimal Alignment &amp; Money Precision Rules", "Pence &amp; VAT",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{dec_cards}{dec_tbl}</div>',
        g_rule, w_rule,
        tutor_note="When multiplying decimals in Section A (e.g. 1.4 &times; 2.6), count the decimal places in <b>both</b> numbers "
                   "first so you place the point accurately in the product.",
    )

    money_board = V.col_board(
        headers=["&pound;", "H", "T", "U", "t", "h"],
        dot_after=4,
        borrows=["", "", "3", "9", "9", "10"],
        rows=[
            {"op": "", "cells": [
                {"val": "&pound;", "unit": True},
                "2",
                {"val": "4", "slashed": True},
                {"val": "0", "slashed": True},
                {"val": "0", "pad": True},
                {"val": "0", "pad": True},
            ]},
            {"op": "&minus;", "cells": [{"val": "&pound;", "unit": True}, "", "3", "8", "7", "5"]},
        ],
        answer_row={"op": "", "cells": [{"val": "&pound;", "unit": True}, "2", "0", "1", "2", "5"]},
        note="Green dashed 0s pad £240 to £240.00 before subtracting",
    )
    money_flow1 = V.flow_boxes([
        ("Pad Zeros", "&pound;240.00", "emerald"),
        ("Subtract", "&minus;&pound;38.75", "amber"),
        ("Balance", "&pound;201.25", "sky"),
    ], with_arrows=False)
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Subtracting an Invoice Discount With Padding Zeros",
        question_html="A supplier invoice totals <b>&pound;240</b> before a <b>&pound;38.75</b> credit discount is deducted. Calculate the balance due.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{money_board}{money_flow1}</div>',
        steps=[
            "Pad &pound;240 with two green trailing zeros (<b>&pound;240.00</b>) so both decimal points align.",
            "Borrow from the 4 tens across the zeros (leaving 3 tens, 9 units, 9 tenths, and 10 hundredths).",
            "Subtract column by column: 10 &minus; 5 = 5, 9 &minus; 7 = 2, 9 &minus; 8 = 1, 3 &minus; 3 = 0, 2 &minus; 0 = 2.",
        ],
        answer_str="£201.25",
        check_str="£201.25 + £38.75 = £240.00",
        tone="sky",
        layout="side",
    )
    mini_chk9 = V.method_blueprint(
        "Spot-the-Mistake: Trailing Currency Zeros",
        "Mini-Check",
        V.trap_pair(
            "Dropping the Final Zero",
            "Writing a calculator readout of <b>45.9</b> directly as &pound;45.9 or forgetting .00 when subtracting pence.",
            "Always Show 2 Decimal Places",
            "Pounds and pence always require two digits after the decimal point: write <b>&pound;45.90</b>.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "Mental check for &pound;240 &minus; &pound;38.75: subtract &pound;39 first (&pound;201.00), then add back 25p &rarr; <b>&pound;201.25</b>!",
        kicker="MENTAL CHECK",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 9 &bull; Money Subtraction", badge="W1")
        + m1 + mini_chk9 + tip_p2,
    )

    vat_flow = V.flow_boxes([
        ("Whole Multiply", "145 &times; 264 = 38,280", "sky"),
        ("Count 3 d.p.", "&pound;38.280 = &pound;38.28", "purple"),
        ("Add 20% VAT", "&times; 1.20 = &pound;45.936", "amber"),
        ("Round 2 d.p.", "&pound;45.94", "emerald"),
    ])
    vat_tbl = V.visual_table(
        ["Step", "Calculation", "Place-Value / Rounding Note"],
        [
            ["1. Cable Cost", "14.5 (1 d.p.) &times; 2.64 (2 d.p.)", ("Total = 3 d.p. &rarr; &pound;38.28", "hl-sky")],
            ["2. Apply 20% VAT", "&pound;38.28 &times; 1.20", "&pound;45.936 (keep 3rd decimal digit)"],
            ["3. Round to Pence", "3rd d.p. is 6 (&ge; 5 &rarr; round up)", ("&pound;45.94", "hl-emerald")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Decimal Multiplication &amp; Adding 20% VAT",
        question_html="An operative buys <b>14.5 metres</b> of cabling at <b>&pound;2.64 per metre</b> plus <b>20% VAT</b>. Find the total cost to the nearest penny.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{vat_flow}{vat_tbl}</div>',
        steps=[
            "Multiply without points: 145 &times; 264 = 38,280. Count 1 + 2 = 3 decimal places &rarr; <b>&pound;38.28</b>.",
            "Add 20% VAT using multiplier 1.20: &pound;38.28 &times; 1.20 = <b>&pound;45.936</b>.",
            "Round at the very end: the thousandths digit is 6 (&ge; 5), so round up to <b>&pound;45.94</b>.",
        ],
        answer_str="£45.94",
        check_str="20% of £38.28 = £7.656; £38.28 + £7.656 = £45.936 ≈ £45.94",
        tone="emerald",
        layout="stack",
    )
    recap9 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 9",
        "Quick Reference",
        V.cheat_grid([
            ("Count Total d.p.", "1 d.p. &times; 2 d.p. always gives 3 d.p. before dropping trailing zeros.", "sky"),
            ("Round Only Once", "Never round &pound;38.28 or mid-steps prematurely; round only your final pence figure.", "emerald"),
        ], cols=2),
    )
    tip_p3_t9 = K.tutor_tip(
        "Subi",
        "When dividing a decimal by a decimal (e.g. 6.4 &divide; 0.2), multiply BOTH numbers by 10 first (64 &divide; 2 = <b>32</b>)!",
        kicker="DECIMAL DIVISION TRICK",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 9 &bull; Decimals &amp; VAT", badge="W2")
        + m2 + recap9 + tip_p3_t9,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 10: Order of Operations (BIDMAS)
# =============================================================================
def _topic_10(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    p1 = _learn_page(
        10, title, kicker, photo_rel,
        "Topic 10 Applied Context: Engineering &amp; Finance Formulas",
        "<p>Numbers must be worked out in an agreed <b>priority order</b> so everyone reaches "
        "the exact same result, whether on paper or inside a spreadsheet formula.</p>"
        "<p>Work through the <b>4-step BIDMAS ladder</b> top to bottom. For ties on Steps 3 or 4, work strictly "
        "from <b>left to right</b>.</p>",
        "The 4-Step BIDMAS Priority Ladder", "BIDMAS Order",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{V.bidmas_ladder()}{V.flow_boxes([("1st", "Brackets ( )", "sky"), ("2nd", "Indices x&sup2;, &radic;", "purple"), ("3rd", "Divide &amp; Multiply", "emerald"), ("4th", "Add &amp; Subtract", "amber")])}</div>',
        g_rule, w_rule,
        tutor_note="When substituting numbers into a word formula (like <b>C = 25 + 0.18u + s&sup2;</b>), "
                   "work out powers (s&sup2;) and multiplications (0.18 &times; u) before adding!",
    )

    sd1 = V.stepdown_board([
        ("tag-i", "Indices", '(180 &minus; 4 &times; <span class="mv-target">5&sup2;</span>) &divide; 2'),
        ("tag-m", "Multiply", '(180 &minus; <span class="mv-target">4 &times; 25</span>) &divide; 2'),
        ("tag-b", "Brackets", '(<span class="mv-target">180 &minus; 100</span>) &divide; 2'),
        ("tag-d", "Divide", '<span class="mv-target">80 &divide; 2</span>'),
        ("tag-ans", "Result", '<strong>40</strong>'),
    ])
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Working Out Brackets With Powers Inside",
        question_html="Work out the warehouse cost formula: <b>(180 &minus; 4 &times; 5&sup2;) &divide; 2</b>.",
        visual_html=sd1,
        steps=[
            "Inside the brackets, Indices come before Multiply/Subtract: 5&sup2; = <b>25</b>.",
            "Still inside the brackets, Multiply before Subtract: 4 &times; 25 = <b>100</b>.",
            "Finish the brackets (180 &minus; 100 = <b>80</b>), then Divide by 2 &rarr; <b>40</b>.",
        ],
        answer_str="40",
        check_str="40 × 2 = 80; 180 - 100 = 80",
        tone="sky",
        layout="side",
    )
    mini_chk10 = V.method_blueprint(
        "Spot-the-Mistake: Left-to-Right Trap",
        "Mini-Check",
        V.trap_pair(
            "Working Left-to-Right Blindly",
            "Doing 180 &minus; 4 = 176 first gives 176 &times; 25 &divide; 2 = <b>2,200</b> &mdash; <b>Wrong!</b>",
            "Follow BIDMAS Tiers",
            "Even inside brackets, <b>5&sup2;</b> and <b>4 &times; 25</b> must be completed before subtracting from 180.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "Rewrite the whole expression on a new line after each step, changing only the highlighted part. "
        "This guarantees 0 sign errors and earns full method marks.",
        kicker="PRESENTATION TIP",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 10 &bull; Step-Down Board", badge="W1")
        + m1 + mini_chk10 + tip_p2,
    )

    sd2 = V.stepdown_board([
        ("tag-i", "Indices (Cube)", '<span class="mv-target">4&sup3;</span> &minus; &radic;81 &times; 5'),
        ("tag-i", "Indices (Root)", '64 &minus; <span class="mv-target">&radic;81</span> &times; 5'),
        ("tag-m", "Multiply", '64 &minus; <span class="mv-target">9 &times; 5</span>'),
        ("tag-s", "Subtract", '<span class="mv-target">64 &minus; 45</span>'),
        ("tag-ans", "Result", '<strong>19</strong>'),
    ])
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Powers, Roots &amp; Subtraction Priority",
        question_html="Work out the exact value of <b>4&sup3; &minus; &radic;81 &times; 5</b> without a scientific calculator.",
        visual_html=sd2,
        steps=[
            "Work out both Indices first: 4&sup3; = 4 &times; 4 &times; 4 = <b>64</b>, and &radic;81 = <b>9</b>.",
            "Multiply before subtracting: 9 &times; 5 = <b>45</b>.",
            "Subtract last: 64 &minus; 45 = <b>19</b>.",
        ],
        answer_str="19",
        check_str="64 - 45 = 19 (19 + 45 = 64)",
        tone="purple",
        layout="side",
    )
    recap10 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 10",
        "Quick Reference",
        V.cheat_grid([
            ("Equal-Priority Ties", "Division &amp; Multiplication tie (go left-to-right); Addition &amp; Subtraction tie (go left-to-right).", "sky"),
            ("Basic Calculators", "Non-scientific calculators work left-to-right; always enter each BIDMAS step separately.", "emerald"),
        ], cols=2),
    )
    tip_p3 = K.tutor_tip(
        "Subi",
        "Know your common powers for Section A: squares 1&sup2; to 12&sup2; (up to 144) and cubes 2&sup3;=8, 3&sup3;=27, 4&sup3;=64, 5&sup3;=125.",
        kicker="NON-CALC POWERS",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 10 &bull; Powers &amp; Roots", badge="W2")
        + m2 + recap10 + tip_p3,
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 11: Estimation & Approximation
# =============================================================================
def _topic_11(title, kicker, photo_rel, g_rule, w_rule) -> list[tuple[str, str]]:
    sf_tbl = V.visual_table(
        ["Original Number", "1st Non-Zero Digit", "Next Decider Digit", "1 Sig Fig Estimate"],
        [
            ["48.7", "4", "8 (&ge; 5 &rarr; round up)", ("50", "hl-sky")],
            ["31.25", "3", "1 (&lt; 5 &rarr; stay)", ("30", "hl-sky")],
            ["592.4", "5", "9 (&ge; 5 &rarr; round up)", ("600", "hl-emerald")],
            ["19.6", "1", "9 (&ge; 5 &rarr; round up)", ("20", "hl-emerald")],
        ],
    )
    sf_flow = V.flow_boxes([
        ("1. Find 1st Non-Zero", "Leftmost digit &ne; 0", "sky"),
        ("2. Check Next Digit", "5+ up, 4&minus; stay", "purple"),
        ("3. Pad Zeros", "1 sig fig + zeros", "amber"),
        ("4. Calculate", "Fast mental check", "emerald"),
    ])
    p1 = _learn_page(
        11, title, kicker, photo_rel,
        "Topic 11 Applied Context: Checking Quotes &amp; Stock Totals",
        "<p>Estimation checks whether a calculator result is sensible before you commit to it. "
        "Rounding every input to <b>1 significant figure (1 s.f.)</b> turns awkward decimals into a fast mental sum.</p>"
        "<p>Examiners look for your <b>pre-rounded values</b> on the page &mdash; never compute the exact total first.</p>",
        "Rounding to 1 Significant Figure (1 s.f.)", "Pre-Round Rule",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{sf_tbl}{sf_flow}</div>',
        g_rule, w_rule,
    )

    est_flow = V.flow_boxes([
        ("48.7 &rarr; 1 s.f.", "50", "sky"),
        ("Multiply", "&times;", "purple"),
        ("&pound;31.25 &rarr; 1 s.f.", "&pound;30", "sky"),
        ("Estimate", "&pound;1,500", "emerald"),
    ])
    est_trap = V.trap_pair(
        "Exact-First Trap",
        "Calculating 48.7 &times; 31.25 = &pound;1,521.88 and rounding afterwards loses method marks.",
        "Pre-Round Before Multiplying",
        "Round 48.7 &rarr; <b>50</b> and 31.25 &rarr; <b>30</b> first, then multiply: 50 &times; 30 = <b>&pound;1,500</b>.",
    )
    m1 = V.worked_model_box(
        badge="Exam Model 1",
        title="Estimating Plant Machinery Hire Costs",
        question_html="Estimate the cost of <b>48.7 hours</b> of plant machinery hire at <b>&pound;31.25 per hour</b>.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{est_flow}{est_trap}</div>',
        steps=[
            "Round 48.7 to 1 significant figure: 8 &ge; 5, so round up to <b>50</b>.",
            "Round &pound;31.25 to 1 significant figure: 1 &lt; 5, so keep 3 and pad &rarr; <b>&pound;30</b>.",
            "Multiply the rounded figures: 50 &times; &pound;30 = <b>&pound;1,500</b>.",
        ],
        answer_str="£1,500",
        check_str="Exact 48.7 × 31.25 = £1,521.88 (matches ~£1,500)",
        tone="sky",
        layout="stack",
    )
    mini_chk11 = V.method_blueprint(
        "Spot-the-Mistake: Rounding to Decimal Places Instead of 1 s.f.",
        "Mini-Check",
        V.trap_pair(
            "Rounding to Nearest Whole Number",
            "Rounding 48.7 &rarr; <b>49</b> and 31.25 &rarr; <b>31</b> gives 49 &times; 31, which is awkward to do in your head!",
            "Round to 1 Non-Zero Digit",
            "48.7 &rarr; <b>50</b> and 31.25 &rarr; <b>30</b> keeps only 1 non-zero digit each, making 50 &times; 30 = <b>1,500</b> instant.",
        ),
        tone="amber",
    )
    tip_p2 = K.tutor_tip(
        "Subi",
        "When estimating <b>50 &times; 30</b>, multiply 5 &times; 3 = 15, then append the two zeros &rarr; <b>1,500</b>.",
        kicker="ZERO-COUNTING TRICK",
    )
    p2 = (
        "Worked Models",
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 11 &bull; Cost Estimation", badge="W1")
        + m1 + mini_chk11 + tip_p2,
    )

    div_flow = V.flow_boxes([
        ("592.4 &rarr; 1 s.f.", "600", "sky"),
        ("19.6 &rarr; 1 s.f.", "20", "purple"),
        ("Cancel Zeros", "60 &divide; 2", "amber"),
        ("Estimate", "30", "emerald"),
    ])
    div_eq = V.frac_equation_board(
        f'<span>592.4 &divide; 19.6 &nbsp;&asymp;&nbsp;</span>'
        f'{V.stacked_frac("600", "20")}'
        f'<span>&nbsp;=&nbsp;</span>'
        f'{V.stacked_frac("60", "2")}'
        f'<span>&nbsp;=&nbsp;</span>'
        f'<span style="color:#15803d;">30</span>'
    )
    m2 = V.worked_model_box(
        badge="Exam Model 2",
        title="Division Estimate &amp; Plausibility Check",
        question_html="Use 1 significant figure estimation to approximate <b>592.4 &divide; 19.6</b> and check whether a calculator output of 300 is sensible.",
        visual_html=f'<div style="display:flex;flex-direction:column;gap:2mm;">{div_flow}{div_eq}</div>',
        steps=[
            "Round both numbers to 1 significant figure: 592.4 &rarr; <b>600</b> and 19.6 &rarr; <b>20</b>.",
            "Cancel matching trailing zeros: 600 &divide; 20 = 60 &divide; 2 = <b>30</b>.",
            "Conclusion: <b>300 is not sensible</b> (10 times too large; the true answer is ~30).",
        ],
        answer_str="Estimate = 30 (300 is not sensible)",
        check_str="Mental check: 30 × 20 = 600",
        tone="emerald",
        layout="stack",
    )
    recap11 = V.method_blueprint(
        "Exam Method Recap &bull; Topic 11",
        "Quick Reference",
        V.cheat_grid([
            ("Always Show Rounded Inputs", "Write 600 &divide; 20 clearly on the exam line before giving 30.", "sky"),
            ("Reverse Check", "In Section B, you can use estimation as a formal 'check your answer' step!", "emerald"),
        ], cols=2),
    )
    tip_p3 = K.tutor_tip(
        "Subi",
        "For decimals smaller than 1 (e.g. 0.48), the first non-zero digit is 4, so 1 significant figure is <b>0.5</b>.",
        kicker="SMALL DECIMALS",
    )
    p3 = (
        "Worked Model 2",
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 11 &bull; Division &amp; Checking", badge="W2")
        + m2 + recap11 + tip_p3,
    )
    return [p1, p2, p3]


_BUILDERS = {
    1: _topic_1,
    2: _topic_2,
    3: _topic_3,
    4: _topic_4,
    5: _topic_5,
    6: _topic_6,
    7: _topic_7,
    8: _topic_8,
    9: _topic_9,
    10: _topic_10,
    11: _topic_11,
}


def build_strand1_topic_pages(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    g_rule: str,
    w_rule: str,
) -> list[tuple[str, str]]:
    """Return bespoke website-style visual mathematics pages for Strand 1 (Topics 1-11)."""
    builder = _BUILDERS.get(t_num)
    if builder is None:
        raise ValueError(f"Topic {t_num} is outside Strand 1 (expected 1..11)")
    return builder(title, kicker, photo_rel, g_rule, w_rule)
