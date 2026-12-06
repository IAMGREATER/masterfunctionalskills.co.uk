# -*- coding: utf-8 -*-
"""
books/a4/maths_qr.py
=============================================================================
Inline SVG QR Video Walkthrough Badges & Official Specification Checklists
with RAG Confidence Trackers for Maths Entry 3, Level 1, and Level 2 Core Guides.
Uses /usr/bin/qrencode -t SVG with verified slugs from mfs-video-modal.js.
=============================================================================
"""

import re
import subprocess
from functools import lru_cache
import a4_kit as K

VIDEO_BASE = "https://masterfunctionalskills.co.uk/video-solution.html?topic="
VIDEO_DISPLAY_BASE = "masterfunctionalskills.co.uk/video-solution.html?topic="

L2_VIDEO_SLUGS = {
    1: "numbers-and-place-value",
    2: "ordering-numbers",
    3: "fractions",
    4: "percentages",
    5: "percentages-and-percentage-change",
    6: "simple-and-compound-interest",
    7: "ratio",
    8: "proportion",
    9: "decimals",
    10: "bidmas",
    11: "rounding-and-estimating",
    13: "unit-conversions",
    14: "speed-distance-and-time",
    15: "perimeter-area-and-composite-plans",
    16: "perimeter",
    17: "area",
    18: "perimeter-area-and-composite-plans",
    19: "area",
    20: "volume-and-surface-area",
    21: "volume-and-surface-area",
    22: "scale-drawings",
    26: "averages-and-spread",
    27: "frequency-and-two-way-tables",
    28: "scatter-graphs-and-correlation",
    29: "frequency-and-two-way-tables",
    30: "bar-charts-and-pie-charts",
    31: "probability-and-expected-frequency",
    32: "probability-trees",
    12: "formulas",
    23: "coordinates-and-midpoints",
    24: "3d-shapes-and-nets",
    25: "angles-and-parallel-lines",
}

L1_VIDEO_SLUGS = {
    1: "numbers-and-place-value",
    2: "ordering-numbers",
    3: "addition-and-subtraction",
    4: "multiplication",
    5: "division",
    6: "fractions-of-amounts",
    7: "decimals",
    8: "percentages",
    9: "ratio",
    10: "proportion",
    11: "rounding-and-estimating",
    17: "decimals",
    18: "everyday-scales-thermometers-and-timetables",
    19: "everyday-scales-thermometers-and-timetables",
    20: "unit-conversions",
    21: "unit-conversions",
    22: "unit-conversions",
    23: "perimeter",
    24: "area",
    25: "symmetry-tessellation-and-2d-properties",
    26: "scale-drawings",
    30: "lists-tally-charts-and-line-graphs",
    31: "bar-charts-and-pie-charts",
    32: "lists-tally-charts-and-line-graphs",
    33: "averages-and-spread",
    34: "averages-and-spread",
    35: "frequency-and-two-way-tables",
    36: "probability-and-expected-frequency",
    12: "simple-and-compound-interest",
    13: "bidmas",
    14: "formulas",
    15: "fdp-conversions",
    16: "everyday-scales-thermometers-and-timetables",
    27: "volume",
    28: "3d-shapes-and-nets",
    29: "scale-drawings",
    37: "bar-charts-and-pie-charts",
}

E3_VIDEO_SLUGS = {
    1: "e3-numbers-to-1000-and-patterns",
    2: "e3-numbers-to-1000-and-patterns",
    3: "e3-addition-and-subtraction",
    4: "e3-addition-and-subtraction",
    5: "e3-multiplication-and-division",
    6: "e3-multiplication-and-division",
    7: "e3-multiplication-and-division",
    8: "e3-everyday-fractions",
    9: "e3-money-and-decimals",
    10: "e3-rounding-and-estimating",
    11: "e3-money-and-decimals",
    13: "e3-time-clocks-and-calendars",
    14: "e3-everyday-measures-and-scales",
    15: "e3-everyday-measures-and-scales",
    16: "e3-everyday-measures-and-scales",
    17: "e3-everyday-measures-and-scales",
    18: "e3-shapes-angles-and-directions",
    19: "e3-shapes-angles-and-directions",
    20: "e3-shapes-angles-and-directions",
    21: "e3-shapes-angles-and-directions",
    22: "e3-lists-tallies-tables-and-charts",
    23: "e3-lists-tallies-tables-and-charts",
    24: "e3-lists-tallies-tables-and-charts",
    12: "e3-rounding-and-estimating",
}

