# -*- coding: utf-8 -*-
"""
books/a4/maths_l2_strand3.py
=============================================================================
Website-style Visual Mathematics pages for Strand 3 (Handling Information &
Data: Topics 26 to 32) of MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf.

Exports:
    build_strand3_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        -> list[tuple[str, str]]
=============================================================================
"""

from __future__ import annotations

import a4_kit as K
import maths_l2_visual_components as V


def _topic_26(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    """Topic 22: Mean, Median, Mode & Range."""
    concept_html = (
        "<p>Three averages describe typical values in different ways: the <b>Mean</b> shares the total equally across all items, "
        "the <b>Median</b> is the exact middle value once ordered, and the <b>Mode</b> is the value that appears most often.</p>"
        "<p><b>Range</b> is <b>NOT</b> an average &mdash; it measures <b>spread and consistency</b>. A smaller range means data values "
        "sit closer together, so performance is more consistent and reliable.</p>"
    )
    measures_grid = (
        V.cheat_grid([
            ("1. Mean (Fair-Share Average)",
             "Add all numbers together, then divide by how many values there are: <b>Total &divide; Count</b>. "
             "Extreme outliers pull the mean up or down.", "sky"),
            ("2. Median (Middle Value)",
             "Put all numbers in order smallest-to-largest first, then pick the middle value. "
             "For an even count, find halfway between the middle pair.", "emerald"),
            ("3. Mode (Most Common)",
             "The value (or category) that occurs most frequently. A list can have one mode, "
             "more than one mode, or no mode if all values appear once.", "purple"),
            ("4. Range (Spread &amp; Consistency)",
             "<b>Range = Highest &minus; Lowest</b>. Always compare BOTH an average and the range "
             "when deciding which team or machine is better.", "amber"),
        ], cols=2)
        + '<div style="margin-top:2.2mm;">'
        + V.flow_boxes([
            ("Always Step 1", "Order Small &rarr; Large", "sky"),
            ("Compare Datasets", "1 Average + 1 Range", "emerald"),
            ("Outlier Effect", "Use Median, not Mean", "purple"),
        ])
        + "</div>"
    )

    p1 = (
        K.page_title(title, kicker=kicker, badge=26)
        + V.concept_banner(photo_rel, "Topic 26 Applied Context: Delivery Logs &amp; Performance", concept_html)
        + V.method_blueprint("Four Core Measures at a Glance", "3 Averages + 1 Spread", measures_grid, tone="sky")
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
    )

    # Page 2: Model 1 (Ordered colour-coded tile strip + even-count tip)
    ordered_strip = V.visual_table(
        ["Pos 1 (Min)", "Pos 2", "Pos 3 (Mode)", "Pos 4 (Median &amp; Mode)", "Pos 5", "Pos 6", "Pos 7 (Max)"],
        [[
            ("18", "hl-amber"),
            "19",
            ("21", "hl-sky"),
            ("21", "hl-emerald"),
            "24",
            "26",
            ("32", "hl-amber"),
        ]],
    )
    m1_visual = (
        '<div style="font-size:9.6pt;font-weight:700;color:#0369a1;margin-bottom:1.4mm;">'
        'Ordered Tile Strip (Amber = Range Extremes, Sky/Emerald = Mode 21, Emerald = Middle 4th Value)</div>'
        + ordered_strip
    )
    m1 = V.worked_model_box(
        badge="Section A / B",
        title="Worked Exam Model 1: Mean, Median, Mode &amp; Range",
        question_html="Seven delivery drivers log their daily parcel drops: <b>18, 24, 21, 19, 32, 21, 26</b>. "
                      "Calculate the <b>mean</b>, <b>median</b>, <b>mode</b>, and <b>range</b>.",
        visual_html=m1_visual,
        steps=[
            "<b>Order smallest to largest:</b> 18, 19, 21, 21, 24, 26, 32 (7 values total).",
            "<b>Mean:</b> (18 + 19 + 21 + 21 + 24 + 26 + 32) &divide; 7 = 161 &divide; 7 = <b>23 deliveries</b>.",
            "<b>Median &amp; Mode:</b> With 7 numbers, the 4th value is the exact middle (<b>21</b>). "
            "The value 21 also appears twice, so Mode = <b>21</b>.",
            "<b>Range:</b> Highest &minus; Lowest = 32 &minus; 18 = <b>14 deliveries</b>.",
        ],
        answer_str="Mean = 23, Median = 21, Mode = 21, Range = 14",
        check_str="23 sits comfortably between 18 and 32",
        tone="sky",
        layout="stack",
    )
    even_median = V.flow_boxes([
        ("Ordered Even List", "14, 18, 22, 26", "sky"),
        ("Middle Pair", "18 and 22", "purple"),
        ("Add &amp; Halve", "(18 + 22) &divide; 2", "amber"),
        ("Median", "20", "emerald"),
    ])
    p2 = (
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 26 &bull; Calculating All Four Measures", badge="W1")
        + m1
        + V.method_blueprint("What If There Is an Even Number of Values?", "Median Method", even_median, tone="emerald")
    )

    # Page 3: Model 2 (Team A vs Team B consistency comparison + Trap Pair)
    comp_table = V.visual_table(
        ["Measure", "Team A (Consistent)", "Team B (Erratic)", "What It Shows"],
        [
            ["<b>Mean (Average)</b>", ("24 parcels/hr", "hl-sky"), ("24 parcels/hr", "hl-sky"), "Equal typical hourly output"],
            ["<b>Range (Spread)</b>", ("6 parcels/hr", "hl-emerald"), ("19 parcels/hr", "hl-amber"), "Team A is far more consistent"],
        ],
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; 2 Marks",
        title="Worked Exam Model 2: Comparing Two Datasets",
        question_html="A logistics manager compares two packing teams over a week. <b>Team A</b> has Mean = 24 parcels/hr and Range = 6. "
                      "<b>Team B</b> has Mean = 24 parcels/hr and Range = 19. Which team is more consistent, and why?",
        visual_html=comp_table,
        steps=[
            "<b>Compare the average (Mean):</b> Both Team A and Team B have the exact same mean of <b>24 parcels/hr</b>, "
            "so their overall average speed is identical.",
            "<b>Compare the spread (Range):</b> Team A has a range of <b>6</b> compared to Team B's range of <b>19</b>.",
            "<b>Write a full two-part conclusion:</b> State clearly that Team A is <b>more consistent</b> because its smaller range "
            "means hourly output varies much less.",
        ],
        answer_str="Team A is more consistent (same mean 24, smaller range 6 vs 19)",
        check_str="Both average and spread addressed",
        tone="emerald",
        layout="stack",
    )
    trap = V.trap_pair(
        "Incomplete Comparison (Loses Marks)",
        "\"Team A is better because 6 is smaller than 19.\"<br>"
        "<b>Why it fails:</b> It never names the <b>range</b>, never compares the <b>mean</b>, and does not mention <b>consistency</b>.",
        "Full 2-Mark Exam Sentence",
        "\"Both teams have the same mean (24), so average output is equal. <b>Team A is more consistent</b> because its range is smaller (6 &lt; 19).\"",
    )
    p3 = (
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 26 &bull; Comparing Average &amp; Consistency", badge="W2")
        + m2
        + trap
    )
    return [("Learn &bull; Method", p1), ("Worked Models", p2), ("Worked Model 2", p3)]


def _topic_27(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    """Topic 23: Grouped Frequency Tables & Estimated Mean."""
    concept_html = (
        "<p>When continuous data such as waiting times or parcel weights is grouped into class intervals (like <b>0&ndash;10</b> or <b>10&ndash;20</b>), "
        "we can no longer see the individual raw numbers.</p>"
        "<p>Using the halfway <b>midpoint</b> of each group lets us estimate the grand total, then divide by the <b>total frequency (&Sigma;f, meaning the sum of all frequencies)</b> "
        "to find the <b>estimated mean</b>.</p>"
    )
    blueprint_html = (
        V.flow_boxes([
            ("Step 1 &bull; Midpoint (x)", "(Low + High) &divide; 2", "sky"),
            ("Step 2 &bull; Multiply", "f &times; x per row", "purple"),
            ("Step 3 &bull; Divide", "&Sigma;(f &times; x) &divide; &Sigma;f", "emerald"),
        ])
        + '<div style="margin-top:2.2mm;">'
        + V.cheat_grid([
            ("Modal Class", "The interval with the <b>highest frequency (f)</b> &mdash; write the full class interval, not the frequency.", "sky"),
            ("Reason It Is an Estimate", "Exact individual values inside each grouped interval are unknown, so midpoints give the best estimate.", "purple"),
        ], cols=2)
        + '</div><div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Never Divide by Number of Rows",
            "Dividing &Sigma;(f &times; x) by <b>3 rows</b> gives a wildly impossible answer outside the table scale.",
            "Always Divide by Total Frequency (&Sigma;f)",
            "Add the <b>Frequency (f)</b> column first, then calculate <b>&Sigma;(f &times; x) &divide; &Sigma;f</b>.",
        )
        + "</div>"
    )
    p1 = (
        K.page_title(title, kicker=kicker, badge=27)
        + V.concept_banner(photo_rel, "Topic 27 Applied Context: Grouped Data Records", concept_html)
        + V.method_blueprint("3-Step Grouped Table Guide", "Estimated Mean", blueprint_html, tone="sky")
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
    )

    # Page 2: Model 1 (Waiting times 0-10 (12), 10-20 (24), 20-30 (14))
    wait_table = V.visual_table(
        ["Wait Time (mins)", "Frequency (f)", "Midpoint (x)", "f &times; x"],
        [
            ["0 &le; t &lt; 10", "12", ("5", "hl-sky"), "12 &times; 5 = <b>60</b>"],
            ["10 &le; t &lt; 20", "24", ("15", "hl-sky"), "24 &times; 15 = <b>360</b>"],
            ["20 &le; t &lt; 30", "14", ("25", "hl-sky"), "14 &times; 25 = <b>350</b>"],
        ],
        footer_row=["Totals", ("&Sigma;f = 50", "hl-emerald"), "&mdash;", ("&Sigma;(f &times; x) = 770", "hl-emerald")],
    )
    m1 = V.worked_model_box(
        badge="Section B &bull; 3&ndash;4 Marks",
        title="Worked Exam Model 1: Clinic Waiting Times Estimated Mean",
        question_html="A community clinic records patient waiting times: <b>0&ndash;10 mins (12 patients)</b>, "
                      "<b>10&ndash;20 mins (24 patients)</b>, and <b>20&ndash;30 mins (14 patients)</b>. Estimate the mean waiting time.",
        visual_html=wait_table,
        steps=[
            "<b>Find midpoints (x):</b> (0+10)&divide;2 = <b>5</b>; (10+20)&divide;2 = <b>15</b>; (20+30)&divide;2 = <b>25</b>.",
            "<b>Multiply f &times; x:</b> 60 + 360 + 350 = <b>770 minutes</b> estimated total waiting time.",
            "<b>Divide by total frequency (&Sigma;f = 50):</b> 770 &divide; 50 = <b>15.4 minutes</b>.",
        ],
        answer_str="15.4 minutes",
        check_str="15.4 mins sits inside the main 10&ndash;20 min class",
        tone="sky",
        layout="stack",
    )
    why_est = V.method_blueprint(
        "Why Is It Called an 'Estimated' Mean?",
        "1-Mark Exam Question",
        "<div style='font-size:10pt;line-height:1.4;color:#0f172a;'>"
        "Because the raw individual times inside each bracket are unknown (for instance, the 12 patients in 0&ndash;10 mins "
        "might have waited 2 mins or 9 mins). Using each group's <b>midpoint</b> is the fairest estimate.</div>",
        tone="amber",
    )
    p2 = (
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 27 &bull; 4-Column Grouped Mean Table", badge="W1")
        + m1
        + why_est
    )

    # Page 3: Model 2 (Parcel weights 0<=w<4 (6), 4<=w<8 (14), 8<=w<12 (10))
    parcel_table = V.visual_table(
        ["Parcel Weight (kg)", "Frequency (f)", "Midpoint (x)", "f &times; x"],
        [
            ["0 &le; w &lt; 4", "6", ("2", "hl-sky"), "6 &times; 2 = <b>12</b>"],
            ["4 &le; w &lt; 8 (Modal)", ("14", "hl-purple"), ("6", "hl-sky"), "14 &times; 6 = <b>84</b>"],
            ["8 &le; w &lt; 12", "10", ("10", "hl-sky"), "10 &times; 10 = <b>100</b>"],
        ],
        footer_row=["Totals", ("&Sigma;f = 30", "hl-emerald"), "&mdash;", ("&Sigma;(f &times; x) = 196", "hl-emerald")],
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; 4 Marks",
        title="Worked Exam Model 2: Parcel Weights &amp; Modal Class",
        question_html="A courier weighs 30 parcels: <b>0 &le; w &lt; 4 kg (6)</b>, <b>4 &le; w &lt; 8 kg (14)</b>, "
                      "<b>8 &le; w &lt; 12 kg (10)</b>. Calculate the estimated mean weight and state the modal class.",
        visual_html=parcel_table,
        steps=[
            "<b>Midpoints &amp; f &times; x:</b> Midpoints are 2, 6, 10 &rarr; &Sigma;(f &times; x) = 12 + 84 + 100 = <b>196 kg</b>.",
            "<b>Estimated Mean:</b> Divide by total parcels (&Sigma;f = 30): 196 &divide; 30 = 6.533... &rarr; <b>6.53 kg (2 d.p.)</b>.",
            "<b>Modal Class:</b> The interval with the highest frequency (14 parcels) is <b>4 &le; w &lt; 8 kg</b>.",
        ],
        answer_str="Estimated mean = 6.53 kg; Modal class = 4 &le; w &lt; 8 kg",
        check_str="6.53 kg lies neatly inside the 4&ndash;8 kg modal class",
        tone="emerald",
        layout="stack",
    )
    extra_cards = V.cheat_grid([
        ("Modal Class vs Mode", "For grouped data, write the full class interval (<b>4 &le; w &lt; 8</b>), NOT the frequency number (14).", "purple"),
        ("Finding the Median Group", "Half of 30 is the <b>15th</b> parcel. Cumulative count: 6 (group 1), then 6 + 14 = 20, so the 15th sits in <b>4 &le; w &lt; 8</b>.", "amber"),
    ], cols=2)
    p3 = (
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 27 &bull; Inequality Classes &amp; Modal Interval", badge="W2")
        + m2
        + extra_cards
    )
    return [("Learn &bull; Method", p1), ("Worked Models", p2), ("Worked Model 2", p3)]


def _topic_28(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    """Topic 24: Scatter Graphs & Correlation."""
    concept_html = (
        "<p>Scatter graphs plot paired measurements as points to test whether one variable changes in step with another. "
        "Look at the overall direction of the cloud of points to judge <b>positive</b>, <b>negative</b>, or <b>no correlation</b>.</p>"
        "<p>To estimate a missing value, draw a single straight <b>line of best fit</b> through the main trend (ignoring any isolated "
        "<b>outlier</b>), then read vertically and horizontally from your target value.</p>"
    )
    def _mini_scatter(pts, line_pts=None, stroke="#16a34a"):
        dots = "".join(f'<circle cx="{14+x*10:.1f}" cy="{54-y*4.4:.1f}" r="2.6" fill="#0284c7"/>' for x, y in pts)
        lhtml = ""
        if line_pts:
            (x1, y1), (x2, y2) = line_pts
            lhtml = f'<line x1="{14+x1*10:.1f}" y1="{54-y1*4.4:.1f}" x2="{14+x2*10:.1f}" y2="{54-y2*4.4:.1f}" stroke="{stroke}" stroke-width="2"/>'
        return (
            f'<svg viewBox="0 0 130 62" style="width:100%;height:14mm;display:block;margin:1mm 0;" xmlns="http://www.w3.org/2000/svg">'
            f'<rect x="10" y="4" width="112" height="52" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>'
            f'<line x1="14" y1="54" x2="118" y2="54" stroke="#0f172a" stroke-width="1.6"/>'
            f'<line x1="14" y1="54" x2="14" y2="8" stroke="#0f172a" stroke-width="1.6"/>'
            f'{lhtml}{dots}</svg>'
        )

    pos_thumb = _mini_scatter([(1.2, 1.5), (2.2, 2.7), (3.4, 3.2), (4.5, 4.9), (5.8, 5.4), (7.0, 6.8), (8.2, 7.6), (9.2, 8.8)], ((1, 1.3), (9.5, 9.0)), "#16a34a")
    neg_thumb = _mini_scatter([(1.2, 8.7), (2.3, 7.6), (3.5, 6.8), (4.6, 5.2), (5.8, 4.6), (7.0, 3.4), (8.1, 2.6), (9.2, 1.4)], ((1, 8.9), (9.5, 1.2)), "#dc2626")
    none_thumb = _mini_scatter([(1.4, 7.8), (2.0, 2.1), (3.3, 6.0), (4.5, 8.4), (5.2, 1.6), (6.5, 4.8), (7.6, 7.9), (8.8, 2.7), (9.3, 6.2)], None)

    corr_grid = (
        V.cheat_grid([
            ("Positive Correlation (&#8599;)", f"{pos_thumb}Points slope upward left-to-right: as X increases, Y also increases.", "emerald"),
            ("Negative Correlation (&#8600;)", f"{neg_thumb}Points slope downward left-to-right: as X increases, Y decreases.", "sky"),
            ("No Correlation", f"{none_thumb}Points are scattered randomly with no clear direction or trend.", "amber"),
        ], cols=3)
        + '<div style="margin-top:2.2mm;">'
        + V.flow_boxes([
            ("Line Rule 1", "Use a single straight ruler", "sky"),
            ("Line Rule 2", "Equal points above &amp; below", "emerald"),
            ("Line Rule 3", "Ignore extreme outliers", "crimson"),
        ])
        + "</div>"
    )
    p1 = (
        K.page_title(title, kicker=kicker, badge=28)
        + V.concept_banner(photo_rel, "Topic 28 Applied Context: Scatter Graphs &amp; Trend Lines", concept_html)
        + V.method_blueprint("Correlation Types &amp; Line of Best Fit Rules", "Visual Guide", corr_grid, tone="sky")
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
    )

    # Page 2: Model 1 (Vehicle Age vs Sale Price with negative correlation, outlier, read at Age=4 -> £9,000)
    car_svg = V.scatter_svg(
        x_lbl="Vehicle Age (years)",
        y_lbl="Sale Price (£0k to £15k)",
        points=[(1.0, 8.8), (1.8, 8.4), (2.5, 7.2), (3.2, 7.0), (4.8, 5.4), (5.6, 4.1), (6.5, 3.8), (7.4, 2.3), (8.2, 2.0)],
        line=((0.5, 9.5), (9.0, 1.0)),
        read=(4.0, 6.0),
        outlier=(7.5, 8.6),
        height_mm=56,
        x_ticks=["0", "2", "4", "6", "8", "10"],
        y_ticks=["£0k", "£3k", "£6k", "£9k", "£12k", "£15k"],
    )
    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Exam Model 1: Vehicle Age vs Resale Price",
        question_html="A used-car dealer plots <b>Vehicle Age (0&ndash;10 yrs)</b> against <b>Sale Price (£0k&ndash;£15k)</b>. "
                      "Describe the correlation, identify the outlier, and estimate the price of a <b>4-year-old</b> vehicle.",
        visual_html=car_svg,
        steps=[
            "<b>Correlation:</b> Points slope downward left-to-right, showing <b>negative correlation</b> (older cars have lower prices).",
            "<b>Line of Best Fit &amp; Outlier:</b> Ignore the circled extreme point at ~7.5 yrs (an <b>outlier</b>) and draw the green line through the main cluster.",
            "<b>Read-off Prediction:</b> Move straight up from <b>Age = 4</b> (red dotted line) to the line of best fit, then across to <b>&pound;9,000</b>.",
        ],
        answer_str="Negative correlation; predicted price for a 4-year-old vehicle = £9,000",
        check_str="£9,000 sits smoothly between 3-yr and 5-yr values",
        tone="sky",
        layout="side",
    )
    lobf_trap = V.trap_pair(
        "Common Line of Best Fit Mistakes",
        "Never join the dots zig-zag, never force the line through (0, 0), and never pull the line toward an outlier.",
        "Examiner Method",
        "Place a transparent ruler over the main cluster so roughly half the points sit above the line and half sit below.",
    )
    read_flow = V.method_blueprint(
        "3-Step Scatter Graph Read-Off",
        "Prediction Guide",
        V.flow_boxes([
            ("1. Start on Axis", "Locate Age = 4", "sky"),
            ("2. Hit Line", "Move vertically straight up", "emerald"),
            ("3. Read Answer", "Move horizontally to &pound;9,000", "purple"),
        ]),
        tone="amber",
    )
    p2 = (
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 28 &bull; Negative Correlation, Outlier &amp; Read-Off", badge="W1")
        + m1
        + lobf_trap
        + read_flow
    )

    # Page 3: Model 2 (Ice Cream Sales vs Temperature: positive correlation, interpolation vs extrapolation, causation)
    ice_svg = V.scatter_svg(
        x_lbl="Daily Temperature (°C)",
        y_lbl="Ice Cream Sales (£)",
        points=[(1.2, 1.9), (2.0, 2.3), (2.8, 3.4), (3.6, 3.8), (4.5, 4.9), (5.5, 5.5), (6.4, 6.7), (7.2, 6.9), (8.2, 8.2), (8.8, 8.5)],
        line=((1.0, 1.6), (9.0, 8.8)),
        read=(5.0, 5.2),
        outlier=None,
        height_mm=50,
        x_ticks=["10°C", "14°C", "18°C", "22°C", "26°C", "30°C"],
        y_ticks=["£0", "£100", "£200", "£300", "£400", "£500"],
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Exam Model 2: Ice Cream Sales &amp; Prediction Limits",
        question_html="A kiosk plots daily temperature (12&deg;C to 28&deg;C) against ice cream sales. "
                      "Estimate sales at <b>20&deg;C</b>, and explain why predicting sales at <b>42&deg;C</b> is unreliable.",
        visual_html=ice_svg,
        steps=[
            "<b>Correlation:</b> Points rise from bottom-left to top-right, showing <b>positive correlation</b> (warmer days bring higher sales).",
            "<b>Predicting inside the data (20&deg;C):</b> 20&deg;C sits inside the recorded range (12&deg;C&ndash;28&deg;C). Reading up to the green line gives <b>&pound;260</b> (reliable).",
            "<b>Predicting outside the data (42&deg;C):</b> 42&deg;C lies far outside the plotted range, so the trend may not continue (e.g. stock runs out or people stay indoors).",
        ],
        answer_str="Positive correlation; £260 at 20°C (reliable); 42°C is outside the data (unreliable)",
        check_str="Prediction inside recorded data range is valid",
        tone="emerald",
        layout="side",
    )
    causation = V.method_blueprint(
        "Correlation Does NOT Prove Causation",
        "Critical Exam Reasoning",
        "<div style='font-size:10pt;line-height:1.4;color:#0f172a;'>"
        "A strong link on a scatter graph does not automatically mean X <b>causes</b> Y. "
        "For example, ice cream sales and sunglasses sales show positive correlation because a <b>third factor</b> (hot sunny weather) drives both.</div>",
        tone="purple",
    )
    p3 = (
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 28 &bull; Positive Correlation &amp; Extrapolation", badge="W2")
        + m2
        + causation
    )
    return [("Learn &bull; Method", p1), ("Worked Models", p2), ("Worked Model 2", p3)]


def _topic_29(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    """Topic 25: Two-Way Frequency Tables."""
    concept_html = (
        "<p>Two-way tables sort data across <b>two categories at once</b> &mdash; for example, patient group vs vaccination status, "
        "or shift pattern vs contract type.</p>"
        "<p>Every row adds across to its right-hand <b>Row Total</b>, and every column adds down to its bottom <b>Column Total</b>. "
        "This lets you deduce missing boxes step by step like a logic grid.</p>"
    )
    blueprint_html = (
        V.flow_boxes([
            ("Step 1 &bull; Scan", "Find a row/col with 1 gap", "sky"),
            ("Step 2 &bull; Subtract", "Total &minus; Known = Missing", "emerald"),
            ("Step 3 &bull; Verify", "Rows &amp; Cols = Grand Total", "purple"),
        ])
        + '<div style="margin-top:2.2mm;">'
        + V.cheat_grid([
            ("Whole Group Probability", "Use the <b>Grand Total</b> in the bottom-right corner as your bottom number (denominator).", "sky"),
            ("Specific Row/Column Probability", "If asked about <b>just one group</b> (e.g. 'of the Male patients'), divide by that row or column total.", "amber"),
        ], cols=2)
        + '</div><div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Do Not Confuse Grand Total With Row Total",
            "\"Of the Male patients, what fraction were vaccinated?\" does <b>NOT</b> use 120 as the bottom number.",
            "Match Wording to Bottom Number",
            "\"Of all patients\" &rarr; divide by <b>120</b>. \"Of Male patients\" &rarr; divide by <b>50</b> (the Male row total).",
        )
        + "</div>"
    )
    p1 = (
        K.page_title(title, kicker=kicker, badge=29)
        + V.concept_banner(photo_rel, "Topic 29 Applied Context: Two-Way Tables &amp; Surveys", concept_html)
        + V.method_blueprint("Row-and-Column Method", "Grid Logic + Probability", blueprint_html, tone="sky")
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
    )

    # Page 2: Model 1 (Clinic Vaccination Two-Way Table: 120 patients, 70 Female / 45 Vacc, 50 Male / 25 Vacc)
    clinic_table = V.visual_table(
        ["Patient Group", "Vaccinated", "Unvaccinated", "Row Total"],
        [
            ["<b>Female</b>", "45", ("25  (70 &minus; 45)", "hl-emerald"), ("70", "hl-sky")],
            ["<b>Male</b>", "25", ("25  (50 &minus; 25)", "hl-emerald"), ("50", "hl-sky")],
        ],
        footer_row=["Column Total", ("70  (45 + 25)", "hl-amber"), ("50  (25 + 25)", "hl-amber"), ("120", "hl-purple")],
    )
    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Exam Model 1: Clinic Vaccination Two-Way Table",
        question_html="A local clinic records <b>120 patients</b>: <b>70 are Female</b> (45 vaccinated) and <b>50 are Male</b> (25 vaccinated). "
                      "Complete the two-way table and find the number of unvaccinated males.",
        visual_html=clinic_table,
        steps=[
            "<b>Deduce Unvaccinated Females:</b> Female row total 70 &minus; 45 vaccinated = <b>25 unvaccinated females</b>.",
            "<b>Deduce Unvaccinated Males:</b> Male row total 50 &minus; 25 vaccinated = <b>25 unvaccinated males</b>.",
            "<b>Complete Column Totals:</b> Total Vaccinated = 45 + 25 = <b>70</b>; Total Unvaccinated = 25 + 25 = <b>50</b>.",
        ],
        answer_str="25 unvaccinated males (Total vaccinated = 70, Total unvaccinated = 50)",
        check_str="70 + 50 = 120 across both rows and columns",
        tone="sky",
        layout="stack",
    )
    trap1 = V.trap_pair(
        "Stopping Before Checking Both Directions",
        "Filling cells without checking column totals can leave arithmetic errors unnoticed.",
        "Always Cross-Check the Corner Box",
        "Verify that the sum of Row Totals (70 + 50) equals the sum of Column Totals (70 + 50) = <b>120</b>.",
    )
    p2 = (
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 29 &bull; Deducing Missing Cells", badge="W1")
        + m1
        + trap1
    )

    # Page 3: Model 2 (Staff Shift Preference 80 staff: Morning/Afternoon/Night x Full-Time/Part-Time + P = 18/80 = 0.225)
    shift_table = V.visual_table(
        ["Shift Preference", "Full-Time", "Part-Time", "Row Total"],
        [
            ["<b>Morning</b>", "22", "10", "32"],
            ["<b>Afternoon</b>", "12", ("18  (30 &minus; 12)", "hl-emerald"), "30"],
            ["<b>Night</b>", "14", ("4  (18 &minus; 14)", "hl-emerald"), ("18  (80 &minus; 62)", "hl-sky")],
        ],
        footer_row=["Column Total", "48", ("32  (80 &minus; 48)", "hl-amber"), ("80", "hl-purple")],
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; 4 Marks",
        title="Worked Exam Model 2: Shift Preference Table &amp; Probability",
        question_html="In a survey of <b>80 staff</b>, 48 work Full-Time. Morning has 22 FT and 10 PT (total 32). "
                      "Afternoon has 12 FT (total 30). Night has 14 FT. Complete the table and find the probability a randomly selected staff member "
                      "prefers <b>Afternoon &amp; Part-Time</b>.",
        visual_html=shift_table,
        steps=[
            "<b>Night Row Total:</b> 80 &minus; (32 + 30) = <b>18</b>. Then Night Part-Time = 18 &minus; 14 = <b>4</b>.",
            "<b>Afternoon Part-Time:</b> 30 &minus; 12 = <b>18</b> (Check PT total: 10 + 18 + 4 = 32, and 48 + 32 = 80).",
            "<b>Probability (from all 80 staff):</b> P(Afternoon &amp; PT) = 18 &divide; 80 = 9/40 = <b>0.225 (or 22.5%)</b>.",
        ],
        answer_str="Afternoon PT = 18; P = 18/80 = 9/40 = 0.225 (22.5%)",
        check_str="Check row & column totals: 32 + 30 + 18 = 80 and 48 + 32 = 80",
        tone="emerald",
        layout="stack",
    )
    cond_tip = V.method_blueprint(
        "Watch the Bottom Number: Whole Group vs One Shift",
        "Check the Wording",
        "<div style='font-size:10pt;line-height:1.4;color:#0f172a;'>"
        "Choosing from <b>all 80 staff</b> uses bottom number <b>80</b> (18/80 = 0.225). "
        "Choosing from <b>just the 30 Afternoon staff</b> uses bottom number <b>30</b> (18/30 = 0.60). Always check who is being picked!</div>",
        tone="amber",
    )
    p3 = (
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 29 &bull; Multi-Row Deduction &amp; Probability", badge="W2")
        + m2
        + cond_tip
    )
    return [("Learn &bull; Method", p1), ("Worked Models", p2), ("Worked Model 2", p3)]


