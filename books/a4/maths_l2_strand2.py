# -*- coding: utf-8 -*-
"""
books/a4/maths_l2_strand2.py
=============================================================================
Website-style Visual Mathematics pages for Strand 2: Measures, Shapes & Space
(Topics 13 to 22) of MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf.

Exports:
    build_strand2_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        -> list[tuple[str, str]]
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
    """Standard Page 1 (Learn & Method) layout with balanced ~205-230mm height."""
    body = (
        K.page_title(title, kicker=kicker, badge=t_num)
        + V.concept_banner(photo_rel, caption, concept_html)
        + V.method_blueprint(bp_title, bp_badge, bp_body, tone=bp_tone)
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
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
    """Spacious Worked Model page (Page 2 or Page 3) with zero cramping."""
    body = (
        K.page_title(f"{title}: {header_suffix}", kicker=f"Topic {t_num} &bull; {sub_kicker}", badge=t_num)
        + model_html
        + extra_html
        + tutor_html
    )
    return (header_suffix, body)


# =============================================================================
# Topic 12: Metric & Imperial Conversions
# =============================================================================
def _topic_13(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    p1 = _p1(
        13, title, kicker, photo_rel,
        caption="Topic 13 Applied Context: Converting Length, Mass &amp; Capacity",
        concept_html=(
            "<p>Functional Skills Level 2 tests both <strong>metric conversions</strong> (decimal steps of "
            "10, 100, and 1,000) and <strong>common imperial units</strong> used in UK transport, retail, "
            "and health clinics (miles, gallons, stone, pounds, inches, and feet).</p>"
            "<p>Always decide the <strong>direction</strong> before calculating: converting from a "
            "<strong>larger unit to a smaller unit</strong> needs <strong>multiplication (&times;)</strong>; "
            "converting from a <strong>smaller unit to a larger unit</strong> needs <strong>division (&divide;)</strong>.</p>"
        ),
        bp_title="Metric Ladder &amp; Imperial Conversions",
        bp_badge="Core Reference",
        bp_tone="sky",
        bp_body=(
            V.cheat_grid([
                ("Metric Length", "<b>1 km = 1,000 m</b><br>1 m = 100 cm<br>1 cm = 10 mm", "sky"),
                ("Metric Mass &amp; Liquid", "<b>1 tonne = 1,000 kg</b><br>1 kg = 1,000 g<br>1 litre = 1,000 ml", "emerald"),
                ("Imperial Mass", "<b>1 stone = 14 lbs</b><br><b>1 kg = 2.2 lbs</b><br>(lbs &rarr; kg: &divide; 2.2)", "amber"),
                ("Imperial Distance", "<b>5 miles = 8 km</b><br>1 mile &asymp; 1.6 km<br>1 inch = 2.54 cm", "purple"),
                ("Imperial Length &amp; Fuel", "<b>1 foot = 30 cm</b><br><b>1 gallon = 4.5 litres</b><br>1 pint &asymp; 0.568 L", "sky"),
                ("Direction Check", "Big unit &rarr; Small: <b>&times;</b><br>Small unit &rarr; Big: <b>&divide;</b><br>More small parts fit inside!", "crimson"),
            ], cols=3)
            + '<div style="margin-top:2.2mm;">'
            + V.flow_boxes([
                ("Metric Step: mm &harr; cm", "&times; 10 or &divide; 10", "sky"),
                ("Metric Step: cm &harr; m", "&times; 100 or &divide; 100", "purple"),
                ("Metric Step: m &harr; km", "&times; 1,000 or &divide; 1,000", "emerald"),
            ], with_arrows=False)
            + "</div>"
        ),
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "Before touching your calculator, convert mixed measurements into a single unit (e.g. 2 m 35 cm = 2.35 m, or 14 st 5 lbs = 201 lbs)."),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Calculator",
        title="Worked Model 1: Stone &amp; Pounds to Kilograms",
        question_html="A clinic records a patient&rsquo;s weight as <b>14 stone 5 lbs</b>. Convert this weight into <b>kilograms</b>, giving your answer to 2 decimal places. (Use 1 stone = 14 lbs and 1 kg = 2.2 lbs)",
        visual_html=V.flow_boxes([
            ("14 stone &rarr; lbs", "14 &times; 14 = 196 lbs", "sky"),
            ("Add 5 extra lbs", "196 + 5 = 201 lbs", "purple"),
            ("Convert lbs &rarr; kg", "201 &divide; 2.2 = 91.3636...", "amber"),
            ("Round to 2 d.p.", "91.36 kg", "emerald"),
        ]),
        steps=[
            "Convert the stones into pounds first: <b>14 &times; 14 = 196 lbs</b>.",
            "Add the remaining 5 lbs to get one single unit: <b>196 + 5 = 201 lbs</b>.",
            "Since 1 kg = 2.2 lbs, kilogram values are smaller numbers than pound values, so divide: <b>201 &divide; 2.2 = 91.3636... kg</b>.",
            "Round neatly to 2 decimal places: <b>91.36 kg</b>.",
        ],
        answer_str="91.36 kg",
        check_str="91.36 &times; 2.2 = 200.99 &asymp; 201 lbs",
        tone="sky",
        layout="stack",
    )
    metric_tbl = V.visual_table(
        ["Convert From &rarr; To", "Operation", "Quick Example"],
        [
            ["km &rarr; m &nbsp;|&nbsp; m &rarr; km", ("&times; 1,000 &nbsp;|&nbsp; &divide; 1,000", "hl-sky"), "3.4 km = 3,400 m"],
            ["m &rarr; cm &nbsp;|&nbsp; cm &rarr; m", ("&times; 100 &nbsp;|&nbsp; &divide; 100", "hl-emerald"), "245 cm = 2.45 m"],
            ["cm &rarr; mm &nbsp;|&nbsp; mm &rarr; cm", ("&times; 10 &nbsp;|&nbsp; &divide; 10", "hl-amber"), "8.5 cm = 85 mm"],
            ["kg &rarr; g &nbsp;|&nbsp; L &rarr; ml", ("&times; 1,000 &nbsp;|&nbsp; &divide; 1,000", "hl-purple"), "650 ml = 0.65 L"],
        ],
    )
    p2 = _model_page(
        13, title, "Worked Model 1", "Mass &amp; Metric-Imperial",
        m1,
        extra_html=metric_tbl,
        tutor_html=K.tutor_tip("Subi", "Never write 14 stone 5 lbs as 14.5 stone! There are 14 pounds in a stone (not 10), so always convert stones &times; 14 first."),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Multi-Step",
        title="Worked Model 2: Road Trip Kilometres &amp; Fuel Litres",
        question_html="A fleet van drives <b>240 km</b> and uses <b>36 litres</b> of fuel. Using <b>5 miles = 8 km</b> and <b>1 gallon = 4.5 litres</b>, find the distance in <b>miles</b> and fuel in <b>gallons</b>.",
        visual_html=(
            '<div style="display:flex;flex-direction:column;gap:2.6mm;">'
            + V.flow_boxes([
                ("Distance (km)", "240 km", "navy"),
                ("Find 8 km blocks", "240 &divide; 8 = 30", "sky"),
                ("Multiply by 5 miles", "30 &times; 5 = 150 miles", "emerald"),
            ])
            + V.flow_boxes([
                ("Fuel Used (L)", "36 litres", "navy"),
                ("Divide by 4.5 L/gal", "36 &divide; 4.5", "amber"),
                ("Fuel in Gallons", "8 gallons", "emerald"),
            ])
            + "</div>"
        ),
        steps=[
            "For distance, divide 240 km by 8 to find how many 8 km blocks fit: <b>240 &divide; 8 = 30</b>.",
            "Multiply by 5 to convert to miles (miles are fewer than km): <b>30 &times; 5 = 150 miles</b>.",
            "For fuel, 1 gallon holds 4.5 litres, so divide litres by 4.5: <b>36 &divide; 4.5 = 8 gallons</b>.",
            "State both converted measurements clearly with units: <b>150 miles</b> and <b>8 gallons</b>.",
        ],
        answer_str="150 miles and 8 gallons",
        check_str="150 &divide; 5 &times; 8 = 240 km; 8 &times; 4.5 = 36 L",
        tone="emerald",
        layout="stack",
    )
    trap12 = V.trap_pair(
        "Wrong Direction Trap",
        "Multiplying 201 lbs &times; 2.2 = 442.2 kg, or multiplying 240 km &times; 8 &divide; 5 = 384 miles. Always check: is a mile longer than a km? Yes, so miles must be the smaller number!",
        "Sense-Check Every Conversion",
        "1 kg is heavier than 1 lb, so kg &lt; lbs (91.36 &lt; 201). 1 mile is longer than 1 km, so miles &lt; km (150 &lt; 240). 1 gallon &gt; 1 litre, so gallons &lt; litres (8 &lt; 36).",
    )
    p3 = _model_page(
        13, title, "Worked Model 2", "Distance &amp; Fuel Capacity",
        m2,
        extra_html=trap12,
        tutor_html=K.tutor_tip("Subi", "For 5 miles = 8 km, remember the quick ratio chain: km &rarr; miles is (&divide; 8 &times; 5), while miles &rarr; km is (&divide; 5 &times; 8)."),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 14: Compound Units: Speed, Density & Rates of Pay
# =============================================================================
def _topic_14(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    triangles_grid = (
        '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2.4mm;">'
        + V.formula_triangle_svg("Distance", "Speed", "Time", "Speed Triangle", "#0284c7", height_mm=34)
        + V.formula_triangle_svg("Mass", "Density", "Volume", "Density Triangle", "#15803d", height_mm=34)
        + V.formula_triangle_svg("Total Pay", "Pay Rate", "Hours", "Pay Rate Triangle", "#7e22ce", height_mm=34)
        + "</div>"
        + '<div style="margin-top:2mm;font-size:10pt;font-weight:700;color:#0f172a;text-align:center;">'
          'Cover the quantity you want: <span style="color:#0369a1;">Top &divide; Bottom</span> &nbsp;|&nbsp; '
          '<span style="color:#15803d;">Left &times; Right</span>'
          '</div>'
    )
    p1 = _p1(
        14, title, kicker, photo_rel,
        caption="Topic 14 Applied Context: Speed, Density &amp; Rates of Pay",
        concept_html=(
            "<p><strong>Compound measures</strong> link two different measurements into one rate: "
            "<strong>Speed</strong> compares distance to time (mph or km/h), <strong>Density</strong> compares "
            "mass to volume (g/cm&sup3; or kg/m&sup3;), and <strong>Rates of Pay</strong> compare money earned to hours worked (&pound;/hour).</p>"
            "<p>The biggest exam trap is <strong>mixed time units</strong>: hours and minutes use 60 minutes per hour, not 100. "
            "Always divide minutes by 60 before using Speed or Pay formulas.</p>"
        ),
        bp_title="The Three Compound Measure Formula Triangles",
        bp_badge="Visual Formulas",
        bp_tone="sky",
        bp_body=triangles_grid,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "Quick decimal hours check: 15 mins = 0.25 h, 30 mins = 0.5 h, 45 mins = 0.75 h, 6 mins = 0.1 h. Divide any minute value by 60!"),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Time Trap",
        title="Worked Model 1: Average Speed With Minutes to Decimal Hours",
        question_html="A delivery van travels <b>145 miles</b> from Birmingham to London in <b>2 hours 45 minutes</b>. Calculate its average speed in <b>mph</b> (to 1 decimal place).",
        visual_html=(
            '<div style="display:flex;flex-direction:column;gap:2mm;">'
            + V.formula_triangle_svg("Distance", "Speed", "Time", "Cover Speed = D &divide; T", "#0284c7", height_mm=32)
            + V.flow_boxes([
                ("45 mins &rarr; hrs", "45 &divide; 60 = 0.75 h", "amber"),
                ("Total Time", "2 + 0.75 = 2.75 h", "sky"),
                ("Speed = D &divide; T", "145 &divide; 2.75 = 52.7 mph", "emerald"),
            ])
            + "</div>"
        ),
        steps=[
            "Convert 45 minutes into decimal hours by dividing by 60: <b>45 &divide; 60 = 0.75 hours</b>.",
            "Add to the whole hours: total time = <b>2 + 0.75 = 2.75 hours</b>.",
            "Cover <b>Speed</b> in the triangle: <b>Speed = Distance &divide; Time = 145 &divide; 2.75 = 52.727...</b> &rarr; <b>52.7 mph</b>.",
        ],
        answer_str="52.7 mph",
        check_str="52.73 &times; 2.75 = 145.0 miles",
        tone="sky",
        layout="side",
    )
    trap13 = V.trap_pair(
        "The 2.45 Hours Trap",
        "Writing 2 hours 45 minutes as <b>2.45 hours</b> gives 145 &divide; 2.45 = 59.2 mph (WRONG!). There are 60 minutes in an hour, not 100.",
        "Always Divide Minutes by 60",
        "15 mins = 15 &divide; 60 = <b>0.25 h</b> &nbsp;|&nbsp; 30 mins = <b>0.5 h</b><br>45 mins = 45 &divide; 60 = <b>0.75 h</b> &nbsp;|&nbsp; 12 mins = <b>0.2 h</b>",
    )
    p2 = _model_page(
        14, title, "Worked Model 1", "Average Speed &amp; Decimal Time",
        m1,
        extra_html=trap13,
        tutor_html=K.tutor_tip("Subi", "If your answer needs minutes from decimal hours (e.g. 1.35 hours), multiply the decimal part by 60: 0.35 &times; 60 = 21 minutes &rarr; 1h 21m."),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Density",
        title="Worked Model 2: Calculating Steel Beam Density",
        question_html="A solid steel support beam has a mass of <b>2,340 kg</b> and a volume of <b>0.3 m&sup3;</b>. Calculate the density of the steel in <b>kg/m&sup3;</b>.",
        visual_html=V.formula_triangle_svg("Mass", "Density", "Volume", "Cover Density = M &divide; V", "#15803d", height_mm=44),
        steps=[
            "Look at the Density triangle and cover <b>Density</b>: <b>Density = Mass &divide; Volume</b>.",
            "Check units match the required output (<b>kg</b> and <b>m&sup3;</b> give <b>kg/m&sup3;</b>).",
            "Substitute and divide: <b>2,340 &divide; 0.3 = 7,800 kg/m&sup3;</b> (dividing by 0.3 makes the number larger).",
        ],
        answer_str="7,800 kg/m&sup3;",
        check_str="7,800 &times; 0.3 = 2,340 kg",
        tone="emerald",
        layout="side",
    )
    unit_tbl = (
        V.flow_boxes([
            ("Mass (M)", "2,340 kg", "sky"),
            ("Volume (V)", "0.3 m&sup3;", "purple"),
            ("Density = M &divide; V", "2,340 &divide; 0.3 = 7,800 kg/m&sup3;", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.visual_table(
            ["Compound Measure", "3 Rearrangements", "Standard Exam Units"],
            [
                ["Speed (S, D, T)", "S = D &divide; T &nbsp;|&nbsp; D = S &times; T &nbsp;|&nbsp; T = D &divide; S", ("mph, km/h, m/s", "hl-sky")],
                ["Density (D, M, V)", "D = M &divide; V &nbsp;|&nbsp; M = D &times; V &nbsp;|&nbsp; V = M &divide; D", ("g/cm&sup3;, kg/m&sup3;", "hl-emerald")],
                ["Rates of Pay (P, R, H)", "Pay = Rate &times; Hours &nbsp;|&nbsp; Rate = Pay &divide; Hours", ("&pound;/hr, overtime &times;1.5", "hl-purple")],
            ],
        )
        + "</div>"
    )
    p3 = _model_page(
        14, title, "Worked Model 2", "Density, Mass &amp; Rates of Pay",
        m2,
        extra_html=unit_tbl,
        tutor_html=K.tutor_tip("Subi", "The unit itself tells you the formula! <b>kg/m&sup3;</b> means kg &divide; m&sup3;, <b>miles/hour</b> means miles &divide; hours, and <b>&pound;/hour</b> means pay &divide; hours."),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 14: Perimeter of Composite 2D Shapes
# =============================================================================
def _topic_15(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        '<div style="display:grid;grid-template-columns:1.05fr 1fr;gap:3mm;align-items:center;">'
        + V.l_shape_svg("Outer Width (W)", "Outer Height (H)", "Top (w)", "Right (h)", "? = H - h", "? = W - w", height_mm=40)
        + '<div class="mv-steps">'
          '<div class="mv-step-item"><span class="mv-step-num">1</span><div><b>Find Missing Vertical Side:</b><br>Full Height &minus; Known Vertical Side (H &minus; h).</div></div>'
          '<div class="mv-step-item emerald"><span class="mv-step-num">2</span><div><b>Find Missing Horizontal Side:</b><br>Full Width &minus; Known Horizontal Side (W &minus; w).</div></div>'
          '<div class="mv-step-item amber"><span class="mv-step-num">3</span><div><b>Walk the Outside Rim:</b><br>Add all 6 outer edges; subtract any gates/doors at the end.</div></div>'
          '</div>'
        + "</div>"
    )
    p1 = _p1(
        15, title, kicker, photo_rel,
        caption="Topic 15 Applied Context: Measuring Outer Boundaries &amp; Fencing",
        concept_html=(
            "<p><strong>Perimeter</strong> is the total distance walked right around the <strong>outside boundary</strong> "
            "of a flat 2D shape. It is a single length measured in <strong>mm, cm, m, or km</strong> (never squared).</p>"
            "<p>Exam L-shapes always leave <strong>two outer sides unlabelled</strong>. You must calculate those "
            "missing lengths by subtracting parallel opposite edges before adding all sides together.</p>"
        ),
        bp_title="Missing Side Guide (L-Shapes)",
        bp_badge="Boundary Method",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "Perimeter vs Area: Perimeter is the <b>fence around the outside (m)</b>; Area is the <b>turf covering the inside (m&sup2;)</b>."),
    )

    m1 = V.worked_model_box(
        badge="Section A/B &bull; Core",
        title="Worked Model 1: Industrial Yard With Two Missing Sides",
        question_html="An L-shaped industrial yard has outer dimensions <b>18 m by 14 m</b>, with a top-left width of <b>7 m</b> and a lower-right vertical edge of <b>6 m</b>. Find the total perimeter.",
        visual_html=V.l_shape_svg("18 m", "14 m", "7 m", "6 m", "? = 8 m", "? = 11 m", height_mm=50),
        steps=[
            "Deduce the missing vertical step: <b>14 &minus; 6 = 8 m</b> (crimson).",
            "Deduce the missing horizontal step: <b>18 &minus; 7 = 11 m</b> (green).",
            "Verify opposite pairs match: <b>7 + 11 = 18 m</b> and <b>8 + 6 = 14 m</b>.",
            "Sum all 6 outer edges clockwise: <b>7 + 8 + 11 + 6 + 18 + 14 = 64 m</b>.",
        ],
        answer_str="64 m",
        check_str="2 &times; (18 + 14) = 64 m (outer rectangle match!)",
        tone="sky",
        layout="side",
    )
    pair_chk = (
        V.cheat_grid([
            ("Horizontal Edges Check", "Top edges: 7 m + 11 m = <b>18 m</b><br>Bottom edge = <b>18 m</b> (Matches!)", "sky"),
            ("Vertical Edges Check", "Right edges: 8 m + 6 m = <b>14 m</b><br>Left edge = <b>14 m</b> (Matches!)", "emerald"),
        ], cols=2)
        + '<div style="margin-top:2.4mm;">'
        + V.flow_boxes([
            ("Top + Step", "7 + 11 = 18 m", "sky"),
            ("Left + Steps", "14 + 8 + 6 = 28 m", "purple"),
            ("Bottom Edge", "+ 18 m", "amber"),
            ("Total Perimeter", "64 m", "emerald"),
        ])
        + "</div>"
    )
    p2 = _model_page(
        15, title, "Worked Model 1", "Finding Missing Sides",
        m1,
        extra_html=pair_chk,
        tutor_html=K.tutor_tip("Subi", "For any simple L-shape with one inner corner, the perimeter equals the full enclosing rectangle: 2 &times; (18 + 14) = 64 m. Use that as a fast reverse check!"),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Costing",
        title="Worked Model 2: Fencing an L-Shaped Patio Minus a Gate",
        question_html="An L-shaped patio measures <b>12 m by 9 m</b> overall, with a <b>4 m</b> top arm and <b>3 m</b> right edge. Fencing costs <b>&pound;18.50 per metre</b>, leaving a <b>2 m</b> gap for a gate. Find the total fencing cost.",
        visual_html=V.l_shape_svg("12 m", "9 m", "4 m", "3 m", "? = 6 m", "? = 8 m", height_mm=46),
        steps=[
            "Find missing sides: vertical = <b>9 &minus; 3 = 6 m</b>; horizontal = <b>12 &minus; 4 = 8 m</b>.",
            "Full perimeter: <b>4 + 6 + 8 + 3 + 12 + 9 = 42 m</b>.",
            "Subtract the 2 m gate opening: <b>42 &minus; 2 = 40 m</b> of fencing needed.",
            "Multiply by unit price: <b>40 &times; &pound;18.50 = &pound;740.00</b>.",
        ],
        answer_str="&pound;740.00",
        check_str="&pound;740.00 &divide; &pound;18.50 = 40 m; 40 + 2 = 42 m",
        tone="emerald",
        layout="side",
    )
    trap14 = (
        V.flow_boxes([
            ("Full Perimeter", "42 m", "sky"),
            ("Minus 2 m Gate", "42 &minus; 2 = 40 m", "amber"),
            ("&times; &pound;18.50/m", "&pound;740.00", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Common Perimeter Mistakes",
            "1. Only adding the 4 numbers printed on the diagram (12 + 9 + 4 + 3 = 28 m — misses two whole edges!).<br>2. Forgetting to subtract the 2 m gate gap before multiplying by &pound;18.50.",
            "Foolproof Edge-Ticking Habit",
            "Count how many sides the shape has first (an L-shape has <b>6 sides</b>). Lightly tick off all 6 measurements as you type them into your calculator.",
        )
        + "</div>"
    )
    p3 = _model_page(
        15, title, "Worked Model 2", "Gate Gaps &amp; Fencing Costs",
        m2,
        extra_html=trap14,
        tutor_html=K.tutor_tip("Subi", "Watch out if fencing is sold in fixed rolls (e.g. 10 m rolls): divide total metres by roll length and always round UP to whole rolls."),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 15: Circumference of Circles
# =============================================================================
def _topic_16(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;">'
        + V.circle_svg("d = 2 &times; r (Full width)", "r (Half)", semi=False, title="Full Circle: C = 3.142 &times; d", height_mm=42)
        + V.circle_svg("Flat base = d (MUST ADD!)", "r (Half)", semi=True, title="Semicircle Arc = (&pi; &times; d) &divide; 2", height_mm=42)
        + "</div>"
        + '<div style="margin-top:2.2mm;">'
        + V.flow_boxes([
            ("Given Radius (r)?", "Double it: d = 2 &times; r", "purple"),
            ("Full Circle Rim", "C = 3.142 &times; d", "sky"),
            ("Semicircle Perimeter", "(C &divide; 2) + d", "emerald"),
        ])
        + "</div>"
    )
    p1 = _p1(
        16, title, kicker, photo_rel,
        caption="Topic 16 Applied Context: Curved Edges, Edging &amp; Wheels",
        concept_html=(
            "<p><strong>Circumference</strong> is the perimeter of a circle &mdash; the distance around its curved outer rim. "
            "For every circle, dividing circumference by diameter gives <strong>pi (&pi; &asymp; 3.142)</strong>.</p>"
            "<p>Exam questions often give you the <strong>radius (r)</strong> instead of the <strong>diameter (d)</strong>. "
            "Always check which line is shown: radius goes half-way across; diameter goes right through the centre.</p>"
        ),
        bp_title="Circle &amp; Semicircle Circumference Guide (&pi; = 3.142)",
        bp_badge="C = &pi; &times; d",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "If an exam gives you the <b>circumference</b> and asks for the diameter, reverse the formula: <b>diameter = Circumference &divide; 3.142</b>."),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Full Circle",
        title="Worked Model 1: Outer Circumference of a Roundabout",
        question_html="A circular traffic roundabout has a <b>diameter of 24 metres</b>. Calculate its outer circumference to 2 decimal places. (Use &pi; = 3.142)",
        visual_html=V.circle_svg("d = 24 m", "r = 12 m", semi=False, title="Circular Roundabout", height_mm=46),
        steps=[
            "Check what you are given: the full width across the centre is the <b>diameter = 24 m</b>.",
            "Write the formula: <b>Circumference = &pi; &times; d = 3.142 &times; 24</b>.",
            "Multiply and round to 2 decimal places: <b>3.142 &times; 24 = 75.408 m &rarr; 75.41 m</b>.",
        ],
        answer_str="75.41 m",
        check_str="75.41 &divide; 3.142 = 24.00 m",
        tone="sky",
        layout="side",
    )
    extra15_1 = (
        V.flow_boxes([
            ("Given Radius (r)", "Double it: d = 2 &times; r", "purple"),
            ("Multiply by &pi;", "C = 3.142 &times; d", "sky"),
            ("If Semicircle", "(C &divide; 2) + d", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Radius vs Diameter Mix-Up",
            "Using r = 12 m directly in 3.142 &times; 12 = 37.70 m gives only half the true circumference! Or confusing &pi;d with &pi;r&sup2; (area).",
            "Memory Aid for Circumference",
            "<b>C = &pi; &times; d</b> (Circumference uses <b>d</b>iameter). Remember: &ldquo;Cherry Pies Delicious&rdquo; &rarr; <b>C = &pi; d</b>!",
        )
        + "</div>"
        + '<div style="margin-top:2mm;">'
        + V.cheat_grid([
            ("Quick Estimate (&pi; &asymp; 3)", "3 &times; 24 m = 72 m (close to 75.41 m!)", "sky"),
            ("Reverse Check", "Diameter = Circumference &divide; 3.142", "emerald"),
        ], cols=2)
        + "</div>"
    )
    p2 = _model_page(
        16, title, "Worked Model 1", "Full Circle Circumference",
        m1,
        extra_html=extra15_1,
        tutor_html=K.tutor_tip("Subi", "A quick mental check: &pi; is just over 3, so the circumference is always slightly more than 3 times the diameter (3 &times; 24 = 72 m, and 75.41 m is right!)."),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Semicircle",
        title="Worked Model 2: Semicircular Window Frame Perimeter",
        question_html="A semicircular window has a <b>radius of 1.4 m</b>. Calculate the total length of trim needed around both its curved top and flat bottom edge. (Use &pi; = 3.142)",
        visual_html=V.circle_svg("d = 2.8 m (flat edge)", "r = 1.4 m", semi=True, title="Semicircular Window", height_mm=48),
        steps=[
            "Double the radius to find the diameter: <b>d = 2 &times; 1.4 = 2.8 m</b>.",
            "Find the curved semicircular arc (half a full circle): <b>(3.142 &times; 2.8) &divide; 2 = 8.7976 &divide; 2 = 4.3988&nbsp;m (&asymp; 4.40&nbsp;m)</b>.",
            "Add the straight flat bottom edge (the diameter): <b>4.3988 + 2.8 = 7.1988&nbsp;m &rarr; 7.20&nbsp;m</b>.",
            "Round neatly to 2 decimal places and include units: <b>7.20&nbsp;m</b>.",
        ],
        answer_str="7.20&nbsp;m",
        check_str="4.40 + 2.80 = 7.20&nbsp;m",
        tone="emerald",
        layout="side",
    )
    trap15 = (
        V.flow_boxes([
            ("Radius &rarr; Diameter", "1.4 &times; 2 = 2.8&nbsp;m", "purple"),
            ("Curved Arc", "(3.142 &times; 2.8) &divide; 2 = 4.40&nbsp;m", "sky"),
            ("Add Flat Base", "4.40 + 2.80 = 7.20&nbsp;m", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "The Missing Flat Edge Trap",
            "Stopping after <b>(3.142 &times; 2.8) &divide; 2 = 4.40&nbsp;m</b> only measures the curved arch — it leaves the bottom of the window completely open!",
            "Curved Arc + Straight Diameter",
            "A semicircle perimeter is a closed loop: <b>Curved Arc (4.40&nbsp;m) + Flat Diameter (2.80&nbsp;m) = 7.20&nbsp;m</b>. (If given radius, double it first!)",
        )
        + "</div>"
    )
    p3 = _model_page(
        16, title, "Worked Model 2", "Semicircle Perimeter",
        m2,
        extra_html=trap15,
        tutor_html=K.tutor_tip("Subi", "Watch out for wheels rolling along a road: 1 full turn of a wheel travels a distance equal to 1 full circumference (&pi; &times; d)."),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 16: Area of Rectangles, Triangles & Parallelograms
# =============================================================================
def _topic_17(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        V.cheat_grid([
            ("Rectangle", "<b>Area = length &times; width</b><br>All four corners are 90&deg;.<br>Example: 9 m &times; 2.5 m = 22.5 m&sup2;", "sky"),
            ("Triangle", "<b>Area = (base &times; height) &divide; 2</b><br>Half of a matching rectangle.<br>Never forget &divide; 2!", "amber"),
            ("Parallelogram", "<b>Area = base &times; upright height</b><br>Do NOT divide by 2.<br>Ignore the sloping edge!", "emerald"),
        ], cols=3)
        + '<div style="margin-top:2.2mm;padding:2mm 3mm;border-radius:8px;background:#fef2f2;border:1.8px solid #f87171;font-size:10pt;font-weight:700;color:#7f1d1d;text-align:center;">'
          '&#9888; 90&deg; Upright Height Rule: Always multiply the base by the <strong>perpendicular (90&deg;) vertical height</strong> &mdash; NEVER use a slanted side!'
          '</div>'
        + '<div style="margin-top:2mm;">'
        + V.flow_boxes([
            ("1. Match Units", "All cm or all m", "purple"),
            ("2. Spot 90&deg; Height", "Ignore slant edge", "amber"),
            ("3. Apply Formula", "Square units (m&sup2;)", "emerald"),
        ], with_arrows=False)
        + '</div>'
    )
    p1 = _p1(
        17, title, kicker, photo_rel,
        caption="Topic 17 Applied Context: Painting Walls, Flooring &amp; Bays",
        concept_html=(
            "<p><strong>Area</strong> measures how much flat 2D surface sits inside a shape, recorded in "
            "<strong>square units</strong> (cm&sup2;, m&sup2;). Always convert lengths to identical units before multiplying.</p>"
            "<p>A triangle takes up <strong>exactly half</strong> the space of a rectangle or parallelogram with the same "
            "base and upright height &mdash; which is why only triangles divide by 2.</p>"
        ),
        bp_title="Core 2D Area Formulas &amp; The 90&deg; Height Rule",
        bp_badge="3 Formulas",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "When buying carpet tiles, paint tins, or turf rolls, divide total area by coverage per pack and always <b>round UP</b> to whole packs."),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Triangle",
        title="Worked Model 1: Triangular Warehouse Roof Gable",
        question_html="A triangular warehouse gable has a <b>base of 8.4 m</b>, a <b>vertical height of 3.5 m</b>, and a sloping edge of <b>5.5 m</b>. Calculate the area of the gable.",
        visual_html=V.triangle_parallelogram_svg("triangle", "base = 8.4 m", "h = 3.5 m", "slant = 5.5 m", height_mm=51),
        steps=[
            "Identify the 90&deg; upright height (<b>3.5 m</b>) and ignore the distractor slant side (<b>5.5 m</b>).",
            "Multiply base by perpendicular height: <b>8.4 &times; 3.5 = 29.4</b>.",
            "Divide by 2 for a triangle: <b>29.4 &divide; 2 = 14.7 m&sup2;</b>.",
            "Include square area units (m&sup2;) in your final line: <b>14.7 m&sup2;</b>.",
        ],
        answer_str="14.7 m&sup2;",
        check_str="(14.7 &times; 2) &divide; 8.4 = 3.5 m",
        tone="sky",
        layout="side",
    )
    extra16_1 = (
        V.flow_boxes([
            ("Base &times; 90&deg; Height", "8.4 &times; 3.5 = 29.4", "sky"),
            ("Halve for Triangle", "29.4 &divide; 2 = 14.7 m&sup2;", "emerald"),
            ("Slant Side (5.5 m)", "IGNORED!", "crimson"),
        ])
        + '<div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Two Classic Triangle Traps",
            "1. Multiplying by the sloping edge: (8.4 &times; 5.5) &divide; 2 = 23.1 m&sup2; (WRONG!).<br>2. Forgetting &divide; 2 and leaving 29.4 m&sup2;.",
            "Right Method Every Time",
            "Spot the little <b>90&deg; right-angle square</b> on the diagram: multiply base &times; upright height, then <b>&divide; 2</b> = <b>14.7 m&sup2;</b>.",
        )
        + "</div>"
    )
    p2 = _model_page(
        17, title, "Worked Model 1", "Triangle Area &amp; Slant Trap",
        m1,
        extra_html=extra16_1,
        tutor_html=K.tutor_tip("Subi", "Examiners love adding the sloping side length as a distractor. Cross it out lightly on the diagram as soon as you spot it!"),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Parallelogram",
        title="Worked Model 2: Parallelogram Tarmac Loading Bay",
        question_html="A delivery bay is shaped as a parallelogram with <b>base 6.2 m</b>, <b>upright height 4.0 m</b>, and <b>sloping side 4.8 m</b>. Calculate its tarmac area in m&sup2;.",
        visual_html=V.triangle_parallelogram_svg("parallelogram", "base = 6.2 m", "h = 4.0 m", "4.8 m", height_mm=42),
        steps=[
            "Ignore the sloping edge (<b>4.8 m</b>); use the 90&deg; perpendicular height (<b>4.0 m</b>).",
            "Apply Parallelogram Area = base &times; upright height (do NOT divide by 2).",
            "Multiply: <b>6.2 &times; 4.0 = 24.8 m&sup2;</b>.",
        ],
        answer_str="24.8 m&sup2;",
        check_str="24.8 &divide; 4.0 = 6.2 m",
        tone="emerald",
        layout="side",
    )
    unit_area = (
        V.cheat_grid([
            ("Mixed Units Trap", "<b>3 m by 50 cm:</b><br>Convert 50 cm &rarr; <b>0.5 m</b> first!<br>Area = 3 &times; 0.5 = <b>1.5 m&sup2;</b>", "amber"),
            ("Square Unit Conversion", "<b>1 m&sup2; = 100 cm &times; 100 cm</b><br>1 m&sup2; = <b>10,000 cm&sup2;</b><br>(NOT 100 cm&sup2;!)", "purple"),
        ], cols=2)
        + '<div style="margin-top:2mm;">'
        + V.visual_table(
            ["Shape", "Area Formula", "Example Result"],
            [
                ["Rectangle", "length &times; width", ("6.2 &times; 4.0 = 24.8 m&sup2;", "hl-sky")],
                ["Parallelogram", "base &times; upright height", ("6.2 &times; 4.0 = 24.8 m&sup2;", "hl-emerald")],
                ["Triangle", "(base &times; upright height) &divide; 2", ("(8.4 &times; 3.5) &divide; 2 = 14.7 m&sup2;", "hl-amber")],
            ],
        )
        + "</div>"
    )
    p3 = _model_page(
        17, title, "Worked Model 2", "Parallelogram Area &amp; Units",
        m2,
        extra_html=unit_area,
        tutor_html=K.tutor_tip("Subi", "Imagine slicing the left triangle off a parallelogram and sliding it to the right side &mdash; it forms an exact rectangle of base &times; upright height!"),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 17: Area of Trapeziums & Composite Shapes
# =============================================================================
def _topic_18(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        V.flow_boxes([
            ("Step 1: Add Parallel Sides", "a + b", "sky"),
            ("Step 2: Halve (Average)", "(a + b) &divide; 2", "purple"),
            ("Step 3: &times; Upright Height", "&times; h (at 90&deg;)", "amber"),
            ("Result: Trapezium Area", "((a + b) &divide; 2) &times; h", "emerald"),
        ])
        + '<div style="margin-top:2.4mm;">'
        + V.cheat_grid([
            ("Composite Method 1: Split &amp; Add", "Draw a dashed line to split an L-shape into <b>Shape A + Shape B</b>, find each area, then add.", "sky"),
            ("Composite Method 2: Full Box &minus; Cutout", "Find the <b>large outer rectangle</b> area, then <b>subtract</b> the missing corner cutout.", "emerald"),
        ], cols=2)
        + "</div>"
        + '<div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Internal Line Warning",
            "Do <b>not</b> include the dashed split line in perimeter questions — split lines are only for finding <b>area</b>.",
            "Verify Both Methods",
            "On tricky floorplans, use Split &amp; Add to solve, then Cutout to double-check!",
        )
        + "</div>"
    )
    p1 = _p1(
        18, title, kicker, photo_rel,
        caption="Topic 18 Applied Context: Irregular Plots, Bays &amp; Floorplans",
        concept_html=(
            "<p>A <strong>trapezium</strong> has one pair of parallel sides (labelled <em>a</em> and <em>b</em>) "
            "separated by a perpendicular height <em>h</em>. Averaging the two parallel sides turns it into an equivalent rectangle.</p>"
            "<p>For <strong>composite L-shapes</strong>, split the plan cleanly into non-overlapping rectangles or triangles "
            "(Shape A and Shape B), or subtract the corner cutout from the full outer rectangle.</p>"
        ),
        bp_title="Trapezium Formula &amp; Composite Splitting Guide",
        bp_badge="Shape Splitting",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "A trapezium does NOT have to look symmetrical &mdash; any 4-sided shape with one pair of parallel edges uses <b>((a + b) &divide; 2) &times; h</b>."),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Trapezium",
        title="Worked Model 1: Trapezium Car Park Space",
        question_html="A car park bay is shaped as a trapezium with parallel sides <b>a = 4.5 m</b> and <b>b = 6.5 m</b>, and a perpendicular width of <b>2.8 m</b>. Calculate the area of the bay.",
        visual_html=V.trapezium_svg("a = 4.5 m", "b = 6.5 m", "h = 2.8 m", height_mm=52),
        steps=[
            "Identify the two parallel edges (<b>a = 4.5 m</b> and <b>b = 6.5 m</b>) and the 90&deg; gap (<b>h = 2.8 m</b>).",
            "Add the two parallel sides together: <b>4.5 + 6.5 = 11.0 m</b>.",
            "Divide by 2 to find the average width: <b>11.0 &divide; 2 = 5.5 m</b>.",
            "Multiply by the 90&deg; perpendicular height: <b>5.5 &times; 2.8 = 15.4 m&sup2;</b>.",
        ],
        answer_str="15.4 m&sup2;",
        check_str="15.4 &divide; 2.8 = 5.5 m (midpoint of 4.5 and 6.5)",
        tone="amber",
        layout="side",
    )
    extra17_1 = (
        V.flow_boxes([
            ("a + b", "4.5 + 6.5 = 11.0 m", "sky"),
            ("&divide; 2", "11.0 &divide; 2 = 5.5 m", "purple"),
            ("&times; h", "5.5 &times; 2.8 = 15.4 m&sup2;", "emerald"),
        ])
        + '<div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Calculator Order Trap (BIDMAS)",
            "Typing <b>4.5 + 6.5 &divide; 2 &times; 2.8</b> without brackets divides only 6.5 by 2, giving 13.6 m&sup2; (WRONG!).",
            "Always Press = After Adding",
            "Type <b>4.5 + 6.5 =</b> (gives 11.0), then <b>&divide; 2 =</b> (gives 5.5), then <b>&times; 2.8 = 15.4 m&sup2;</b>.",
        )
        + "</div>"
    )
    p2 = _model_page(
        18, title, "Worked Model 1", "Trapezium Area",
        m1,
        extra_html=extra17_1,
        tutor_html=K.tutor_tip("Subi", "Wait until you have added (a + b) BEFORE dividing by 2! On a calculator, always press equals after 4.5 + 6.5 before pressing &divide; 2."),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Composite",
        title="Worked Model 2: Composite L-Shape Floor (Shape A + Shape B)",
        question_html="An L-shaped workshop floor is <b>7 m by 7 m</b> overall, with a left column <b>4 m wide</b> and a lower-right wing <b>2 m high</b>. Split the plan into Shape A and Shape B to find total floor area.",
        visual_html=V.l_shape_svg("7 m", "7 m", "4 m", "2 m", "5 m", "3 m", split_mode=True, height_mm=48),
        steps=[
            "Draw a vertical dashed split line to form <b>Shape A</b> (left) and <b>Shape B</b> (right).",
            "Area of Shape A = <b>7 m &times; 4 m = 28 m&sup2;</b>.",
            "Find Shape B width (<b>7 &minus; 4 = 3 m</b>), then Area of Shape B = <b>3 m &times; 2 m = 6 m&sup2;</b>.",
            "Add both parts together: <b>28 + 6 = 34 m&sup2;</b>.",
        ],
        answer_str="34 m&sup2;",
        check_str="Cutout check: (7 &times; 7) &minus; (3 &times; 5) = 49 &minus; 15 = 34 m&sup2;",
        tone="emerald",
        layout="side",
    )
    trap17 = (
        V.flow_boxes([
            ("Shape A", "7 &times; 4 = 28 m&sup2;", "sky"),
            ("Shape B", "3 &times; 2 = 6 m&sup2;", "purple"),
            ("Total Area", "28 + 6 = 34 m&sup2;", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Shape B Width Trap",
            "Using the full bottom length (7 m &times; 2 m = 14 m&sup2;) for Shape B double-counts the bottom-left corner inside Shape A!",
            "Use Only the Uncounted Section",
            "Shape A already covers 4 m of the 7 m width, so Shape B is only <b>7 &minus; 4 = 3 m</b> wide: <b>3 &times; 2 = 6 m&sup2;</b>.",
        )
        + "</div>"
    )
    p3 = _model_page(
        18, title, "Worked Model 2", "Composite L-Shape Splitting",
        m2,
        extra_html=trap17,
        tutor_html=K.tutor_tip("Subi", "Using the Cutout Method (49 &minus; 15 = 34 m&sup2;) takes 10 seconds and confirms your Shape A + Shape B total is 100% accurate."),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 18: Area of Circles & Semicircles
# =============================================================================
def _topic_19(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;">'
        + V.circle_svg("d = 2 &times; r (halve first!)", "r (r &times; r)", semi=False, title="Circle Area = 3.142 &times; r&sup2;", height_mm=42)
        + V.circle_svg("d (halve to r)", "r = d &divide; 2", semi=True, title="Semicircle Area = (3.142 &times; r&sup2;) &divide; 2", height_mm=42)
        + "</div>"
        + '<div style="margin-top:2.2mm;">'
        + V.flow_boxes([
            ("1. Halve d", "r = d &divide; 2", "sky"),
            ("2. Square r", "r&sup2; = r &times; r", "purple"),
            ("3. &times; 3.142", "Full Circle Area", "amber"),
            ("4. &divide; 2 (if semi)", "Semicircle Area", "emerald"),
        ])
        + "</div>"
    )
    p1 = _p1(
        19, title, kicker, photo_rel,
        caption="Topic 19 Applied Context: Patios, Circular Lawns &amp; Pizzas",
        concept_html=(
            "<p>The area of a circle uses the <strong>radius (r)</strong> &mdash; the distance from the centre to the edge &mdash; "
            "using the formula <strong>Area = &pi; &times; r&sup2;</strong> (with &pi; = 3.142).</p>"
            "<p>Two rules prevent lost marks: first, if given the <strong>diameter (d)</strong>, always halve it "
            "(<strong>r = d &divide; 2</strong>); second, <strong>r&sup2; means r &times; r</strong>, never r &times; 2!</p>"
        ),
        bp_title="Circle &amp; Semicircle Area Guide (&pi; = 3.142)",
        bp_badge="Area = &pi; r&sup2;",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "For shaded ring or cutout problems (e.g. a circular pond inside a rectangular lawn), calculate <b>Outer Area &minus; Inner Circle Area</b>."),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Full Circle",
        title="Worked Model 1: Circular Patio Paving Area",
        question_html="A circular garden patio has a <b>diameter of 7.2 metres</b>. Calculate its total paved surface area to 2 decimal places. (Use &pi; = 3.142)",
        visual_html=V.circle_svg("d = 7.2 m", "r = 3.6 m", semi=False, title="Circular Patio", height_mm=49),
        steps=[
            "Halve the diameter to find the radius: <b>r = 7.2 &divide; 2 = 3.6 m</b>.",
            "Square the radius (r &times; r): <b>3.6&sup2; = 3.6 &times; 3.6 = 12.96</b>.",
            "Multiply by &pi; = 3.142: <b>3.142 &times; 12.96 = 40.72032 m&sup2;</b>.",
            "Round neatly to 2 decimal places: <b>40.72 m&sup2;</b>.",
        ],
        answer_str="40.72 m&sup2;",
        check_str="40.72 &divide; 3.142 &asymp; 12.96 = 3.6 &times; 3.6",
        tone="sky",
        layout="side",
    )
    extra18_1 = (
        V.flow_boxes([
            ("Halve Diameter", "7.2 &divide; 2 = 3.6 m", "sky"),
            ("Square Radius", "3.6 &times; 3.6 = 12.96", "purple"),
            ("Multiply by &pi;", "40.72 m&sup2;", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "The r &times; 2 &amp; Diameter Traps",
            "1. Calculating 3.6 &times; 2 = 7.2 instead of 3.6 &times; 3.6 = 12.96.<br>2. Using d = 7.2 directly (3.142 &times; 7.2&sup2; = 162.88 m&sup2; — four times too big!).",
            "Halve First, Then r &times; r",
            "Step 1: Diameter 7.2 &divide; 2 = <b>3.6 m</b>.<br>Step 2: Square it: <b>3.6 &times; 3.6 = 12.96</b>.<br>Step 3: <b>3.142 &times; 12.96 = 40.72 m&sup2;</b>.",
        )
        + "</div>"
    )
    p2 = _model_page(
        19, title, "Worked Model 1", "Full Circle Area",
        m1,
        extra_html=extra18_1,
        tutor_html=K.tutor_tip("Subi", "Mental check for circle area: a circle fills roughly three-quarters of the square around it (7.2 &times; 7.2 = 51.84; 3/4 of 52 &asymp; 39 m&sup2;, matching 40.72 m&sup2;!)."),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Semicircle + Packs",
        title="Worked Model 2: Semicircular Garden Lawn &amp; Seed Packs",
        question_html="A semicircular garden lawn has a <b>diameter of 8 m</b>. Calculate its area to 2 decimal places (&pi; = 3.142). Grass seed costs <b>&pound;6.50 per pack</b>, and each pack covers <b>10 m&sup2;</b>. How many packs are needed?",
        visual_html=V.circle_svg("d = 8 m", "r = 4 m", semi=True, title="Semicircular Lawn", height_mm=42),
        steps=[
            "Halve diameter to get radius: <b>r = 8 &divide; 2 = 4 m</b>.",
            "Full circle area = <b>3.142 &times; 4&sup2; = 3.142 &times; 16 = 50.272 m&sup2;</b>.",
            "Halve for the semicircle: <b>50.272 &divide; 2 = 25.136 m&sup2; &rarr; 25.14 m&sup2;</b>.",
            "Seed packs needed: <b>25.14 &divide; 10 = 2.514</b> &rarr; round UP to <b>3 whole packs</b> (cost: 3 &times; &pound;6.50 = <b>&pound;19.50</b>).",
        ],
        answer_str="25.14 m&sup2; &bull; 3 seed packs (&pound;19.50)",
        check_str="25.136 &times; 2 = 50.272; 3 packs cover 30 m&sup2; (&gt; 25.14 m&sup2;)",
        tone="emerald",
        layout="side",
    )
    flow18 = V.flow_boxes([
        ("Radius r", "8 &divide; 2 = 4 m", "sky"),
        ("Square r&sup2;", "4 &times; 4 = 16", "purple"),
        ("Full Circle", "3.142 &times; 16 = 50.27 m&sup2;", "amber"),
        ("Semicircle (&divide; 2)", "25.14 m&sup2; &rarr; 3 packs", "emerald"),
    ])
    p3 = _model_page(
        19, title, "Worked Model 2", "Semicircle Area &amp; Coverage",
        m2,
        extra_html=flow18,
        tutor_html=K.tutor_tip("Subi", "For a semicircle <b>area</b>, simply divide the full circle area by 2. Do NOT add the diameter &mdash; you only add the diameter for <em>perimeter</em>!"),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 19: Surface Area of 3D Prisms & Cylinders
# =============================================================================
def _topic_20(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        V.cheat_grid([
            ("Cuboid Net (6 Faces)", "<b>Total = 2(lw + lh + wh)</b><br>Top &amp; Bottom: 2 &times; (l &times; w)<br>Front &amp; Back: 2 &times; (l &times; h)<br>Left &amp; Right: 2 &times; (w &times; h)", "sky"),
            ("Cylinder Net (3 Faces)", "<b>Total = 2&pi;r&sup2; + &pi;dh</b><br>2 Circular Ends: 2 &times; 3.142 &times; r&sup2;<br>Curved Rectangle: 3.142 &times; d &times; h<br>(Width of rectangle = circumference!)", "emerald"),
            ("Open-Top Check", "<b>Read the wording carefully!</b><br>Open-topped box or tank?<br>Omit the top rectangle (lw) or top circle (&pi;r&sup2;).", "crimson"),
        ], cols=3)
        + '<div style="margin-top:2.2mm;">'
        + V.flow_boxes([
            ("2 Circular Ends", "2 &times; 3.142 &times; r&sup2;", "sky"),
            ("Curved Wall (+)", "3.142 &times; d &times; h", "purple"),
            ("Cylinder TSA (Add Both)", "2&pi;r&sup2; + &pi;dh (m&sup2;)", "emerald"),
        ], with_arrows=False)
        + "</div>"
    )
    p1 = _p1(
        20, title, kicker, photo_rel,
        caption="Topic 20 Applied Context: Painting Tanks, Wrapping Crates &amp; Nets",
        concept_html=(
            "<p><strong>Total Surface Area</strong> is the combined area of every <strong>outside face</strong> on a 3D object "
            "&mdash; think of the exact amount of paint or wrapping paper needed to coat the exterior in <strong>m&sup2; or cm&sup2;</strong>.</p>"
            "<p>Unfolding a solid into a flat <strong>2D net</strong> ensures you never miss a face. A cylinder net has "
            "<strong>two circles</strong> plus <strong>one curved rectangle</strong> whose width equals the circle&rsquo;s circumference (&pi; &times; d).</p>"
        ),
        bp_title="3D Net Breakdown &amp; Surface Area Formulas",
        bp_badge="2D Nets",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "Think of a soup tin label: when you peel it off flat, it is a <b>rectangle</b> with width = circumference (&pi; &times; d) and height = h!"),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Cylinder",
        title="Worked Model 1: Closed Cylindrical Water Tank",
        question_html="A closed cylindrical water storage tank has <b>radius 1.5 m</b> and <b>height 4 m</b>. Calculate the total external surface area to paint. (Use &pi; = 3.142)",
        visual_html=V.solid_svg("cylinder", {"r": "r = 1.5 m", "h": "h = 4 m", "sub": "Closed Tank (d = 3 m)"}, height_mm=43),
        steps=[
            "Area of two circular ends: <b>2 &times; 3.142 &times; 1.5&sup2; = 2 &times; 3.142 &times; 2.25 = 14.139 m&sup2; (&asymp; 14.14 m&sup2;)</b>.",
            "Find diameter for the curved wall: <b>d = 2 &times; 1.5 = 3 m</b>.",
            "Curved wall rectangle (&pi; &times; d &times; h): <b>3.142 &times; 3 &times; 4 = 37.704 m&sup2; (&asymp; 37.70 m&sup2;)</b>.",
            "Add all 3 faces together: <b>14.139 + 37.704 = 51.843 m&sup2; &rarr; 51.84 m&sup2;</b>.",
        ],
        answer_str="51.84 m&sup2;",
        check_str="14.14 + 37.70 = 51.84 m&sup2;",
        tone="sky",
        layout="side",
    )
    cyl_tbl = (
        V.flow_boxes([
            ("2 Ends (2&pi;r&sup2;)", "14.14 m&sup2;", "sky"),
            ("Curved Side (&pi;dh)", "37.70 m&sup2;", "purple"),
            ("Total Surface Area", "51.84 m&sup2;", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.visual_table(
            ["Cylinder Net Part", "Formula", "Calculation", "Face Area"],
            [
                ["Top + Bottom Circles (2)", "2 &times; &pi; &times; r&sup2;", "2 &times; 3.142 &times; 2.25", ("14.14 m&sup2;", "hl-sky")],
                ["Curved Side Rectangle (1)", "&pi; &times; d &times; h", "3.142 &times; 3 &times; 4", ("37.70 m&sup2;", "hl-emerald")],
            ],
            footer_row=["Total Exterior Surface Area", "2&pi;r&sup2; + &pi;dh", "14.14 + 37.70", ("51.84 m&sup2;", "hl-amber")],
        )
        + "</div>"
    )
    p2 = _model_page(
        20, title, "Worked Model 1", "Closed Cylinder Surface Area",
        m1,
        extra_html=cyl_tbl,
        tutor_html=K.tutor_tip("Subi", "If the exam states the water tank is <b>open at the top</b>, use only 1 circle (&pi;r&sup2; = 7.07 m&sup2;) instead of 2 circles!"),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Cuboid",
        title="Worked Model 2: Shipping Crate (Closed vs Open-Top)",
        question_html="A wooden shipping crate measures <b>length 5 m</b>, <b>width 4 m</b>, and <b>height 3 m</b>. Calculate the total surface area of a <b>closed crate</b>, then compare with an <b>open-top</b> crate.",
        visual_html=V.solid_svg("cuboid", {"l": "l = 5 m", "w": "w = 4 m", "h": "h = 3 m"}, height_mm=43),
        steps=[
            "Calculate one of each unique face: Top/Base (<b>5 &times; 4 = 20 m&sup2;</b>), Front/Back (<b>5 &times; 3 = 15 m&sup2;</b>), Side (<b>4 &times; 3 = 12 m&sup2;</b>).",
            "Add the three pairs and double for all 6 faces: <b>2 &times; (20 + 15 + 12) = 2 &times; 47 = 94 m&sup2;</b>.",
            "For an <b>open-top</b> crate, subtract the single top lid (20 m&sup2;): <b>94 &minus; 20 = 74 m&sup2;</b>.",
        ],
        answer_str="Closed: 94 m&sup2; (Open-top: 74 m&sup2;)",
        check_str="30 (F/B) + 24 (L/R) + 40 (T/B) = 94 m&sup2;",
        tone="emerald",
        layout="side",
    )
    extra19_2 = (
        V.visual_table(
            ["Crate Faces", "Dimensions", "Closed Area", "Open-Top Area"],
            [
                ["Top &amp; Base", "5 m &times; 4 m", "2 &times; 20 = 40 m&sup2;", ("1 &times; 20 = 20 m&sup2;", "hl-amber")],
                ["Front &amp; Back", "5 m &times; 3 m", "2 &times; 15 = 30 m&sup2;", "30 m&sup2;"],
                ["Left &amp; Right", "4 m &times; 3 m", "2 &times; 12 = 24 m&sup2;", "24 m&sup2;"],
            ],
            footer_row=["Total Surface Area", "Sum of faces", ("94 m&sup2;", "hl-emerald"), ("74 m&sup2;", "hl-sky")],
        )
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Surface Area vs Volume Confusion",
            "Multiplying 5 &times; 4 &times; 3 = 60 m&sup3; finds the <b>Volume</b> inside the crate, NOT the outside Surface Area!",
            "Check the Units &amp; Meaning",
            "Painting/varnishing/wrapping = <b>Surface Area (m&sup2;)</b> &rarr; <b>94 m&sup2;</b>. Filling with liquid/boxes = <b>Volume (m&sup3;)</b> &rarr; 60 m&sup3;.",
        )
        + "</div>"
    )
    p3 = _model_page(
        20, title, "Worked Model 2", "Cuboid Surface Area",
        m2,
        extra_html=extra19_2,
        tutor_html=K.tutor_tip("Subi", "Use the quick pairing trick for cuboids: multiply every pair of numbers (5&times;4, 5&times;3, 4&times;3), add them up, then double!"),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 20: Volume of Cuboids, Prisms & Cylinders
# =============================================================================
def _topic_21(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        V.cheat_grid([
            ("Cuboid Volume", "<b>V = l &times; w &times; h</b><br>Front area (l &times; w) &times; depth (h)<br>Measured in cm&sup3; or m&sup3;", "sky"),
            ("Triangular Prism", "<b>V = (&frac12; &times; b &times; h) &times; length</b><br>Find triangle end area first,<br>then &times; 3D prism length.", "amber"),
            ("Cylinder Volume", "<b>V = &pi; &times; r&sup2; &times; h</b><br>Circle area (3.142 &times; r&sup2;)<br>multiplied by height h.", "emerald"),
        ], cols=3)
        + '<div style="margin-top:2.2mm;">'
        + V.flow_boxes([
            ("1 cm&sup3;", "1 ml", "sky"),
            ("1,000 cm&sup3;", "1 litre", "purple"),
            ("1 m&sup3;", "1,000 litres", "emerald"),
        ], with_arrows=False)
        + "</div>"
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Length Units Must Match First",
            "Never multiply metres by centimetres directly (e.g. 2 m &times; 50 cm = 100 is WRONG!).",
            "Cross-Section &times; Depth",
            "Convert all dimensions to the same unit first, find front face area, then &times; 3D depth.",
        )
        + "</div>"
    )
    p1 = _p1(
        21, title, kicker, photo_rel,
        caption="Topic 21 Applied Context: Pools, Storage Drums &amp; Capacity",
        concept_html=(
            "<p><strong>Volume</strong> measures the 3D space or capacity inside an object in <strong>cubic units</strong> "
            "(cm&sup3;, m&sup3;) or <strong>litres</strong>. Remember: r&sup3; means r &times; r &times; r, and r&sup2; means r &times; r.</p>"
            "<p>Every uniform prism &mdash; cuboid, triangular prism, or cylinder &mdash; uses one master rule: "
            "<strong>Volume = Cross-Sectional Area &times; Depth (or Height)</strong>.</p>"
        ),
        bp_title="Master Volume Formula (Cross-Section &times; Depth) &amp; Litres",
        bp_badge="3D Capacity",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "Watch out for flow-rate follow-up questions: divide total litres by the pump speed (litres/minute) to find filling time!"),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Capacity",
        title="Worked Model 1: Swimming Pool Volume in Litres",
        question_html="A rectangular swimming pool is <b>25 m long</b>, <b>10 m wide</b>, and has an average <b>depth of 1.8 m</b>. Calculate how many <b>litres</b> of water it holds. (1 m&sup3; = 1,000 litres)",
        visual_html=V.solid_svg("cuboid", {"l": "l = 25 m", "w": "w = 10 m", "h": "h = 1.8 m"}, height_mm=49),
        steps=[
            "Find the water surface area: <b>25 &times; 10 = 250 m&sup2;</b>.",
            "Multiply by depth to get volume in m&sup3;: <b>250 &times; 1.8 = 450 m&sup3;</b>.",
            "Convert cubic metres to litres (&times; 1,000): <b>450 &times; 1,000 = 450,000 litres</b>.",
        ],
        answer_str="450 m&sup3; = 450,000 litres",
        check_str="450,000 &divide; 1,000 = 450 m&sup3;; 450 &divide; 250 = 1.8 m",
        tone="sky",
        layout="side",
    )
    extra20_1 = (
        V.flow_boxes([
            ("Top Area", "25 &times; 10 = 250 m&sup2;", "sky"),
            ("&times; Depth", "250 &times; 1.8 = 450 m&sup3;", "amber"),
            ("m&sup3; &rarr; Litres", "450 &times; 1,000 = 450,000 L", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Capacity Conversion Trap",
            "Multiplying 450 m&sup3; &times; 100 = 45,000 L (WRONG!), or mixing cm and m in the same formula without converting first.",
            "Cubic Metre Rule",
            "1 m = 100 cm, so 1 m&sup3; = 100 &times; 100 &times; 100 = 1,000,000 cm&sup3; = <b>1,000 litres</b>. Always multiply m&sup3; by <b>1,000</b>.",
        )
        + "</div>"
    )
    p2 = _model_page(
        21, title, "Worked Model 1", "Cuboid Pool &amp; Litres",
        m1,
        extra_html=extra20_1,
        tutor_html=K.tutor_tip("Subi", "A cubic metre (1 m &times; 1 m &times; 1 m) is huge &mdash; it holds 1,000 one-litre milk cartons! Never multiply m&sup3; by 100."),
    )

    m2 = V.worked_model_box(
        badge="Section B &bull; Cylinder",
        title="Worked Model 2: Cylindrical Tank Volume &amp; Litres",
        question_html="A large cylindrical industrial tank has <b>radius 1.5 m</b> and <b>height 4 m</b>. Calculate its volume in <b>m&sup3;</b> (to 2 d.p.) and its capacity in <b>litres</b>. (Use &pi; = 3.142)",
        visual_html=V.solid_svg("cylinder", {"r": "r = 1.5 m", "h": "h = 4 m", "sub": "Cylindrical Industrial Tank"}, height_mm=43),
        steps=[
            "Square the radius first: <b>1.5&sup2; = 1.5 &times; 1.5 = 2.25</b>.",
            "Find circular cross-section area: <b>3.142 &times; 2.25 = 7.0695 m&sup2;</b>.",
            "Multiply by cylinder height: <b>7.0695 &times; 4 = 28.278 m&sup3; &asymp; 28.28 m&sup3;</b>.",
            "Convert to litres (&times; 1,000): <b>28.28 &times; 1,000 = 28,280 litres</b>.",
        ],
        answer_str="28.28 m&sup3; (28,280 litres)",
        check_str="28.28 &divide; 4 = 7.07 m&sup2;; 7.07 &divide; 2.25 &asymp; 3.142",
        tone="emerald",
        layout="side",
    )
    extra20_2 = (
        V.flow_boxes([
            ("Square r", "1.5 &times; 1.5 = 2.25", "purple"),
            ("Circle Base", "3.142 &times; 2.25 = 7.07 m&sup2;", "sky"),
            ("&times; Height 4 m", "28.28 m&sup3;", "amber"),
            ("&times; 1,000", "28,280 litres", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Radius Squared &amp; Capacity Traps",
            "1. Computing 3.142 &times; 2 &times; 1.5 &times; 4 = 37.70 (that is curved surface area, NOT volume!).<br>2. Dividing by 1,000 instead of multiplying when converting m&sup3; &rarr; litres.",
            "Volume = &pi; &times; r &times; r &times; h",
            "Always write <b>r &times; r</b> explicitly (1.5 &times; 1.5 = 2.25), multiply by 3.142 &times; 4 = <b>28.28 m&sup3;</b>, then &times; 1,000 = <b>28,280 litres</b>.",
        )
        + "</div>"
    )
    p3 = _model_page(
        21, title, "Worked Model 2", "Cylinder Volume &amp; Capacity",
        m2,
        extra_html=extra20_2,
        tutor_html=K.tutor_tip("Subi", "If a tank is only <b>filled to 80%</b> or <b>3/4 full</b>, find the full volume first, then multiply by 0.8 or 0.75 at the end."),
    )
    return [p1, p2, p3]


# =============================================================================
# Topic 22: Scale Drawings, Maps & Scale Diagrams
# =============================================================================
def _topic_22(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    bp_html = (
        V.flow_boxes([
            ("Plan &rarr; Real", "Measure &times; Scale Factor", "sky"),
            ("Convert cm &rarr; m", "&divide; 100", "purple"),
            ("Convert m &rarr; km", "&divide; 1,000", "emerald"),
        ])
        + '<div style="margin-top:1.6mm;">'
        + V.flow_boxes([
            ("Reverse (Real &rarr; Plan)", "Real (cm) &divide; Scale Factor", "amber"),
        ], with_arrows=False)
        + '</div>'
        + '<div style="margin-top:2.4mm;">'
        + V.cheat_grid([
            ("Rule 1: Same Units", "A ratio like <b>1 : 50</b> means 1 cm on paper equals <b>50 cm</b> (0.5 m) in real life.", "sky"),
            ("Rule 2: Scale Up to Real", "To go from drawing to real life, <b>multiply</b> by the scale number, then change cm to m or km.", "amber"),
            ("Rule 3: Scale Down to Draw", "To draw a scale diagram, change real metres to cm first (&times; 100), then <b>divide</b> by the scale.", "emerald"),
        ], cols=3)
        + "</div>"
        + '<div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Scale Area Trap",
            "Never multiply a plan&rsquo;s <b>area</b> directly by the scale factor (e.g. cm&sup2; &times; 50 is WRONG!).",
            "Convert Sides Before Area",
            "Multiply both <b>length</b> and <b>width</b> by the scale factor first, convert to metres, then multiply!",
        )
        + "</div>"
    )
    p1 = _p1(
        22, title, kicker, photo_rel,
        caption="Topic 22 Applied Context: Maps, Room Plans &amp; Scale Diagrams",
        concept_html=(
            "<p><strong>Scale ratios</strong> such as <strong>1 : 50</strong> or <strong>1 : 25,000</strong> show how much smaller a drawing is than real life: "
            "1 cm on paper stands for 50 cm or 25,000 cm in real life.</p>"
            "<p>For room or garden areas, always convert both <strong>length</strong> and <strong>width</strong> into real metres "
            "<em>before</em> multiplying to find area. To draw on a squared grid, divide real centimetres by the scale factor.</p>"
        ),
        bp_title="Scale Ratio Chain &amp; 3 Golden Scale Rules",
        bp_badge="Scale Diagrams",
        bp_tone="sky",
        bp_body=bp_html,
        g_rule=g_rule,
        w_rule=w_rule,
        extra_tip=K.tutor_tip("Subi", "Quick scale check: on a <b>1 : 100</b> plan, 1 cm = 1 m. On a <b>1 : 50</b> plan, 2 cm = 1 m. On a <b>1 : 200</b> plan, 1 cm = 2 m."),
    )

    m1 = V.worked_model_box(
        badge="Section B &bull; Map Scale",
        title="Worked Model 1: Converting 1 : 25,000 Map Distance to km",
        question_html="An Ordnance Survey map has a scale of <b>1 : 25,000</b>. Two villages are <b>6.4 cm</b> apart on the map. Calculate the real straight-line distance in <b>kilometres</b>.",
        visual_html=V.flow_boxes([
            ("Map Distance", "6.4 cm", "navy"),
            ("Multiply by 25,000", "160,000 cm", "sky"),
            ("Convert cm &rarr; m", "160,000 &divide; 100 = 1,600 m", "amber"),
            ("Convert m &rarr; km", "1,600 &divide; 1,000 = 1.6 km", "emerald"),
        ]),
        steps=[
            "Multiply the map measurement by the scale factor: <b>6.4 &times; 25,000 = 160,000 cm</b>.",
            "Convert centimetres to metres (&divide; 100): <b>160,000 &divide; 100 = 1,600 m</b>.",
            "Convert metres to kilometres (&divide; 1,000): <b>1,600 &divide; 1,000 = 1.6 km</b>.",
        ],
        answer_str="1.6 km",
        check_str="1.6 km = 160,000 cm; 160,000 &divide; 25,000 = 6.4 cm",
        tone="sky",
        layout="stack",
    )
    scale_tbl = V.visual_table(
        ["Common Scale", "1 cm on Paper Represents", "Typical Exam Context"],
        [
            ["1 : 50", ("50 cm = 0.5 m", "hl-sky"), "Kitchen / furniture room plan"],
            ["1 : 100", ("100 cm = 1 m", "hl-emerald"), "Garden patio or house plan"],
            ["1 : 25,000", ("25,000 cm = 250 m = 0.25 km", "hl-amber"), "Walking &amp; local village map"],
            ["1 : 50,000", ("50,000 cm = 500 m = 0.5 km", "hl-purple"), "Regional driving / cycling map"],
        ],
    )
    p2 = _model_page(
        22, title, "Worked Model 1", "Map Scale &amp; Unit Chains",
        m1,
        extra_html=scale_tbl,
        tutor_html=K.tutor_tip("Subi", "Shortcut for 1 : 25,000: every 4 cm on the map equals 1 km in real life! Here 6.4 &divide; 4 = 1.6 km."),
    )

    plan_svg = V.svg_wrap(
        '<svg viewBox="0 0 260 155" style="width:100%;height:44mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="14" y="10" width="232" height="135" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<g stroke="#e2e8f0" stroke-width="0.9">'
        + "".join(f'<line x1="{30+i*22}" y1="22" x2="{30+i*22}" y2="128"/>' for i in range(10))
        + "".join(f'<line x1="30" y1="{22+j*21}" x2="228" y2="{22+j*21}"/>' for j in range(6))
        + '</g>'
        '<rect x="52" y="43" width="154" height="63" fill="#dcfce7" fill-opacity="0.7" stroke="#15803d" stroke-width="2.5"/>'
        '<text x="129" y="72" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0f172a">7 cm &times; 3 cm</text>'
        '<text x="129" y="88" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="700" fill="#15803d">(Real: 14 m &times; 6 m)</text>'
        '<text x="129" y="140" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#0369a1">Scale 1 : 200 (1 cm = 2 m)</text>'
        '</svg>'
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; Scale Diagram",
        title="Worked Model 2: Drawing a Room on a 1 : 200 Scale Plan",
        question_html="A community hall measures <b>14 m long by 6 m wide</b>. Work out its length and width on a <b>1 : 200</b> scale drawing, then find its real floor area.",
        visual_html=plan_svg,
        steps=[
            "Convert real metres to centimetres: 14 m = <b>1,400 cm</b>; 6 m = <b>600 cm</b>.",
            "Divide by scale factor 200: Plan length = 1,400 &divide; 200 = <b>7 cm</b>; Plan width = 600 &divide; 200 = <b>3 cm</b>.",
            "Real floor area (use real metres!): <b>14 m &times; 6 m = 84 m&sup2;</b>.",
        ],
        answer_str="Plan size = 7 cm &times; 3 cm &nbsp;|&nbsp; Real area = 84 m&sup2;",
        check_str="7 &times; 3 = 21 cm&sup2; on paper, NOT 84 m&sup2;; always convert sides first",
        tone="emerald",
        layout="side",
    )
    extra21_2 = (
        V.flow_boxes([
            ("Real Length", "14 m = 1,400 cm", "sky"),
            ("Divide by 200", "1,400 &divide; 200 = 7 cm", "amber"),
            ("Draw on Grid", "7 cm &times; 3 cm box", "emerald"),
        ])
        + '<div style="margin-top:2mm;">'
        + V.trap_pair(
            "Forgetting to Convert Metres to Centimetres",
            "Doing 14 &divide; 200 = <b>0.07</b> gives metres, not cm. Always convert metres to cm (&times; 100) before dividing!",
            "Scale Diagram &amp; Area Rules",
            "<b>Drawing:</b> Real (m) &times; 100 &divide; scale = cm on grid.<br><b>Area:</b> Scale length &amp; width into real metres FIRST, then multiply.",
        )
        + "</div>"
    )
    p3 = _model_page(
        22, title, "Worked Model 2", "Creating a Scale Diagram",
        m2,
        extra_html=extra21_2,
        tutor_html=K.tutor_tip("Subi", "Always label your scale diagram with the scale (e.g. <b>1 : 200</b>) or grid key (e.g. <b>1 square = 2 m</b>) so the marker can see how you drew it."),
    )
    return [p1, p2, p3]


_BUILDERS = {
    13: _topic_13,
    14: _topic_14,
    15: _topic_15,
    16: _topic_16,
    17: _topic_17,
    18: _topic_18,
    19: _topic_19,
    20: _topic_20,
    21: _topic_21,
    22: _topic_22,
}


def build_strand2_topic_pages(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    g_rule: str,
    w_rule: str,
) -> list[tuple[str, str]]:
    """Return bespoke website-style visual maths pages (before Practice Drills) for Topic 12..21."""
    if t_num not in _BUILDERS:
        raise ValueError(f"maths_l2_strand2 only supports Topics 12..21, got {t_num!r}")
    return _BUILDERS[t_num](title, kicker, photo_rel, g_rule, w_rule)
