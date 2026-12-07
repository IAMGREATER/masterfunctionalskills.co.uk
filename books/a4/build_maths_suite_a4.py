#!/usr/bin/env python3
"""
books/a4/build_maths_suite_a4.py
=============================================================================
Compiles all 5 Master Functional Skills Mathematics publications in the
upgraded A4 layout:
1. MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf
2. MasterFunctionalSkills_Maths_Level_2_Companion_Workbook.pdf
3. MasterFunctionalSkills_Maths_Level_1_Core_Guide.pdf
4. MasterFunctionalSkills_Maths_Level_1_Companion_Workbook.pdf
5. MasterFunctionalSkills_Maths_Entry_Level_3_Core_Guide.pdf

Upgrades applied:
- Complete 2-column Table of Contents on Page 2 of every book listing all
  Topics / Worksheets, Checkpoints, Case Studies / Workshops, Mock Exams,
  and Reference Sections with exact page numbers
- Dedicated wide-angle 16:9 / landscape thematic photographs with compact
  single-line captions (zero repeated photos within any book, zero portrait
  crops, head-safe object-position framing)
- Granular per-topic, per-worksheet, per-checkpoint, and per-mock Reference
  Section blocks via K.ref_pages() with 0 column/page overflows
- 100% confidentiality compliance (Tutor Subi, 0 forbidden organisation names)
=============================================================================
"""

import os
import sys
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROJECT_DIR / "books" / "maths_builders"))

import a4_kit as K
import book_photo_manifest as bpm
import maths_suite_reference as ref
import maths_companion_unique_data as mcu
import maths_qr as mqr
from maths_l2_visual_components import VISUAL_MATHS_CSS
from maths_l2_strand1 import build_strand1_topic_pages
from maths_l2_strand2 import build_strand2_topic_pages
from maths_l2_strand3 import build_strand3_topic_pages
from maths_l2_extended import build_extended_l2_topic_pages, build_fdp_conversion_drill_page
from maths_l1_visual import build_l1_topic_pages
from maths_l1_extended import build_extended_l1_topic_pages
from maths_e3_visual import build_e3_topic_pages
from maths_l2_companion_drills import build_l2_companion_worksheet_html, L2_DRILL_ANSWER_KEY
from maths_l1_companion_drills import build_l1_companion_worksheet_html, L1_DRILL_ANSWER_KEY
from maths_suite_content import (
    TOPIC_L2_QUESTIONS,
    CHECKPOINT_L2_QUESTIONS,
    MOCK_MATHS_L2_DATA,
    WORKBOOK_L2_DRILLS,
    TOPIC_L1_QUESTIONS,
    CHECKPOINT_L1_QUESTIONS,
    MOCK_MATHS_L1_DATA,
    WORKBOOK_L1_DRILLS,
    TOPIC_E3_QUESTIONS,
    CHECKPOINT_E3_QUESTIONS,
    MOCK_MATHS_E3_DATA,
)

DOWNLOADS = PROJECT_DIR / "assets" / "downloads"
DOCUMENTS = Path("/home/subi/Documents")
COV = K.COVER_DIR


# =============================================================================
# Exclusive 1:1 Book Photo Mappings Loaded from book_photo_manifest.json
# =============================================================================
L2_TOPIC_PHOTOS = {int(k): v for k, v in bpm.get_book_photos("Maths_Level_2_Core_Guide").items()}
# Re-key the 28 manifest topics to the renumbered topic order (12-21 -> 13-22, 22-28 -> 26-32)
_renum = {12: 13, 13: 14, 14: 15, 15: 16, 16: 17, 17: 18, 18: 19, 19: 20, 20: 21, 21: 22,
          22: 26, 23: 27, 24: 28, 25: 29, 26: 30, 27: 31, 28: 32}
L2_TOPIC_PHOTOS = {_renum.get(k, k): v for k, v in L2_TOPIC_PHOTOS.items()}
L2_TOPIC_PHOTOS.update({
    1: "retail_shop/warehouse_stock.jpg",
    2: "charts_data_screens/fancy_ordering_numbers.jpg",
    3: "kitchen_cooking_recipes/baker_flour_dough.jpg",
    12: "construction_trades/electrician_tools.jpg",
    15: "maths_thematic/m4_trapezium_carpark.jpg",
    23: "maths_thematic/m11_grid_map_warehouse.jpg",
    24: "construction_trades/blueprints_plans.jpg",
    25: "home_diy_decorating/architectural_symmetry.jpg",
    26: "charts_data_screens/fancy_averages_distribution.jpg",
    27: "charts_data_screens/analytics_dashboard.jpg",
    30: "charts_data_screens/fancy_pie_chart.jpg",
})
L1_TOPIC_PHOTOS = {int(k): v for k, v in bpm.get_book_photos("Maths_Level_1_Core_Guide").items()}
_l1_renum = {12:17,13:18,14:19,15:20,16:21,17:22,18:23,19:24,20:25,21:26,22:30,23:31,24:32,25:33,26:34,27:35,28:36}
L1_TOPIC_PHOTOS = {_l1_renum.get(k, k): v for k, v in L1_TOPIC_PHOTOS.items()}
L1_TOPIC_PHOTOS.update({
    7: "measuring_tools/fancy_measuring_gauges.jpg",
    8: "charts_data_screens/fancy_percentages_calc.jpg",
    12: "money_shopping_bills/calculator_finance.jpg",
    13: "maths_thematic/m3_bidmas_engineering.jpg",
    14: "maths_l1_comp_extra/ml1w_03.jpg",
    15: "charts_data_screens/fancy_fdp_equivalence.jpg",
    16: "maths_l1_comp_extra/ml1w_05.jpg",
    20: "measuring_tools/tape_measure.jpg",
    21: "measuring_tools/digital_weight_scales.jpg",
    22: "maths_thematic/m9_metric_liquid_capacity.jpg",
    23: "maths_thematic/m4_trapezium_carpark.jpg",
    24: "maths_l1_comp_extra/ml1w_17.jpg",
    25: "measuring_tools/geometric_2d_shapes.jpg",
    27: "maths_l1_comp_extra/ml1w_19.jpg",
    28: "measuring_tools/fancy_3d_shapes.jpg",
    29: "construction_trades/blueprints_plans.jpg",
    31: "charts_data_screens/fancy_bar_chart.jpg",
    32: "maths_thematic/m10_pictogram_cycle_hub.jpg",
    36: "maths_thematic/m7_probability_quality_control.jpg",
    37: "charts_data_screens/fancy_line_graph.jpg",
})
_E3_MANIFEST = {int(k): v for k, v in bpm.get_book_photos("Maths_Entry_Level_3_Core_Guide").items()}
_e3_renum = {12:13,13:14,14:15,15:16,16:17,17:18,18:19,19:20,20:21,21:22,22:23,23:24,24:12}
E3_TOPIC_PHOTOS = {_e3_renum.get(k, k): v for k, v in {kk: _E3_MANIFEST[kk] for kk in range(1, 25)}.items()}
E3_TOPIC_PHOTOS.update({
    1: "retail_shop/warehouse_stock.jpg",
    9: "money_shopping_bills/paying_card.jpg",
    12: "money_shopping_bills/calculator_finance.jpg",
    15: "measuring_tools/digital_weight_scales.jpg",
    16: "maths_thematic/m9_metric_liquid_capacity.jpg",
    18: "measuring_tools/geometric_2d_shapes.jpg",
})
E3_WORKSHOP_PHOTOS = [_E3_MANIFEST[k] for k in range(25, 33)]
E3_WORKSHOP_PHOTOS[0] = "retail_shop/customer_service.jpg"
E3_WORKSHOP_PHOTOS[1] = "e3_thematic/r12_pharmacy_cream.jpg"
E3_WORKSHOP_PHOTOS[4] = "measuring_tools/fancy_3d_shapes.jpg"
E3_WORKSHOP_PHOTOS[6] = "e3_thematic/r4_office_laminator.jpg"
E3_WORKSHOP_PHOTOS[7] = "classroom_studying_adults/adult_learners_class.jpg"
WORKBOOK_L2_PHOTOS = bpm.get_book_photos("Maths_Level_2_Companion_Workbook")
WORKBOOK_L1_PHOTOS = bpm.get_book_photos("Maths_Level_1_Companion_Workbook")
WORKBOOK_L1_PHOTOS[35] = "e3_thematic/r2_community_garden.jpg"


def resolve_maths_photo(rel_path):
    p = K.PHOTO_DIR / rel_path
    if not p.exists():
        raise FileNotFoundError(f"Missing exclusive maths photo on disk: {p}")
    return p.resolve().as_uri()


def maths_hero_banner(rel_path, caption="", height_mm=58):
    """Proportional enlarged split scenario banner with full unwrapped explanation panel."""
    uri = resolve_maths_photo(rel_path)
    return K.split_hero_card(
        uri,
        caption=caption,
        height_mm=max(float(height_mm or 58), 56.0),
        pos="center 22%",
        kicker="MATHEMATICS IN CONTEXT",
        margin="0 0 2.0mm 0",
    )


def maths_paired_scenario(rel_path, caption, right_box_html):
    """
    Rearranges the page to eliminate letterbox cropping:
    Pairs a bold 16:9 medium-to-big scenario picture card side-by-side with
    the statutory formula/scaffold box. Shows 100% of the picture in natural 16:9 ratio.
    """
    uri = resolve_maths_photo(rel_path)
    cap_html = (
        f"<div style='padding:0.95mm 1.6mm;font-size:7.6pt;font-weight:700;line-height:1.25;color:var(--primary);"
        f"background:#eff6ff;border-top:1px solid #bfdbfe;text-align:center;'>{caption}</div>"
    ) if caption else ""
    card_html = (
        f"<div style='background:#ffffff;border:1.5px solid var(--primary);border-radius:6px;overflow:hidden;"
        f"box-shadow:0 1.5px 4px rgba(0,0,0,0.08);display:flex;flex-direction:column;justify-content:flex-start;'>"
        f"<div style='width:100%;flex:1 1 auto;min-height:42mm;overflow:hidden;background:#0f172a;'>"
        f"<img src='{uri}' alt='' style='width:100%;height:100%;object-fit:cover;object-position:center 25%;display:block;'/>"
        f"</div>"
        f"{cap_html}"
        f"</div>"
    )
    return (
        f"<div style='display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;align-items:stretch;margin-bottom:2.2mm;'>"
        f"{card_html}"
        f"<div style='display:flex;flex-direction:column;justify-content:center;'>{right_box_html}</div>"
        f"</div>"
    )


def svg_circle_semicircle_diagram():
    """Crisp SVG diagram showing Radius (r), Diameter (d), Full Circle & Semicircle area."""
    return """
    <div style='background:#ffffff;border:1.5px solid #bfdbfe;border-radius:6px;padding:1.6mm 3mm;margin-bottom:1.4mm;'>
      <div style='font-size:7.6pt;font-weight:800;text-transform:uppercase;letter-spacing:0.6px;color:var(--primary);margin-bottom:0.8mm;'>
        Visual Formula Diagram &bull; Radius (r) vs Diameter (d)
      </div>
      <svg viewBox="0 0 640 132" style="width:100%;height:23mm;display:block;" xmlns="http://www.w3.org/2000/svg">
        <!-- Left: Full Circle -->
        <circle cx="90" cy="60" r="44" fill="#dbeafe" stroke="#002040" stroke-width="2.5"/>
        <!-- Diameter line (dashed) -->
        <line x1="46" y1="60" x2="134" y2="60" stroke="#0f766e" stroke-width="2" stroke-dasharray="5,3"/>
        <!-- Radius line (solid crimson) -->
        <line x1="90" y1="60" x2="121" y2="29" stroke="#dc2626" stroke-width="2.8"/>
        <circle cx="90" cy="60" r="3.5" fill="#002040"/>
        <text x="90" y="122" text-anchor="middle" font-family="Lexend, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#0f766e">d = 7.2 m (full width)</text>
        <text x="142" y="34" font-family="Lexend, Arial, sans-serif" font-size="11" font-weight="800" fill="#dc2626">r = 3.6 m</text>
        <text x="204" y="42" font-family="Montserrat, Arial, sans-serif" font-size="12.5" font-weight="800" fill="#002040">Full Circle</text>
        <text x="204" y="62" font-family="Lexend, Arial, sans-serif" font-size="11" font-weight="600" fill="#1e293b">Radius r = d &divide; 2</text>
        <text x="204" y="81" font-family="Lexend, Arial, sans-serif" font-size="11.5" font-weight="800" fill="#0284c7">Area = &pi; &times; r&sup2;</text>
        <text x="204" y="100" font-family="Lexend, Arial, sans-serif" font-size="10.5" fill="#475569">(Always square r first: r &times; r)</text>

        <!-- Divider -->
        <line x1="382" y1="12" x2="382" y2="126" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4,3"/>

        <!-- Right: Semicircle -->
        <path d="M 412 88 A 50 50 0 0 1 512 88 Z" fill="#dcfce7" stroke="#0f766e" stroke-width="2.5"/>
        <line x1="462" y1="88" x2="462" y2="38" stroke="#dc2626" stroke-width="2.5"/>
        <circle cx="462" cy="88" r="3.5" fill="#0f766e"/>
        <text x="462" y="106" text-anchor="middle" font-family="Lexend, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#0f766e">diameter d</text>
        <text x="468" y="66" font-family="Lexend, Arial, sans-serif" font-size="11" font-weight="800" fill="#dc2626">r</text>
        <text x="530" y="46" font-family="Montserrat, Arial, sans-serif" font-size="12.5" font-weight="800" fill="#0f766e">Semicircle</text>
        <text x="530" y="66" font-family="Lexend, Arial, sans-serif" font-size="11" font-weight="600" fill="#1e293b">Half of a circle</text>
        <text x="530" y="85" font-family="Lexend, Arial, sans-serif" font-size="11.5" font-weight="800" fill="#15803d">Area = (&pi; &times; r&sup2;) &divide; 2</text>
      </svg>
    </div>
    """


def svg_clinical_thermometer_banner(caption):
    """Crisp SVG medical room thermometer diagram replacing AI-garbled station dial."""
    # Scale 10 C to 30 C across x = 60 to 460 (20 degrees -> 20 px per degree)
    ticks = []
    for deg in range(10, 31):
        x = 60 + (deg - 10) * 20
        is_major = (deg % 5 == 0)
        h = 18 if is_major else 10
        ticks.append(f"<line x1='{x}' y1='86' x2='{x}' y2='{86+h}' stroke='#334155' stroke-width='{2 if is_major else 1.2}'/>")
        if is_major:
            ticks.append(f"<text x='{x}' y='120' text-anchor='middle' font-family='Lexend, Arial, sans-serif' font-size='12' font-weight='700' fill='#1e293b'>{deg}&deg;C</text>")
    # 18 C is at x = 60 + 8*20 = 220; 21 C is at x = 60 + 11*20 = 280
    ticks_svg = "".join(ticks)
    return f"""
    <div style='display:grid;grid-template-columns:1.38fr 1fr;gap:3mm;background:#ffffff;border:1.5px solid var(--primary);border-radius:6px;overflow:hidden;margin-bottom:2.2mm;min-height:56mm;'>
      <div style='background:#f8fafc;padding:3mm 3.5mm;display:flex;flex-direction:column;justify-content:center;border-right:1px solid #cbd5e1;'>
        <div style='font-size:8.2pt;font-weight:800;color:var(--primary);text-transform:uppercase;letter-spacing:0.5px;margin-bottom:1.5mm;'>
          Medical Room Wall Thermometer (&deg;C)
        </div>
        <svg viewBox="0 0 510 148" style="width:100%;height:38mm;display:block;" xmlns="http://www.w3.org/2000/svg">
          <!-- Thermometer outer housing -->
          <rect x="24" y="48" width="462" height="32" rx="16" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>
          <!-- Bulb -->
          <circle cx="36" cy="64" r="20" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>
          <!-- Mercury column up to 21 C (x=280) -->
          <rect x="40" y="55" width="240" height="18" rx="4" fill="#dc2626"/>
          <!-- Recommended 18 C marker (x=220) -->
          <line x1="220" y1="22" x2="220" y2="86" stroke="#15803d" stroke-width="2.5" stroke-dasharray="4,3"/>
          <rect x="155" y="4" width="130" height="20" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
          <text x="220" y="18" text-anchor="middle" font-family="Lexend, Arial, sans-serif" font-size="11" font-weight="800" fill="#15803d">Target: 18&deg;C</text>
          <!-- Current 21 C marker (x=280) -->
          <line x1="280" y1="28" x2="280" y2="86" stroke="#b91c1c" stroke-width="2.5"/>
          <rect x="290" y="4" width="150" height="20" rx="4" fill="#fee2e2" stroke="#dc2626" stroke-width="1.5"/>
          <text x="365" y="18" text-anchor="middle" font-family="Lexend, Arial, sans-serif" font-size="11" font-weight="800" fill="#b91c1c">Reading: 21&deg;C</text>
          <!-- Scale ticks -->
          {ticks_svg}
        </svg>
        <div style='font-size:8.4pt;font-weight:700;color:#b91c1c;margin-top:1mm;'>
          Reading = 21&deg;C &nbsp;|&nbsp; Recommended = 18&deg;C &nbsp;|&nbsp; Difference = 3&deg;C too warm
        </div>
      </div>
      <div style='padding:3mm 3.5mm;background:#eff6ff;display:flex;flex-direction:column;justify-content:center;'>
        <div style='font-size:7.6pt;font-weight:800;text-transform:uppercase;letter-spacing:0.6px;color:var(--accent);margin-bottom:1.2mm;'>
          MATHEMATICS IN CONTEXT
        </div>
        <div style='font-size:9.2pt;font-weight:700;line-height:1.38;color:var(--primary);'>
          {caption}
        </div>
      </div>
    </div>
    """


def l2_worked_example_card(title, question, steps, compact=False):
    """Calibrated Maths L2 worked example card allowing two distinct examples per Learn page."""
    pad = "1.7mm 3.2mm" if compact else "2.0mm 3.5mm"
    fs = "9.2pt" if compact else "9.6pt"
    lh = "1.26" if compact else "1.30"
    li_mb = "0.7mm" if compact else "1.0mm"
    q_mb = "1.1mm" if compact else "1.4mm"
    st_html = "".join(
        f"<li style='position:relative;padding-left:7.5mm;margin-bottom:{li_mb};counter-increment:st;'>"
        f"<span style='position:absolute;left:0;top:0.2mm;width:4.8mm;height:4.8mm;border-radius:50%;"
        f"background:var(--light);color:var(--primary);font-weight:800;font-size:8.6pt;display:inline-flex;"
        f"align-items:center;justify-content:center;border:1.2px solid var(--accent);'>{idx}</span>{s}</li>"
        for idx, s in enumerate(steps, 1)
    )
    return (
        f"<div class='box worked' style='padding:{pad};font-size:{fs};line-height:{lh};'>"
        f"<div class='bt' style='font-size:10.3pt;margin-bottom:0.8mm;'><span class='ico' style='width:5mm;height:5mm;font-size:8.5pt;'>&#9998;</span>{title}</div>"
        f"<div class='q' style='margin-bottom:{q_mb};'>{question}</div>"
        f"<ol style='margin:0;padding-left:0;list-style:none;'>{st_html}</ol>"
        f"</div>"
    )


def maths_toc_page(level_label, subtitle, sections_left, sections_right, footer_book):
    """Standard uncluttered 2-column Table of Contents on Page 2."""
    return K.standard_toc_page(
        book_title=level_label,
        level_kicker="Master Functional Skills &bull; Reformed Mathematics",
        subtitle=subtitle,
        sections=sections_left,
        footer_book=footer_book,
        page_no=2,
        cols=2,
        right_sections=sections_right,
    )


def split_mock_sol_blocks(mock_dict):
    """Splits each mock solution at Section B so no single ref_block overflows a column."""
    blocks = []
    for m_idx in sorted(mock_dict.keys()):
        m_title, m_sol = mock_dict[m_idx]
        if "<b>Section B" in m_sol:
            parts = m_sol.split("<b>Section B", 1)
            sec_a_html = parts[0].rstrip("<br>")
            sec_b_html = "<b>Section B" + parts[1]
            blocks.append(K.ref_block(f"{m_title} &bull; Section A", sec_a_html))
            blocks.append(K.ref_block(f"{m_title} &bull; Section B", sec_b_html))
        else:
            blocks.append(K.ref_block(m_title, m_sol))
    return blocks