def _topic_30(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    """Topic 26: Pie Charts: Calculating Angles & Frequencies."""
    concept_html = (
        "<p>A pie chart divides a full <b>360&deg; circle</b> into sectors so each slice's angle matches its share of the total frequency.</p>"
        "<p>Level 2 exams test both directions: calculating angles from frequencies to <b>draw</b> a chart, and working backwards from a measured "
        "angle to recover the <b>number of items</b> it represents.</p>"
    )
    blueprint_html = (
        V.flow_boxes([
            ("1. Angle Per Item", "360&deg; &divide; Total f", "sky"),
            ("2. Draw Sector", "f &times; Angle per item", "emerald"),
        ])
        + '<div style="margin-top:1.6mm;">'
        + V.flow_boxes([
            ("Reverse (Given Angle &rarr; Count)", "(Angle &divide; 360&deg;) &times; Total", "purple"),
        ], with_arrows=False)
        + '</div>'
        + '<div style="margin-top:2.2mm;">'
        + V.cheat_grid([
            ("Angle Sum Check", "Always add all calculated angles together &mdash; they MUST total <b>360&deg;</b>.", "emerald"),
            ("Reverse Shortcut", "Find <b>degrees per item</b> (Known Angle &divide; Known Frequency) and divide other angles by it.", "amber"),
        ], cols=2)
        + '</div><div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Do Not Confuse Degrees With Percentages",
            "A 90&deg; sector is <b>25%</b> (90 &divide; 360 = 1/4), <b>NOT</b> 90% of the chart!",
            "Use 360&deg; as the Whole Circle",
            "Half circle = 180&deg; (50%); Quarter circle = 90&deg; (25%); Tenth = 36&deg; (10%).",
        )
        + "</div>"
    )
    p1 = (
        K.page_title(title, kicker=kicker, badge=30)
        + V.concept_banner(photo_rel, "Topic 30 Applied Context: Proportions of a Circle", concept_html)
        + V.method_blueprint("Two-Way Pie Chart Formula Guide", "360&deg; Full Circle", blueprint_html, tone="sky")
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
    )

    # Page 2: Model 1 (180 employees commute: 72 Drive=144, 54 Train=108, 36 Bus=72, 18 Walk=36)
    commute_table = V.visual_table(
        ["Method", "Freq (f)", "&times; 2&deg;", "Angle"],
        [
            ["Drive", "72", "72 &times; 2&deg;", ("144&deg;", "hl-sky")],
            ["Train", "54", "54 &times; 2&deg;", ("108&deg;", "hl-emerald")],
            ["Bus", "36", "36 &times; 2&deg;", ("72&deg;", "hl-amber")],
            ["Walk", "18", "18 &times; 2&deg;", ("36&deg;", "hl-purple")],
        ],
        footer_row=["Total", ("180", "hl-sky"), "360&deg;&divide;180", ("360&deg;", "hl-emerald")],
    )
    commute_pie = V.pie_chart_svg([
        ("Drive", 144, "#0284c7"),
        ("Train", 108, "#16a34a"),
        ("Bus", 72, "#d97706"),
        ("Walk", 36, "#7e22ce"),
    ], size_mm=44)
    m1_visual = (
        '<div style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:3mm;align-items:center;">'
        f'<div>{commute_table}</div><div>{commute_pie}</div></div>'
    )
    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Exam Model 1: Calculating Pie Chart Angles",
        question_html="A survey of <b>180 employees</b> asks how they commute: <b>72 Drive</b>, <b>54 Train</b>, <b>36 Bus</b>, and <b>18 Walk</b>. "
                      "Calculate every sector angle to draw the pie chart.",
        visual_html=m1_visual,
        steps=[
            "<b>Find degrees per employee:</b> 360&deg; &divide; 180 employees = <b>2&deg; per person</b>.",
            "<b>Multiply each frequency by 2&deg;:</b> Drive = <b>144&deg;</b>, Train = <b>108&deg;</b>, Bus = <b>72&deg;</b>, Walk = <b>36&deg;</b>.",
            "<b>Verify full circle:</b> 144&deg; + 108&deg; + 72&deg; + 36&deg; = <b>360&deg;</b>.",
        ],
        answer_str="Drive 144°, Train 108°, Bus 72°, Walk 36°",
        check_str="All angles sum to 360°",
        tone="sky",
        layout="stack",
    )
    p2 = (
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 30 &bull; Frequency Table to Protractor Angles", badge="W1")
        + m1
        + V.method_blueprint(
            "Protractor Drawing Tip",
            "Accuracy",
            "<div style='font-size:10pt;line-height:1.4;color:#0f172a;'>"
            "Start with a vertical radius from the centre to 12 o'clock (0&deg;), draw the first sector clockwise, "
            "then place your protractor baseline along the new edge for each next sector.</div>",
            tone="emerald",
        )
    )

    # Page 3: Model 2 (Reverse Pie Chart: 120° = 40 customers -> Total = 120, 75° -> 25 customers)
    rev_pie = V.pie_chart_svg([
        ("Group A (40)", 120, "#0284c7"),
        ("Group B (?)", 75, "#16a34a"),
        ("Other", 165, "#94a3b8"),
    ], size_mm=42)
    rev_flow = V.flow_boxes([
        ("Given Sector", "120&deg; = 40", "sky"),
        ("Degrees / Cust.", "120&deg; &divide; 40 = 3&deg;", "amber"),
        ("Total Customers", "360&deg; &divide; 3&deg; = 120", "purple"),
        ("75&deg; Sector", "75&deg; &divide; 3&deg; = 25", "emerald"),
    ])
    m2_visual = f'<div style="display:flex;flex-direction:column;gap:2.4mm;">{rev_pie}{rev_flow}</div>'
    m2 = V.worked_model_box(
        badge="Section B &bull; 3&ndash;4 Marks",
        title="Worked Exam Model 2: Reverse Pie Chart (Angles to Frequencies)",
        question_html="In a customer feedback pie chart, a <b>120&deg;</b> sector represents <b>40 customers</b>. "
                      "Find (a) the <b>total number of customers</b> surveyed, and (b) how many customers are in the <b>75&deg;</b> sector.",
        visual_html=m2_visual,
        steps=[
            "<b>Find degrees per customer:</b> 120&deg; &divide; 40 customers = <b>3&deg; per customer</b> (or note 120&deg;/360&deg; = 1/3 of the circle).",
            "<b>Find total surveyed:</b> 360&deg; &divide; 3&deg; = <b>120 customers</b> (equivalently, 40 &times; 3 = 120).",
            "<b>Find 75&deg; sector frequency:</b> 75&deg; &divide; 3&deg; = <b>25 customers</b> (or 75/360 &times; 120 = 25).",
        ],
        answer_str="Total = 120 customers; 75° sector = 25 customers",
        check_str="Other (165°) = 55 customers; 40 + 25 + 55 = 120",
        tone="purple",
        layout="stack",
    )
    trap2 = V.trap_pair(
        "Never Read Degrees as Percentages or Counts",
        "A 75&deg; slice is <b>NOT</b> 75% and does <b>NOT</b> represent 75 people &mdash; a pie chart totals 360&deg;, not 100!",
        "Always Divide by Degrees Per Item",
        "Once you know 1 customer = 3&deg;, divide any angle by 3&deg; (or use Angle &divide; 360 &times; Total).",
    )
    p3 = (
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 30 &bull; Recovering Frequencies From Angles", badge="W2")
        + m2
        + trap2
    )
    return [("Learn &bull; Method", p1), ("Worked Models", p2), ("Worked Model 2", p3)]