SLUG_MAPS = {
    "L2": L2_VIDEO_SLUGS,
    "L1": L1_VIDEO_SLUGS,
    "E3": E3_VIDEO_SLUGS,
}


@lru_cache(maxsize=None)
def qr_svg(url: str) -> str:
    """Render an inline SVG QR code via /usr/bin/qrencode without XML headers."""
    res = subprocess.run(
        ["/usr/bin/qrencode", "-t", "SVG", "-m", "1", "-l", "M", "-o", "-", url],
        capture_output=True,
        text=True,
        check=True,
    )
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", res.stdout)
    svg = re.sub(r"<!DOCTYPE[^>]*>\s*", "", svg)
    svg = re.sub(
        r"<svg\b",
        '<svg style="width:14mm;height:14mm;display:block;flex-shrink:0;" ',
        svg,
        count=1,
    )
    return svg.strip()


def qr_video_strip(level: str, topic_num: int, topic_title: str = "") -> str:
    """Compact ~17mm QR banner linking to the matching MFS video walkthrough."""
    slug = SLUG_MAPS[level].get(topic_num)
    if not slug:
        return ""
    url = f"{VIDEO_BASE}{slug}"
    svg = qr_svg(url)
    return (
        "<div style='margin-top:1.5mm;padding:1.5mm 2.5mm;background:#f8fafc;"
        "border:1px solid var(--soft);border-left:3.5px solid var(--primary);border-radius:4px;"
        "display:flex;align-items:center;gap:3mm;page-break-inside:avoid;'>"
        f"<div style='width:14mm;height:14mm;background:#fff;padding:0.4mm;border:1px solid #cbd5e1;border-radius:3px;flex-shrink:0;'>{svg}</div>"
        "<div style='flex:1;min-width:0;'>"
        "<div style='font-size:8.8pt;font-weight:800;color:var(--primary);line-height:1.2;'>"
        "Watch Free Step-by-Step Video Walkthrough"
        "</div>"
        "<div style='font-size:7.6pt;color:#475569;margin-top:0.5mm;line-height:1.25;'>"
        "Scan QR or visit <b>" + VIDEO_DISPLAY_BASE + slug + "</b> for tutor worked video explanations."
        "</div>"
        "</div>"
        "</div>"
    )