# =============================================================================
# 1. Maths Level 2 Core Study Guide
# =============================================================================
def build_maths_l2_core():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf")
    print("="*70)

    BOOK = "Maths Level 2 Core Guide"
    front_cov = COV / "maths_l2_core_cover_page-1.png"
    back_cov = COV / "maths_l2_core_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    # p1: Front Cover
    pages.append(K.front_cover(front_cov))
    # p2: Placeholder for 2-Column Table of Contents
    pages.append(None)
    # p3-p4: Placeholders for Official Specification Checklist & Red / Amber / Green Confidence Checklist
    pages.append(None)
    pages.append(None)

    # 28 Two-Page Topics = 56 pages (p3 to p58)
    TOPICS_L2 = [
        # Strand 1: Number & Number Systems (12 topics)

        (1, "Place Value, Ordering & Large Numbers", "Number &bull; Standard N1", "office desk laptop paperwork",
         "In large numbers up to 1,000,000, each digit column represents a power of ten. Use commas or spaces between thousands.",
         "Separate digits into groups of three from the right: Millions, Thousands, Units.",
         "A warehouse records 425,800 units in Q1 and 389,950 units in Q2. How many more in Q1?",
         ["Align columns: 425,800 - 389,950", "Perform column subtraction with borrowing", "Difference = <b>35,850 units</b>"],
         "Always align digits by their place value, never by the leftmost digit.", "Don't confuse hundred thousands with millions."),
        (2, "Negative Numbers & Financial Balances", "Number &bull; Standard N2", "calculator finance bills money",
         "Negative numbers represent values below zero (bank overdrafts, temperatures, sea level). Adding a negative is subtraction.",
         "Positive + Positive = Positive. Positive + Negative = Subtract smaller from larger.",
         "A business account is at -£1,450. A client pays £3,200, then bills of £850 and £1,120 are debited.",
         ["Start: -£1,450 + £3,200 = +£1,750", "Deduct bills: £1,750 - £850 = £900", "Deduct staff: £900 - £1,120 = <b>-£220</b> (Overdraft)"],
         "Moving right on the number line increases value; moving left decreases value.", "Subtracting a negative becomes an addition: 5 - (-3) = 8."),
        (3, "Fraction Operations & Mixed Numbers", "Number &bull; Standard N3", "kitchen cooking scales recipe",
         "Fractions represent equal parts of a whole. To add or subtract, you MUST find a common denominator.",
         "Multiply fractions: multiply numerators together, then denominators together. Divide: flip second fraction and multiply.",
         "Calculate 2 1/4 + 1 2/3 for a catering recipe calculation.",
         ["Convert to improper: 9/4 + 5/3", "Common denominator 12: 27/12 + 20/12 = 47/12", "Convert to mixed: <b>3 11/12</b>"],
         "Always convert mixed numbers to improper fractions before multiplying or dividing.", "Never add denominators together: 1/2 + 1/2 is not 2/4!"),
        (4, "Percentages of Amounts & Multipliers", "Number &bull; Standard N4", "supermarket retail shelves groceries",
         "Percent means 'out of 100'. Use single-step decimal multipliers to calculate percentage changes efficiently.",
         "Percentage increase: Multiplier = 1 + (percentage / 100). Decrease: Multiplier = 1 - (percentage / 100).",
         "An operative earns £24,500. They receive a 4.5% cost of living pay rise. What is the new salary?",
         ["Multiplier for 4.5% increase = 1.045", "Calculation: £24,500 x 1.045", "New salary = <b>£25,602.50</b>"],
         "Use decimal multipliers for calculator questions to save time and reduce errors.", "Check if question asks for the INCREASE or the FINAL TOTAL."),
        (5, "Reverse Percentages & Original Value", "Number &bull; Standard N5", "retail shop till payment",
         "Reverse percentage problems give you the value AFTER an increase or decrease and ask for the ORIGINAL value.",
         "Original Value = Final Value / Multiplier. NEVER just calculate the percentage of the final value!",
         "A laptop is on sale for £468 after a 20% discount. What was the original price before the sale?",
         ["After 20% off, £468 represents 80% of original price (0.80 multiplier)", "Calculation: £468 / 0.80", "Original price = <b>£585.00</b>"],
         "Always divide by the percentage multiplier to work backwards to the original 100%.", "Do NOT add 20% of £468 (£93.60) — that gives the wrong answer (£561.60)."),
        (6, "Compound Interest, Tax & Depreciation", "Number &bull; Standard N6", "analytics dashboard charts screen",
         "Compound interest adds interest to both the starting sum and past interest. Tax and budgeting work out deductions from earnings.",
         "Final Amount = Start x (1 + r)^n. Net Pay = Gross Pay - Income Tax - National Insurance.",
         "A healthcare worker invests £5,000 in a savings bond paying 3.2% compound interest per year for 3 years.",
         ["Multiplier = 1.032", "Formula: £5,000 x (1.032)^3", "£5,000 x 1.099105 = <b>£5,495.52</b>"],
         "Apply the multiplier repeatedly or use the power key (x^y) on your calculator.", "Simple interest gives less than compound interest over multiple years."),
        (7, "Ratio Division in 2 & 3 Parts", "Number &bull; Standard N7", "construction builder measuring site",
         "Ratios show relative sizes of quantities. To divide into a ratio, find the value of one part.",
         "Step 1: Add ratio parts. Step 2: Total amount / Total parts = 1 part. Step 3: Multiply by each ratio part.",
         "Concrete is mixed in the ratio cement : sand : gravel = 1 : 2 : 4. How much sand is needed for 840 kg of mix?",
         ["Total parts: 1 + 2 + 4 = 7 parts", "Value of 1 part: 840 kg / 7 = 120 kg", "Sand (2 parts): 2 x 120 kg = <b>240 kg</b>"],
         "Always check your answers sum back to the original total (120 + 240 + 480 = 840).", "Read the order of terms carefully: cement : sand : gravel."),
        (8, "Direct & Inverse Proportion", "Number &bull; Standard N8", "kitchen cooking scales recipe",
         "Direct proportion: as one increases, the other increases at the same rate. Inverse: as one increases, the other decreases.",
         "Direct: find unitary value (value for 1) then multiply. Inverse: Total work = workers x days = constant.",
         "It takes 4 decorators 6 days to paint an office block. How long would it take 3 decorators?",
         ["Total work required = 4 decorators x 6 days = 24 worker-days", "Time for 3 decorators = 24 worker-days / 3 decorators", "Total time = <b>8 days</b>"],
         "More workers means FEWER days: inverse proportion always multiplies to a constant product.", "Direct proportion problems maintain a constant ratio (division)."),
        (9, "Decimals & Money Calculations", "Number &bull; Standard N9", "receipts invoice checking audit",
         "Decimals represent tenths, hundredths, and thousandths. Money is always rounded to 2 decimal places (£0.00).",
         "Align decimal points vertically for addition and subtraction. For multiplication, count total decimal places.",
         "An operative buys 14.5 metres of cabling at £2.64 per metre plus VAT at 20%.",
         ["Cable cost: 14.5 x £2.64 = £38.28", "Add 20% VAT: £38.28 x 1.20 = £45.936", "Rounded to 2 decimal places = <b>£45.94</b>"],
         "Always include two decimal places for currency answers (write £45.90, not £45.9).", "Round down only at the very final step of your multi-step calculation."),
        (10, "Order of Operations (BIDMAS)", "Number &bull; Standard N10", "calculator finance bills money",
         "Calculations must follow the agreed order: Brackets, Indices (powers), Division/Multiplication, Addition/Subtraction.",
         "Work inside brackets first, then powers/roots, then left-to-right for division/multiplication.",
         "Work out the warehouse cost formula: (180 - 4 x 5^2) / 2.",
         ["Indices first: 5^2 = 25", "Multiplication: 4 x 25 = 100", "Brackets: 180 - 100 = 80", "Division: 80 / 2 = <b>40</b>"],
         "Calculators without bracket keys work left to right; enter BIDMAS steps one by one.", "Division and multiplication have equal priority — work left to right."),
        (11, "Estimation & Approximation", "Number &bull; Standard N11", "warehouse stock inventory boxes",
         "Estimation rounds every number in a sum to 1 significant figure to check if an answer is sensible.",
         "Round each number to 1 significant figure BEFORE doing the calculation.",
         "Estimate the cost of 48.7 hours of plant machinery hire at £31.25 per hour.",
         ["Round 48.7 to 1 sig fig = 50", "Round £31.25 to 1 sig fig = £30", "Estimated calculation = 50 x £30 = <b>£1,500</b>"],
         "Do not work out the exact answer first and then round it — round BEFORE calculating.", "Estimation is a great way to check your answers in Section A."),

        (12, "Formulas in Words & Letters (Substitution)", "Number &bull; Standard N12", "calculator finance bills money",
         "Formulas use words or letters to show how amounts link together. Put numbers in place of letters and follow BIDMAS.",
         "3n = 3 x n; 2(l + w) = 2 x (l + w); t^2 = t x t.",
         "Use C = 25h + 40 when h = 3.",
         ["Substitute h = 3: 25(3) + 40", "75 + 40 = <b>115</b>"],
         "Always follow BIDMAS inside formulas: do powers and brackets before multiplying and adding.", "Never multiply the fixed call-out charge by the number of hours."),

        # Strand 2: Measures, Shapes & Space (13 topics)

        (13, "Metric & Imperial Conversions", "Measure &bull; Standard M13", "tape measure centimetres metric",
         "Functional skills requires converting between metric units (mm, cm, m, km; g, kg; ml, l) and key imperial benchmarks.",
         "Key imperial equivalences: 1 inch = 2.54 cm; 1 foot = 30 cm; 1 kg = 2.2 lbs; 1 gallon = 4.5 litres; 5 miles = 8 km.",
         "A patient weighs 14 stone 5 lbs in clinic. Convert this weight into kilograms.",
         ["Total pounds: (14 x 14) + 5 = 196 + 5 = 201 lbs", "Convert lbs to kg: 201 / 2.2", "Weight = <b>91.36 kg</b>"],
         "Check whether your conversion factor requires multiplying or dividing.", "Remember: 1 stone = 14 pounds (lbs)."),
        (14, "Compound Units: Speed, Density & Rates of Pay", "Measure &bull; Standard M14", "travel transport commute",
         "Speed is how fast something moves: Speed = Distance &divide; Time. Density = Mass &divide; Volume. Pay = Hourly Rate &times; Hours.",
         "Speed triangle: Put Distance (D) at the top, Speed (S) and Time (T) at the bottom. Cover S to get D &divide; T.",
         "A delivery van travels 145 miles from Birmingham to London in 2 hours 45 minutes. Find average speed.",
         ["Convert 45 mins to decimal hours: 45 &divide; 60 = 0.75 hours", "Total time = 2.75 hours", "Speed = 145 &divide; 2.75 = <b>52.7 mph</b>"],
         "Always convert minutes to decimal hours by dividing by 60 (2 hours 45 mins is 2.75h, NOT 2.45h!).", "Density is measured in g/cm³ or kg/m³."),
        (15, "Perimeter of Composite 2D Shapes", "Measure &bull; Standard M15", "flooring measuring dimensions area",
         "Perimeter is the total boundary distance around the outside edge of a 2D shape.",
         "Find all missing horizontal and vertical side lengths first, then sum all outer edges.",
         "An L-shaped industrial yard has outer dimensions 18 m by 14 m with an inset section 7 m by 6 m.",
         ["Missing horizontal = 18 - 7 = 11 m", "Missing vertical = 14 - 6 = 8 m", "Perimeter = 18 + 14 + 7 + 6 + 11 + 8 = <b>64 m</b>"],
         "Do not include interior dashed boundary lines in perimeter totals.", "Tick off each side as you sum it to avoid missing any edge."),
        (16, "Circumference of Circles", "Measure &bull; Standard M16", "measuring tools digital scales",
         "Circumference is the distance around the outside edge of a circle: Circumference = 3.142 &times; diameter.",
         "If you are given the radius, double it first to get the diameter: diameter = 2 &times; radius.",
         "A circular roundabout has a diameter of 24 metres. Calculate its outer circumference.",
         ["Formula: Circumference = 3.142 &times; diameter", "Calculation: 3.142 &times; 24 m", "Circumference = <b>75.41 metres</b>"],
         "For a semi-circle perimeter: calculate (3.142 &times; diameter &divide; 2) + diameter (don't forget to add the flat straight edge!).", "Remember: Circumference = 3.142 &times; diameter."),
        (17, "Area of Rectangles, Triangles & Parallelograms", "Measure &bull; Standard M17", "paint roller wall decorating",
         "Area is the flat surface space inside a 2D shape, measured in square units (cm², m²).",
         "Rectangle = length &times; width. Triangle = (base &times; height) &divide; 2. Parallelogram = base &times; height.",
         "A triangular warehouse roof gable has a base of 8.4 m and perpendicular vertical height of 3.5 m.",
         ["Formula: Triangle Area = (base &times; height) &divide; 2", "Calculation: (8.4 &times; 3.5) &divide; 2 = 29.4 &divide; 2", "Area = <b>14.7 m²</b>"],
         "Always use the upright vertical height at 90°, NEVER the slanted sloping side!", "For triangles, always divide by 2 at the end."),
        (18, "Area of Trapeziums & Composite Shapes", "Measure &bull; Standard M18", "blueprints plans architecture scale",
         "Trapezium area = ((a + b) &divide; 2) &times; h, where a and b are the parallel sides and h is the upright height.",
         "Split complex composite shapes into separate rectangles and triangles, find each area, then add together.",
         "A car park space is a trapezium with parallel sides 4.5 m and 6.5 m and perpendicular width 2.8 m.",
         ["Sum of parallel sides: 4.5 + 6.5 = 11.0 m", "Average: 11.0 &divide; 2 = 5.5 m", "Area: 5.5 &times; 2.8 = <b>15.4 m²</b>"],
         "Add the two parallel edges first, divide by 2, then multiply by the perpendicular distance.", "For L-shapes, draw a dashed line and label sections 'Shape A' and 'Shape B'."),
        (19, "Area of Circles & Semicircles", "Measure &bull; Standard M19", "kitchen scales baking ingredients",
         "Area of a circle: Circle Area = π r² = 3.142 &times; r² (where the ² symbol means squared: r² = radius &times; radius). Multiply the radius by itself (r²) first, then multiply by 3.142.",
         "If you are given the diameter, halve it first to get the radius: radius = diameter &divide; 2. Semicircle area = (π r²) &divide; 2 = (3.142 &times; r²) &divide; 2.",
         "A circular patio has a diameter of 7.2 metres. Calculate its total paved surface area.",
         ["Halve diameter to get radius: 7.2 &divide; 2 = 3.6 m", "Square radius (r² = r &times; r): 3.6² = 3.6 &times; 3.6 = 12.96", "Area: π r² = 3.142 &times; 12.96 = <b>40.72 m²</b>"],
         "Always square the radius (r² = radius &times; radius) before multiplying by 3.142.", "Do NOT use diameter in the area calculation — always halve to radius first!"),
        (20, "Surface Area of 3D Prisms & Cylinders", "Measure &bull; Standard M20", "diy tools box homeowner",
         "Total surface area is the sum of the areas of all external faces of a 3D solid.",
         "Cuboid: 2(lw + lh + wh). Cylinder: 2πr² + πdh = (2 &times; 3.142 &times; r²) + (3.142 &times; d &times; h), where r² means r &times; r [two circular ends + curved rectangle].",
         "A cylindrical storage water tank has radius 1.5 m and height 4 m. Calculate total surface area.",
         ["Two circular ends: 2 &times; π r² = 2 &times; 3.142 &times; 1.5² = 2 &times; 3.142 &times; 2.25 = 14.14 m²", "Curved side: π &times; d &times; h = 3.142 &times; 3 &times; 4 = 37.70 m²", "Total surface area = 14.14 + 37.70 = <b>51.84 m²</b>"],
         "The ² symbol means squared (r² = r &times; r). Check if a cylinder is OPEN at one or both ends!", "Surface area is measured in m²; volume is measured in m³."),
        (21, "Volume of Cuboids, Prisms & Cylinders", "Measure &bull; Standard M21", "warehouse worker stock boxes",
         "Volume is the 3D space inside a solid: Volume = Cross-Sectional Area x Length. Units are cubic (³, where x³ = x &times; x &times; x).",
         "Cuboid = l &times; w &times; h. Triangular prism = 1/2 &times; b &times; h &times; length. Cylinder = π r² h = 3.142 &times; r² &times; h (where r² = r &times; r).",
         "A swimming pool is 25 m long, 10 m wide, with an average depth of 1.8 m. Calculate water volume.",
         ["Volume of cuboid = 25 x 10 x 1.8", "Calculation = 250 x 1.8 = 450 m³", "Convert to litres (1 m³ = 1,000 litres): <b>450,000 litres</b>"],
         "Prism volume rule: Find the front face area first, then multiply by the 3D depth/length.", "Remember: 1 cm³ = 1 ml, 1,000 cm³ = 1 litre, 1 m³ = 1,000 litres."),
        (22, "Scale Drawings, Maps & Scale Diagrams", "Measure &bull; Standard M22", "compass direction navigation bearings",
         "Scale drawings show real distances in proportion. A 1 : 50 scale means 1 cm on paper equals 50 cm in real life.",
         "Paper to real: multiply by the scale number. Real to paper: change metres to cm (x 100), then divide by the scale number.",
         "A map has a scale of 1 : 25,000. Two villages are 6.4 cm apart on the map. Find real distance in km.",
         ["Real distance in cm: 6.4 x 25,000 = 160,000 cm", "Convert to metres: 160,000 / 100 = 1,600 m", "Convert to kilometres: 1,600 / 1,000 = <b>1.6 km</b>"],
         "Always scale length and width into real metres BEFORE multiplying to find area.", "Scale 1 : 50 means 1 cm on paper represents 50 cm (0.5 m) in real life."),

        (23, "2D Coordinates (All 4 Quadrants & Midpoints)", "Measure &bull; Standard M23", "blueprints plans architecture scale",
         "Coordinates (x, y) locate points across all four positive and negative areas around the origin (0, 0).",
         "Midpoint = ((x1 + x2)/2, (y1 + y2)/2).",
         "Find midpoint of (-4, -2) and (2, 4).",
         ["x = (-4+2)/2 = -1; y = (-2+4)/2 = 1", "Midpoint = <b>(-1, 1)</b>"],
         "Always read the horizontal x-number FIRST, then the vertical y-number SECOND.", "Watch minus signs carefully: (-4, 2) goes 4 LEFT and 2 UP."),
        (24, "Plans, Elevations & 3D Nets", "Measure &bull; Standard M24", "construction builder measuring site",
         "Plans and elevations show 3D solids from above (Plan), straight ahead (Front), and side (Side Elevation). Nets unfold 3D shapes into flat 2D faces.",
         "Cuboid net = 6 rectangles; Triangular prism = 3 rectangles + 2 triangles; Cylinder = 2 circles + 1 rectangle (width = 3.142 x d).",
         "Find curved panel width for cylinder d = 20 cm.",
         ["Width = pi x d = 3.14 x 20", "<b>62.8 cm</b>"],
         "Check whether the scale is 1 square = 1 m or 1 square = 0.5 m before drawing elevations.", "Count faces on a net before folding: opposite faces on a cuboid never touch each other."),
        (25, "Angles in 2D & 3D Shapes", "Measure &bull; Standard M25", "compass direction navigation bearings",
         "Straight line = 180 deg, around a point = 360 deg, triangle = 180 deg, four-sided shape = 360 deg.",
         "Isosceles triangles have 2 equal base angles. Right angle = 90 deg.",
         "Find the fourth angle in a patio with corners 90 deg, 90 deg, 115 deg.",
         ["360 - (90 + 90 + 115) = <b>65 deg</b>"],
         "Always write a short reason (e.g. 'Angles on a straight line add to 180 deg') to earn full method marks.", "Check whether a question asks for an inside angle or an outside straight-line angle."),

        # Strand 3: Handling Information & Data (7 topics)

        (26, "Mean, Median, Mode & Range", "Data &bull; Standard D26", "analytics dashboard charts screen",
         "Averages summarise a data set: Mean = Total / Count; Median = middle number; Mode = most frequent; Range = spread.",
         "Order data from smallest to largest BEFORE finding the median. If even number of values, average the middle two.",
         "Seven delivery drivers log their daily deliveries: 18, 24, 21, 19, 32, 21, 26. Find mean and median.",
         ["Mean: (18+24+21+19+32+21+26) / 7 = 161 / 7 = <b>23 deliveries</b>", "Ordered: 18, 19, 21, <b>21</b>, 24, 26, 32", "Median = <b>21</b>, Mode = <b>21</b>, Range = 32 - 18 = <b>14</b>"],
         "Range is a measure of SPREAD/CONSISTENCY, NOT an average. A smaller range means more consistent.", "Outliers (extreme high/low values) distort the mean, but not the median."),
        (27, "Grouped Frequency Tables & Estimated Mean", "Data &bull; Standard D27", "tablet spreadsheet columns data",
         "When continuous data is grouped into classes, calculate the midpoints to estimate the mean value.",
         "Step 1: Find midpoint of each class. Step 2: Multiply midpoint x frequency (f x x). Step 3: Sum(f x x) / Sum(f).",
         "Hospital waiting times: 0-10 mins (f=12), 10-20 mins (f=24), 20-30 mins (f=14). Estimate the mean wait time.",
         ["Midpoints: 5, 15, 25", "f x x: (12 x 5) + (24 x 15) + (14 x 25) = 60 + 360 + 350 = 770", "Sum of frequencies: 12 + 24 + 14 = 50", "Estimated mean: 770 / 50 = <b>15.4 minutes</b>"],
         "Always divide by total frequency (number of patients/items), NEVER by the number of rows!", "It is an ESTIMATED mean because the exact individual raw values inside each group are unknown."),
        (28, "Scatter Graphs & Correlation", "Data &bull; Standard D28", "analytics dashboard charts screen",
         "Scatter graphs show the relationship between two variables. Correlation can be positive, negative, or zero.",
         "Line of best fit: Draw a straight line through the balance of points, with equal points above and below.",
         "A garage plots vehicle age (years) against sale price (£). Points slope downwards from top-left to bottom-right.",
         ["Correlation: <b>Negative correlation</b> (as age increases, price decreases)", "Use the line of best fit to predict the price of a 4-year-old vehicle", "Read across from 4 on the horizontal axis to the line, then to the price axis"],
         "Do not force your line of best fit through the origin (0, 0) unless the data requires it.", "Correlation does not prove causation: two variables may be linked by an external factor."),
        (29, "Two-Way Frequency Tables", "Data &bull; Standard D29", "tablet spreadsheet columns data",
         "Two-way tables categorise data across two different variables. Every row total and column total must sum correctly.",
         "Fill in missing cells by subtracting known values from row or column totals.",
         "A clinic records 120 patients: 70 females (45 vaccinated) and 50 males (25 vaccinated). Find unvaccinated males.",
         ["Unvaccinated males = Total males - Vaccinated males = 50 - 25 = <b>25</b>", "Total vaccinated = 45 + 25 = 70", "Total unvaccinated = 120 - 70 = 50 (25 female + 25 male)"],
         "Check that the grand total in the bottom-right corner matches both row and column sums.", "Two-way tables are frequently paired with probability questions in Section B exams."),
        (30, "Pie Charts: Calculating Angles & Frequencies", "Data &bull; Standard D30", "analytics dashboard charts screen",
         "A full circle is 360°. Each category's sector angle represents its proportion of the total frequency.",
         "Angle per item = 360° / Total frequency. Sector angle = Category frequency x Angle per item.",
         "A survey of 180 employees asks for their commute method: 72 drive, 54 train, 36 bus, 18 walk. Find angle for train.",
         ["Degrees per person: 360° / 180 = 2° per employee", "Train sector angle: 54 x 2° = <b>108°</b>", "Drive = 144°, Bus = 72°, Walk = 36° (Total: 144+108+72+36 = 360°)"],
         "Always check all sector angles add up to exactly 360°.", "Use a protractor carefully from the centre point and align the baseline with 0°."),
        (31, "Single & Combined Event Probability", "Data &bull; Standard D31", "everyday objects lifestyle",
         "Probability measures how likely an event is to occur, on a scale from 0 (impossible) to 1 (certain).",
         "P(event) = Number of successful outcomes / Total number of possible outcomes. P(not event) = 1 - P(event).",
         "A quality control batch has 450 items: 18 are defective. Find the probability of choosing a NON-defective item.",
         ["Non-defective items = 450 - 18 = 432", "Probability = 432 / 450 = 48 / 50 = <b>0.96</b> (or 96% / 24/25)"],
         "Probabilities can be written as fractions, decimals, or percentages, but NEVER as ratios!", "The probabilities of all possible outcomes always add up to 1."),
        (32, "Probability Tree Diagrams & Independent Events", "Data &bull; Standard D32", "analytics dashboard charts screen",
         "Tree diagrams display all possible outcomes for sequential events. Multiply along branches for combined probability.",
         "Independent events do not affect each other. Multiply probabilities: P(A and B) = P(A) x P(B).",
         "A machine has a 0.05 probability of component failure on Run 1 and 0.05 on Run 2. Find probability BOTH fail.",
         ["Multiply branch probabilities: 0.05 x 0.05", "Calculation: <b>0.0025</b> (or 0.25% / 1 in 400)"],
         "Multiply ALONG branches (AND rule); ADD across separate end branches (OR rule).", "Check that the probabilities on any set of branching lines add up to 1.0."),

    ]

    p_curr = 5
    topic_start_pages = {}
    fdp_drill_page = 5
    for u in TOPICS_L2:
        (t_num, title, kicker, p_kw, idea, formula, ex_q, ex_steps, g_rule, w_rule) = u
        topic_start_pages[t_num] = p_curr
        photo_rel = L2_TOPIC_PHOTOS[t_num]

        # --- Multi-Page Website-Style Visual Learn & Worked Exam Models ---
        if t_num <= 11:
            learn_pages = build_strand1_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        elif 13 <= t_num <= 22:
            learn_pages = build_strand2_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        elif t_num >= 26:
            learn_pages = build_strand3_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        else:
            learn_pages = build_extended_l2_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)

        for hdr_sub, page_body in learn_pages:
            pages.append(K.page(page_body, header=(BOOK, f"Topic {t_num} &bull; {hdr_sub}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        # --- Right Page: Guided Practice ---
        p_qs = TOPIC_L2_QUESTIONS[t_num]
        right_body = (
            K.page_title(f"{title}: Practice Drills", kicker=f"Topic {t_num} &bull; Your Workspace", badge="P")
            + K.practice_stack(p_qs, answer_label=None)
            + mqr.qr_video_strip("L2", t_num, title)
        )
        pages.append(K.page(right_body, header=(BOOK, f"Topic {t_num} &bull; Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        if t_num == 4:
            fdp_drill_page = p_curr
            fdp_hdr, fdp_body = build_fdp_conversion_drill_page()
            pages.append(K.page(fdp_body, header=(BOOK, f"Topics 3&ndash;4 &bull; {fdp_hdr}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # p59-70: 3 End-of-Strand 4-Page Checkpoints = 12 pages
    cp_start_pages = {}
    checkpoints = [
        ("Strand 1: Number &amp; Number Systems Checkpoint", "Number", 25),
        ("Strand 2: Measures, Shapes &amp; Space Checkpoint", "Measures &amp; Shapes", 35),
        ("Strand 3: Handling Information &amp; Data Checkpoint", "Handling Data", 25)
    ]
    for c_idx, (c_title, c_strand, c_marks) in enumerate(checkpoints):
        cp_start_pages[c_idx + 1] = p_curr
        for cp_page in range(4):
            cp_body = (
                K.page_title(f"{c_title} &bull; Part {cp_page+1} of 4",
                             kicker=f"Checkpoint Assessment &bull; {c_strand} &bull; Page {cp_page+1}/4",
                             badge=f"CP{c_idx+1}")
                + K.practice_stack(CHECKPOINT_L2_QUESTIONS[(c_idx, cp_page)], start=cp_page*3+1, answer_label=None)
            )
            pages.append(K.page(cp_body, header=(BOOK, f"Checkpoint {c_idx+1} &bull; {c_strand}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # 2 Full Practice Exams (16 pages: 8 pages per exam, 16 + 48 = 64 marks)
    mock_start_pages = {}
    for m_idx in range(2):
        mock_start_pages[m_idx + 1] = p_curr
        # Section A: Non-Calculator (3 pages, 16 marks)
        for sa_p in range(3):
            inst_a = (
                "<div style='background:#fef2f2;border:1.5px solid #fca5a5;border-left:4px solid #dc2626;"
                "border-radius:6px;padding:2mm 3mm;margin-bottom:2mm;font-size:8.8pt;color:#7f1d1d;'>"
                "<b>Section A Instructions:</b> Time allowed: <b>25 minutes</b> &bull; Total marks: <b>16 marks</b> &bull; "
                "<b>Do NOT use a calculator.</b> Show all your working clearly.</div>"
                if sa_p == 0 else ""
            )
            sa_body = (
                K.page_title(f"Practice Exam {m_idx+1} &bull; Section A (Non-Calculator)",
                             kicker=f"Exam-Style Practice &bull; Part {sa_p+1} of 3 &bull; 25 Mins &bull; 16 Marks &bull; No Calculator",
                             badge=f"M{m_idx+1}A")
                + inst_a
                + K.practice_stack(MOCK_MATHS_L2_DATA[m_idx]["sec_a"][sa_p], start=sa_p*2+1, answer_label=None)
            )
            pages.append(K.page(sa_body, header=(BOOK, f"Practice Exam {m_idx+1} &bull; Section A"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        # Section B: Calculator Allowed (5 pages, 48 marks)
        for sb_p in range(5):
            inst_b = (
                "<div style='background:#f0f9ff;border:1.5px solid #bae6fd;border-left:4px solid #0284c7;"
                "border-radius:6px;padding:2mm 3mm;margin-bottom:2mm;font-size:8.8pt;color:#0c4a6e;'>"
                "<b>Section B Instructions:</b> Time allowed: <b>1 hour 20 minutes</b> &bull; Total marks: <b>48 marks</b> &bull; "
                "<b>Calculator allowed.</b> Show all steps, units, and a check where asked.</div>"
                if sb_p == 0 else ""
            )
            sb_body = (
                K.page_title(f"Practice Exam {m_idx+1} &bull; Section B (Calculator Allowed)",
                             kicker=f"Exam-Style Practice &bull; Part {sb_p+1} of 5 &bull; 1 hr 20 mins &bull; 48 Marks &bull; Calculator Allowed",
                             badge=f"M{m_idx+1}B")
                + inst_b
                + K.practice_stack(MOCK_MATHS_L2_DATA[m_idx]["sec_b"][sb_p], start=sb_p*2+7, answer_label=None)
            )
            pages.append(K.page(sb_body, header=(BOOK, f"Practice Exam {m_idx+1} &bull; Section B"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # Reference Section via K.ref_pages (Cohesive Lexend house style)
    ref_start_page = p_curr
    ref_blocks = []
    for t_idx in range(1, 33):
        t_title, t_sol = ref.MATHS_L2_TOPIC_SOLUTIONS[t_idx]
        ref_blocks.append(K.ref_block(t_title, t_sol))
        if t_idx == 4 and "fdp" in ref.MATHS_L2_TOPIC_SOLUTIONS:
            fdp_t, fdp_s = ref.MATHS_L2_TOPIC_SOLUTIONS["fdp"]
            ref_blocks.append(K.ref_block(fdp_t, fdp_s))
    for cp_i in (1, 2, 3):
        cp_title, cp_sol = ref.MATHS_L2_CHECKPOINT_SOLUTIONS[cp_i]
        ref_blocks.append(K.ref_block(cp_title, cp_sol))
    ref_blocks.extend(split_mock_sol_blocks(ref.MATHS_L2_MOCK_SOLUTIONS))
    if "<b>Measures" in ref.MATHS_L2_FORMULAS:
        f_p1, f_p2 = ref.MATHS_L2_FORMULAS.split("<b>Measures", 1)
        ref_blocks.append(K.ref_block("Level 2 Key Formulas (Number &amp; Finance)", f_p1))
        ref_blocks.append(K.ref_block("Level 2 Key Formulas (Measures, Shapes &amp; Data)", "<p style='margin:0;'><b>Measures" + f_p2))
    else:
        ref_blocks.append(K.ref_block("Level 2 Key Formulas &amp; Conversions", ref.MATHS_L2_FORMULAS))
    g_l2 = ref.MATHS_L2_GLOSSARY
    ref_blocks.append(K.ref_block("Plain-English Maths Glossary (Part 1)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l2[:6])))
    ref_blocks.append(K.ref_block("Plain-English Maths Glossary (Part 2)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l2[6:12])))
    ref_blocks.append(K.ref_block("Plain-English Maths Glossary (Part 3)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l2[12:])))
    l2_index_page_map = {
        "Angles in 2D & 3D shapes": topic_start_pages[25],
        "Area of 2D shapes": topic_start_pages[17],
        "Area of circle": topic_start_pages[19],
        "Averages (mean, median, mode)": topic_start_pages[26],
        "BIDMAS / order of operations": topic_start_pages[10],
        "Checkpoints (Number, Shapes, Data)": cp_start_pages[1],
        "Circumference of circle": topic_start_pages[16],
        "Compound interest & tax": topic_start_pages[6],
        "Coordinates (4 quadrants & midpoints)": topic_start_pages[23],
        "Density, mass, volume": topic_start_pages[14],
        "Depreciation": topic_start_pages[6],
        "Estimated mean from grouped data": topic_start_pages[27],
        "Estimation and rounding": topic_start_pages[11],
        "FDP conversions & ordering": fdp_drill_page,
        "Formulas & substitution": topic_start_pages[12],
        "Fractions (arithmetic & mixed)": topic_start_pages[3],
        "Frequency tables": topic_start_pages[29],
        "Maps and scale diagrams": topic_start_pages[22],
        "Metric & imperial conversions": topic_start_pages[13],
        "Mock practice exams": mock_start_pages[1],
        "Negative numbers": topic_start_pages[2],
        "Nets of 3D shapes": topic_start_pages[24],
        "Percentages & multipliers": topic_start_pages[4],
        "Perimeter of composite shapes": topic_start_pages[15],
        "Pie charts": topic_start_pages[30],
        "Plans & elevations": topic_start_pages[24],
        "Probability & trees": topic_start_pages[31],
        "Range and data comparison": topic_start_pages[26],
        "Rates of pay & overtime": topic_start_pages[14],
        "Ratio division (2 & 3 parts)": topic_start_pages[7],
        "Reverse percentages": topic_start_pages[5],
        "Scatter graphs & correlation": topic_start_pages[28],
        "Speed, distance, time": topic_start_pages[14],
        "Surface area of 3D solids": topic_start_pages[20],
        "Two-way tables": topic_start_pages[29],
        "Volume of prisms and cylinders": topic_start_pages[21],
    }
    ix_html_1 = ""
    for letter, entries in ref.MATHS_L2_INDEX[:7]:
        for t, _ in entries:
            assert t in l2_index_page_map, f"Unmapped L2 index entry: {t}"
        items = "".join(f"<div class='ix'><span>{t}</span><span>{l2_index_page_map[t]}</span></div>" for t, p in entries)
        ix_html_1 += f"<div class='ix-letter'>{letter}</div>{items}"
    ref_blocks.append(K.ref_block("Topic Index (A–M)", ix_html_1))
    ix_html_2 = ""
    for letter, entries in ref.MATHS_L2_INDEX[7:]:
        for t, _ in entries:
            assert t in l2_index_page_map, f"Unmapped L2 index entry: {t}"
        items = "".join(f"<div class='ix'><span>{t}</span><span>{l2_index_page_map[t]}</span></div>" for t, p in entries)
        ix_html_2 += f"<div class='ix-letter'>{letter}</div>{items}"
    ref_blocks.append(K.ref_block("Topic Index (N–V)", ix_html_2))

    ref_page_list = K.ref_pages("Worked Solutions, Formulas &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Step-by-Step Worked Solutions, Key Formulas &amp; Plain-English Glossary",
                                cols=2, theme=cover_theme, notes_title="Calculation Notes &amp; Formula Log",
                                house_style=True)
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # My Confidence Check
    audit_page_no = p_curr
    audit_body = (
        K.page_title("My Exam Readiness Checklist", kicker="Final Review &bull; Exam Day Tips", badge="CHECK")
        + K.box_html(
            "<p>Use this quick checklist before sitting your Level 2 Functional Skills Maths exam.</p>"
            + K.bullets([
                "<b>Section A Timing:</b> 25 minutes for 16 marks (~1.5 minutes per mark). No calculator allowed — check every step.",
                "<b>Section B Timing:</b> 1 hour 20 minutes for 48 marks (~1.6 minutes per mark). Calculator allowed — pace yourself.",
                "<b>Always Show Working:</b> Write every calculation step clearly so you pick up method marks even if you slip on a digit.",
                "<b>State Units Clearly:</b> Remember £, m², m³, kg, mph, or % in your final answer.",
                "<b>Show a Check:</b> Do a reverse calculation or rounding estimate whenever a question asks you to check your answer."
            ]),
            title="Key Exam Day Reminders"
        )
        + K.fill_notes("Personal Exam Day Checklist &amp; Notes", 40)
    )
    pages.append(K.page(audit_body, header=(BOOK, "Exam Readiness Checklist"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("Formula Practice &amp; Working Space", kicker="Pre-Exam Practice", badge="NOTES")
            + K.fill_grid("Formula Memory &amp; Extra Working Space", 200)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Formula Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p3-p4: Curriculum Checklist & Red / Amber / Green Confidence Checklist
    pages[2], pages[3] = mqr.build_dfe_tracker_pages("L2", BOOK, topic_start_pages, page_start=3)

    # Populate p2: Complete 2-Column Table of Contents
    toc_left = [
        ("CHECK", "Topic Checklist &amp; Red / Amber / Green Tracker", [
            ("LIST", "Full Level 2 Topic Checklist &amp; Confidence Tracker", "3"),
        ]),
        ("N1–N12", "Strand 1: Number &amp; Number Systems (40&#8209;50%)", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_L2[:12]
        ]),
        ("M13–M25", "Strand 2: Measures, Shapes &amp; Space (30&#8209;40%)", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_L2[12:25]
        ]),
    ]
    toc_right = [
        ("D26–D32", "Strand 3: Handling Information &amp; Data (20&#8209;30%)", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_L2[25:32]
        ]),
        ("CP1–CP3", "End-of-Strand Checkpoints (12p)", [
            ("CP1", "Strand 1: Number &amp; Number Systems Checkpoint", str(cp_start_pages[1])),
            ("CP2", "Strand 2: Measures, Shapes &amp; Space Checkpoint", str(cp_start_pages[2])),
            ("CP3", "Strand 3: Handling Information &amp; Data Checkpoint", str(cp_start_pages[3])),
        ]),
        ("EX1–EX2", "Full Practice Exams (16p)", [
            ("EX1", "Practice Exam 1 (Section A Non-Calc &amp; Section B Calc)", str(mock_start_pages[1])),
            ("EX2", "Practice Exam 2 (Section A Non-Calc &amp; Section B Calc)", str(mock_start_pages[2])),
        ]),
        ("REF", "Solutions, Formulas, Glossary &amp; Index", [
            ("SOL", "Step-by-Step Worked Solutions, Formulas &amp; Index", str(ref_start_page)),
            ("CHECK", "Exam Readiness Checklist", str(audit_page_no)),
        ]),
    ]
    pages[1] = maths_toc_page(
        "Maths Level 2 Core Study Guide",
        "All 28 Level 2 Topics Across 32 Lessons, 3 Checkpoints, 2 Full Practice Exams &amp; Worked Solutions",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - Maths Level 2 Core Guide", extra_css=VISUAL_MATHS_CSS)
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


# =============================================================================
# 2. Maths Level 2 Companion Workbook
# =============================================================================
def build_maths_l2_workbook():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Maths_Level_2_Companion_Workbook.pdf")
    print("="*70)

    BOOK = "Maths Level 2 Companion Workbook"
    front_cov = COV / "maths_l2_companion_cover_page-1.png"
    back_cov = COV / "maths_l2_companion_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    pages.append(K.front_cover(front_cov))
    pages.append(None)  # p2: 2-Column Table of Contents

    # 38 Drill Worksheets = 76 pages (p3 to p78, 2 pages per drill)
    p_curr = 3
    ws_start_pages = {}
    ws_titles = {}
    ws_title_map = {n: t for n, t, _, _ in L2_DRILL_ANSWER_KEY}
    for d_idx in range(38):
        ws_num = d_idx + 1
        ws_start_pages[ws_num] = p_curr
        ws_title = ws_title_map.get(ws_num, ref.MATHS_L2_WORKBOOK_SOLUTIONS.get(ws_num, (f"Worksheet {ws_num}: Applied Practice Drills", ""))[0])
        ws_titles[ws_num] = ws_title
        drill_qs = WORKBOOK_L2_DRILLS.get(ws_num, [
            {"q": f"<b>Task {ws_num}.1:</b> Core calculation problem testing precision arithmetic and unit notation.", "marks": 2},
            {"q": f"<b>Task {ws_num}.2:</b> Multi-step applied workplace problem involving percentages, ratio, or geometry.", "marks": 3, "weight": 1.2}
        ])
        p1_body, p2_body = build_l2_companion_worksheet_html(d_idx, ws_num, ws_title, "", drill_qs)
        pages.append(K.page(p1_body, header=(BOOK, f"Worksheet {ws_num} &bull; Quick Practice Drills"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        pages.append(K.page(p2_body, header=(BOOK, f"Worksheet {ws_num} &bull; Exam Questions"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p71-82: 3 End-of-Strand 4-Page Checkpoints = 12 pages
    cp_start_page = p_curr
    for cp_idx in range(3):
        for cp_p in range(4):
            qs = mcu.L2_COMPANION_CHECKPOINTS.get((cp_idx, cp_p), CHECKPOINT_L2_QUESTIONS.get((cp_idx, cp_p), []))
            cp_body = (
                K.page_title(f"Checkpoint Assessment {cp_idx+1} &bull; Part {cp_p+1}/4", kicker="Strand Checkpoint", badge=f"CP{cp_idx+1}")
                + K.practice_stack(qs, start=cp_p*3+1, answer_label=None)
            )
            pages.append(K.page(cp_body, header=(BOOK, f"Checkpoint {cp_idx+1}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # p83-88: 3 Mixed Real-Life Job Tasks = 6 pages (2 pages each)
    cs_start_page = p_curr
    case_studies = [
        ("Community Clinic &amp; Hall Refurbishment",
         "Calculate flooring area, antimicrobial paint requirements, and project budget compliance.",
         [
             {"q": "<b>Task 1 (Flooring &amp; Paint Costing):</b> A rectangular community clinic hall measures 15 m long by 8 m wide, with walls 3 m high. Anti-slip vinyl flooring costs £24.50 per m². Antimicrobial wall paint covers 12 m² per tin and each tin costs £38.00 (ignore doors/windows for safety margin). Calculate the combined material cost for the floor and 2 coats of wall paint.", "marks": 4},
             {"q": "<b>Task 2 (Labour &amp; Budget Compliance):</b> Three Estates operatives working 8 hours per day can complete the refurbishment in 5 days at £18.50 per hour each. If the Site Manager has a total refurbishment budget of £5,200 (materials + labour), determine whether the project is within budget and state the surplus or deficit.", "marks": 4}
         ]),
        ("Logistics Hub &amp; Pallet Loading Optimisation",
         "Determine volume capacities, weight axle tolerances, and delivery fuel efficiency.",
         [
             {"q": "<b>Task 1 (Container Volume &amp; Payload Limit):</b> An articulated trailer has internal dimensions 13.2 m long, 2.4 m wide, and 2.6 m high. Standard Euro-pallets measure 1.2 m by 0.8 m and are stacked to a height of 1.3 m (allowing 2 tiers high). Each loaded pallet weighs 380 kg. Calculate the maximum number of pallets that fit in the trailer and check if their total weight is within the 26-tonne axle payload limit.", "marks": 4},
             {"q": "<b>Task 2 (Fleet Fuel &amp; Delivery Schedule):</b> The loaded lorry travels 210 miles at an average speed of 50 mph, plus a 45-minute driver rest break. Fuel consumption is 8.4 miles per gallon (1 gallon = 4.55 litres) and diesel costs £1.48 per litre. Calculate the total journey time and total fuel cost.", "marks": 4}
         ]),
        ("Commercial Construction Site &amp; Concrete Pour",
         "Calculate trench volumes, foundation mix ratios, and site labour scheduling.",
         [
             {"q": "<b>Task 1 (Trench Volume &amp; Mix Ratio):</b> A foundation trench is 25 m long, 0.8 m wide, and 1.2 m deep. Concrete has a density of 2,400 kg/m³ and is mixed using cement, sand, and aggregate in the ratio 1 : 2 : 3 by mass. Calculate the trench volume in m³ and the mass of cement required in tonnes.", "marks": 4},
             {"q": "<b>Task 2 (Site Staffing &amp; Labour Cost):</b> Six groundworkers take 8 working days to excavate and pour the foundations. To beat forecasted frost, the site manager wants the work completed in 4 working days. How many additional groundworkers must be hired, and what is the total labour bill if each worker is paid £165 per day?", "marks": 4}
         ])
    ]
    for cs_idx, (cs_title, cs_desc, cs_tasks) in enumerate(case_studies):
        cs_photo = WORKBOOK_L2_PHOTOS[34 + cs_idx]
        spec_box = K.box_html(f"<p style='margin:0 0 1mm 0;font-size:9.4pt;line-height:1.3;'>{cs_desc}</p><p style='margin:0;font-size:8.8pt;color:var(--primary);'>Work through all steps cleanly, convert units first, and write your final decision clearly.</p>", "Project Brief")
        cs_body_1 = (
            K.page_title(f"Case Study {cs_idx+1}: {cs_title}", kicker="Real-Life Project Task", badge=f"CS{cs_idx+1}")
            + maths_paired_scenario(cs_photo, f"Case Study {cs_idx+1}: {cs_title}", spec_box)
            + K.practice_stack(cs_tasks, answer_label=None)
        )
        pages.append(K.page(cs_body_1, header=(BOOK, f"Case Study {cs_idx+1}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        step_guide = (
            "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm;margin-bottom:3mm;'>"
            "<div style='border:0.3mm solid var(--border);border-radius:1.5mm;padding:2mm 2.5mm;background:#f8fafc;font-size:8.3pt;'><b>Step 1: Task 1 Working</b><br><span style='color:var(--muted);'>Convert units first &amp; show formulas</span></div>"
            "<div style='border:0.3mm solid var(--border);border-radius:1.5mm;padding:2mm 2.5mm;background:#f8fafc;font-size:8.3pt;'><b>Step 2: Task 2 Working</b><br><span style='color:var(--muted);'>Keep full numbers until the end</span></div>"
            "<div style='border:0.3mm solid var(--border);border-radius:1.5mm;padding:2mm 2.5mm;background:#f0fdf4;font-size:8.3pt;'><b>Step 3: Final Check</b><br><span style='color:var(--muted);'>State units &amp; Yes/No decision</span></div>"
            "</div>"
        )
        cs_body_2 = (
            K.page_title(f"Case Study {cs_idx+1} &bull; Your Workspace", kicker="Step-by-Step Workspace")
            + step_guide
            + K.fill_grid("Full calculation working and final decision:", 175)
        )
        pages.append(K.page(cs_body_2, header=(BOOK, f"Case Study {cs_idx+1} &bull; Grid"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p89-104: 2 Full Practice Exam Papers = 16 pages
    papers_start_page = p_curr
    for m_idx in range(2):
        paper_data = mcu.L2_COMPANION_PRACTICE_PAPERS[m_idx]
        paper_all_qs = []
        for p in paper_data["sec_a"]:
            paper_all_qs.extend(p)
        for p in paper_data["sec_b"]:
            paper_all_qs.extend(p)
        for p_idx in range(8):
            p_slice = paper_all_qs[p_idx*2 : p_idx*2+2]
            is_sec_a = p_idx < 3
            sec_kicker = "Section A &bull; Non-Calculator (16 Marks)" if is_sec_a else "Section B &bull; Calculator Allowed (48 Marks)"
            sec_bar = ""
            if p_idx == 0:
                sec_bar = "<div style='background:#fef2f2;border-left:1.2mm solid #b91c1c;padding:2mm 3mm;margin-bottom:2.5mm;border-radius:1mm;font-size:8.6pt;color:#7f1d1d;'><b>Section A &bull; Non-Calculator:</b> 25 minutes &bull; 16 marks total &bull; Do <b>not</b> use a calculator for Q1&ndash;Q6.</div>"
            elif p_idx == 3:
                sec_bar = "<div style='background:#f0f9ff;border-left:1.2mm solid #0369a1;padding:2mm 3mm;margin-bottom:2.5mm;border-radius:1mm;font-size:8.6pt;color:#0c4a6e;'><b>Section B &bull; Calculator Allowed:</b> 1 hour 20 minutes &bull; 48 marks total &bull; Show all working for Q7&ndash;Q16.</div>"
            m_body = (
                K.page_title(f"Practice Paper {m_idx+1} &bull; Page {p_idx+1} of 8", kicker=sec_kicker, badge=f"P{m_idx+1}")
                + sec_bar
                + K.practice_stack(p_slice, start=p_idx*2+1, answer_label=None)
            )
            pages.append(K.page(m_body, header=(BOOK, f"Practice Paper {m_idx+1}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # Reference Section via K.ref_pages (Granular blocks so 0 overflows)
    ref_start_page = p_curr
    ref_blocks = []
    for ws_n, ws_t, d_ans, e_ans in L2_DRILL_ANSWER_KEY:
        d_html = " &bull; ".join(f"<b>({i})</b> {a}" for i, a in enumerate(d_ans, 1))
        e_html = " &bull; ".join(f"<b>Q{i}:</b> {a}" for i, a in enumerate(e_ans, 1))
        ref_t = ws_t.replace("Worksheet ", f"W")
        ref_blocks.append(K.ref_block(ref_t, f"<p style='margin:0 0 1mm;'><b>Part A Drills:</b> {d_html}</p><p style='margin:0;'><b>Part B Exam:</b> {e_html}</p>"))
    ref_blocks.append(K.ref_block(
        "Case Studies 1–3 Model Solutions",
        "<p style='margin:0 0 1.2mm;'><b>CS1 (Community Clinic):</b> Floor 120 m² (£2,940) + Paint 276 m² ÷ 12 = 23 tins (£874) = <b>£3,814 materials</b>. Labour 120 hrs × £18.50 = £2,220. Total = <b>£6,034 (£834 over budget)</b>.</p>"
        "<p style='margin:0 0 1.2mm;'><b>CS2 (Logistics Hub):</b> 11 × 3 × 2 = <b>66 pallets</b>; Mass = <b>25.08 t ≤ 26 t (OK)</b>. Time = <b>4h 57m</b>; Fuel = 25 gal = 113.75 L × £1.48 = <b>£168.35</b>.</p>"
        "<p style='margin:0;'><b>CS3 (Concrete Pour):</b> Volume = <b>24 m³</b>; Mass = 57.6 t → Cement (1/6) = <b>9.6 tonnes</b>. Workers for 4 days = 12 (<b>6 extra workers</b>); Labour = <b>£7,920.00</b>.</p>"
    ))
    for cp_i in (1, 2, 3):
        cp_title, cp_sol = mcu.L2_COMPANION_CHECKPOINT_SOLUTIONS[cp_i]
        ref_blocks.append(K.ref_block(cp_title, cp_sol))
    ref_blocks.extend(split_mock_sol_blocks(mcu.L2_COMPANION_PAPER_SOLUTIONS))
    ref_blocks.append(K.ref_block("Level 2 Checking &amp; Exam Toolkit", mcu.COMPANION_L2_EXAM_TOOLKIT))
    g_l2_wb = ref.MATHS_L2_GLOSSARY
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 1)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l2_wb[:7])))
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 2)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l2_wb[7:])))

    checklist_page_no_placeholder = ref_start_page  # updated below once ref_page_list length known
    wb2_ix_entries = [
        ((ws_titles[i].split(":", 1)[1].strip() if ":" in ws_titles[i] else ws_titles[i]), ws_start_pages[i])
        for i in range(1, 39)
    ]
    wb2_ix_entries.extend([
        ("Checkpoints 1–3", cp_start_page),
        ("Case Studies 1–3", cs_start_page),
        ("Practice Papers 1–2", papers_start_page),
    ])
    wb2_ix_entries.sort(key=lambda x: x[0].lower())
    mid_ix = (len(wb2_ix_entries) + 1) // 2
    ref_blocks.append(K.ref_block("Curriculum &amp; Topic Index (Part 1)", "".join(f"<div class='ix'><span>{t}</span><span>{p}</span></div>" for t, p in wb2_ix_entries[:mid_ix])))
    ref_blocks.append(K.ref_block("Curriculum &amp; Topic Index (Part 2)", "".join(f"<div class='ix'><span>{t}</span><span>{p}</span></div>" for t, p in wb2_ix_entries[mid_ix:])))

    ref_page_list = K.ref_pages("Companion Workbook Reference: Complete Model Solutions", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Worked Answers for All 38 Worksheets, Case Studies &amp; Papers",
                                cols=2, theme=cover_theme, notes_title="My Workbook Review &amp; Notes", house_style=True)
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Self-Assessment Progress Checklist page
    checklist_page = p_curr
    cl_rows = "".join(
        f"<tr style='border-bottom:0.2mm solid #e2e8f0;'>"
        f"<td style='padding:0.9mm 1.5mm;font-weight:700;color:var(--primary);'>W{i}</td>"
        f"<td style='padding:0.9mm 1.5mm;'>{ws_titles[i].split(':', 1)[1].strip() if ':' in ws_titles[i] else ws_titles[i]}</td>"
        f"<td style='padding:0.9mm 1.5mm;text-align:center;'>&#9744;</td>"
        f"<td style='padding:0.9mm 1.5mm;text-align:center;'>&#9744;</td>"
        f"</tr>"
        for i in range(1, 39)
    )
    cl_html = (
        K.page_title("My Level 2 Progress Checklist", kicker="Self-Assessment &amp; Exam Readiness", badge="CHECK")
        + "<p style='margin:0 0 2mm;font-size:8.6pt;color:var(--muted);'>Tick each worksheet once you have completed all drills and checked your answers in the back of the book.</p>"
        + "<div style='display:grid;grid-template-columns:1fr 1fr;gap:4mm;font-size:7.6pt;line-height:1.25;'>"
        + f"<table style='width:100%;border-collapse:collapse;'><thead><tr style='background:var(--primary-pale);'><th style='padding:1mm;text-align:left;'>ID</th><th style='padding:1mm;text-align:left;'>Topic</th><th style='padding:1mm;text-align:center;'>Done</th><th style='padding:1mm;text-align:center;'>Need Review</th></tr></thead><tbody>"
        + "".join(
            f"<tr style='border-bottom:0.2mm solid #e2e8f0;'>"
            f"<td style='padding:0.95mm 1.2mm;font-weight:700;color:var(--primary);'>W{i}</td>"
            f"<td style='padding:0.95mm 1.2mm;'>{ws_titles[i].split(':', 1)[1].strip() if ':' in ws_titles[i] else ws_titles[i]}</td>"
            f"<td style='padding:0.95mm 1.2mm;text-align:center;'>&#9744;</td>"
            f"<td style='padding:0.95mm 1.2mm;text-align:center;'>&#9744;</td></tr>"
            for i in range(1, 20)
        )
        + "</tbody></table>"
        + f"<table style='width:100%;border-collapse:collapse;'><thead><tr style='background:var(--primary-pale);'><th style='padding:1mm;text-align:left;'>ID</th><th style='padding:1mm;text-align:left;'>Topic</th><th style='padding:1mm;text-align:center;'>Done</th><th style='padding:1mm;text-align:center;'>Need Review</th></tr></thead><tbody>"
        + "".join(
            f"<tr style='border-bottom:0.2mm solid #e2e8f0;'>"
            f"<td style='padding:0.95mm 1.2mm;font-weight:700;color:var(--primary);'>W{i}</td>"
            f"<td style='padding:0.95mm 1.2mm;'>{ws_titles[i].split(':', 1)[1].strip() if ':' in ws_titles[i] else ws_titles[i]}</td>"
            f"<td style='padding:0.95mm 1.2mm;text-align:center;'>&#9744;</td>"
            f"<td style='padding:0.95mm 1.2mm;text-align:center;'>&#9744;</td></tr>"
            for i in range(20, 39)
        )
        + "</tbody></table></div>"
    )
    pages.append(K.page(cl_html, header=(BOOK, "My Progress Checklist"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("My Final Exam Notes &amp; Working Space", kicker="Workbook Completion Notes", badge="NOTES")
            + K.fill_grid("Extra calculations, key formulas to remember, and revision reminders:", 200)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Completion Notes"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p2: Complete 2-Column Table of Contents
    def clean_ws_label(t):
        return t.split(":", 1)[1].strip() if ":" in t else t

    toc_left = [
        ("W1–W22", "Targeted Workplace Practice Drills (Part 1)", [
            (f"W{i}", clean_ws_label(ws_titles[i]), str(ws_start_pages[i])) for i in range(1, 23)
        ]),
    ]
    toc_right = [
        ("W23–W38", "Targeted Workplace Practice Drills (Part 2)", [
            (f"W{i}", clean_ws_label(ws_titles[i]), str(ws_start_pages[i])) for i in range(23, 39)
        ]),
        ("CP &amp; CS", "Checkpoints &amp; Real-Life Case Studies", [
            ("CP1–CP3", "3 End-of-Strand 4-Page Checkpoints", str(cp_start_page)),
            ("CS1–CS3", "3 Mixed Real-Life Job Tasks (Clinic, Logistics, Site)", str(cs_start_page)),
        ]),
        ("PAPERS", "Full Realistic Practice Examination Papers", [
            ("P1–P2", "2 Full Official-Style Practice Exam Papers (16 pages)", str(papers_start_page)),
        ]),
        ("REF", "Model Solutions, Checklist, Glossary &amp; Index", [
            ("SOL", "Worksheets 1–38, Checkpoints, Glossary &amp; Index", str(ref_start_page)),
            ("CHK", "My Level 2 Progress Checklist", str(checklist_page)),
        ]),
    ]
    pages[1] = maths_toc_page(
        "Mathematics Level 2 Companion Workbook",
        "38 Guided Workplace Practice Drills, 5mm Working Grids, Case Studies &amp; 2 Full Practice Papers",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_Maths_Level_2_Companion_Workbook.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - Maths Level 2 Companion Workbook", extra_css=VISUAL_MATHS_CSS)
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


# =============================================================================
# 3. Maths Level 1 Core Study Guide
# =============================================================================
def build_maths_l1_core():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Maths_Level_1_Core_Guide.pdf")
    print("="*70)

    BOOK = "Maths Level 1 Core Guide"
    front_cov = COV / "maths_l1_core_cover_page-1.png"
    back_cov = COV / "maths_l1_core_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    pages.append(K.front_cover(front_cov))
    pages.append(None)  # p2: 2-Column Table of Contents
    pages.append(None)  # p3: DfE Spec & Red / Amber / Green Confidence Checklist (1/2)
    pages.append(None)  # p4: DfE Spec & Red / Amber / Green Confidence Checklist (2/2)

    # 37 Topics (p5+)
    TOPICS_L1 = [
        # Strand 1: Number (16 topics)

        (1, "Counting, Ordering & Writing Numbers to 1,000,000", "Number &bull; Level 1", "office desk laptop paperwork",
         "Numbers up to 1,000,000 are written with digits grouped in threes. Each position has a distinct place value.",
         "Units, Tens, Hundreds, Thousands, Ten Thousands, Hundred Thousands, Millions.",
         "Order these warehouse inventory counts from smallest to largest: 48,210; 40,890; 48,090.",
         ["Compare ten thousands first: all 40,000", "Compare thousands: 40,890 is smallest", "Compare hundreds: 48,090 then 48,210", "Correct order: <b>40,890; 48,090; 48,210</b>"],
         "Always align digits from the right when comparing number size.", "Don't confuse forty thousand with four hundred thousand."),
        (2, "Negative Numbers in Practical Contexts", "Number &bull; Level 1", "calculator finance bills money",
         "Negative numbers show values below zero such as freezer temperatures or bank overdrafts.",
         "Temperature rise: count up through zero. Overdraft: negative balance means money owed to the bank.",
         "A cold storage freezer is at -18°C. A sensor alert triggers if temperature rises by 7°C. What is the new reading?",
         ["Start at -18°C", "Add 7°C: -18 + 7", "New temperature = <b>-11°C</b>"],
         "Remember: moving towards zero increases temperature.", "A smaller negative number is actually warmer than a larger negative number!"),
        (3, "Column Addition & Subtraction with Money", "Number &bull; Level 1", "receipts invoice checking audit",
         "Align decimal points vertically in straight columns before adding or subtracting monetary values.",
         "Add or subtract from right to left, carrying or borrowing across columns as needed.",
         "A tradesperson buys supplies: £142.50, £68.75, and £29.99. Find the total cost.",
         ["Align decimal points: 142.50 + 68.75 + 29.99", "Sum pennies: 0 + 5 + 9 = 14 (carry 1)", "Total = <b>£241.24</b>"],
         "Always include the £ sign and exactly two decimal places in money answers.", "Keep digits in neat vertical columns to avoid alignment slips."),
        (4, "Multiplication of 2-Digit & 3-Digit Numbers", "Number &bull; Level 1", "supermarket retail shelves groceries",
         "Long multiplication allows multiplying multi-digit quantities in vocational purchasing tasks.",
         "Multiply by units first, then multiply by tens (remember the zero placeholder!), then add.",
         "A clinic orders 24 boxes of medical gloves. Each box contains 125 pairs. How many pairs in total?",
         ["Multiply 125 x 4 = 500", "Multiply 125 x 20 = 2,500 (placeholder 0)", "Add: 500 + 2,500 = <b>3,000 pairs</b>"],
         "Never forget the zero in the second row when multiplying by the tens digit.", "Estimate first: 25 x 120 = 3,000 to verify your answer."),
        (5, "Division with Remainders in Context", "Number &bull; Level 1", "warehouse stock inventory boxes",
         "Division splits quantities into equal shares. Interpret remainders based on the real-world situation.",
         "Round UP if packing items into boxes; round DOWN if counting complete sets.",
         "An operative has 148 components. Each shipping crate holds 12 components. How many crates are needed?",
         ["Divide: 148 / 12 = 12 remainder 4", "12 crates will leave 4 components unpacked", "Total crates needed to ship all items = <b>13 crates</b>"],
         "Always interpret the remainder: does the scenario need an extra crate or van?", "Don't leave an exam answer as '12 r 4' when asked for full crates."),
        (6, "Fractions of Quantities: Unit & Non-Unit", "Number &bull; Level 1", "kitchen cooking scales recipe",
         "To find a fraction of an amount: Divide by the bottom (denominator), then multiply by the top (numerator).",
         "Amount / Denominator x Numerator = Fraction of amount.",
         "Find 3/4 of £360 for an equipment deposit payment.",
         ["Divide by 4: £360 / 4 = £90 (one quarter)", "Multiply by 3: £90 x 3 = <b>£270</b>"],
         "Remember: 'Divide by the bottom, times by the top'.", "Check your answer is smaller than the original amount for proper fractions."),
        (7, "Decimals: Ordering, Place Value & Rounding", "Number &bull; Level 1", "measuring tools digital scales",
         "Decimals represent parts of a whole: tenths (0.1), hundredths (0.01), and thousandths (0.001).",
         "To round to 1 decimal place: look at the hundredths digit. 5 or more rounds up; 4 or less stays.",
         "Round 14.86 metres to 1 decimal place for a carpet fitting measurement.",
         ["Look at second decimal place: 6 (hundredths)", "Since 6 >= 5, round the tenths up from 8 to 9", "Rounded = <b>14.9 metres</b>"],
         "Add trailing zeros when aligning decimals of different lengths (e.g. 3.40 and 3.25).", "Money is always rounded to 2 decimal places."),
        (8, "Simple Percentages: 10%, 25%, 50% & 75%", "Number &bull; Level 1", "retail shop till payment",
         "Key percentage fractions: 50% = half (/ 2); 25% = quarter (/ 4); 10% = divide by 10; 75% = 3/4.",
         "Build other percentages from 10%: 20% = 10% x 2; 5% = half of 10%; 15% = 10% + 5%.",
         "A sofa costs £480. In a seasonal sale it is reduced by 25%. Find the sale price.",
         ["Find 25% (divide by 4): £480 / 4 = £120 discount", "Deduct discount: £480 - £120", "Sale price = <b>£360.00</b>"],
         "Always read carefully: does the question ask for the DISCOUNT or the SALE PRICE?", "10% is the master building block — find 10% by shifting digits one place right."),
        (9, "Simple Ratio: Sharing in 2 Parts", "Number &bull; Level 1", "paint roller wall decorating",
         "Ratios compare parts of a whole. To share in a ratio, find the value of one part.",
         "Add parts -> Total / Parts = 1 part -> Multiply by each ratio number.",
         "Share £240 between two charity branches in the ratio 3 : 1.",
         ["Total parts: 3 + 1 = 4 parts", "One part: £240 / 4 = £60", "Branch 1 (3 parts): 3 x £60 = £180", "Branch 2 (1 part): 1 x £60 = <b>£60</b>"],
         "Always check the two shares add back up to the starting total (£180 + £60 = £240).", "Keep the numbers in the same order as written in the question."),
        (10, "Simple Proportion & Scaling Recipes", "Number &bull; Level 1", "kitchen cooking scales recipe",
         "Direct proportion means if you double one amount, you double the other.",
         "Find the quantity for 1 portion/item (unitary method), then multiply by the target number.",
         "A soup recipe for 4 people needs 600 ml of stock. How much stock is needed for 6 people?",
         ["Stock for 1 person: 600 ml / 4 = 150 ml", "Stock for 6 people: 150 ml x 6 = <b>900 ml</b>"],
         "Divide by the starting number of people first, then multiply by the new number.", "Check units match: convert ml to litres if required."),
        (11, "Estimation & Checking Calculations", "Number &bull; Level 1", "warehouse stock inventory boxes",
         "Estimation checks whether an answer is sensible by rounding numbers to the nearest 10, 100, or whole number.",
         "Round numbers before calculating: 49 x 21 ~ 50 x 20 = 1,000.",
         "Estimate the total cost of 19 safety helmets at £11.85 each.",
         ["Round 19 to 20", "Round £11.85 to £10 or £12", "Estimate: 20 x £10 = £200 (or 20 x £12 = <b>£240</b>)"],
         "Examiners award separate marks for showing an estimated check of your answer.", "Always write down the rounded calculation clearly."),

        (12, "Square Numbers & Simple Interest", "Number &bull; Level 1", "calculator finance bills money",
         "Square numbers multiply a whole number by itself (n^2 = n x n). Simple interest adds a fixed % of the starting principal each year.",
         "1^2=1, 2^2=4, ..., 12^2=144. Interest = Principal x Rate x Years.",
         "Find 7^2 and 5% simple interest on £800 for 3 years.",
         ["7^2 = 49", "5% of £800 = £40/yr x 3 = £120"],
         "Square numbers multiply a number by itself, never by 2.", "Check whether simple interest asks for interest only or total balance."),
        (13, "Order of Operations (BIDMAS)", "Number &bull; Level 1", "calculator finance bills money",
         "BIDMAS enforces exact priority: Brackets, Indices, Division & Multiplication (left to right), Addition & Subtraction (left to right).",
         "Brackets -> Indices -> Div/Mult -> Add/Sub.",
         "Calculate 6 + 4 x 5.",
         ["4 x 5 = 20", "6 + 20 = 26"],
         "Multiply and divide BEFORE adding and subtracting.", "D & M have equal rank — work strictly left to right."),
        (14, "Formulas in Words (1- & 2-Step)", "Number &bull; Level 1", "kitchen cooking scales recipe",
         "Word formulas link workplace quantities. Substitute each word with its value and apply BIDMAS.",
         "Total = Fixed Fee + (Rate x Units).",
         "Roast Time = (40 x kg) + 30 for 2.5 kg.",
         ["40 x 2.5 = 100", "100 + 30 = 130 mins"],
         "Multiply the rate by units before adding the fixed fee.", "Include units such as £ or minutes."),
        (15, "Equivalent Fractions & FDP Equivalence", "Number &bull; Level 1", "supermarket retail shelves groceries",
         "Simplify fractions by dividing top and bottom by the HCF. Convert mixed fractions, decimals, and percentages to % to compare.",
         "Fraction -> %: (top / bottom) x 100.",
         "Order 0.35, 38%, 2/5.",
         ["0.35 = 35%, 2/5 = 40%", "Order: 0.35, 38%, 2/5"],
         "Multiply or divide top and bottom by the SAME number for equivalent fractions.", "Write final ordered answers using the original numbers."),
        (16, "Multiplying & Dividing by 10, 100, 1,000 & Scales", "Number &bull; Level 1", "measuring tools digital scales",
         "Shift digits left to multiply and right to divide by 10, 100, 1,000. Divide scale intervals by the number of gaps to read unnumbered ticks.",
         "1 tick = Labelled Jump / Number of Gaps.",
         "0.45 x 1,000 and 50 ml over 5 gaps.",
         ["0.45 x 1,000 = 450", "50 / 5 = 10 ml per tick"],
         "Count the SPACES between labelled numbers on a scale, not the lines.", "Never move the decimal point without filling empty gaps with zeros."),
        # Strand 2: Measures, Shapes & Space (13 topics)

        (17, "Money & Giving Change", "Measures &bull; Level 1", "coins pounds currency cash",
         "Calculate total spend and work out change from £10, £20, or £50 notes.",
         "Change = Amount given - Total spend.",
         "A customer buys items costing £3.45, £2.80, and £6.15. They pay with a £20 note. Calculate their change.",
         ["Total cost: 3.45 + 2.80 + 6.15 = £12.40", "Calculate change: £20.00 - £12.40", "Change = <b>£7.60</b>"],
         "Line up decimal points when calculating change.", "Count up from the bill to the payment note to double-check."),
        (18, "12-Hour & 24-Hour Clock Time", "Measure &bull; Level 1", "everyday objects wall clock time",
         "24-hour time uses 4 digits from 00:00 to 23:59 without am or pm. For times after 12:00, add 12 to the pm hour.",
         "To convert pm to 24h: add 12 to hour (3:15 pm = 15:15). To convert 24h to pm: subtract 12 (19:40 = 7:40 pm).",
         "A shift starts at 08:30 and finishes at 16:45. How long was the shift?",
         ["Count hours from 08:30 to 16:30 = 8 hours", "Count remaining minutes from 16:30 to 16:45 = 15 minutes", "Total duration = <b>8 hours 15 minutes</b>"],
         "There are 60 minutes in an hour, NOT 100! 8 hours 15 mins is not 8.15 hours.", "00:00 is midnight; 12:00 is midday."),
        (19, "Reading Bus & Train Timetables", "Measure &bull; Level 1", "travel transport bus stop timetable",
         "Timetables show departure and arrival times in columns or rows.",
         "Read down a column to track a single vehicle journey; read across a row to see departures from one stop.",
         "A bus leaves High Street at 14:22 and arrives at the Hospital at 14:58. How long does the journey take?",
         ["From 14:22 to 14:58", "Calculate difference: 58 - 22 minutes", "Journey time = <b>36 minutes</b>"],
         "Check for notes like 'Saturdays only' or 'Does not run on Bank Holidays'.", "Calculate journey duration by counting up to the next hour first."),
        (20, "Metric Units of Length: mm, cm, m, km", "Measure &bull; Level 1", "tape measure centimetres metric",
         "Metric length conversions: 10 mm = 1 cm; 100 cm = 1 m; 1,000 m = 1 km.",
         "To convert smaller unit to larger: divide. To convert larger unit to smaller: multiply.",
         "A wooden skirting board is 2.4 metres long. Convert this length into centimetres.",
         ["Conversion: 1 metre = 100 centimetres", "Calculation: 2.4 x 100", "Length = <b>240 cm</b>"],
         "Multiply by 100 to convert metres to cm; divide by 100 to convert cm to metres.", "Remember: mm is millimetres, cm is centimetres, m is metres, km is kilometres."),
        (21, "Metric Units of Weight: g and kg", "Measure &bull; Level 1", "measuring tools digital scales",
         "Metric mass conversions: 1,000 grams (g) = 1 kilogram (kg).",
         "Grams to kg: divide by 1,000. Kg to grams: multiply by 1,000.",
         "A parcel weighs 1,750 grams. What is its weight in kilograms?",
         ["Conversion: 1 kg = 1,000 g", "Calculation: 1,750 / 1,000", "Weight = <b>1.75 kg</b>"],
         "Divide by 1,000 by moving digits three places to the right.", "A bag of sugar weighs about 1 kg."),
        (22, "Metric Units of Capacity: ml and litres", "Measures &bull; Level 1", "kitchen cooking scales recipe",
         "Liquid capacity conversions: 1,000 millilitres (ml) = 1 litre (l).",
         "Ml to litres: divide by 1,000. Litres to ml: multiply by 1,000.",
         "A cleaning operative mixes 250 ml of disinfectant into 4.5 litres of water. Convert 4.5 litres to ml.",
         ["Conversion: 1 litre = 1,000 ml", "Calculation: 4.5 x 1,000", "Water volume = <b>4,500 ml</b>"],
         "Always convert all quantities to the SAME unit before adding or comparing.", "A 1-litre bottle of water weighs about 1 kg."),
        (23, "Perimeter of Rectangles & Simple Shapes", "Measure &bull; Level 1", "flooring measuring dimensions area",
         "Perimeter is the total boundary distance around the outside of a 2D shape.",
         "Rectangle perimeter = 2 x (length + width) or sum of all 4 sides.",
         "A rectangular garden is 9 metres long and 6 metres wide. Find the total fencing needed to enclose it.",
         ["Formula: 2 x (length + width)", "Calculation: 2 x (9 + 6) = 2 x 15", "Perimeter = <b>30 metres</b>"],
         "Don't forget to include all 4 sides of a rectangle, not just the two labelled sides.", "Perimeter is measured in simple units (m, cm), NOT square units."),
        (24, "Area of Rectangles: Length x Width", "Measure &bull; Level 1", "paint roller wall decorating",
         "Area is the flat surface space inside a 2D shape, measured in square units (m², cm²).",
         "Area of a rectangle = length x width.",
         "A bedroom floor is 4.5 metres long and 3 metres wide. What is the area of carpet needed?",
         ["Formula: Area = length x width", "Calculation: 4.5 x 3", "Area = <b>13.5 m²</b>"],
         "Area answers MUST have square unit labels: m², cm², or mm².", "Do not confuse area (length x width) with perimeter (distance around edge)."),
        (25, "Line Symmetry, 2D Shapes &amp; Right Angles", "Shapes &bull; Level 1", "blueprints plans architecture scale",
         "A line of symmetry splits a 2D shape into two identical halves that fold onto each other. Squares have 4 lines; non-square rectangles have 2.",
         "Right angle = 90° (square corner). Straight line = 180°. Full turn = 360°.",
         "How many lines of symmetry does a non-square rectangle have?",
         ["1 vertical mirror line + 1 horizontal mirror line = <b>2 lines of symmetry</b>", "Diagonal folds do not match on a non-square rectangle"],
         "Check right-angle corners (90°) when drawing rectangles or squares on a grid.", "A small square in a corner marks a 90° right angle."),
        (26, "Compass Directions & Quarter Turns", "Measure &bull; Level 1", "compass direction navigation bearings",
         "The 8 main compass points: North, North-East, East, South-East, South, South-West, West, North-West.",
         "Remember: 'Naughty Elephants Squirt Water' for North, East, South, West (clockwise).",
         "A delivery van is travelling North and turns 90° clockwise. Which direction is it now facing?",
         ["Start facing North", "Turn 90° clockwise = one quarter turn right", "New heading = <b>East</b>"],
         "Clockwise is the direction clock hands move; anti-clockwise is to the left.", "Between North and East is North-East (45°)."),

        (27, "Volume of Cubes/Cuboids & Composite L-Shapes", "Measure &bull; Level 1", "warehouse stock inventory boxes",
         "Volume = length x width x height (cm^3 or m^3). Composite L-shapes split into two rectangles A and B.",
         "1,000 cm^3 = 1 litre; 1 m^3 = 1,000 litres.",
         "Volume of 50 x 30 x 20 cm.",
         ["50 x 30 x 20 = 30,000 cm^3", "30,000 / 1,000 = 30 litres"],
         "Check all three dimensions use the same unit before multiplying.", "Do not confuse volume (l x w x h) with surface area."),
        (28, "2D Nets & Recognising 3D Shapes", "Measure &bull; Level 1", "diy tools box homeowner",
         "2D nets fold up into 3D solids. Count the flat faces, straight edges, and corners (vertices) to match any net to its 3D shape.",
         "Cube = 6 squares; Triangular prism = 2 triangles + 3 rectangles; Square pyramid = 1 square + 4 triangles.",
         "Identify net with 2 triangles and 3 rectangles.",
         ["Triangular prism"],
         "Match each 2D shape in the net to the flat faces of the 3D solid.", "Opposite faces on a cuboid net are separated by one face."),
        (29, "Maps, Scale Drawings &amp; Angles", "Shapes &bull; Level 1", "compass direction navigation bearings",
         "Map scales convert paper cm to real m or km. Measure angles in degrees using a protractor or straight-line rules (180°).",
         "Scale 1 : N means real cm = plan cm x N. Divide by 100 to convert cm to metres.",
         "6.5 cm on 1 cm : 4 km map.",
         ["6.5 x 4 = 26 km"],
         "Put the protractor crosshair on the corner and read from the 0° line.", "For a 1 : N scale, multiply cm by N, then divide by 100 to get metres."),
        # Strand 3: Handling Information & Data (8 topics)

        (30, "Tally Charts & Frequency Tables", "Data &bull; Level 1", "tablet spreadsheet columns data",
         "Tally marks record counts in groups of five (four vertical lines with a diagonal cross).",
         "Count tallies to find the frequency (total count) for each category.",
         "A transport survey records 14 tallies for car travel. Write the tally representation.",
         ["Two complete bundles of five = 10 tallies", "Four single tally lines = 4 tallies", "Total = <b>5 + 5 + 4 = 14</b>"],
         "Every fifth mark crosses through the group of four.", "Always check the sum of frequencies equals the total sample size."),
        (31, "Bar Charts: Scales & Comparison", "Data &bull; Level 1", "analytics dashboard charts screen",
         "Bar charts represent categories with rectangular bars of equal width. The height shows the frequency.",
         "Read the vertical axis scale carefully: check what each grid line represents (1, 2, 5, 10).",
         "In a bar chart, Monday has 25 sales and Wednesday has 40 sales. How many more sales were made on Wednesday?",
         ["Read values: Wed = 40, Mon = 25", "Subtract: 40 - 25", "Difference = <b>15 sales</b>"],
         "Leave equal gaps between bars in a categorical bar chart.", "Always check what one square on the scale is worth before reading values."),
        (32, "Pictograms with Key Symbols", "Data &bull; Level 1", "everyday objects lifestyle",
         "Pictograms use picture symbols to show data. A key explains what each full symbol represents.",
         "Part of a symbol represents a fraction of the value (e.g. half a circle = half the key value).",
         "A pictogram key shows 1 circle = 8 vehicles. How many vehicles are represented by 3.5 circles?",
         ["3 full circles: 3 x 8 = 24", "Half circle: 0.5 x 8 = 4", "Total = 24 + 4 = <b>28 vehicles</b>"],
         "Always check the KEY first — never assume 1 symbol represents 1 item!", "Half a symbol represents half of the key's value."),
        (33, "Mean Average: Total / Count", "Data &bull; Level 1", "analytics dashboard charts screen",
         "The mean is the average found by adding all values together, then dividing by the number of values.",
         "Mean = Sum of all values / Number of values.",
         "A worker's daily hours over 5 days are: 7, 8, 8, 9, 8. Find their mean daily working hours.",
         ["Sum all values: 7 + 8 + 8 + 9 + 8 = 40 hours", "Divide by 5 days: 40 / 5", "Mean daily hours = <b>8 hours</b>"],
         "The mean must be between the smallest and largest values in the data set.", "If the mean doesn't divide evenly, round sensibly (e.g. to 1 decimal place)."),
        (34, "Range: Measure of Spread (High - Low)", "Data &bull; Level 1", "analytics dashboard charts screen",
         "The range measures how spread out data is: Range = Highest value - Lowest value.",
         "A smaller range means results are more consistent; a larger range means more varied.",
         "A department records daily call volumes: 45, 62, 38, 55, 71, 49. Find the range of calls.",
         ["Identify highest value = 71", "Identify lowest value = 38", "Range: 71 - 38 = <b>33 calls</b>"],
         "Range is NOT an average — it is a measure of consistency or variation.", "Scan the list carefully to ensure you pick the true maximum and minimum."),
        (35, "Reading Information from Data Tables", "Data &bull; Level 1", "tablet spreadsheet columns data",
         "Tables present information organised into labelled rows and columns.",
         "Find the required row and column, and read the value where they intersect.",
         "A price table shows postage costs: Letter (£0.85), Large Letter (£1.55), Small Parcel (£3.29). Find cost for 3 parcels.",
         ["Locate Small Parcel row = £3.29", "Multiply by 3: 3 x £3.29", "Total cost = <b>£9.87</b>"],
         "Read table headers and footnote conditions carefully.", "Cross-reference row and column headers with a ruler if needed."),
        (36, "Probability: Certain, Likely, Evens, Unlikely, Impossible", "Data &bull; Level 1", "everyday objects lifestyle",
         "Probability describes how likely an event is using words: Impossible (0), Unlikely, Evens (0.5 / 50-50), Likely, Certain (1).",
         "Evens means equal chance of happening or not happening (e.g. flipping a coin).",
         "What is the probability of rolling a number between 1 and 6 on a standard fair dice?",
         ["Every face is between 1 and 6", "Outcome is guaranteed: <b>Certain</b> (Probability = 1)"],
         "Evens is 50-50 (half chance).", "Impossible means there is zero chance of the event occurring."),

        (37, "Line Graphs, Pie Charts & Grouped Discrete Data", "Data &bull; Level 1", "analytics dashboard charts screen",
         "Line graphs show trends over time; pie charts show proportions of 360 deg; grouped discrete tables use non-overlapping intervals.",
         "Pie angle = (frequency / total) x 360 deg.",
         "90 deg quarter sector out of 120 learners.",
         ["120 / 4 = 30 learners"],
         "All pie chart sector angles must add up to 360 deg.", "Keep discrete intervals non-overlapping (e.g. 0-9, 10-19).")
    ]

    p_curr = 5
    topic_start_pages = {}
    for u in TOPICS_L1:
        (t_num, title, kicker, p_kw, idea, formula, ex_q, ex_steps, g_rule, w_rule) = u
        topic_start_pages[t_num] = p_curr
        photo_rel = L1_TOPIC_PHOTOS[t_num]

        # Multi-Page Website-Style Visual Learn & Worked Exam Models (L1)
        if t_num in (12, 13, 14, 15, 16, 27, 28, 29, 37):
            learn_pages = build_extended_l1_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        else:
            learn_pages = build_l1_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        for hdr_sub, page_body in learn_pages:
            pages.append(K.page(page_body, header=(BOOK, f"Topic {t_num} &bull; {hdr_sub}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        # Right Page: Practice
        p_qs = TOPIC_L1_QUESTIONS[t_num]
        right_body = (
            K.page_title(f"{title}: Practice Drills", kicker=f"Topic {t_num} &bull; Your Workspace", badge="P")
            + K.practice_stack(p_qs, answer_label=None)
            + mqr.qr_video_strip("L1", t_num, title)
        )
        pages.append(K.page(right_body, header=(BOOK, f"Topic {t_num} &bull; Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p59-70: 3 End-of-Strand 4-Page Checkpoints = 12 pages
    cp_start_pages = {}
    for cp_idx in range(3):
        cp_start_pages[cp_idx + 1] = p_curr
        for cp_p in range(4):
            qs = CHECKPOINT_L1_QUESTIONS.get((cp_idx, cp_p), [
                {"q": f"<b>Question {cp_p*3+1}:</b> Level 1 problem assessing core skill.", "marks": 2},
                {"q": f"<b>Question {cp_p*3+2}:</b> Applied question requiring clear working and units.", "marks": 3, "weight": 1.3}
            ])
            cp_body = (
                K.page_title(f"Checkpoint Assessment {cp_idx+1} &bull; Part {cp_p+1}/4", kicker="Level 1 Review &bull; Exam Style", badge=f"CP{cp_idx+1}")
                + K.practice_stack(qs, start=cp_p*3+1, answer_label=None)
            )
            pages.append(K.page(cp_body, header=(BOOK, f"Checkpoint {cp_idx+1}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # p71-86: 2 Full Practice Exam Papers = 16 pages
    mock_start_pages = {}
    for m_idx in range(2):
        mock_start_pages[m_idx + 1] = p_curr
        mock_obj = MOCK_MATHS_L1_DATA[0] if m_idx == 0 else mcu.L1_CORE_MOCK_2
        # Section A: Non-Calculator (3 pages, 14 marks)
        for sa_p in range(3):
            sec_a_bar = (
                "<div style='background:#fef2f2;border-left:1.2mm solid #b91c1c;padding:2mm 3mm;margin-bottom:2.5mm;border-radius:1mm;font-size:8.6pt;color:#7f1d1d;'>"
                "<b>Section A &bull; Non-Calculator:</b> 25 minutes &bull; 14 marks total &bull; Do <b>not</b> use a calculator for Q1&ndash;Q6.</div>"
                if sa_p == 0 else ""
            )
            sa_body = (
                K.page_title(f"Mock Exam {m_idx+1} &bull; Section A (Non-Calculator)",
                             kicker=f"Level 1 Mock Exam &bull; Part {sa_p+1} of 3 &bull; No Calculator Allowed",
                             badge=f"M{m_idx+1}A")
                + sec_a_bar
                + K.practice_stack(mock_obj["sec_a"][sa_p], start=sa_p*2+1, answer_label=None)
            )
            pages.append(K.page(sa_body, header=(BOOK, f"Mock {m_idx+1} &bull; Section A"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        # Section B: Calculator Allowed (5 pages, 42 marks)
        for sb_p in range(5):
            sec_b_bar = (
                "<div style='background:#f0f9ff;border-left:1.2mm solid #0369a1;padding:2mm 3mm;margin-bottom:2.5mm;border-radius:1mm;font-size:8.6pt;color:#0c4a6e;'>"
                "<b>Section B &bull; Calculator Allowed:</b> 1 hour 20 minutes &bull; 42 marks total &bull; Show all working for Q7&ndash;Q16.</div>"
                if sb_p == 0 else ""
            )
            sb_body = (
                K.page_title(f"Mock Exam {m_idx+1} &bull; Section B (Calculator Allowed)",
                             kicker=f"Level 1 Mock Exam &bull; Part {sb_p+1} of 5 &bull; Calculator Permitted",
                             badge=f"M{m_idx+1}B")
                + sec_b_bar
                + K.practice_stack(mock_obj["sec_b"][sb_p], start=sb_p*2+7, answer_label=None)
            )
            pages.append(K.page(sb_body, header=(BOOK, f"Mock {m_idx+1} &bull; Section B"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # Reference Section via K.ref_pages (Granular blocks so 0 overflows)
    ref_start_page = p_curr
    ref_blocks = []
    for t_idx in range(1, 38):
        t_title, t_sol = ref.MATHS_L1_TOPIC_SOLUTIONS[t_idx]
        ref_blocks.append(K.ref_block(t_title, t_sol))
    for cp_i in (1, 2, 3):
        cp_title, cp_sol = ref.MATHS_L1_CHECKPOINT_SOLUTIONS[cp_i]
        ref_blocks.append(K.ref_block(cp_title, cp_sol))
    l1_core_mock_sols = {1: ref.MATHS_L1_MOCK_SOLUTIONS[1], 2: mcu.L1_CORE_MOCK_2_SOL}
    ref_blocks.extend(split_mock_sol_blocks(l1_core_mock_sols))
    ref_blocks.append(K.ref_block("Level 1 Formulas &amp; Conversions", ref.MATHS_L1_FORMULAS))
    g_l1 = ref.MATHS_L1_GLOSSARY
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 1)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l1[:6])))
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 2)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l1[6:])))
    l1_index_page_map = {
        "Adding & subtracting money": topic_start_pages[3],
        "Angles & straight lines": topic_start_pages[25],
        "Area of rectangles & L-shapes": topic_start_pages[24],
        "Bar charts & scales": topic_start_pages[31],
        "BIDMAS (order of operations)": topic_start_pages[13],
        "Capacity (ml & litres)": topic_start_pages[22],
        "Checkpoints 1, 2, 3": cp_start_pages[1],
        "Compass directions": topic_start_pages[26],
        "Decimals & rounding": topic_start_pages[7],
        "Division with remainders": topic_start_pages[5],
        "Equivalent fractions & FDP": topic_start_pages[15],
        "Estimation & checking": topic_start_pages[11],
        "Formulas in words": topic_start_pages[14],
        "Fractions of amounts": topic_start_pages[6],
        "Grouped discrete data": topic_start_pages[37],
        "Line graphs & pie charts": topic_start_pages[37],
        "Line symmetry & 2D shapes": topic_start_pages[25],
        "Maps & map scales": topic_start_pages[29],
        "Mean average": topic_start_pages[33],
        "Metric length (mm, cm, m, km)": topic_start_pages[20],
        "Mock exams 1 & 2": mock_start_pages[1],
        "Money & giving change": topic_start_pages[17],
        "Multiplication (column)": topic_start_pages[4],
        "Multiplying & dividing by 10, 100, 1,000": topic_start_pages[16],
        "Negative numbers": topic_start_pages[2],
        "Percentages & simple interest": topic_start_pages[8],
        "Perimeter of rectangles": topic_start_pages[23],
        "Pictograms with keys": topic_start_pages[32],
        "Place value & ordering numbers": topic_start_pages[1],
        "Probability words & scales": topic_start_pages[36],
        "Proportion & recipes": topic_start_pages[10],
        "Range (measure of spread)": topic_start_pages[34],
        "Ratio sharing (2 parts)": topic_start_pages[9],
        "Reading unnumbered scales": topic_start_pages[16],
        "Square numbers": topic_start_pages[12],
        "Tables of data": topic_start_pages[35],
        "Tally charts": topic_start_pages[30],
        "Time (12h & 24h clock)": topic_start_pages[18],
        "Timetables (bus & train)": topic_start_pages[19],
        "Volume of cubes & cuboids": topic_start_pages[27],
        "Weight (g & kg)": topic_start_pages[21],
        "2D nets & 3D shapes": topic_start_pages[28],
    }
    ix_slices = [
        ("Curriculum &amp; Topic Index (A–L)", ref.MATHS_L1_INDEX[:8]),
        ("Curriculum &amp; Topic Index (M–Z)", ref.MATHS_L1_INDEX[8:]),
    ]
    for ix_title, ix_subset in ix_slices:
        ix_html = ""
        for letter, entries in ix_subset:
            for t, _p in entries:
                assert t in l1_index_page_map, f"Missing L1 index key: {t}"
            items = "".join(f"<div class='ix'><span>{t}</span><span>{l1_index_page_map[t]}</span></div>" for t, _p in entries)
            ix_html += f"<div class='ix-letter'>{letter}</div>{items}"
        ref_blocks.append(K.ref_block(ix_title, ix_html))

    ref_page_list = K.ref_pages("Reference Section: Solutions, Formulas &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Step-by-Step Worked Answers, Formulas &amp; Glossary",
                                cols=2, theme=cover_theme, notes_title="My Calculation Notes &amp; Formula Log", house_style=True)
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Self-Audit
    audit_page_no = p_curr
    audit_body = (
        K.page_title("My Level 1 Progress Check", kicker="Final Review &bull; Exam Readiness", badge="AUDIT")
        + K.box_html(
            "<p>Check off your skills before taking your Functional Skills Maths Level 1 exam:</p>"
            + K.bullets([
                "I can add, subtract, multiply, and divide whole numbers and decimals.",
                "I can calculate simple fractions (1/2, 1/4, 3/4) and percentages (10%, 25%, 50%).",
                "I can convert between metric units (mm, cm, m, km; g, kg; ml, l).",
                "I can calculate perimeter and area of rectangular spaces.",
                "I can read information from tables, bar charts, and timetables.",
                "I always show my working and write the correct units (£, m, kg)."
            ]),
            title="Core Level 1 Maths Skills"
        )
        + K.fill_notes("Personal Exam Day Checklist &amp; Targets", 40)
    )
    pages.append(K.page(audit_body, header=(BOOK, "Self-Audit"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("Candidate Formula Practice &amp; Tutor Sign-Off", kicker="Level 1 Exam Readiness", badge="SIGN")
            + K.fill_grid("Candidate Formula Memory &amp; Pre-Exam Working Space", 200)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Formula Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p3-p4: Official Specification Checklist & Red / Amber / Green Confidence Checklist
    pages[2], pages[3] = mqr.build_dfe_tracker_pages("L1", BOOK, topic_start_pages, page_start=3)

    # Populate p2: Complete 2-Column Table of Contents
    toc_left = [
        ("SPEC", "Topics List &amp; Red / Amber / Green Confidence Checklist", [
            ("L1", "Full Level 1 Topics &amp; Red / Amber / Green Confidence Checklist", "3"),
        ]),
        ("T1–T16", "Strand 1: Number &amp; Whole Number Operations", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_L1[:16]
        ]),
        ("T17–T29", "Strand 2: Measures, Money &amp; Shapes", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_L1[16:29]
        ]),
    ]
    toc_right = [
        ("T30–T37", "Strand 3: Handling Data, Tables &amp; Charts", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_L1[29:37]
        ]),
        ("CP1–CP3", "End-of-Strand Checkpoint Assessments (12p)", [
            ("CP1", "Strand 1: Number Checkpoint", str(cp_start_pages[1])),
            ("CP2", "Strand 2: Measures, Shapes &amp; Space Checkpoint", str(cp_start_pages[2])),
            ("CP3", "Strand 3: Handling Data &amp; Probability Checkpoint", str(cp_start_pages[3])),
        ]),
        ("M1–M2", "Realistic Mock Examinations (16p)", [
            ("M1", "Mock Exam 1 (Section A Non-Calc &amp; Section B Calc)", str(mock_start_pages[1])),
            ("M2", "Mock Exam 2 (Section A Non-Calc &amp; Section B Calc)", str(mock_start_pages[2])),
        ]),
        ("REF", "Solutions, Formulas, Glossary &amp; Index", [
            ("SOL", "Step-by-Step Worked Answers, Formulas &amp; Index", str(ref_start_page)),
            ("AUDIT", "My Level 1 Progress Check", str(audit_page_no)),
        ]),
    ]
    pages[1] = maths_toc_page(
        "Mathematics Level 1 Core Study Guide",
        "Complete 37-Topic Curriculum, Visual Models, End-of-Strand Checkpoints &amp; 2 Official Mocks",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_Maths_Level_1_Core_Guide.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - Maths Level 1 Core Guide", extra_css=VISUAL_MATHS_CSS)
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


# =============================================================================
# 4. Maths Level 1 Companion Workbook
# =============================================================================
def build_maths_l1_workbook():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Maths_Level_1_Companion_Workbook.pdf")
    print("="*70)

    BOOK = "Maths Level 1 Companion Workbook"
    front_cov = COV / "maths_l1_companion_cover_page-1.png"
    back_cov = COV / "maths_l1_companion_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    pages.append(K.front_cover(front_cov))
    pages.append(None)  # p2: 2-Column Table of Contents

    # 34 Drill Worksheets = 68 pages (p3 to p70)
    p_curr = 3
    ws_start_pages = {}
    ws_titles = {}
    ws_title_map = {n: t for n, t, _, _ in L1_DRILL_ANSWER_KEY}
    for d_idx in range(34):
        ws_num = d_idx + 1
        ws_start_pages[ws_num] = p_curr
        ws_title = ws_title_map[ws_num]
        ws_titles[ws_num] = ws_title
        drill_qs = WORKBOOK_L1_DRILLS.get(ws_num, [
            {"q": f"<b>Task {ws_num}.1:</b> Foundation problem testing accurate calculation.", "marks": 2},
            {"q": f"<b>Task {ws_num}.2:</b> Practical workplace problem with numbers and units.", "marks": 2}
        ])
        p1_body, p2_body = build_l1_companion_worksheet_html(d_idx, ws_num, ws_title, "", drill_qs)
        pages.append(K.page(p1_body, header=(BOOK, f"Worksheet {ws_num} &bull; Quick Practice Drills"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        pages.append(K.page(p2_body, header=(BOOK, f"Worksheet {ws_num} &bull; Exam Questions"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p71-82: 3 End-of-Strand 4-Page Checkpoints = 12 pages
    cp_start_page = p_curr
    for cp_idx in range(3):
        for cp_p in range(4):
            qs = mcu.L1_COMPANION_CHECKPOINTS.get((cp_idx, cp_p), CHECKPOINT_L1_QUESTIONS.get((cp_idx, cp_p), []))
            cp_body = (
                K.page_title(f"Checkpoint Assessment {cp_idx+1} &bull; Part {cp_p+1}/4", kicker="Strand Checkpoint", badge=f"CP{cp_idx+1}")
                + K.practice_stack(qs, start=cp_p*3+1, answer_label=None)
            )
            pages.append(K.page(cp_body, header=(BOOK, f"Checkpoint {cp_idx+1}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # p83-88: 3 Mixed Real-Life Job Tasks = 6 pages (2 pages each)
    cs_start_page = p_curr
    case_studies = [
        ("Retail Store Stock &amp; Customer Orders",
         "Calculate product totals, delivery weights, and customer receipts.",
         [
             {"q": "<b>Task 1 (Order Cost &amp; Staff Discount):</b> A customer orders 4 fleeces at £22.50 each, 3 pairs of walking boots at £45.00 each, and 5 pairs of thermal socks at £4.80 per pair. Calculate the subtotal before discount, and find the final amount payable after a 10% loyalty discount.", "marks": 3},
             {"q": "<b>Task 2 (Parcel Weight &amp; Courier Postage):</b> Each fleece weighs 450 g, each pair of boots weighs 1,100 g, and each pair of socks weighs 80 g. The cardboard shipping box weighs 400 g. Calculate the total parcel weight in kilograms. If courier delivery costs £6.50 for parcels up to 5 kg and £9.75 for parcels over 5 kg, how much is the postage?", "marks": 3}
         ]),
        ("Community Garden &amp; Perimeter Fencing",
         "Determine border lengths, turf area, and soil bag quantities.",
         [
             {"q": "<b>Task 1 (Boundary Fencing Cost):</b> A rectangular community garden plot measures 14 metres long by 8 metres wide. Wooden fencing panels are installed around all four sides, except for a 2-metre wide entrance gate. Fencing costs £15.00 per metre. Calculate the total length of fencing required and its total cost.", "marks": 3},
             {"q": "<b>Task 2 (Lawn Turf Area &amp; Compost Bags):</b> Inside the plot, a rectangular lawn area measuring 9 metres by 5 metres is laid with turf costing £6.00 per m². In addition, 15 bags of organic compost are bought at £4.50 per bag. Calculate the combined cost of the turf and compost.", "marks": 3}
         ]),
        ("Sports Club Event Budget &amp; Ticket Sales",
         "Calculate ticket revenue, refreshment expenses, and final profit.",
         [
             {"q": "<b>Task 1 (Ticket Revenue):</b> A local football club holds an awards evening. They sell 85 adult tickets at £12.00 each and 40 junior tickets at £6.50 each. Calculate the total money raised from ticket sales.", "marks": 3},
             {"q": "<b>Task 2 (Event Expenses &amp; Net Profit):</b> The club pays £350.00 for hall hire, £425.00 for buffet catering, and £115.00 for trophies and medals. Calculate the total expenses and work out the net profit made by the club.", "marks": 3}
         ])
    ]
    for cs_idx, (cs_title, cs_desc, cs_tasks) in enumerate(case_studies):
        cs_photo = WORKBOOK_L1_PHOTOS[34 + cs_idx]
        spec_box = K.box_html(f"<p style='margin:0 0 1mm 0;font-size:9.4pt;line-height:1.3;'>{cs_desc}</p><p style='margin:0;font-size:8.8pt;color:var(--primary);'>Work through each task cleanly, show all working steps, and state units in every answer.</p>", "Project Brief")
        cs_body_1 = (
            K.page_title(f"Case Study {cs_idx+1}: {cs_title}", kicker="Real-Life Project Task", badge=f"CS{cs_idx+1}")
            + maths_paired_scenario(cs_photo, f"Case Study {cs_idx+1}: {cs_title}", spec_box)
            + K.practice_stack(cs_tasks, answer_label=None)
        )
        pages.append(K.page(cs_body_1, header=(BOOK, f"Case Study {cs_idx+1}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        step_guide = (
            "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm;margin-bottom:3mm;'>"
            "<div style='border:0.3mm solid var(--border);border-radius:1.5mm;padding:2mm 2.5mm;background:#f8fafc;font-size:8.3pt;'><b>Step 1: Task 1 Working</b><br><span style='color:var(--muted);'>Set out totals &amp; convert units cleanly</span></div>"
            "<div style='border:0.3mm solid var(--border);border-radius:1.5mm;padding:2mm 2.5mm;background:#f8fafc;font-size:8.3pt;'><b>Step 2: Task 2 Working</b><br><span style='color:var(--muted);'>Keep full decimals until the end</span></div>"
            "<div style='border:0.3mm solid var(--border);border-radius:1.5mm;padding:2mm 2.5mm;background:#f0fdf4;font-size:8.3pt;'><b>Step 3: Final Check</b><br><span style='color:var(--muted);'>Include &pound;/m/kg &amp; do a reverse check</span></div>"
            "</div>"
        )
        cs_body_2 = (
            K.page_title(f"Case Study {cs_idx+1} &bull; Your Workspace", kicker="Step-by-Step Workspace")
            + step_guide
            + K.fill_grid("Full calculation working and final answer check:", 175)
        )
        pages.append(K.page(cs_body_2, header=(BOOK, f"Case Study {cs_idx+1} &bull; Grid"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p89-104: 2 Full Practice Exam Papers = 16 pages
    papers_start_page = p_curr
    for m_idx in range(2):
        paper_data = mcu.L1_COMPANION_PRACTICE_PAPERS[m_idx]
        paper_all_qs = []
        for p in paper_data["sec_a"]:
            paper_all_qs.extend(p)
        for p in paper_data["sec_b"]:
            paper_all_qs.extend(p)
        for p_idx in range(8):
            p_slice = paper_all_qs[p_idx*2 : p_idx*2+2]
            is_sec_a = p_idx < 3
            sec_kicker = "Section A &bull; Non-Calculator (14 Marks)" if is_sec_a else "Section B &bull; Calculator Allowed (42 Marks)"
            sec_bar = ""
            if p_idx == 0:
                sec_bar = "<div style='background:#fef2f2;border-left:1.2mm solid #b91c1c;padding:2mm 3mm;margin-bottom:2.5mm;border-radius:1mm;font-size:8.6pt;color:#7f1d1d;'><b>Section A &bull; Non-Calculator:</b> 25 minutes &bull; 14 marks total &bull; Do <b>not</b> use a calculator for Q1&ndash;Q6.</div>"
            elif p_idx == 3:
                sec_bar = "<div style='background:#f0f9ff;border-left:1.2mm solid #0369a1;padding:2mm 3mm;margin-bottom:2.5mm;border-radius:1mm;font-size:8.6pt;color:#0c4a6e;'><b>Section B &bull; Calculator Allowed:</b> 1 hour 20 minutes &bull; 42 marks total &bull; Show all working for Q7&ndash;Q16.</div>"
            m_body = (
                K.page_title(f"Practice Paper {m_idx+1} &bull; Page {p_idx+1} of 8", kicker=sec_kicker, badge=f"P{m_idx+1}")
                + sec_bar
                + K.practice_stack(p_slice, start=p_idx*2+1, answer_label=None)
            )
            pages.append(K.page(m_body, header=(BOOK, f"Practice Paper {m_idx+1}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # Reference Section via K.ref_pages (Granular blocks so 0 overflows)
    ref_start_page = p_curr
    ref_blocks = []
    for ws_n, ws_t, d_ans, e_ans in L1_DRILL_ANSWER_KEY:
        d_html = " &bull; ".join(f"<b>({i})</b> {a}" for i, a in enumerate(d_ans, 1))
        e_html = " &bull; ".join(f"<b>Q{i}:</b> {a}" for i, a in enumerate(e_ans, 1))
        ref_blocks.append(K.ref_block(f"W{ws_n}: {ws_t}", f"<p style='margin:0 0 1mm;'><b>Part A Drills:</b> {d_html}</p><p style='margin:0;'><b>Part B Exam:</b> {e_html}</p>"))
    ref_blocks.append(K.ref_block(
        "Case Studies 1–3 Model Solutions",
        "<p style='margin:0 0 1.2mm;'><b>CS1 (Retail Orders):</b> Subtotal = £90 + £135 + £24 = <b>£249.00</b>; After 10% discount = <b>£224.10</b>. Weight = 5,900 g = <b>5.9 kg</b> → Postage = <b>£9.75</b>.</p>"
        "<p style='margin:0 0 1.2mm;'><b>CS2 (Community Garden):</b> Fencing = 44 m − 2 m = <b>42 m</b> × £15 = <b>£630.00</b>. Turf = 45 m² × £6 = £270; Compost = £67.50; Total = <b>£337.50</b>.</p>"
        "<p style='margin:0;'><b>CS3 (Sports Club Event):</b> Tickets = £1,020 + £260 = <b>£1,280.00</b>. Expenses = <b>£890.00</b>; Net profit = £1,280 − £890 = <b>£390.00</b>.</p>"
    ))
    for cp_i in (1, 2, 3):
        cp_title, cp_sol = mcu.L1_COMPANION_CHECKPOINT_SOLUTIONS[cp_i]
        ref_blocks.append(K.ref_block(cp_title, cp_sol))
    ref_blocks.extend(split_mock_sol_blocks(mcu.L1_COMPANION_PAPER_SOLUTIONS))
    ref_blocks.append(K.ref_block("Level 1 Checking &amp; Workplace Estimation Toolkit", mcu.COMPANION_L1_EXAM_TOOLKIT))
    g_l1_wb = ref.MATHS_L1_GLOSSARY
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 1)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l1_wb[:6])))
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 2)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_l1_wb[6:])))
    wb1_ix_entries = [
        ((ws_titles[i].split(":", 1)[1].strip() if ":" in ws_titles[i] else ws_titles[i]), ws_start_pages[i])
        for i in range(1, 35)
    ]
    wb1_ix_entries.extend([
        ("Checkpoints 1–3", cp_start_page),
        ("Case Studies 1–3", cs_start_page),
        ("Practice Papers 1–2", papers_start_page),
    ])
    wb1_ix_entries.sort(key=lambda x: x[0].lower())
    mid_ix1 = (len(wb1_ix_entries) + 1) // 2
    ref_blocks.append(K.ref_block("Curriculum &amp; Topic Index (Part 1)", "".join(f"<div class='ix'><span>{t}</span><span>{p}</span></div>" for t, p in wb1_ix_entries[:mid_ix1])))
    ref_blocks.append(K.ref_block("Curriculum &amp; Topic Index (Part 2)", "".join(f"<div class='ix'><span>{t}</span><span>{p}</span></div>" for t, p in wb1_ix_entries[mid_ix1:])))

    ref_page_list = K.ref_pages("Companion Workbook Reference: Complete Worked Answers", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Worked Answers for All 34 Worksheets, Case Studies, Checkpoints &amp; Papers",
                                cols=2, theme=cover_theme, notes_title="My Workbook Review &amp; Notes", house_style=True)
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Self-Assessment Progress Checklist page
    checklist_page_1 = p_curr
    cl1_html = (
        K.page_title("My Level 1 Progress Checklist", kicker="Self-Assessment &amp; Exam Readiness", badge="CHECK")
        + "<p style='margin:0 0 2mm;font-size:8.6pt;color:var(--muted);'>Tick each worksheet once you have completed all drills and checked your answers in the back of the book.</p>"
        + "<div style='display:grid;grid-template-columns:1fr 1fr;gap:4mm;font-size:7.8pt;line-height:1.28;'>"
        + "<table style='width:100%;border-collapse:collapse;'><thead><tr style='background:var(--primary-pale);'><th style='padding:1mm;text-align:left;'>ID</th><th style='padding:1mm;text-align:left;'>Topic</th><th style='padding:1mm;text-align:center;'>Done</th><th style='padding:1mm;text-align:center;'>Need Review</th></tr></thead><tbody>"
        + "".join(
            f"<tr style='border-bottom:0.2mm solid #e2e8f0;'>"
            f"<td style='padding:1.05mm 1.2mm;font-weight:700;color:var(--primary);'>W{i}</td>"
            f"<td style='padding:1.05mm 1.2mm;'>{ws_titles[i].split(':', 1)[1].strip() if ':' in ws_titles[i] else ws_titles[i]}</td>"
            f"<td style='padding:1.05mm 1.2mm;text-align:center;'>&#9744;</td>"
            f"<td style='padding:1.05mm 1.2mm;text-align:center;'>&#9744;</td></tr>"
            for i in range(1, 18)
        )
        + "</tbody></table>"
        + "<table style='width:100%;border-collapse:collapse;'><thead><tr style='background:var(--primary-pale);'><th style='padding:1mm;text-align:left;'>ID</th><th style='padding:1mm;text-align:left;'>Topic</th><th style='padding:1mm;text-align:center;'>Done</th><th style='padding:1mm;text-align:center;'>Need Review</th></tr></thead><tbody>"
        + "".join(
            f"<tr style='border-bottom:0.2mm solid #e2e8f0;'>"
            f"<td style='padding:1.05mm 1.2mm;font-weight:700;color:var(--primary);'>W{i}</td>"
            f"<td style='padding:1.05mm 1.2mm;'>{ws_titles[i].split(':', 1)[1].strip() if ':' in ws_titles[i] else ws_titles[i]}</td>"
            f"<td style='padding:1.05mm 1.2mm;text-align:center;'>&#9744;</td>"
            f"<td style='padding:1.05mm 1.2mm;text-align:center;'>&#9744;</td></tr>"
            for i in range(18, 35)
        )
        + "</tbody></table></div>"
    )
    pages.append(K.page(cl1_html, header=(BOOK, "My Progress Checklist"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("My Final Exam Notes &amp; Working Space", kicker="Workbook Completion Notes", badge="NOTES")
            + K.fill_grid("Extra calculations, key formulas to remember, and revision reminders:", 200)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Completion Notes"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p2: Complete 2-Column Table of Contents
    def clean_ws_label(t):
        return t.split(":", 1)[1].strip() if ":" in t else t

    toc_left = [
        ("W1–W21", "Guided Workplace Practice Drills (Part 1)", [
            (f"W{i}", clean_ws_label(ws_titles[i]), str(ws_start_pages[i])) for i in range(1, 22)
        ]),
    ]
    toc_right = [
        ("W22–W34", "Guided Workplace Practice Drills (Part 2)", [
            (f"W{i}", clean_ws_label(ws_titles[i]), str(ws_start_pages[i])) for i in range(22, 35)
        ]),
        ("CP &amp; CS", "Checkpoints &amp; Real-Life Case Studies", [
            ("CP1–CP3", "3 End-of-Strand 4-Page Checkpoints", str(cp_start_page)),
            ("CS1–CS3", "3 Mixed Real-Life Job Tasks (Retail, Garden, Club)", str(cs_start_page)),
        ]),
        ("PAPERS", "Full Realistic Practice Examination Papers", [
            ("P1–P2", "2 Realistic Practice Exam Papers (16 pages)", str(papers_start_page)),
        ]),
        ("REF", "Worked Answers, Checklist, Glossary &amp; Index", [
            ("SOL", "Worksheets 1–34, Checkpoints, Glossary &amp; Index", str(ref_start_page)),
            ("CHK", "My Level 1 Progress Checklist", str(checklist_page_1)),
        ]),
    ]
    pages[1] = maths_toc_page(
        "Mathematics Level 1 Companion Workbook",
        "34 Guided Workplace Practice Drills, 5mm Working Grids, Case Studies &amp; 2 Full Practice Papers",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_Maths_Level_1_Companion_Workbook.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - Maths Level 1 Companion Workbook", extra_css=VISUAL_MATHS_CSS)
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


# =============================================================================
# 5. Maths Entry Level 3 Core Foundations Guide (14pt Font)
# =============================================================================
def build_maths_e3_core():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Maths_Entry_Level_3_Core_Guide.pdf")
    print("="*70)

    BOOK = "Maths Entry 3 Core Guide"
    front_cov = COV / "maths_e3_core_cover_page-1.png"
    back_cov = COV / "maths_e3_core_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    pages.append(K.front_cover(front_cov))
    pages.append(None)  # p2: 2-Column Table of Contents
    pages.append(None)  # p3: DfE Spec & Red / Amber / Green Confidence Checklist (1/2)
    pages.append(None)  # p4: DfE Spec & Red / Amber / Green Confidence Checklist (2/2)

    # 24 Two-Page Topics = 48+ pages (p5+)
    TOPICS_E3 = [
        # Strand 1: Number (12 topics)

        (1, "Counting, Reading & Writing Numbers up to 1,000", "Number &bull; Entry 3", "everyday objects lifestyle",
         "Numbers up to 1,000 have three place value columns: Hundreds (H), Tens (T), and Units (U).",
         "In 468: 4 hundreds (400), 6 tens (60), 8 units (8). Words: four hundred and sixty-eight.",
         "Write the number five hundred and twenty-four in digits.",
         ["5 hundreds = 500", "2 tens = 20", "4 units = 4", "Combined digits = <b>524</b>"],
         "Always write digits clearly in the correct column.", "Don't write 50024 — remember each column takes one digit!"),
        (2, "Comparing & Ordering Numbers to 1,000", "Number &bull; Entry 3", "supermarket retail shelves groceries",
         "Compare numbers by looking at the largest place value column first (Hundreds, then Tens, then Units).",
         "> means greater than (e.g. 520 > 480). < means less than (e.g. 310 < 390). = means equal to.",
         "Put these parcel weights in order from lightest to heaviest: 482 g, 419 g, 503 g, 475 g.",
         ["Compare hundreds: 419, 475, 482 all start with 4; 503 starts with 5", "Compare tens: 419 (1 ten), 475 (7 tens), 482 (8 tens)", "Correct order: <b>419 g, 475 g, 482 g, 503 g</b>"],
         "The wide end of the > symbol always points towards the larger number.", "Always check whether question asks for smallest-to-largest or largest-to-smallest!"),
        (3, "Addition: Column Method with Regrouping", "Number &bull; Entry 3", "receipts invoice checking audit",
         "Column addition adds numbers in vertical columns from right to left (Units first, then Tens, then Hundreds).",
         "If a column adds up to 10 or more, carry the 1 into the next column on the left.",
         "A shop assistant sells 248 items on Friday and 375 items on Saturday. Find the total items sold.",
         ["Units: 8 + 5 = 13 (write 3, carry 1)", "Tens: 4 + 7 + 1 = 12 (write 2, carry 1)", "Hundreds: 2 + 3 + 1 = 6", "Total = <b>623 items</b>"],
         "Always line up your columns from the right-hand side.", "Don't forget to add in any carried digits!"),
        (4, "Subtraction: Column Method with Borrowing", "Number &bull; Entry 3", "coins pounds currency cash",
         "Column subtraction subtracts the bottom digit from the top digit in each column from right to left.",
         "If the top digit is smaller than the bottom digit, borrow 1 from the column to the left.",
         "A warehouse has 642 boxes in stock. 278 boxes are dispatched on a lorry. How many boxes remain?",
         ["Units: 2 - 8 cannot do; borrow 1 from tens -> 12 - 8 = 4", "Tens: 3 - 7 cannot do; borrow 1 from hundreds -> 13 - 7 = 6", "Hundreds: 5 - 2 = 3", "Remaining = <b>364 boxes</b>"],
         "Never swap the digits around: if the top is smaller, you MUST borrow!", "Check by adding backwards: 265 + 185 = 450."),
        (5, "Multiplication Facts: 2, 3, 4, 5 & 10", "Number &bull; Entry 3", "everyday objects lifestyle",
         "Multiplication is repeated addition. Learn your times tables to calculate quickly in everyday life.",
         "2x table doubles numbers; 5x table ends in 0 or 5; 10x table adds a place-value zero.",
         "A pharmacy orders 8 packs of face masks. Each pack contains 5 masks. How many masks altogether?",
         ["Calculation: 8 packs x 5 masks", "Use 5 times table: 5, 10, 15, 20, 25, 30, 35, 40", "Total masks = <b>40 masks</b>"],
         "Multiplication can be done in any order: 8 x 5 is the same as 5 x 8.", "Multiplying by 10 shifts digits one place to the left."),
        (6, "Multiplying 2-Digit Numbers by 1-Digit", "Number &bull; Entry 3", "kitchen cooking scales recipe",
         "To multiply a 2-digit number by a single digit: Multiply the units first, then multiply the tens.",
         "Partitioning method: 24 x 3 = (20 x 3) + (4 x 3) = 60 + 12 = 72.",
         "A baker makes 3 batches of muffins. Each batch has 24 muffins. How many muffins in total?",
         ["Multiply units: 4 x 3 = 12 (write 2, carry 1)", "Multiply tens: 2 x 3 = 6; add carry: 6 + 1 = 7", "Total muffins = <b>72 muffins</b>"],
         "Break large numbers into tens and units to multiply mentally.", "Check: 25 x 3 = 75, so 72 is very sensible."),
        (7, "Division Facts & Sharing with Remainders", "Number &bull; Entry 3", "warehouse stock inventory boxes",
         "Division shares an amount into equal groups: Total / Number of groups = Items per group.",
         "Any leftover amount is called the remainder.",
         "Share 29 safety badges equally between 4 team members. How many does each get, and how many are left over?",
         ["4 x 7 = 28", "29 - 28 = 1 remainder", "Each person gets <b>7 badges</b> with <b>1 left over</b>"],
         "Multiplication is the opposite of division: 28 / 4 = 7 because 7 x 4 = 28.", "Remainder must always be smaller than the number you divided by."),
        (8, "Fractions of Shapes & Amounts: 1/2, 1/4, 1/3, 1/5, 1/10", "Number &bull; Entry 3", "kitchen cooking scales recipe",
         "A fraction represents equal parts of a whole. 1/2 = half (divide by 2); 1/4 = quarter (divide by 4).",
         "1/3 = third (divide by 3); 1/5 = fifth (divide by 5); 1/10 = tenth (divide by 10).",
         "Find 1/4 of £32 for a customer discount.",
         ["Divide by 4: £32 / 4", "Calculation: 4 x 8 = 32", "Discount = <b>£8.00</b>"],
         "To find half, divide by 2. To find a quarter, halve and halve again.", "All parts of a fraction MUST be equal in size."),
        (9, "Decimals: Money, Tenths & Decimal Sequences", "Number &bull; Entry 3", "receipts invoice checking audit",
         "Decimals separate whole numbers from tenths and hundredths (money uses 2 decimal places). In decimal sequences, add or subtract the same steady step each time.",
         "£4.50 = 4 pounds 50p. Decimal sequences: in 1.2, 1.4, 1.6, 1.8, add +0.2 to get 2.0 (ten tenths roll into the next whole number, NOT 1.10!).",
         "Find the next two numbers in the decimal sequence: 0.4, 0.7, 1.0, 1.3, ___, ___.",
         ["Find the step rule: 0.7 - 0.4 = +0.3 each step", "Add 0.3 to 1.3: 1.3 + 0.3 = <b>1.6</b>", "Add 0.3 again: 1.6 + 0.3 = <b>1.9</b>"],
         "Always write two digits after the decimal point for money (£3.50, not £3.5).", "When crossing a whole number in +0.2 steps: 1.8 + 0.2 = 2.0, NOT 1.10!"),
        (10, "Rounding Numbers & Money (£1 & 10p)", "Number &bull; Entry 3", "supermarket retail shelves groceries",
         "Rounding gives a simple approximate number or money amount (to the nearest £1 or 10p) that is close to the real value.",
         "Look at the next digit (or pence): 5 or more (50p+ for £1, 5p+ for 10p) rounds up; 4 or less stays the same.",
         "Round 67 to the nearest 10 for a quick stock estimate.",
         ["Units digit is 7", "Since 7 >= 5, round the tens digit up from 60 to 70", "Rounded = <b>70</b>"],
         "Numbers ending in 5 always round UP to the higher ten.", "Rounding helps check your answers are sensible."),

        (11, "Money Calculations: Adding Costs & Giving Change", "Number &bull; Entry 3", "coins pounds currency cash",
         "Add prices to find the total bill. Subtract from the payment note to calculate change.",
         "Change = Payment note - Total cost.",
         "You buy a sandwich for £2.85 and a hot drink for £1.65. You pay with a £5 note. Find your change.",
         ["Total cost: £2.85 + £1.65 = £4.50", "Subtract from £5.00: £5.00 - £4.50", "Change = <b>£0.50</b> (50p)"],
         "Count up from £4.50 to £5.00: add 50p to make £5.", "Always check you haven't dropped any pence digits."),
        (12, "Checking Answers & Estimating", "Number &bull; Entry 3", "everyday objects lifestyle",
         "Use the opposite (reverse) sum to check exact answers, and round numbers to the nearest 10 or 100 to estimate totals.",
         "+ checks - | - checks + | x checks / | Round to nearest 10 or 100 to estimate.",
         "Check 348 + 195 = 543 using subtraction.",
         ["Start from total 543 and subtract 195", "543 - 195 = <b>348</b> (Matches!)"],
         "Never just repeat the same sum when asked to show a check.", "Round each number first before adding or subtracting to make a quick estimate."),
        # Strand 2: Measures & Shapes (9 topics)

        (13, "Telling Time: Clock Faces & Digital 12h/24h", "Measure &bull; Entry 3", "everyday objects wall clock time",
         "Clock hands: Short hand points to hours; long hand points to minutes (each number = 5 minutes).",
         "Digital time shows hours : minutes. 24h clock: 14:00 is 2:00 pm (add 12 to afternoon hours).",
         "A shift starts at quarter past 9 in the morning. Write this time in digital 12-hour format.",
         ["Quarter past is 15 minutes past the hour", "Morning is am", "Digital time = <b>9:15 am</b>"],
         "60 minutes = 1 hour; 30 minutes = half past; 15 minutes = quarter past.", "Afternoon times in 24h add 12 to the hour."),
        (14, "Measuring Length: mm, cm and metres", "Measure &bull; Entry 3", "tape measure centimetres metric",
         "Use a ruler or tape measure to measure lengths accurately in metric units.",
         "10 millimetres (mm) = 1 centimetre (cm). 100 centimetres (cm) = 1 metre (m).",
         "A table is 1 metre and 40 cm long. What is its total length in centimetres?",
         ["1 metre = 100 cm", "Add 40 cm: 100 + 40", "Total length = <b>140 cm</b>"],
         "Start measuring from the 0 mark on the ruler, NOT from the wooden end!", "Small objects use mm or cm; rooms and buildings use metres."),
        (15, "Measuring Weight: grams (g) and kilograms (kg)", "Measure &bull; Entry 3", "measuring tools digital scales",
         "Weighing scales measure how heavy objects are. 1,000 grams (g) = 1 kilogram (kg).",
         "1 kg is roughly the weight of a standard bag of sugar.",
         "A recipe needs half a kilogram of flour. How many grams is this?",
         ["1 kg = 1,000 g", "Half of 1,000 g: 1,000 / 2", "Flour required = <b>500 grams</b>"],
         "Always check the scale dial increments: each tick mark might be 10g, 50g, or 100g.", "Letters and food ingredients use grams; luggage and people use kg."),
        (16, "Measuring Capacity: millilitres (ml) and litres (l)", "Measure &bull; Entry 3", "kitchen cooking scales recipe",
         "Measuring jugs measure liquids in millilitres (ml) and litres (l). 1,000 ml = 1 litre.",
         "Half a litre = 500 ml. Quarter of a litre = 250 ml.",
         "A kettle holds 1.5 litres of water. Convert this capacity into millilitres.",
         ["1 litre = 1,000 ml", "0.5 litre = 500 ml", "Total capacity = <b>1,500 ml</b>"],
         "Look at the water level from eye level at the bottom of the curved line.", "Medicine spoons hold 5 ml."),
        (17, "Reading Temperature Scales in °C", "Measure &bull; Entry 3", "everyday objects lifestyle",
         "Thermometers measure temperature in degrees Celsius (°C). Zero (0°C) is the freezing point of water.",
         "Temperatures above zero are warm; temperatures below zero (negative) are freezing cold.",
         "The thermometer in a medical room reads 21°C. The recommended temperature is 18°C. By how much is it too warm?",
         ["Subtract: 21°C - 18°C", "Difference = <b>3°C</b> too warm"],
         "Look at the markings on the thermometer to see if each line is 1°C or 2°C.", "Room temperature is usually around 20°C."),
        (18, "Right Angles & Lines of Symmetry", "Shapes &bull; Entry 3", "measuring_tools/geometric_2d_shapes.jpg",
         "A right angle is a 90° square corner (like the corner of a page). A line of symmetry splits a 2D shape into two matching mirror halves.",
         "Four right angles meet inside every square and rectangle. Count how many ways a shape folds cleanly onto itself.",
         "How many right angles and lines of symmetry does a square tile have?",
         ["Count the square corners: 4 corners = <b>4 right angles</b>", "Fold vertically, horizontally, and along both diagonals: <b>4 lines of symmetry</b>"],
         "Use the corner of a ruler or card to test whether an angle is a right angle!", "Rectangles have 2 lines of symmetry (not the diagonals!)."),
        (19, "Recognising 2D & 3D Shapes in Daily Life", "Shapes &bull; Entry 3", "blueprints plans architecture scale",
         "2D flat shapes: triangle (3 sides), square (4 equal sides), rectangle (4 sides), circle (round).",
         "3D solid shapes: cube (box with square faces), cuboid (box with rectangle faces), cylinder (tube/tin can), sphere (ball).",
         "A food tin has two circular flat ends and one curved side. Name this 3D shape.",
         ["Two circular faces and curved surface = <b>Cylinder</b>", "Examples: soup tin, coin roll, water pipe"],
         "2D shapes are flat on paper; 3D shapes are solid objects you can pick up.", "A square is a special type of rectangle where all 4 sides are equal."),

        (20, "Position, Movement & Compass Directions", "Shapes &amp; Position &bull; Entry 3", "compass direction navigation bearings",
         "Use position words: left, right, forwards, backwards, between, next to, opposite.",
         "Four compass points: North, East, South, West (clockwise from top).",
         "You walk North along a corridor, then turn right. Which compass direction are you now walking in?",
         ["Facing North (up)", "Turning right is 90° clockwise", "New direction = <b>East</b>"],
         "Remember: 'Never Eat Shredded Wheat' for North, East, South, West.", "A quarter turn clockwise is turning to the right."),
        (21, "Reading Information from Grid References", "Shapes &amp; Position &bull; Entry 3", "maps directions navigation route",
         "Grid references pinpoint locations on a map or floor plan using letters and numbers.",
         "Always read the horizontal coordinate first, then the vertical coordinate: 'Along the corridor and up the stairs'.",
         "On a community clinic map, the Pharmacy is in column C, row 4. What is its grid reference?",
         ["Letter first: C", "Number second: 4", "Grid reference = <b>C4</b>"],
         "Always write the horizontal letter first, followed by the vertical number.", "Check your finger points to the square where row and column meet."),
        # Strand 3: Handling Data (3 topics)

        (22, "Collecting Data: Tally Charts & Lists", "Data &bull; Entry 3", "tablet spreadsheet columns data",
         "Tally marks count items in groups of five: four vertical lines and one diagonal strike.",
         "Count tallies by fives to find totals quickly and accurately.",
         "A café records drinks sold during breakfast: Coffee has 3 full tally bundles and 2 single lines. Find total coffees.",
         ["Each bundle of 5 = 5 tallies", "3 bundles: 3 x 5 = 15", "Add 2 single lines: 15 + 2 = <b>17 coffees</b>"],
         "Count in fives first: 5, 10, 15, then count on: 16, 17.", "Draw the diagonal line through the group on the fifth count."),
        (23, "Reading & Drawing Bar Charts", "Data &bull; Entry 3", "analytics dashboard charts screen",
         "Bar charts use rectangular bars of equal width with equal gaps to show numbers for different categories.",
         "Read the height of each bar against the scale on the left side, and add a title and axis labels when drawing.",
         "In a college survey bar chart, 18 learners study English, 24 study Maths, and 12 study Digital Skills. Which subject has the most learners?",
         ["Compare bar heights: English = 18, Maths = 24, Digital = 12", "The tallest bar is Maths with <b>24 learners</b>"],
         "Look at the scale numbers carefully: check if each line is 1, 2, 5, or 10.", "Use a straight ruler across from the top of the bar to the number scale."),
        (24, "Sorting Data Using Venn & Carroll Diagrams", "Data &bull; Entry 3", "everyday objects lifestyle",
         "Venn diagrams sort items into overlapping circles. The overlap area contains items with BOTH properties.",
         "Carroll diagrams sort items into a 2x2 grid based on whether they have or do not have certain features.",
         "In a health check of 20 workers, 12 wear glasses and 8 do not. Where do the 8 go in a Carroll table?",
         ["Under the column labelled 'Does NOT wear glasses'", "Count = <b>8 workers</b>"],
         "Items outside the circles do not belong to either category.", "Check that all sorted items add up to the total starting number."),
    ]

    p_curr = 5
    topic_start_pages = {}
    for u in TOPICS_E3:
        (t_num, title, kicker, p_kw, idea, formula, ex_q, ex_steps, g_rule, w_rule) = u
        topic_start_pages[t_num] = p_curr
        photo_rel = E3_TOPIC_PHOTOS[t_num]

        # Multi-Page Website-Style Visual Learn & Worked Exam Models (E3)
        learn_pages = build_e3_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        for hdr_sub, page_body in learn_pages:
            pages.append(K.page(page_body, header=(BOOK, f"Topic {t_num} &bull; {hdr_sub}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        # Right Page: Practise
        p_qs = TOPIC_E3_QUESTIONS[t_num]
        right_body = (
            K.page_title(f"{title}: Practice", kicker=f"Topic {t_num} &bull; Your Workspace", badge="P")
            + K.practice_stack(p_qs, answer_label=None)
            + mqr.qr_video_strip("E3", t_num, title)
        )
        pages.append(K.page(right_body, header=(BOOK, f"Topic {t_num} &bull; Practise"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p51-66: 8 Vocational Calculation Workshops = 16 pages (2 pages each)
    ws_start_pages = {}
    workshops = [
        ("Retail Cashier &amp; Till Operations", "Adding purchases, checking totals, and giving change."),
        ("Care Home Resident Medication &amp; Liquids", "Measuring millilitres, tracking daily fluids, and reading thermometer scales."),
        ("Catering Kitchen Recipe Scaling", "Doubling muffin batches, weighing flour in grams, and timing oven baking."),
        ("Warehouse Stock Inventory &amp; Packing", "Counting boxes, dividing items into crates, and checking remaining stock."),
        ("Hardware Boxes &amp; Shapes", "Multiplying packs of screws, naming 3D shapes, and counting right angles."),
        ("Logistics Driver Delivery Schedules", "Reading digital time, estimating journey durations, and tracking compass directions."),
        ("Office Supply Ordering &amp; Budgeting", "Adding equipment costs, rounding to nearest £10, and verifying receipts."),
        ("Community Centre Event Planning", "Sorting attendee data, creating tally charts, and drawing bar graphs.")
    ]
    workshop_photos = E3_WORKSHOP_PHOTOS
    workshop_tasks = [
        [{"q": "<b>Task 1 (Retail Transaction):</b> A customer buys bread for £1.45, butter for £2.10, and jam for £1.80. Calculate the total cost.", "marks": 2},
         {"q": "<b>Task 2 (Change Given):</b> The customer pays with a £10 note. How much change does the cashier hand back?", "marks": 2}],
        [{"q": "<b>Task 1 (Daily Fluid Target):</b> A care home resident must drink 1,500 ml of fluids daily. He drinks 350 ml of tea, 400 ml of water, and 250 ml of juice. How many ml has he drunk?", "marks": 2},
         {"q": "<b>Task 2 (Remaining Fluid):</b> How many more millilitres does he need to drink to meet his daily target?", "marks": 2}],
        [{"q": "<b>Task 1 (Recipe Scaling):</b> A muffin recipe making 12 muffins needs 250 g of flour and 100 g of sugar. Calculate the amount of flour needed to make 24 muffins.", "marks": 2},
         {"q": "<b>Task 2 (Baking Time):</b> Muffins go into the oven at 10:15 and bake for 25 minutes. At what time must they be taken out?", "marks": 2}],
        [{"q": "<b>Task 1 (Crate Packaging):</b> A warehouse worker packs 48 coffee mugs into cardboard boxes. Each box holds 6 mugs. How many full boxes does he pack?", "marks": 2},
         {"q": "<b>Task 2 (Pallet Quantity):</b> A pallet holds 120 mugs. How many mugs remain unpacked after filling the 48-mug order?", "marks": 2}],
        [{"q": "<b>Task 1 (Screw Packs):</b> A hardware store sells 12 packs of screws. Each pack contains 6 screws. How many screws are there in total?", "marks": 2},
         {"q": "<b>Task 2 (Box Shape &amp; Right Angles):</b> A rectangular cardboard screw box has 6 flat rectangular faces. Name this 3D shape and state how many right angles are on each flat face.", "marks": 2}],
        [{"q": "<b>Task 1 (Journey Duration):</b> A delivery courier departs depot at 09:15 and arrives at the first delivery address at 10:00. How many minutes did the journey take?", "marks": 2},
         {"q": "<b>Task 2 (Compass Heading):</b> The driver travels North along the high street, then makes a 90° clockwise turn. Which compass direction is the van now heading?", "marks": 2}],
        [{"q": "<b>Task 1 (Stationery Budget):</b> An office manager buys 5 reams of paper at £4.50 each and 2 black ink cartridges at £14.00 each. Find the total order cost.", "marks": 2},
         {"q": "<b>Task 2 (Estimation):</b> Round the order total (£50.50) to the nearest £10 to give a quick budget estimate.", "marks": 2}],
        [{"q": "<b>Task 1 (Attendee Count):</b> A community event registers 24 adults and 18 children. Calculate the total number of attendees.", "marks": 2},
         {"q": "<b>Task 2 (Chair Audit):</b> The hall has 45 chairs available. Are there enough chairs for everyone? How many chairs are spare or short?", "marks": 2}]
    ]
    ws_reminders = [
        "Record currency symbols (£, p) clearly with all change calculations.",
        "Check that fluid measurements clearly state millilitres (ml) or litres (l).",
        "State recipe weights in grams (g) and times using the digital clock.",
        "State the full box count and the exact remainder count.",
        "Show your multiplication clearly and count the square corners (right angles) on each flat face.",
        "Record journey duration in minutes and specify compass travel directions.",
        "State rounded order totals to the nearest £10.",
        "Double-check attendee counts and verify whether seating capacity is sufficient."
    ]
    for ws_idx, (ws_title, ws_desc) in enumerate(workshops):
        ws_start_pages[ws_idx + 1] = p_curr
        ws_body_1 = (
            K.page_title(f"Workshop {ws_idx+1}: {ws_title}", kicker=f"Everyday Maths Workshop &bull; Workshop {ws_idx+1}", badge=f"W{ws_idx+1}")
            + maths_hero_banner(workshop_photos[ws_idx], f"Workshop {ws_idx+1} ({ws_title.replace('&amp;', '&')}): {ws_desc}", height_mm=58)
            + K.box_html(f"<p>{ws_desc}</p><p>Use your maths skills to complete the workplace tasks below:</p>", "Workplace Scenario")
            + K.practice_stack(workshop_tasks[ws_idx], start=1, answer_label=None)
        )
        pages.append(K.page(ws_body_1, header=(BOOK, f"Workshop {ws_idx+1}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        ws_body_2 = (
            K.page_title(f"Workshop {ws_idx+1} &bull; {ws_title} Working Space", kicker=f"Your Workspace &bull; Workshop {ws_idx+1}")
            + K.box_html(
                f"<p>Use this 3-step method to lay out your working for <b>{ws_title}</b>. {ws_reminders[ws_idx]}</p>"
                "<p style='margin:4px 0 0 0;'><b>Step 1:</b> Write down the numbers from the task. &nbsp;|&nbsp; "
                "<b>Step 2:</b> Show your calculation clearly. &nbsp;|&nbsp; "
                "<b>Step 3:</b> Write your final answer with units (£, ml, g, cm, or minutes).</p>",
                f"Guided Working Method &bull; {ws_title}"
            )
            + K.fill_grid(f"Your Working Grid &bull; {ws_title}", 118)
        )
        pages.append(K.page(ws_body_2, header=(BOOK, f"Workshop {ws_idx+1} &bull; Grid"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p67-82: 2 Full Official-Style Entry 3 Mock Exams = 16 pages (8 pages per mock)
    mock_start_pages = {}
    for m_idx in range(2):
        mock_start_pages[m_idx + 1] = p_curr
        # Section A: Non-Calculator (3 pages, 6 questions)
        for sa_p in range(3):
            sa_intro = (
                "<div style='background:#fef2f2;border:1.5px solid #dc2626;border-radius:6px;padding:7px 12px;margin:0 0 8px 0;font-size:11pt;'>"
                "<b>Section A — Non-Calculator:</b> 12 marks &bull; Recommended time: 25 minutes &bull; Show all working clearly."
                "</div>"
            ) if sa_p == 0 else ""
            sa_body = (
                K.page_title(f"Mock Exam {m_idx+1} &bull; Section A (Non-Calculator)",
                             kicker=f"Entry 3 Exam Practice &bull; Section A &bull; Sheet {sa_p+1} &bull; No Calculator",
                             badge=f"M{m_idx+1}A")
                + sa_intro
                + K.practice_stack(MOCK_MATHS_E3_DATA[m_idx]["sec_a"][sa_p], start=sa_p*2+1, answer_label=None)
            )
            pages.append(K.page(sa_body, header=(BOOK, f"Mock {m_idx+1} &bull; Section A"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        # Section B: Calculator Permitted (5 pages, 10 questions)
        for sb_p in range(5):
            sb_intro = (
                "<div style='background:#f0fdf4;border:1.5px solid #15803d;border-radius:6px;padding:7px 12px;margin:0 0 8px 0;font-size:11pt;'>"
                "<b>Section B — Calculator Permitted:</b> 24 marks &bull; Recommended time: 1 hour 20 minutes &bull; Total paper: 36 marks."
                "</div>"
            ) if sb_p == 0 else ""
            sb_body = (
                K.page_title(f"Mock Exam {m_idx+1} &bull; Section B (Calculator Permitted)",
                             kicker=f"Entry 3 Exam Practice &bull; Section B &bull; Sheet {sb_p+1} &bull; Calculator Permitted",
                             badge=f"M{m_idx+1}B")
                + sb_intro
                + K.practice_stack(MOCK_MATHS_E3_DATA[m_idx]["sec_b"][sb_p], start=sb_p*2+7, answer_label=None)
            )
            pages.append(K.page(sb_body, header=(BOOK, f"Mock {m_idx+1} &bull; Section B"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    # Back matter reference section (Granular blocks so 0 overflows)
    ref_start_page = p_curr
    ref_blocks = []
    for t_idx in range(1, 25):
        t_title, t_sol = ref.MATHS_E3_TOPIC_SOLUTIONS[t_idx]
        ref_blocks.append(K.ref_block(t_title, t_sol))
    for ws_idx in range(1, 9):
        ws_title, ws_sol = ref.MATHS_E3_WORKSHOP_SOLUTIONS[ws_idx]
        ref_blocks.append(K.ref_block(ws_title, ws_sol))
    ref_blocks.extend(split_mock_sol_blocks(ref.MATHS_E3_MOCK_SOLUTIONS))
    ref_blocks.append(K.ref_block("Entry 3 Key Rules &amp; Conversions", ref.MATHS_E3_FORMULAS))
    g_e3 = ref.MATHS_E3_GLOSSARY
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 1)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_e3[:9])))
    ref_blocks.append(K.ref_block("Mathematical Glossary (Part 2)", "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in g_e3[9:])))
    e3_index_page_map = {
        "Adding 2-digit & 3-digit numbers": topic_start_pages[3],
        "Bar charts (reading & drawing)": topic_start_pages[23],
        "Capacity (ml and litres)": topic_start_pages[16],
        "Carroll diagrams": topic_start_pages[24],
        "Checking answers & estimating": topic_start_pages[12],
        "Compass directions (N, E, S, W)": topic_start_pages[20],
        "Decimals, money & sequences": topic_start_pages[9],
        "Division & remainders": topic_start_pages[7],
        "Fractions (1/2, 1/4, 1/3, 1/5, 1/10)": topic_start_pages[8],
        "Grid references on maps": topic_start_pages[21],
        "Length (mm, cm, metres)": topic_start_pages[14],
        "Lines of symmetry & right angles": topic_start_pages[18],
        "Mock exams 1 & 2": mock_start_pages[1],
        "Money & giving change": topic_start_pages[11],
        "Multiplication (2, 3, 4, 5, 10 times)": topic_start_pages[5],
        "Number sequences & ordering": topic_start_pages[2],
        "Place value (hundreds, tens, units)": topic_start_pages[1],
        "Rounding numbers & money (£1 & 10p)": topic_start_pages[10],
        "Shapes (2D flat & 3D solid)": topic_start_pages[19],
        "Subtraction with borrowing": topic_start_pages[4],
        "Tally charts": topic_start_pages[22],
        "Temperature in °C": topic_start_pages[17],
        "Time (12h & 24h clock)": topic_start_pages[13],
        "Venn diagrams": topic_start_pages[24],
        "Weight (grams & kilograms)": topic_start_pages[15],
        "Workshops 1–8": ws_start_pages[1],
    }
    ix_html = ""
    for letter, entries in ref.MATHS_E3_INDEX:
        for t, _ in entries:
            assert t in e3_index_page_map, f"Missing E3 index map key: {t}"
        items = "".join(f"<div class='ix'><span>{t}</span><span>{e3_index_page_map[t]}</span></div>" for t, _ in entries)
        ix_html += f"<div class='ix-letter'>{letter}</div>{items}"
    ref_blocks.append(K.ref_block("Curriculum &amp; Topic Index", ix_html))

    ref_page_list = K.ref_pages("Reference Section: Solutions, Glossary &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Step-by-Step Worked Solutions, Key Rules &amp; Index",
                                cols=2, theme=cover_theme, notes_title="My Revision Notes &amp; Exam Checklist", house_style=True)
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Page: My Entry 3 Progress Tracker
    tracker_page_no = p_curr
    tracker_body = (
        K.page_title("My Entry 3 Progress Tracker", kicker="Entry 3 &bull; Progress Check", badge="EVAL")
        + K.box_html(
            "<p>Check off your confidence across all the Entry 3 Functional Skills maths topics as you finish them:</p>"
            + K.bullets([
                "<b>Number Operations:</b> Addition &amp; subtraction with carrying/borrowing; times tables (2, 3, 4, 5, 10); multiplying &amp; dividing with remainders; rounding numbers &amp; money (£1 &amp; 10p).",
                "<b>Fractions &amp; Decimals:</b> Finding 1/2, 1/4, 1/3, 1/5, 1/10 of shapes and amounts; decimals in money (£ and pence) and decimal sequences.",
                "<b>Measures &amp; Shapes:</b> Length (mm, cm, m), weight (g, kg), capacity (ml, l); telling 12h/24h time; right angles, lines of symmetry, 2D &amp; 3D shapes.",
                "<b>Handling Information:</b> Reading &amp; drawing bar charts; tally charts; Venn &amp; Carroll diagrams; grid references and compass directions."
            ]),
            title="Entry 3 Core Maths Skills"
        )
        + K.fill_notes("My Revision Targets &amp; Next Steps", 42)
    )
    pages.append(K.page(tracker_body, header=(BOOK, "Progress Tracker"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Page: Progress Certificate
    cert_body = (
        K.page_title("Progress Certificate", kicker="Entry 3 &bull; Well Done!", badge="AWARD")
        + K.box_html(
            "<p>Well done on completing the topics and practice papers in this study guide! You have practised:</p>"
            + K.bullets([
                "Counting, ordering, adding, and subtracting numbers up to 1,000.",
                "Using times tables, division with remainders, and rounding numbers &amp; money.",
                "Working with halves, quarters, thirds, fifths, tenths, and decimal money.",
                "Measuring length, weight, and capacity with metric units.",
                "Reading clock faces, 12h/24h digital time, temperature scales, right angles, and symmetry.",
                "Reading &amp; drawing bar charts, tally charts, tables, and diagrams."
            ]),
            title="Entry 3 Maths Skills Covered"
        )
        + K.fill_notes("Tutor Notes &amp; Next Steps", 38)
    )
    pages.append(K.page(cert_body, header=(BOOK, "Progress Certificate"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_notes_body = (
            K.page_title("Candidate Revision Notes &amp; Formula Practice", kicker="Personal Working Space", badge="MEMO")
            + K.fill_grid("Your Notes", 200)
        )
        pages.append(K.page(p_notes_body, header=(BOOK, "Revision Notes"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p3-p4: Official Specification Checklist & Red / Amber / Green Confidence Checklist
    pages[2], pages[3] = mqr.build_dfe_tracker_pages("E3", BOOK, topic_start_pages, page_start=3)

    # Populate p2: Complete 2-Column Table of Contents
    toc_left = [
        ("CHK", "Topic Checklist &amp; Confidence Tracker", [
            ("CHK", "Full Entry 3 Topic &amp; Confidence Checklist", "3"),
        ]),
        ("T1–T12", "Strand 1: Number, Money &amp; Place Value up to 1,000", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_E3[:12]
        ]),
        ("T13–T21", "Strand 2: Time, Measure &amp; Shapes", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_E3[12:21]
        ]),
    ]
    toc_right = [
        ("T22–T24", "Strand 3: Information &amp; Data Handling", [
            (f"T{u[0]}", u[1], str(topic_start_pages[u[0]])) for u in TOPICS_E3[21:]
        ]),
        ("W1–W8", "Everyday Maths Workshops (16p)", [
            (f"W{i+1}", workshops[i][0], str(ws_start_pages[i+1])) for i in range(len(workshops))
        ]),
        ("M1–M2", "Entry 3 Mock Exams (16p)", [
            ("M1", "Entry 3 Mock Exam 1 (Section A Non-Calc &amp; Section B Calc)", str(mock_start_pages[1])),
            ("M2", "Entry 3 Mock Exam 2 (Section A Non-Calc &amp; Section B Calc)", str(mock_start_pages[2])),
        ]),
        ("REF", "Solutions, Key Rules, Glossary &amp; Certificate", [
            ("SOL", "Step-by-Step Worked Solutions, Key Rules &amp; Index", str(ref_start_page)),
            ("CERT", "My Entry 3 Progress Tracker &amp; Progress Certificate", str(tracker_page_no)),
        ]),
    ]
    pages[1] = maths_toc_page(
        "Mathematics Entry 3 Core Study Guide",
        "Complete 24-Topic Core Guide, Visual Models, 8 Everyday Workshops &amp; 2 Full Mocks",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_Maths_Entry_Level_3_Core_Guide.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=True, title="Master Functional Skills - Maths Entry 3 Core Guide", extra_css=VISUAL_MATHS_CSS)
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


if __name__ == "__main__":
    r1 = build_maths_l2_core()
    r2 = build_maths_l2_workbook()
    r3 = build_maths_l1_core()
    r4 = build_maths_l1_workbook()
    r5 = build_maths_e3_core()
    print("\nMaths Suite Build Complete: All 5 books generated!")
    print("L2 Core Overflows:", r1.get("overflow", []))
    print("L2 Workbook Overflows:", r2.get("overflow", []))
    print("L1 Core Overflows:", r3.get("overflow", []))
    print("L1 Workbook Overflows:", r4.get("overflow", []))
    print("E3 Core Overflows:", r5.get("overflow", []))