def _topic_31(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    """Topic 27: Single & Combined Event Probability."""
    concept_html = (
        "<p>Probability measures how likely an event is on a fixed scale from <b>0 (impossible)</b> to <b>1 (certain)</b>. "
        "It can be written as a <b>fraction</b>, a <b>decimal</b>, or a <b>percentage</b>.</p>"
        "<p>Either an event happens or it does not happen, so those two probabilities always add up to <b>1</b>: "
        "<b>P(not A) = 1 &minus; P(A)</b>.</p>"
    )
    scale_svg = V.prob_scale_svg([
        (0.15, "Unlikely (0.15)", "#dc2626"),
        (0.50, "Evens (50%)", "#d97706"),
        (0.85, "Likely (0.85)", "#16a34a"),
    ], height_mm=26)
    blueprint_html = (
        scale_svg
        + '<div style="margin-top:2.2mm;">'
        + V.trap_pair(
            "Ratios Are Strictly Forbidden!",
            "Writing <b>1 : 25</b> or <b>'18 in 450'</b> as your final probability answer loses accuracy marks.",
            "Accepted Probability Formats",
            "Write <b>Fraction</b> (24/25), <b>Decimal</b> (0.96), or <b>Percentage</b> (96%) &mdash; unless one format is specified.",
        )
        + "</div>"
    )
    p1 = (
        K.page_title(title, kicker=kicker, badge=31)
        + V.concept_banner(photo_rel, "Topic 31 Applied Context: Quality Inspection &amp; Chance", concept_html)
        + V.method_blueprint("The Probability Scale (0 to 1) &amp; Format Rules", "Core Rules", blueprint_html, tone="sky")
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
    )

    # Page 2: Model 1 (Quality control batch: 18 defective out of 450 -> non-defective = 432/450 = 24/25 = 0.96 = 96%)
    qc_scale = V.prob_scale_svg([
        (0.04, "0.04 Fail", "#dc2626"),
        (0.96, "0.96 Pass", "#16a34a"),
    ], height_mm=28)
    qc_flow = V.flow_boxes([
        ("Non-Defective", "432 pass", "sky"),
        ("Fraction", "432 / 450", "purple"),
        ("Simplified", "24 / 25", "amber"),
        ("Decimal / %", "0.96 = 96%", "emerald"),
    ])
    m1_visual = f'<div style="display:flex;flex-direction:column;gap:2.4mm;">{qc_scale}{qc_flow}</div>'
    m1 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Exam Model 1: Quality Control &amp; Complement Rule",
        question_html="A quality control batch contains <b>450 components</b>, of which <b>18 are defective</b>. "
                      "Find the probability that a randomly selected component is <b>non-defective</b>.",
        visual_html=m1_visual,
        steps=[
            "<b>Count non-defective items:</b> 450 &minus; 18 = <b>432 items</b> pass inspection.",
            "<b>Write and simplify fraction:</b> 432 &divide; 450 (divide top and bottom by 18) = <b>24/25</b>.",
            "<b>Convert to decimal / percentage:</b> 24 &divide; 25 = <b>0.96</b> (or <b>96%</b>).",
        ],
        answer_str="24/25 = 0.96 (or 96%)",
        check_str="P(defective) + P(pass) = 0.04 + 0.96 = 1.00",
        tone="sky",
        layout="stack",
    )
    expected_box = V.method_blueprint(
        "Follow-On Skill: Expected Frequency in Future Batches",
        "Probability &times; Trials",
        "<div style='font-size:10pt;line-height:1.4;color:#0f172a;'>"
        "If the defect rate is <b>0.04</b> (18/450), how many defective components are expected in a new batch of <b>1,500</b>?<br>"
        "<b>Expected faults = Probability &times; Batch size = 0.04 &times; 1,500 = 60 components.</b></div>",
        tone="emerald",
    )
    p2 = (
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 31 &bull; Complement Rule &amp; Probability Scale", badge="W1")
        + m1
        + expected_box
    )

    # Page 3: Model 2 (Sample Space Grid: two 4-sided spinners summed -> total >= 6 is 6/16 = 3/8)
    grid_table = V.visual_table(
        ["Spin 1 + Spin 2", "1", "2", "3", "4"],
        [
            ["<b>1</b>", "2", "3", "4", "5"],
            ["<b>2</b>", "3", "4", "5", ("6", "hl-emerald")],
            ["<b>3</b>", "4", "5", ("6", "hl-emerald"), ("7", "hl-emerald")],
            ["<b>4</b>", "5", ("6", "hl-emerald"), ("7", "hl-emerald"), ("8", "hl-emerald")],
        ],
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; 3 Marks",
        title="Worked Exam Model 2: Two-Event Sample Space Grid",
        question_html="Two fair 4-sided spinners (numbered <b>1, 2, 3, 4</b>) are spun and their scores are <b>added</b>. "
                      "Find the probability of scoring a total of <b>6 or more</b>.",
        visual_html=grid_table,
        steps=[
            "<b>Build the 4 &times; 4 sample space:</b> There are 4 &times; 4 = <b>16 equally likely outcomes</b> in total.",
            "<b>Highlight favourable totals (&ge; 6):</b> Green cells show <b>6</b> outcomes (one 6 in row 2; two in row 3; three in row 4).",
            "<b>Calculate &amp; simplify:</b> P(total &ge; 6) = 6/16 = <b>3/8</b> (or <b>0.375 / 37.5%</b>).",
        ],
        answer_str="6/16 = 3/8 (or 0.375 / 37.5%)",
        check_str="Remaining 10 outcomes are &le; 5; 6/16 + 10/16 = 1",
        tone="purple",
        layout="side",
    )
    grid_trap = V.trap_pair(
        "Listing Unique Sums Without a Grid",
        "Writing \"possible totals are 2, 3, 4, 5, 6, 7, 8 so P(&ge;6) = 3/7\" is <b>WRONG</b> because sums are not equally likely.",
        "Always Draw a Sample Space Table",
        "A 2-way grid lists all <b>16 pairs</b> accurately, showing there is only one way to score 2 but three ways to score 6.",
    )
    ss_flow = V.method_blueprint(
        "Sample Space Grid Method",
        "3-Step Checklist",
        V.flow_boxes([
            ("1. Axes", "Label Both Axes", "sky"),
            ("2. Fill Grid", "4 &times; 4 = 16 pairs", "purple"),
            ("3. Count &amp; Divide", "6 / 16 = 3/8", "emerald"),
        ]),
        tone="amber",
    )
    p3 = (
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 31 &bull; Combined Events Sample Space", badge="W2")
        + m2
        + grid_trap
        + ss_flow
    )
    return [("Learn &bull; Method", p1), ("Worked Models", p2), ("Worked Model 2", p3)]