DFE_SPECS = {
    "L2": [
        ("L2.1", "Read, write, order and compare positive and negative numbers of any size", 1, "T1–T2"),
        ("L2.2", "Carry out calculations with numbers up to one million including checking strategies", 1, "T1, T11"),
        ("L2.3", "Evaluate expressions and make substitutions in given formulae in words and symbols", 12, "T12"),
        ("L2.4", "Identify and know equivalence between fractions, decimals and percentages", 3, "T3, T9"),
        ("L2.5", "Work out percentages of amounts and express one amount as a percentage of another", 4, "T4"),
        ("L2.6", "Calculate percentage change (increase/decrease) and original value after change", 5, "T5"),
        ("L2.7", "Order, add, subtract and compare amounts or quantities using proper/improper fractions", 3, "T3"),
        ("L2.8", "Express one number as a fraction of another", 3, "T3"),
        ("L2.9", "Order, approximate and compare decimals", 9, "T9, T11"),
        ("L2.10", "Add, subtract, multiply and divide decimals up to three decimal places", 9, "T9"),
        ("L2.11", "Understand and calculate using ratios, direct proportion and inverse proportion", 7, "T7–T8"),
        ("L2.12", "Follow the order of precedence of operators, including indices", 10, "T10"),
        ("L2.13", "Calculate amounts of money, compound interest, percentage increases and discounts", 6, "T6"),
        ("L2.14", "Convert between metric and imperial units of length, weight and capacity using factors", 13, "T13"),
        ("L2.15", "Calculate using compound measures including speed, density and rates of pay", 14, "T14"),
        ("L2.16", "Calculate perimeters and areas of 2D shapes including triangles and circles", 15, "T15–T19"),
        ("L2.17", "Use formulae to find volumes and surface areas of 3D shapes (cylinders, prisms)", 20, "T20–T21"),
        ("L2.18", "Calculate actual dimensions from scale drawings and create a scale diagram", 22, "T22"),
        ("L2.19", "Use coordinates in 2D, positive and negative, to specify positions of points", 23, "T23"),
        ("L2.20", "Understand and use common 2D representations of 3D objects (plans & elevations)", 24, "T24"),
        ("L2.21", "Draw 3D shapes to include plans and elevations", 24, "T24"),
        ("L2.22", "Calculate values of angles and/or coordinates with 2D and 3D shapes", 25, "T25"),
        ("L2.23", "Calculate median and mode of a set of quantities", 26, "T26"),
        ("L2.24", "Estimate the mean of a grouped frequency distribution from discrete data", 27, "T27"),
        ("L2.25", "Use mean, median, mode and range to compare two sets of data", 26, "T26"),
        ("L2.26", "Work out the probability of combined events using diagrams and tables (trees)", 31, "T31–T32"),
        ("L2.27", "Express probabilities as fractions, decimals and percentages", 31, "T31"),
        ("L2.28", "Draw and interpret scatter diagrams and recognise positive and negative correlation", 28, "T28–T30"),
    ],
    "L1": [
        ("L1.1", "Read, write, order and compare large numbers (up to one million)", 1, "T1"),
        ("L1.2", "Recognise and use positive and negative numbers", 2, "T2"),
        ("L1.3", "Multiply and divide whole numbers and decimals by 10, 100, 1000", 16, "T16"),
        ("L1.4", "Use multiplication facts and make connections with division facts", 4, "T4–T5"),
        ("L1.5", "Use simple formulae expressed in words for one or two-step operations", 14, "T14"),
        ("L1.6", "Calculate the squares of one-digit and two-digit numbers", 12, "T12"),
        ("L1.7", "Follow the order of precedence of operators (BIDMAS)", 13, "T13"),
        ("L1.8", "Read, write, order and compare common fractions and mixed numbers", 15, "T6, T15"),
        ("L1.9", "Find fractions of whole number quantities or measurements", 6, "T6"),
        ("L1.10", "Read, write, order and compare decimals up to three decimal places", 7, "T7"),
        ("L1.11", "Add, subtract, multiply and divide decimals up to two decimal places", 3, "T3–T7"),
        ("L1.12", "Approximate by rounding to a whole number or to one or two decimal places", 11, "T11"),
        ("L1.13", "Read, write, order and compare percentages in whole numbers", 8, "T8"),
        ("L1.14", "Calculate percentages of quantities, including simple percentage decreases", 8, "T8"),
        ("L1.15", "Estimate answers to calculations using fractions and decimals", 11, "T11"),
        ("L1.16", "Recognise and calculate equivalences between common fractions, decimals & percentages", 15, "T15"),
        ("L1.17", "Work with simple ratio and direct proportions", 9, "T9–T10"),
        ("L1.18", "Calculate simple interest in multiples of 5% on amounts of money", 12, "T12"),
        ("L1.19", "Calculate discounts in multiples of 5% on amounts of money", 8, "T8, T17"),
        ("L1.20", "Convert between units of length, weight, capacity, money and time in the same system", 20, "T20–T22"),
        ("L1.21", "Recognise and make use of simple scales on maps and drawings", 29, "T29"),
        ("L1.22", "Calculate area and perimeter of simple shapes including L-shaped compounds", 23, "T23–T24, T27"),
        ("L1.23", "Calculate the volumes of cubes and cuboids", 27, "T27"),
        ("L1.24", "Draw 2D shapes and demonstrate an understanding of line symmetry", 25, "T25"),
        ("L1.25", "Recognise 2D nets and properties of simple 3D shapes", 28, "T28"),
        ("L1.26", "Use angles when describing position and direction, and measure angles in degrees", 26, "T26, T29"),
        ("L1.27", "Represent discrete data in tables, diagrams and charts (pie charts, bar & line graphs)", 30, "T30–T32, T37"),
        ("L1.28", "Group discrete data and represent grouped data graphically", 37, "T37"),
        ("L1.29", "Find the mean and range of a set of quantities", 33, "T33–T34"),
        ("L1.30", "Understand probability on a scale from 0 (impossible) to 1 (certain)", 36, "T36"),
        ("L1.31", "Use equally likely outcomes to find the probabilities of simple events", 36, "T36"),
    ],
    "E3": [
        ("E3.1", "Count, read, write, order and compare numbers up to 1000", 1, "T1–T2"),
        ("E3.2", "Add and subtract using three-digit whole numbers", 3, "T3–T4, T12"),
        ("E3.3", "Divide three-digit whole numbers by single and double-digit numbers with remainders", 7, "T7"),
        ("E3.4", "Multiply two-digit whole numbers by single and double-digit whole numbers", 6, "T5–T6"),
        ("E3.5", "Approximate by rounding numbers less than 1000 to the nearest 10 or 100", 10, "T10, T12"),
        ("E3.6", "Recognise and continue linear sequences of numbers up to 100", 2, "T2"),
        ("E3.7", "Read, write and understand thirds, quarters, fifths and tenths including equivalences", 8, "T8"),
        ("E3.8", "Read, write and use decimals up to two decimal places", 9, "T9"),
        ("E3.9", "Recognise and continue sequences that involve decimals", 9, "T9"),
        ("E3.10", "Calculate with money using decimal notation & express money in pounds or pence", 11, "T11"),
        ("E3.11", "Round amounts of money to the nearest £1 or 10p", 10, "T10–T11"),
        ("E3.12", "Read, measure and record time using am and pm; 12h and 24h digital/analogue clocks", 13, "T13"),
        ("E3.13", "Use and compare measures of length, capacity, weight and temperature", 14, "T14–T17"),
        ("E3.14", "Compare metric measures of length including millimetres, centimetres, metres & kilometres", 14, "T14"),
        ("E3.15", "Compare measures of weight including grams and kilograms", 15, "T15"),
        ("E3.16", "Compare measures of capacity including millilitres and litres", 16, "T16"),
        ("E3.17", "Use a suitable instrument to measure mass and length", 14, "T14–T15"),
        ("E3.18", "Read and use simple scales to the nearest labelled division", 14, "T14–T17"),
        ("E3.19", "Sort 2D and 3D shapes using properties including lines of symmetry, right angles & edges", 18, "T18–T19"),
        ("E3.20", "Use appropriate positional vocabulary to describe position and direction (8 compass pts)", 20, "T20–T21"),
        ("E3.21", "Extract information from lists, tables, diagrams and charts and create frequency tables", 22, "T22"),
        ("E3.22", "Interpret information to make comparisons from bar charts and frequency tables", 23, "T23–T24"),
        ("E3.23", "Organise and represent information using tally charts, bar charts and tables", 22, "T22–T23"),
    ],
}