def _topic_32(title: str, kicker: str, photo_rel: str, g_rule: str, w_rule: str) -> list[tuple[str, str]]:
    """Topic 28: Probability Tree Diagrams & Independent Events."""
    concept_html = (
        "<p>Probability tree diagrams map out <b>two or more events happening one after another</b>, displaying every possible path clearly.</p>"
        "<p>Events are <b>independent</b> when the first result does not change the probabilities of the second (e.g. two separate machine runs, "
        "or outbound and return trains). Multiply <b>along</b> branches (AND), and add <b>across</b> matching outcomes (OR).</p>"
    )
    tree_rules = (
        V.cheat_grid([
            ("Rule 1: Branches Sum to 1", "Each pair of branches from a single node MUST add to <b>1.0</b> (missing branch = 1 &minus; given).", "sky"),
            ("Rule 2: AND = Multiply", "To find Event A <b>AND</b> Event B, <b>multiply along</b> the path connecting them.", "emerald"),
            ("Rule 3: OR = Add", "When two or more end outcomes satisfy the question, <b>ADD</b> their final probabilities.", "purple"),
        ], cols=3)
        + '<div style="margin-top:2.2mm;">'
        + V.flow_boxes([
            ("'At Least One' Complement Shortcut", "P(At least 1 succeeds) = 1 &minus; P(Both fail)", "emerald"),
        ], with_arrows=False)
        + "</div>"
    )
    p1 = (
        K.page_title(title, kicker=kicker, badge=32)
        + V.concept_banner(photo_rel, "Topic 32 Applied Context: Multi-Stage Reliability", concept_html)
        + V.method_blueprint("AND vs OR Tree Diagram Guide", "Multiply Along &bull; Add Across", tree_rules, tone="sky")
        + K.tip_pair(g_rule, w_rule, golden_title="Key Tip", watch_title="Watch Out!")
    )

    # Page 2: Model 1 (Machine component 0.05 fail / 0.95 pass on Run 1 and Run 2)
    m1_tree = V.prob_tree_svg(
        s1_lbl="Run 1",
        s2_lbl="Run 2",
        b1_top=("Pass", "0.95"),
        b1_bot=("Fail", "0.05"),
        b2_top_top=("Pass", "0.95"),
        b2_top_bot=("Fail", "0.05"),
        b2_bot_top=("Pass", "0.95"),
        b2_bot_bot=("Fail", "0.05"),
        outcomes=[
            ("P, P", "0.95 &times; 0.95 = 0.9025", "#15803d"),
            ("P, F", "0.95 &times; 0.05 = 0.0475", "#b45309"),
            ("F, P", "0.05 &times; 0.95 = 0.0475", "#0369a1"),
            ("F, F", "0.05 &times; 0.05 = 0.0025", "#dc2626"),
        ],
        height_mm=54,
    )
    m1 = V.worked_model_box(
        badge="Section B &bull; 4 Marks",
        title="Worked Exam Model 1: Machine Component Reliability Tree",
        question_html="A machine has a <b>0.05</b> probability of component failure on Run 1 and independently <b>0.05</b> on Run 2. "
                      "Complete the tree diagram and find: (a) P(<b>both</b> runs fail) and (b) P(<b>at least one</b> run passes).",
        visual_html=m1_tree,
        steps=[
            "<b>Fill Pass branches:</b> Each node sums to 1.0, so P(Pass) = 1 &minus; 0.05 = <b>0.95</b> on every Pass branch.",
            "<b>(a) Both fail (AND rule):</b> Multiply along bottom path: 0.05 &times; 0.05 = <b>0.0025</b> (or 0.25%).",
            "<b>(b) At least one passes:</b> Use complement: 1 &minus; P(Both fail) = 1 &minus; 0.0025 = <b>0.9975</b> (or add 0.9025 + 0.0475 + 0.0475).",
        ],
        answer_str="(a) Both fail = 0.0025; (b) At least one passes = 0.9975",
        check_str="0.9025 + 0.0475 + 0.0475 + 0.0025 = 1.0000",
        tone="sky",
        layout="stack",
    )
    trap1 = V.trap_pair(
        "Never Add Along a Single Path",
        "Adding 0.05 + 0.05 = 0.10 is <b>WRONG</b>. Sequential independent events multiply along branches.",
        "Always Check the 4 End Outcomes",
        "All four leaf probabilities (0.9025 + 0.0475 + 0.0475 + 0.0025) MUST sum to exactly <b>1.0000</b>.",
    )
    p2 = (
        K.page_title(f"{title}: Worked Model 1", kicker="Topic 32 &bull; Both Fail &amp; At-Least-One Shortcut", badge="W1")
        + m1
        + trap1
    )

    # Page 3: Model 2 (Train punctuality: 0.8 On Time, 0.2 Late independently on Outbound & Return -> P(exactly one late) = 0.32)
    m2_tree = V.prob_tree_svg(
        s1_lbl="Outbound",
        s2_lbl="Return",
        b1_top=("On Time", "0.8"),
        b1_bot=("Late", "0.2"),
        b2_top_top=("On Time", "0.8"),
        b2_top_bot=("Late", "0.2"),
        b2_bot_top=("On Time", "0.8"),
        b2_bot_bot=("Late", "0.2"),
        outcomes=[
            ("On, On", "0.8 &times; 0.8 = 0.64", "#15803d"),
            ("On, Late", "0.8 &times; 0.2 = 0.16", "#b45309"),
            ("Late, On", "0.2 &times; 0.8 = 0.16", "#0369a1"),
            ("Late, Late", "0.2 &times; 0.2 = 0.04", "#dc2626"),
        ],
        height_mm=54,
    )
    m2 = V.worked_model_box(
        badge="Section B &bull; 4 Marks",
        title="Worked Exam Model 2: Train Punctuality (OR Rule)",
        question_html="A commuter's train is <b>On Time</b> with probability <b>0.8</b> and <b>Late</b> with probability <b>0.2</b> independently "
                      "on both Outbound and Return journeys. Find the probability that <b>exactly one</b> journey is late.",
        visual_html=m2_tree,
        steps=[
            "<b>Path 1 (On Time, then Late):</b> Multiply along branch: 0.8 &times; 0.2 = <b>0.16</b>.",
            "<b>Path 2 (Late, then On Time):</b> Multiply along branch: 0.2 &times; 0.8 = <b>0.16</b>.",
            "<b>Combine with OR rule:</b> Add both matching paths: 0.16 + 0.16 = <b>0.32</b> (or <b>32%</b>).",
        ],
        answer_str="0.32 (or 32% / 8/25)",
        check_str="0.64 + 0.16 + 0.16 + 0.04 = 1.00",
        tone="emerald",
        layout="stack",
    )
    trap2 = V.trap_pair(
        "Two Classic Tree Diagram Errors",
        "1) Adding along a path (0.8 + 0.2 = 1.0) instead of multiplying.<br>"
        "2) Counting only <b>(On, Late) = 0.16</b> and forgetting <b>(Late, On)</b> also gives exactly one late train!",
        "Multiply Along &bull; Add All Matching Paths",
        "Highlight every end outcome that fits the wording, then add those multiplied path probabilities together.",
    )
    p3 = (
        K.page_title(f"{title}: Worked Model 2", kicker="Topic 32 &bull; Combining Multiple Paths (OR Rule)", badge="W2")
        + m2
        + trap2
    )
    return [("Learn &bull; Method", p1), ("Worked Models", p2), ("Worked Model 2", p3)]


_BUILDERS = {
    26: _topic_26,
    27: _topic_27,
    28: _topic_28,
    29: _topic_29,
    30: _topic_30,
    31: _topic_31,
    32: _topic_32,
}


def build_strand3_topic_pages(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    g_rule: str,
    w_rule: str,
) -> list[tuple[str, str]]:
    """Return bespoke visual mathematics (header_suffix, body_html) pages for Strand 3 (Topics 22-28)."""
    if t_num not in _BUILDERS:
        raise ValueError(f"Unsupported Strand 3 topic number: {t_num} (expected 22..28)")
    return _BUILDERS[t_num](title, kicker, photo_rel, g_rule, w_rule)