def build_dfe_tracker_pages(level: str, book_name: str, topic_start_pages: dict, page_start: int = 3) -> list:
    """Return 2 A4 tracker pages covering the full DfE spec with live page refs and RAG boxes."""
    specs = DFE_SPECS[level]
    mid = (len(specs) + 1) // 2
    chunks = [
        (f"Official {level} Subject Content &amp; Red / Amber / Green Confidence Checklist (Section 1)", specs[:mid]),
        (f"Official {level} Subject Content &amp; Red / Amber / Green Confidence Checklist (Section 2)", specs[mid:]),
    ]
    level_label = {"L2": "Level 2", "L1": "Level 1", "E3": "Entry Level 3"}[level]
    out_pages = []
    for idx, (box_title, subset) in enumerate(chunks):
        rows_html = ""
        for code, desc, t_num, t_lbl in subset:
            pg = topic_start_pages.get(t_num, "—")
            rows_html += (
                "<tr>"
                f"<td style='padding:1.2mm 1.5mm;border:1px solid #cbd5e1;font-weight:800;color:var(--primary);white-space:nowrap;'>{code}</td>"
                f"<td style='padding:1.2mm 1.8mm;border:1px solid #cbd5e1;'>{desc}</td>"
                f"<td style='padding:1.2mm 1.5mm;border:1px solid #cbd5e1;text-align:center;white-space:nowrap;font-weight:600;'>{t_lbl}</td>"
                f"<td style='padding:1.2mm 1.5mm;border:1px solid #cbd5e1;text-align:center;white-space:nowrap;font-weight:700;color:var(--primary);'>p.{pg}</td>"
                "<td style='padding:1.2mm 1.5mm;border:1px solid #cbd5e1;text-align:center;white-space:nowrap;font-size:8.2pt;'>&#9744; R &nbsp;&#9744; A &nbsp;&#9744; G</td>"
                "</tr>"
            )
        table_html = (
            "<table style='width:100%;border-collapse:collapse;font-size:8.6pt;line-height:1.24;'>"
            "<thead><tr style='background:var(--primary);color:#fff;'>"
            "<th style='padding:1.4mm 1.5mm;text-align:left;width:13mm;'>Code</th>"
            "<th style='padding:1.4mm 1.8mm;text-align:left;'>Official Statutory Subject Content Statement</th>"
            "<th style='padding:1.4mm 1.5mm;text-align:center;width:16mm;'>Topic</th>"
            "<th style='padding:1.4mm 1.5mm;text-align:center;width:13mm;'>Page</th>"
            "<th style='padding:1.4mm 1.5mm;text-align:center;width:29mm;'>Confidence</th>"
            "</tr></thead>"
            f"<tbody>{rows_html}</tbody>"
            "</table>"
        )
        intro_html = (
            f"<p style='font-size:9.3pt;line-height:1.32;margin:0 0 2mm 0;'>"
            f"Tick your confidence for each Pearson Edexcel {level_label} standard after studying and completing Practice drills: "
            f"<b>R (Red)</b> = Revisit theory &bull; <b>A (Amber)</b> = Needs more practice &bull; <b>G (Green)</b> = Exam ready."
            "</p>"
        ) if idx == 0 else (
            f"<p style='font-size:9.3pt;line-height:1.32;margin:0 0 2mm 0;'>"
            f"Continued from Page {page_start}. Use page references to jump straight to any topic or scan the Practice page QR code for its free video lesson."
            "</p>"
        )
        body = (
            K.page_title(
                f"DfE {level_label} Specification &amp; Red / Amber / Green Confidence Checklist ({idx+1}/2)",
                kicker=f"Official Statutory Coverage Map &bull; Page {page_start + idx}",
                badge=f"{level} SPEC",
            )
            + K.box_html(intro_html + table_html, title=box_title)
            + (
                K.tip_pair(
                    "Focus revision on any Red or Amber statements before attempting timed mock papers.",
                    "Every specification statement above maps directly to lessons, worked models, and QR video walkthroughs.",
                    golden_title="Red / Amber / Green Study Tip",
                    watch_title="Complete Spec Coverage",
                )
                if idx == 1 else ""
            )
        )
        out_pages.append(
            K.page(body, header=(book_name, f"Exam Topics Tracker ({idx+1}/2)"), footer=book_name, page_no=page_start + idx)
        )
    return out_pages
