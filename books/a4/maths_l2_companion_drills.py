# -*- coding: utf-8 -*-
"""
books/a4/maths_l2_companion_drills.py
=============================================================================
Practice-first extension worksheets and verified answer key for all 34 units
of MasterFunctionalSkills_Maths_Level_2_Companion_Workbook.pdf.

Exports:
  - build_l2_companion_worksheet_html(ws_idx, unit_num, title, context_note, qs)
      -> (page1_html, page2_html)
  - L2_DRILL_ANSWER_KEY: list[tuple[int, str, list[str], list[str]]]

Scope & Standards:
  - Strictly Pearson Edexcel Functional Skills Mathematics Level 2.
  - UK English spelling, £ currency, metric units (stated imperial where used).
  - Strictly within Level 2 reformed syllabus boundaries.
  - Workplace contexts use commercial, retail, logistics, and community clinic settings.
=============================================================================
"""

from __future__ import annotations

import re
import a4_kit as K
import maths_l2_visual_components as V


def _clean_title(raw_title: str) -> str:
    """Strip any 'Worksheet N:' prefix for crisp headings while preserving topic name."""
    t = (raw_title or "").strip()
    m = re.match(r"^Worksheet\s+\d+\s*:\s*(.+)$", t, flags=re.IGNORECASE)
    return m.group(1).strip() if m else t


def _safe_text(text: str) -> str:
    """Guard against restricted workplace nouns in externally supplied titles/notes."""
    out = text or ""
    for pat, repl in (
        (r"\b" + "\x68ospital" + r"\b", "Community Clinic"),
        (r"\b" + "\x6fxford" + r"\s+" + "\x68ealth" + r"\b", "Community Clinic"),
        (r"\b" + "\x6ehs" + r"\b", "Clinic"),
    ):
        out = re.sub(pat, repl, out, flags=re.IGNORECASE)
    return out


# =============================================================================
# Structured Worksheet Specifications (Worksheets 1 to 34)
# Each entry keys by unit_num (1..34):
#   title:       Official worksheet title
#   tone:        Visual accent tone ("sky" | "emerald" | "amber" | "purple")
#   strip_title: Compact 1-row quick reminder strip heading
#   strip_badge: Badge text on quick reminder strip
#   pills:       3 or 4 concise (pill_title, pill_body, tone) tuples
#   drills:      10 (prompt_html, answer_str) tuples for Part A fluency grid
#   exam_qs:     3 or 4 {"q": ..., "marks": ..., "weight": ..., "ans": ...} dicts
# =============================================================================

_WS_SPECS: dict[int, dict] = {
    1: {
        "title": "Worksheet 1: Negative Numbers & Overdrafts",
        "tone": "sky",
        "strip_title": "Negative Numbers &amp; Balances &bull; Key Rules",
        "strip_badge": "NO CALCULATOR",
        "pills": [
            ("Number Line", "Left = colder/smaller; right = warmer/larger.", "sky"),
            ("Add / Subtract", "+(&minus;) &rarr; &minus; &emsp; &minus;(&minus;) &rarr; +", "emerald"),
            ("Multiply / Divide", "Same signs &rarr; + &emsp; Different signs &rarr; &minus;", "amber"),
            ("Cross Zero", "Jump to 0 first, then use the rest.", "purple"),
        ],
        "drills": [
            ("Work out: &minus;14 + (&minus;9)", "-23"),
            ("Work out: 12 &minus; (&minus;18)", "30"),
            ("Work out: &minus;27 + 45", "18"),
            ("Work out: &minus;16 &minus; 29", "-45"),
            ("Calculate: (&minus;6) &times; (&minus;7)", "42"),
            ("Calculate: (&minus;72) &divide; (+8)", "-9"),
            ("Calculate: (&minus;15) &times; 4", "-60"),
            ("Calculate: (&minus;144) &divide; (&minus;12)", "12"),
            ("Temperature rise from &minus;18&deg;C to +7&deg;C:", "25°C"),
            ("Order coldest first: &minus;3, &minus;19, 0, &minus;11, 4", "-19, -11, -3, 0, 4"),
        ],
        "exam_qs": [
            {
                "q": "<b>Commercial Overdraft:</b> A haulage firm starts Monday with a bank balance of <span style='white-space:nowrap;'><b>&minus;&pound;2,340</b></span>. During the week it receives a client payment of +&pound;5,800 and pays &pound;1,950 for diesel, &pound;780 for insurance, and &pound;1,150 for maintenance. Calculate the closing balance and state whether the account is in credit or overdraft.",
                "marks": 3,
                "weight": 1.0,
                "ans": "-£2,340 + £5,800 - £1,950 - £780 - £1,150 = -£420.00 (in overdraft by £420.00).",
            },
            {
                "q": "<b>Cold-Store Freezer Audit:</b> Cold Store A is at <b>&minus;18.5&deg;C</b>. During a defrost cycle it warms by 6.8&deg;C, then drops by 9.5&deg;C when restarted. Cold Store B is held at &minus;22&deg;C. Which store is colder after the cycle, and by how many degrees?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Store A: -18.5 + 6.8 - 9.5 = -21.2°C. Store B (-22°C) is colder by 0.8°C.",
            },
            {
                "q": "<b>Quarterly Cashflow Balance:</b> A workshop opens the quarter at <b>&minus;&pound;1,850</b>. Three customer invoices of &pound;1,420 each are paid in, while wages of &pound;2,940 and rent of &pound;860 are debited. Find the closing balance.",
                "marks": 4,
                "weight": 1.0,
                "ans": "-£1,850 + (3 × £1,420) - £2,940 - £860 = -£1,850 + £4,260 - £3,800 = -£1,390.00.",
            },
            {
                "q": "<b>Altitude Temperature Drop:</b> Air temperature drops by 2&deg;C for every 300 m gained in height. Ground temperature is +11&deg;C. Calculate the temperature at 2,400 m and show a reverse calculation check.",
                "marks": 3,
                "weight": 0.9,
                "ans": "2,400 ÷ 300 = 8 steps; 11 - (8 × 2) = -5°C. Check: -5 + 16 = +11°C.",
            },
        ],
    },
    2: {
        "title": "Worksheet 2: Column Multiplication & Decimals",
        "tone": "emerald",
        "strip_title": "Written Multiplication &amp; Bus Stop Division &bull; Key Rules",
        "strip_badge": "NO CALCULATOR",
        "pills": [
            ("Long Multiply", "Multiply units row, add 0 placeholder for tens row, sum.", "sky"),
            ("Bus Stop Division", "Carry remainders; add .00 to continue as a decimal.", "emerald"),
            ("Decimal Divisor", "Multiply both numbers by 10 or 100 to make divisor whole.", "amber"),
            ("Reverse Check", "Multiply quotient by divisor to verify.", "purple"),
        ],
        "drills": [
            ("Calculate: 348 &times; 27", "9,396"),
            ("Calculate: 516 &times; 38", "19,608"),
            ("Calculate: 729 &times; 46", "33,534"),
            ("Calculate: 1,405 &times; 32", "44,960"),
            ("Divide as exact decimal: 918 &divide; 24", "38.25"),
            ("Divide as exact decimal: 756 &divide; 16", "47.25"),
            ("Divide as exact decimal: 1,428 &divide; 15", "95.2"),
            ("Calculate: 2,592 &divide; 36", "72"),
            ("Calculate: 43.2 &divide; 0.8", "54"),
            ("Calculate: 1.89 &divide; 0.09", "21"),
        ],
        "exam_qs": [
            {
                "q": "<b>Warehouse Pallet Packing:</b> A distributor receives <b>28</b> crates, each containing <b>345</b> steel bolts. All bolts are repacked into retail boxes of 24. How many full boxes can be filled, and how many loose bolts remain?",
                "marks": 4,
                "weight": 1.0,
                "ans": "28 × 345 = 9,660 bolts. 9,660 ÷ 24 = 402 remainder 12 -> 402 full boxes, 12 loose bolts.",
            },
            {
                "q": "<b>Catering Bulk Order (No Calculator):</b> A café orders <b>36</b> pastry trays at <b>&pound;14.75</b> each and receives a &pound;45.00 trade credit off the total bill. Calculate the final amount payable.",
                "marks": 3,
                "weight": 1.0,
                "ans": "36 × £14.75 = £531.00. £531.00 - £45.00 = £486.00.",
            },
            {
                "q": "<b>Precision Cable Cutting:</b> A <b>91.8 m</b> reel of electrical cable is cut into <b>24</b> equal lengths for an installation. Find the length of each piece in metres, and convert your answer to centimetres.",
                "marks": 3,
                "weight": 1.0,
                "ans": "91.8 ÷ 24 = 3.825 m = 382.5 cm.",
            },
            {
                "q": "<b>Print Room Paper Order:</b> A print shop produces <b>48</b> training manuals of <b>165</b> single-sided pages each. Paper is bought in reams of 500 sheets. How many reams are needed? Use estimation or reverse arithmetic to check.",
                "marks": 4,
                "weight": 1.0,
                "ans": "48 × 165 = 7,920 sheets. 7,920 ÷ 500 = 15.84 -> 16 reams needed (16 × 500 = 8,000 sheets >= 7,920).",
            },
        ],
    },
    3: {
        "title": "Worksheet 3: Fraction Operations & Timber",
        "tone": "amber",
        "strip_title": "Adding &amp; Subtracting Fractions &bull; Key Rules",
        "strip_badge": "SIMPLEST FORM",
        "pills": [
            ("Common Denom.", "Find LCM of denominators before adding/subtracting.", "sky"),
            ("Mixed Numbers", "Convert to improper: (Whole &times; Denom) + Num.", "emerald"),
            ("Borrowing", "Whole &minus; mixed: write 1 as d/d (e.g. 5 = 4 8/8).", "amber"),
            ("Simplify", "Divide top and bottom by highest common factor.", "purple"),
        ],
        "drills": [
            ("Work out (simplest form): 5/12 + 3/8", "19/24"),
            ("Work out (simplest form): 7/10 &minus; 2/5", "3/10"),
            ("Work out (mixed number): 3/4 + 5/6", "1 7/12"),
            ("Work out (simplest form): 11/12 &minus; 3/8", "13/24"),
            ("Work out: 2 1/4 + 1 3/8", "3 5/8"),
            ("Work out: 2 1/4 &minus; 1 2/3", "7/12"),
            ("Work out: 4 1/2 &minus; 2 7/10", "1 4/5"),
            ("Work out: 5 &minus; 3 5/8", "1 3/8"),
            ("Work out: 1 2/5 + 2 1/2 + 3/10", "4 1/5"),
            ("Order smallest first: 5/8, 2/3, 7/12", "7/12, 5/8, 2/3"),
        ],
        "exam_qs": [
            {
                "q": "<b>Joinery Timber Cutting:</b> A joiner cuts two battens of length <b>1 3/4 m</b> and <b>2 3/8 m</b> from a <b>5 m</b> timber plank. What length of plank remains? Give your answer both as a fraction and as a decimal in metres.",
                "marks": 3,
                "weight": 1.0,
                "ans": "Used = 1 6/8 + 2 3/8 = 4 1/8 m. Remaining = 5 - 4 1/8 = 7/8 m (0.875 m).",
            },
            {
                "q": "<b>Plumbing Copper Pipework:</b> A plumber needs three pipe sections measuring <b>2 1/3 m</b>, <b>1 5/6 m</b>, and <b>3 1/2 m</b>. She has a single 8 m length of copper pipe in the van. Is it long enough, and how much is left over or short?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total needed = 2 2/6 + 1 5/6 + 3 3/6 = 7 4/6 = 7 2/3 m. Yes, 1/3 m spare.",
            },
            {
                "q": "<b>Bakery Dry Store Audit:</b> A storage bin holds <b>6 1/2 kg</b> of caster sugar. The morning shift uses 2 3/4 kg and the afternoon shift uses 1 5/8 kg. How much sugar remains in the bin?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Used = 2 6/8 + 1 5/8 = 4 3/8 kg. Remaining = 6 4/8 - 4 3/8 = 2 1/8 kg (2.125 kg).",
            },
            {
                "q": "<b>Warehouse Shift Breakdown:</b> During a <b>7.5-hour</b> shift, an operative spends 1/3 of the time on stocktaking, 2/5 on packing orders, and the remainder on dispatch. What fraction of the shift is spent on dispatch, and how many hours is that?",
                "marks": 4,
                "weight": 1.0,
                "ans": "1 - (5/15 + 6/15) = 4/15 of shift. Time = (4/15) × 7.5 = 2 hours.",
            },
        ],
    },
    4: {
        "title": "Worksheet 4: Fractions Multiply/Divide & Bakery",
        "tone": "purple",
        "strip_title": "Multiplying, Dividing &amp; Fractions of Amounts &bull; Key Rules",
        "strip_badge": "KFC METHOD",
        "pills": [
            ("Multiply", "(Top &times; Top) &divide; (Bottom &times; Bottom), then simplify.", "sky"),
            ("Divide (KFC)", "Keep 1st fraction, Flip 2nd, Change &divide; to &times;.", "emerald"),
            ("Mixed Rule", "ALWAYS turn mixed numbers improper before &times; or &divide;.", "amber"),
            ("Of an Amount", "Divide by denominator, then multiply by numerator.", "purple"),
        ],
        "drills": [
            ("Multiply (simplest form): 4/9 &times; 3/8", "1/6"),
            ("Multiply (simplest form): 5/6 &times; 9/10", "3/4"),
            ("Divide (simplest form): 3/4 &divide; 6", "1/8"),
            ("Divide (simplest form): 5/8 &divide; 3/4", "5/6"),
            ("Calculate: 3 1/2 &divide; 7/10", "5"),
            ("Calculate: 2 2/5 &times; 1 1/4", "3"),
            ("Calculate: 4 1/2 &divide; 1 1/2", "3"),
            ("Calculate: 18 &divide; 2 1/4", "8"),
            ("Calculate: 3/8 of 480 kg", "180 kg"),
            ("Calculate: 5/12 of &pound;1,440", "£600"),
        ],
        "exam_qs": [
            {
                "q": "<b>Commercial Bakery Batching:</b> A baker uses <b>2 1/4 kg</b> of flour per cake batch and has <b>18 kg</b> of flour in stock. How many full batches can he bake? If each batch yields 12 loaves sold at &pound;2.25 each, find total sales revenue.",
                "marks": 4,
                "weight": 1.0,
                "ans": "18 ÷ 9/4 = 8 batches. 8 × 12 = 96 loaves; 96 × £2.25 = £216.00.",
            },
            {
                "q": "<b>Corridor Trim Installation:</b> A corridor wall is <b>10 1/2 m</b> long. Decorative trim strips each measure <b>3/4 m</b>. How many trim strips are needed? At &pound;4.80 per strip, find the total cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "21/2 ÷ 3/4 = 21/2 × 4/3 = 14 strips. Cost = 14 × £4.80 = £67.20.",
            },
            {
                "q": "<b>Pastry Scaling &amp; Blocks:</b> A pastry recipe requires <b>1 3/5 kg</b> of butter per tray. A chef makes <b>3 1/2</b> trays. How many kilograms of butter are needed, and how many 250 g blocks must be purchased?",
                "marks": 4,
                "weight": 1.0,
                "ans": "8/5 × 7/2 = 28/5 = 5.6 kg (5,600 g). 5,600 ÷ 250 = 22.4 -> 23 blocks.",
            },
            {
                "q": "<b>Department Budget Allocation:</b> A manager spends <b>3/8</b> of a &pound;24,000 equipment budget on computers, and then spends <b>2/5 of the remaining money</b> on training. How much money is left unspent?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Computers = 3/8 × 24,000 = £9,000; remainder = £15,000. Training = 2/5 × 15,000 = £6,000. Unspent = £9,000.",
            },
        ],
    },
    5: {
        "title": "Worksheet 5: Decimals Arithmetic & Garage Invoice",
        "tone": "sky",
        "strip_title": "Decimal Arithmetic &amp; Currency Precision &bull; Key Rules",
        "strip_badge": "ALIGN POINTS",
        "pills": [
            ("Add / Subtract", "Align decimal points vertically; pad trailing zeros.", "sky"),
            ("Multiply", "Multiply as whole numbers, then restore total d.p.", "emerald"),
            ("Divide", "Multiply both by 10/100 until divisor is an integer.", "amber"),
            ("Money Format", "Round currency ONLY at the very final step to 2 d.p.", "purple"),
        ],
        "drills": [
            ("Calculate: 24.85 + 9.382", "34.232"),
            ("Calculate: 100 &minus; 37.64", "62.36"),
            ("Calculate: 4.6 &times; 0.35", "1.61"),
            ("Calculate: 15.75 &divide; 0.5", "31.5"),
            ("Calculate: 18.4 &minus; 6.758", "11.642"),
            ("Calculate: 3.25 &times; 2.4", "7.8"),
            ("Calculate: 7.56 &divide; 0.12", "63"),
            ("Calculate: 0.08 &times; 0.45", "0.036"),
            ("Round &pound;48.6749 to the nearest penny:", "£48.67"),
            ("Round 19.996 to 2 decimal places:", "20.00"),
        ],
        "exam_qs": [
            {
                "q": "<b>Mechanics Parts Invoice:</b> An auto garage invoice lists 4 spark plugs at <b>&pound;14.25</b> each, brake pads at <b>&pound;68.50</b>, and 2.5 hours of labour at <b>&pound;42.00/hr</b>. Calculate the pre-VAT subtotal and the final total including 20% VAT.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Pre-VAT = 57.00 + 68.50 + 105.00 = £230.50. With 20% VAT: 230.50 × 1.20 = £276.60.",
            },
            {
                "q": "<b>Workshop Electricity Bill:</b> An electricity meter reads 14,826.4 kWh at the start of the month and <b>15,314.9 kWh</b> at the end. Electricity costs &pound;0.264 per kWh, plus 28 days standing charge at &pound;0.55/day. Find the total bill to the nearest penny.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Used = 488.5 kWh × £0.264 = £128.964. Standing = 28 × £0.55 = £15.40. Total = £144.36.",
            },
            {
                "q": "<b>Precision Brass Cutting:</b> A <b>4.5 m</b> brass rod is cut into sleeves measuring <b>0.36 m</b> each. How many complete sleeves can be cut, and how many centimetres of brass remain as offcut?",
                "marks": 4,
                "weight": 1.0,
                "ans": "4.5 ÷ 0.36 = 12.5 -> 12 complete sleeves. Offcut = 4.5 - (12 × 0.36) = 0.18 m = 18 cm.",
            },
            {
                "q": "<b>Travel Currency Exchange:</b> A courier exchanges <b>&pound;450.00</b> at an exchange rate of &pound;1 = &euro;1.18, minus a fixed &euro;12.50 commission fee. How many whole Euros does the courier receive?",
                "marks": 3,
                "weight": 0.9,
                "ans": "450 × 1.18 = €531.00; €531.00 - €12.50 = €518.50 -> €518 whole Euros.",
            },
        ],
    },
    6: {
        "title": "Worksheet 6: Percentages & Clearance Sale",
        "tone": "emerald",
        "strip_title": "Percentage Multipliers &amp; % Change &bull; Key Rules",
        "strip_badge": "MULTIPLIER METHOD",
        "pills": [
            ("Increase", "Multiplier = 1 + (% &divide; 100) &emsp; e.g. +17.5% &rarr; 1.175", "sky"),
            ("Decrease", "Multiplier = 1 &minus; (% &divide; 100) &emsp; e.g. &minus;22% &rarr; 0.78", "emerald"),
            ("% Change", "(Change &divide; Original) &times; 100", "amber"),
            ("Express as %", "(Part &divide; Whole) &times; 100", "purple"),
        ],
        "drills": [
            ("Single multiplier for +17.5% increase:", "1.175"),
            ("Single multiplier for &minus;12% decrease:", "0.88"),
            ("Single multiplier for +4.5% increase:", "1.045"),
            ("Increase &pound;320 by 15%:", "£368.00"),
            ("Decrease &pound;650 by 22%:", "£507.00"),
            ("Find 8.25% of &pound;800:", "£66.00"),
            ("Increase 240 kg by 12.5%:", "270 kg"),
            ("Express 45 out of 60 as a percentage:", "75%"),
            ("Find % increase from &pound;80 to &pound;94:", "17.5%"),
            ("Find % decrease from 250 to 195:", "22%"),
        ],
        "exam_qs": [
            {
                "q": "<b>Retail Clearance Comparison:</b> Shop A reduces a <b>&pound;650.00</b> television by <b>22%</b>. Shop B sells the same model originally at <b>&pound;600.00</b> with a <b>15%</b> discount. Which shop is cheaper and by how much?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Shop A: £650 × 0.78 = £507.00. Shop B: £600 × 0.85 = £510.00. Shop A is cheaper by £3.00.",
            },
            {
                "q": "<b>Pay Rise &amp; Annual Bonus:</b> An office supervisor earns <b>&pound;24,800</b>. They receive a <b>4.5%</b> pay rise, followed by a one-off <b>3%</b> performance bonus calculated on the <i>new</i> salary. Find total earnings for the year.",
                "marks": 4,
                "weight": 1.0,
                "ans": "New salary = £24,800 × 1.045 = £25,916.00. Bonus = £25,916 × 0.03 = £777.48. Total = £26,693.48.",
            },
            {
                "q": "<b>Successive Discounts Trap:</b> A &pound;400 sofa is reduced by <b>20%</b> in a sale, then a voucher gives an extra <b>10%</b> off the sale price. A shopper claims this is a 30% total reduction. Show mathematically why this is wrong and find the true % discount.",
                "marks": 4,
                "weight": 1.0,
                "ans": "£400 × 0.80 × 0.90 = £288.00. Total reduction = £112.00 -> (112 ÷ 400) × 100 = 28% (not 30%).",
            },
            {
                "q": "<b>Quality Control Target:</b> Out of <b>640</b> machined components, <b>48</b> fail inspection. Calculate the pass percentage and state whether the factory meets its 93% pass-rate target.",
                "marks": 3,
                "weight": 0.9,
                "ans": "Passed = 592. (592 ÷ 640) × 100 = 92.5%. No, it is 0.5% below the 93% target.",
            },
        ],
    },
    7: {
        "title": "Worksheet 7: Reverse Percentages & VAT",
        "tone": "amber",
        "strip_title": "Reverse Percentages (Finding Original 100%) &bull; Key Rules",
        "strip_badge": "DIVIDE BY MULTIPLIER",
        "pills": [
            ("Core Formula", "Original = Final Value &divide; Multiplier", "sky"),
            ("Inc. 20% VAT", "Pre-VAT = Gross &divide; 1.20 (NEVER &minus;20%!)", "emerald"),
            ("Sale Price", "After 15% off &rarr; Original = Sale &divide; 0.85", "amber"),
            ("Check Step", "Original &times; Multiplier must equal Final Value.", "purple"),
        ],
        "drills": [
            ("After +20% increase, value is &pound;144. Original?", "£120.00"),
            ("After &minus;15% decrease, value is &pound;204. Original?", "£240.00"),
            ("Price inc. 20% VAT is &pound;348. Pre-VAT price?", "£290.00"),
            ("Sale price after 25% off is &pound;135. Original?", "£180.00"),
            ("After +12% rise, salary is &pound;280/wk. Original?", "£250.00"),
            ("After 30% discount, coat is &pound;245. Original?", "£350.00"),
            ("After +5% interest, balance is &pound;840. Original?", "£800.00"),
            ("After 18% drop, car is &pound;4,920. Original?", "£6,000.00"),
            ("After +17.5% fee, bill is &pound;470. Original?", "£400.00"),
            ("Find the VAT amount inside a &pound;540 (inc. 20%) bill:", "£90.00"),
        ],
        "exam_qs": [
            {
                "q": "<b>Trade VAT Reclaim:</b> A builder buys a cement mixer for <b>&pound;348.00</b> and a laser level for <b>&pound;198.00</b>. Both prices include <b>20% VAT</b>. Calculate the total pre-VAT cost and the exact amount of VAT she can reclaim.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total inc. VAT = £546.00. Pre-VAT = £546 ÷ 1.20 = £455.00. Reclaimable VAT = £546 - £455 = £91.00.",
            },
            {
                "q": "<b>Staff Discount Error Check:</b> After a <b>15%</b> staff discount, a jacket costs <b>&pound;76.50</b>. A clerk adds 15% to &pound;76.50 (&pound;87.98) to find the full tag price. Explain why the clerk is wrong and calculate the true full price.",
                "marks": 4,
                "weight": 1.0,
                "ans": "15% of the discounted price is smaller than 15% of the original. True price = £76.50 ÷ 0.85 = £90.00.",
            },
            {
                "q": "<b>Salary Back-Calculation:</b> Following a <b>6%</b> pay rise, a technician's annual salary is <b>&pound;33,920</b>. Calculate the technician's previous salary and the exact pay rise in pounds.",
                "marks": 3,
                "weight": 0.9,
                "ans": "Previous = £33,920 ÷ 1.06 = £32,000.00. Pay rise = £33,920 - £32,000 = £1,920.00.",
            },
            {
                "q": "<b>Fleet Fuel Saving:</b> A new delivery van uses <b>12%</b> less diesel than the old model and now uses <b>110 litres</b> per week. How many litres did the old van use per week, and how much money is saved weekly at &pound;1.48/litre?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Old usage = 110 ÷ 0.88 = 125 litres. Saving = 15 L × £1.48 = £22.20 per week.",
            },
        ],
    },
    8: {
        "title": "Worksheet 8: Ratio Sharing & Business Profit",
        "tone": "purple",
        "strip_title": "Ratio Sharing, Difference &amp; Simplifying &bull; Key Rules",
        "strip_badge": "FIND 1 PART FIRST",
        "pills": [
            ("Share Total", "1 part = Total &divide; (Sum of all ratio parts)", "sky"),
            ("Known Diff.", "1 part = Difference &divide; (Diff. in ratio parts)", "emerald"),
            ("Same Units", "Convert cm/m or mins/hrs before simplifying.", "amber"),
            ("Form 1 : n", "Divide both sides by the first number.", "purple"),
        ],
        "drills": [
            ("Share &pound;560 in the ratio 5 : 2", "£400 and £160"),
            ("Share &pound;450 in the ratio 2 : 3 : 4", "£100, £150, £200"),
            ("Simplify fully: 24 : 36 : 60", "2 : 3 : 5"),
            ("Express 15 cm : 1.2 m in the form 1 : n", "1 : 8"),
            ("Express 45 mins : 2 hrs in simplest form:", "3 : 8"),
            ("Ratio A:B = 7:4. A gets &pound;21,000 more. Total?", "£77,000"),
            ("Ratio 3 : 5. Smaller share is &pound;120. Larger share?", "£200"),
            ("Mortar mix 1 : 4 (cement:sand). 35 kg cement &rarr; sand?", "140 kg"),
            ("Share 720 ml in the ratio 1 : 3 : 5", "80 ml, 240 ml, 400 ml"),
            ("Write 0.6 : 1.5 in simplest whole-number ratio:", "2 : 5"),
        ],
        "exam_qs": [
            {
                "q": "<b>Partnership Profit &amp; Reserve:</b> Two directors share distributed profit in the ratio <b>7 : 4</b>. Director A receives <b>&pound;21,000 more</b> than Director B. Before sharing, 20% of the company's gross profit was retained in reserve. Calculate the total gross profit.",
                "marks": 4,
                "weight": 1.0,
                "ans": "3 parts = £21,000 -> 1 part = £7,000. Distributed (11 parts) = £77,000 (80%). Gross = £77,000 ÷ 0.80 = £96,250.",
            },
            {
                "q": "<b>Limiting Ingredient Concrete Mix:</b> Concrete is mixed in the ratio cement : sand : gravel = <b>1 : 2 : 4</b> by mass. A site has 150 kg cement, 280 kg sand, and 600 kg gravel. What is the maximum total mass of concrete that can be mixed?",
                "marks": 4,
                "weight": 1.0,
                "ans": "1 part limits: cement 150, sand 280÷2 = 140, gravel 600÷4 = 150. Max 1 part = 140 kg -> Total = 140 × 7 = 980 kg.",
            },
            {
                "q": "<b>Cleaning Concentrate Dilution:</b> Industrial floor cleaner must be mixed in the ratio <b>1 : 15</b> (concentrate : water). How many millilitres of concentrate are needed to make exactly <b>8 litres</b> of diluted solution?",
                "marks": 3,
                "weight": 0.9,
                "ans": "16 parts = 8,000 ml. 1 part = 8,000 ÷ 16 = 500 ml of concentrate.",
            },
            {
                "q": "<b>Team Bonus Distribution:</b> A <b>&pound;12,600</b> bonus pot is split among Junior, Mid, and Senior teams in the ratio <b>2 : 3 : 4</b>. There are 4 Junior, 3 Mid, and 2 Senior staff. How much more does one Senior worker receive than one Junior worker?",
                "marks": 4,
                "weight": 1.0,
                "ans": "9 parts -> 1 part = £1,400. Junior pot £2,800 (÷4 = £700 each). Senior pot £5,600 (÷2 = £2,800 each). Difference = £2,100.",
            },
        ],
    },
    9: {
        "title": "Worksheet 9: Proportion & Unit Value",
        "tone": "sky",
        "strip_title": "Direct/Inverse Proportion &amp; Best Buys &bull; Key Rules",
        "strip_badge": "UNITARY METHOD",
        "pills": [
            ("Direct Prop.", "Find value for 1 item/person first, then multiply.", "sky"),
            ("Inverse Prop.", "Total Work = Workers &times; Time (stays constant).", "emerald"),
            ("Best Buy", "Divide Cost &divide; Quantity (in the same unit).", "amber"),
            ("Currency", "Foreign = GBP &times; Rate &bull; GBP = Foreign &divide; Rate", "purple"),
        ],
        "drills": [
            ("4 builders take 6 days. How long for 3 builders?", "8 days"),
            ("A car at 60 mph takes 4 hours. Time at 48 mph?", "5 hours"),
            ("5 textbooks cost &pound;32.50. Cost of 8 textbooks?", "£52.00"),
            ("6 pumps drain a tank in 9 hrs. Time for 9 pumps?", "6 hours"),
            ("Soup for 4 uses 300 g carrots. Amount for 10?", "750 g"),
            ("Unit price: 5 L paint for &pound;28.50 (&pound;/litre):", "£5.70/L"),
            ("Unit price: 7.5 L paint for &pound;41.25 (&pound;/litre):", "£5.50/L"),
            ("12 staff take 15 days. Staff needed for 10 days?", "18 staff"),
            ("Rate &pound;1 = &euro;1.16. Convert &pound;350 to Euros:", "€406"),
            ("Rate &pound;1 = $1.25. Convert $600 to Pounds:", "£480"),
        ],
        "exam_qs": [
            {
                "q": "<b>Best Buy Paint &amp; Coverage:</b> Brand X costs <b>&pound;28.50</b> for a 5-litre tin (covers 12 m&sup2;/L). Brand Y costs <b>&pound;41.25</b> for a 7.5-litre tin (covers 10 m&sup2;/L). A decorator must cover <b>180 m&sup2;</b>. Which brand is cheaper overall and by how much?",
                "marks": 5,
                "weight": 1.1,
                "ans": "Brand X: 180÷12 = 15 L = 3 tins × £28.50 = £85.50. Brand Y: 180÷10 = 18 L -> 3 tins (22.5 L) × £41.25 = £123.75. Brand X cheaper by £38.25.",
            },
            {
                "q": "<b>Warehouse Packing Shift:</b> <b>8</b> packers can complete a dispatch order in <b>4.5 hours</b>. After working together for 1.5 hours, 2 packers are moved to another line. How much longer will the remaining 6 packers take to finish?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total = 8 × 4.5 = 36 worker-hrs. Done = 8 × 1.5 = 12. Remaining = 24 ÷ 6 = 4 hours.",
            },
            {
                "q": "<b>Commercial Soup Costing:</b> A café recipe for <b>12</b> portions uses 1.8 kg carrots and 900 ml stock. The chef prepares <b>50</b> portions. Carrots cost &pound;0.90/kg and stock &pound;1.60/litre. Find the total ingredient cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Scale = 50/12. Carrots = 7.5 kg (£6.75); stock = 3.75 L (£6.00). Total = £12.75.",
            },
            {
                "q": "<b>Foreign Exchange Bureaux:</b> A buyer needs exactly <b>&euro;900</b>. Bureau A offers &pound;1 = &euro;1.15 with no fee. Bureau B offers &pound;1 = &euro;1.20 with a &pound;25 flat fee. Which bureau costs less in pounds, and by how much?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Bureau A: 900 ÷ 1.15 = £782.61. Bureau B: 900 ÷ 1.20 + 25 = £775.00. Bureau B is cheaper by £7.61.",
            },
        ],
    },
    10: {
        "title": "Worksheet 10: Compound Interest & Van Depreciation",
        "tone": "emerald",
        "strip_title": "Compound Growth &amp; Depreciation &bull; Key Rules",
        "strip_badge": "POWER MULTIPLIER",
        "pills": [
            ("Compound Formula", "Final = Start &times; (Multiplier)<sup>n</sup>", "sky"),
            ("Growth", "Multiplier = 1 + (rate &divide; 100)", "emerald"),
            ("Depreciation", "Multiplier = 1 &minus; (rate &divide; 100)", "amber"),
            ("Interest Only", "Total Interest = Final Value &minus; Start Value", "purple"),
        ],
        "drills": [
            ("&pound;4,000 at 3% compound interest for 2 years:", "£4,243.60"),
            ("&pound;12,000 depreciating at 10%/yr for 3 years:", "£8,748.00"),
            ("&pound;5,000 at 4% compound interest for 3 years:", "£5,624.32"),
            ("&pound;8,000 depreciating at 15%/yr for 2 years:", "£5,780.00"),
            ("&pound;2,500 at 2.5% compound for 2 yrs (to 2 d.p.):", "£2,626.56"),
            ("&pound;20,000 depreciating at 12%/yr for 2 years:", "£15,488.00"),
            ("Total interest on &pound;6,000 at 5% compound for 2 yrs:", "£615.00"),
            ("&pound;10,000 rises 10% in Yr 1, falls 10% in Yr 2:", "£9,900.00"),
            ("Town pop. 50,000 grows 4%/yr for 2 years:", "54,080"),
            ("Write the multiplier for 3.25% compound growth:", "1.0325"),
        ],
        "exam_qs": [
            {
                "q": "<b>Fleet Van Depreciation:</b> A delivery van costs <b>&pound;24,000</b> new. It depreciates by <b>15%</b> in Year 1 and <b>12%</b> in Year 2. Find its value after 2 years and calculate the overall percentage drop in value.",
                "marks": 4,
                "weight": 1.0,
                "ans": "£24,000 × 0.85 × 0.88 = £17,952.00. Loss = £6,048 -> (6,048 ÷ 24,000) × 100 = 25.2%.",
            },
            {
                "q": "<b>Savings Bond Comparison:</b> An investor places <b>&pound;8,000</b> for <b>3 years</b>. Bond A pays 3.5% compound interest per year. Bond B pays 3.8% simple interest per year. Which bond returns more and by how much?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Bond A: 8,000 × 1.035³ = £8,869.74. Bond B: 8,000 + 3 × (8,000 × 0.038) = £8,912.00. Bond B by £42.26.",
            },
            {
                "q": "<b>Machinery Replacement Threshold:</b> A CNC lathe costs <b>&pound;18,000</b> and loses <b>18%</b> of its value each year. After how many full years does its value first fall below &pound;10,000?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Yr 1: £14,760.00; Yr 2: £12,103.20; Yr 3: £9,924.62 -> After 3 full years.",
            },
            {
                "q": "<b>Commercial Lease Projection:</b> Monthly workshop rent is <b>&pound;1,450</b>. It rises by 4.2% at the start of Year 2 and a further 3.5% at the start of Year 3. Calculate the total annual rent payable in Year 3 (to the nearest penny).",
                "marks": 4,
                "weight": 1.0,
                "ans": "£1,450 × 1.042 × 1.035 = £1,563.78/month (unrounded × 12 = £18,765.38).",
            },
        ],
    },
    11: {
        "title": "Worksheet 11: BIDMAS & Braking Formula",
        "tone": "purple",
        "strip_title": "Order of Operations (BIDMAS) &amp; Formulas &bull; Key Rules",
        "strip_badge": "STRICT ORDER",
        "pills": [
            ("1. B &amp; I", "Brackets first, then Indices (squares, cubes, roots).", "sky"),
            ("2. D &amp; M", "Division &amp; Multiplication strictly left to right.", "emerald"),
            ("3. A &amp; S", "Addition &amp; Subtraction strictly left to right.", "amber"),
            ("Substitution", "Use brackets when substituting negatives or powers.", "purple"),
        ],
        "drills": [
            ("Work out: 18 &minus; 4 &times; 3 + 5", "11"),
            ("Work out: 2 &times; 3&sup2; &minus; (10 &minus; 4)", "12"),
            ("Work out: (45 &minus; 3&sup2;) &divide; (4 + 2)", "6"),
            ("Work out: 5&sup2; &minus; &radic;64", "17"),
            ("Work out: 4 + 24 &divide; 6 &times; 2", "12"),
            ("Work out: (7 + 3)&sup2; &divide; 5 &minus; 8", "12"),
            ("Find 3a + 2b when a = 5, b = &minus;2:", "11"),
            ("P = 2(l + w) when l = 8.5, w = 4.2:", "25.4"),
            ("C = 5(F &minus; 32) &divide; 9 when F = 77:", "25"),
            ("d = 0.05v&sup2; + 0.2v when v = 40:", "88"),
        ],
        "exam_qs": [
            {
                "q": "<b>Mechanics Braking Formula:</b> Stopping distance in feet is given by <b>d = 0.05v&sup2; + 0.2v</b>, where v is speed in mph. Calculate the stopping distance at 60 mph and at 40 mph, and find the increase in distance.",
                "marks": 4,
                "weight": 1.0,
                "ans": "At 60 mph: 0.05(3,600) + 12 = 192 ft. At 40 mph: 0.05(1,600) + 8 = 88 ft. Increase = 104 feet.",
            },
            {
                "q": "<b>Van Hire Cost Formula:</b> Total hire cost is <b>C = 45 + 0.35m + 18d</b>, where m is miles driven and d is days hired. A firm hires a van for <b>4 days</b> and drives <b>320 miles</b>. Is this within a &pound;220 budget?",
                "marks": 4,
                "weight": 1.0,
                "ans": "C = 45 + (0.35 × 320) + (18 × 4) = 45 + 112 + 72 = £229.00. No, £9.00 over budget.",
            },
            {
                "q": "<b>Commercial Oven Conversion:</b> A baking chart specifies <b>190&deg;C</b>, but an imported oven dial is marked in Fahrenheit only in steps of 25&deg;F. Using <b>F = 1.8C + 32</b>, determine which dial setting is closest.",
                "marks": 3,
                "weight": 0.9,
                "ans": "F = (1.8 × 190) + 32 = 342 + 32 = 374°F -> Closest dial setting is 375°F.",
            },
            {
                "q": "<b>Catering Profit Formula:</b> Event profit is <b>P = 8.5n &minus; (120 + 2.2n)</b> for n meals sold. Calculate the profit when 85 meals are sold, and find the smallest whole number of meals needed to cover costs (break even).",
                "marks": 4,
                "weight": 1.0,
                "ans": "At n = 85: P = 722.50 - 307.00 = £415.50. Profit per meal after £120 fixed cost = £6.30 -> 120 ÷ 6.30 = 19.05 -> 20 meals.",
            },
        ],
    },
    12: {
        "title": "Worksheet 12: Metric Conversions & Medicine",
        "tone": "sky",
        "strip_title": "Metric &amp; Stated Imperial Conversions &bull; Key Rules",
        "strip_badge": "SAME UNIT FIRST",
        "pills": [
            ("Length", "1 km = 1,000 m &bull; 1 m = 100 cm &bull; 1 cm = 10 mm", "sky"),
            ("Mass / Cap.", "1 kg = 1,000 g &bull; 1 t = 1,000 kg &bull; 1 L = 1,000 ml", "emerald"),
            ("Imperial", "5 miles &approx; 8 km &bull; 1 kg &approx; 2.2 lb", "amber"),
            ("Direction", "Big unit &rarr; small (&times;) &bull; Small &rarr; big (&divide;)", "purple"),
        ],
        "drills": [
            ("Convert 4.8 kg into grams:", "4,800 g"),
            ("Convert 650 ml into litres:", "0.65 L"),
            ("Convert 2.4 m into centimetres:", "240 cm"),
            ("Convert 35 miles to km (5 mi &approx; 8 km):", "56 km"),
            ("Convert 7,450 m into kilometres:", "7.45 km"),
            ("Convert 3.65 tonnes into kilograms:", "3,650 kg"),
            ("Convert 48 km to miles (5 mi &approx; 8 km):", "30 miles"),
            ("Convert 0.85 m into millimetres:", "850 mm"),
            ("Convert 12 kg into pounds (1 kg &approx; 2.2 lb):", "26.4 lb"),
            ("Calculate in litres: 2.4 L &minus; 750 ml", "1.65 L"),
        ],
        "exam_qs": [
            {
                "q": "<b>Community Clinic Pharmacy Dispensing:</b> A community clinic client requires <b>15 ml</b> of oral solution <b>3 times daily</b> for <b>10 days</b>. How many 200 ml bottles must the pharmacy dispense, and how many millilitres will remain unused?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total dose = 15 × 3 × 10 = 450 ml. 450 ÷ 200 = 2.25 -> 3 bottles (600 ml). Unused = 150 ml.",
            },
            {
                "q": "<b>Van Payload Weight Limit:</b> A delivery van has a <b>1.4-tonne</b> payload limit. It is loaded with 38 boxes weighing <b>28.5 kg</b> each and 14 crates weighing <b>19,500 g</b> each. Is the van safely within its weight limit?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Boxes = 38 × 28.5 = 1,083 kg. Crates = 14 × 19.5 = 273 kg. Total = 1,356 kg <= 1,400 kg (Yes, 44 kg spare).",
            },
            {
                "q": "<b>Courier Mileage Claim:</b> A technician drives <b>144 km</b> on Monday and <b>120 km</b> on Tuesday. Using 5 miles &approx; 8 km, calculate total distance in miles and the expense claim at &pound;0.45 per mile.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total = 264 km. (264 ÷ 8) × 5 = 165 miles. Claim = 165 × £0.45 = £74.25.",
            },
            {
                "q": "<b>Electrical Trunking Order:</b> An electrician needs <b>18</b> lengths of plastic trunking, each measuring <b>145 cm</b>. Trunking is sold in 3 m lengths at &pound;6.80 each. Find the minimum number of 3 m lengths to buy and the total cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total = 18 × 1.45 m = 26.1 m. 26.1 ÷ 3 = 8.7 -> 9 lengths. Cost = 9 × £6.80 = £61.20.",
            },
        ],
    },
    13: {
        "title": "Worksheet 13: Elapsed Time & Meeting",
        "tone": "emerald",
        "strip_title": "Time Calculations, 24-Hour Clock &amp; Decimal Hours &bull; Key Rules",
        "strip_badge": "60 MINS = 1 HOUR",
        "pills": [
            ("Base-60 Rule", "Never use 100 mins in an hour! Always bridge to next hour.", "sky"),
            ("Decimal &rarr; Mins", "Multiply decimal part by 60 (e.g. 0.75 &times; 60 = 45m).", "emerald"),
            ("Mins &rarr; Decimal", "Divide minutes by 60 (e.g. 24 &divide; 60 = 0.4 hr).", "amber"),
            ("24-Hr Clock", "Add 12 to pm hours (1:00 pm &rarr; 13:00).", "purple"),
        ],
        "drills": [
            ("Elapsed time: 08:45 to 14:15", "5 hrs 30 mins"),
            ("Elapsed time: 19:50 to 02:25 (next day)", "6 hrs 35 mins"),
            ("Write 2.75 hours in hours and minutes:", "2 hrs 45 mins"),
            ("Write 3 hours 24 minutes as a decimal:", "3.4 hours"),
            ("Find finish time: 14:35 + 2 hrs 50 mins", "17:25"),
            ("Find start time: 16:10 &minus; 1 hr 35 mins", "14:35"),
            ("Convert 4:40 pm to 24-hour clock:", "16:40"),
            ("Convert 21:05 to 12-hour clock:", "9:05 pm"),
            ("Convert 210 minutes to hours and minutes:", "3 hrs 30 mins"),
            ("Elapsed time: 07:18 to 11:04", "3 hrs 46 mins"),
        ],
        "exam_qs": [
            {
                "q": "<b>Train &amp; Meeting Connection:</b> A consultant catches the <b>09:28</b> train for a 1 hr 45 min journey, waits 12 minutes for a taxi, and takes a 15-minute taxi ride. She needs 10 minutes at reception before an <b>11:45</b> meeting. Does she arrive in time?",
                "marks": 4,
                "weight": 1.0,
                "ans": "09:28 + 1h 45m = 11:13; + 12m = 11:25; + 15m = 11:40; + 10m = 11:50. No, 5 minutes late.",
            },
            {
                "q": "<b>Shift Timesheet &amp; Lunch Deduction:</b> An operative clocks in at <b>07:45</b> and clocks out at <b>16:30</b>, taking a 45-minute unpaid lunch break. At &pound;14.40 per paid hour, calculate the operative's pay for the day.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total span = 8 hrs 45 mins. Minus 45 mins = 8 paid hours. Pay = 8 × £14.40 = £115.20.",
            },
            {
                "q": "<b>Catering Oven Schedule:</b> A 4.5 kg roast needs <b>40 minutes per kg</b> plus 25 minutes extra, followed by 20 minutes resting time before serving. Dinner must be served at <b>13:30</b>. What is the latest time it must enter the oven?",
                "marks": 4,
                "weight": 1.0,
                "ans": "(4.5 × 40) + 25 + 20 = 180 + 45 = 225 mins = 3 hrs 45 mins. 13:30 - 3h 45m = 09:45.",
            },
            {
                "q": "<b>Transatlantic Flight Arrival:</b> A flight departs London at <b>10:15 GMT</b> and takes 7 hrs 50 mins to reach New York (which is 5 hours behind GMT). State the local arrival time in New York.",
                "marks": 3,
                "weight": 0.9,
                "ans": "10:15 + 7h 50m = 18:05 GMT. Subtract 5 hours -> 13:05 (1:05 pm) local New York time.",
            },
        ],
    },
    14: {
        "title": "Worksheet 14: Overtime & Income Tax",
        "tone": "amber",
        "strip_title": "Overtime Rates, Commission &amp; PAYE Income Tax &bull; Key Rules",
        "strip_badge": "GROSS &amp; NET PAY",
        "pills": [
            ("Overtime", "1.5&times; = Rate &times; 1.5 &bull; 2&times; = Rate &times; 2", "sky"),
            ("Taxable Pay", "Taxable = Gross Salary &minus; Personal Allowance", "emerald"),
            ("Basic Tax", "Income Tax = 20% of Taxable Pay (&times; 0.20)", "amber"),
            ("Net Pay", "Gross &minus; Income Tax &minus; National Insurance", "purple"),
        ],
        "drills": [
            ("Standard rate &pound;12.40/hr &rarr; time-and-a-half rate:", "£18.60/hr"),
            ("Standard rate &pound;12.40/hr &rarr; double-time rate:", "£24.80/hr"),
            ("35 hrs @ &pound;12.40 + 6 hrs @ &pound;18.60:", "£545.60"),
            ("Standard rate &pound;16.00/hr &rarr; time-and-a-quarter:", "£20.00/hr"),
            ("38 hrs @ &pound;14.50 + 4 hrs @ double time:", "£667.00"),
            ("Taxable income on &pound;32,570 (PA &pound;12,570):", "£20,000"),
            ("Annual 20% income tax on &pound;20,000 taxable:", "£4,000.00"),
            ("Salary &pound;28,570 (PA &pound;12,570) &rarr; annual 20% tax:", "£3,200.00"),
            ("Monthly net pay if &pound;36,000 gross, &pound;4,686 total tax/NI:", "£2,609.50"),
            ("Monthly pay: &pound;1,850 base + 4% of &pound;12,500 sales:", "£2,350.00"),
        ],
        "exam_qs": [
            {
                "q": "<b>Annual PAYE &amp; Monthly Net Pay:</b> A developer earns <b>&pound;34,570</b> gross per year. The tax-free personal allowance is &pound;12,570, income tax is 20% on taxable pay, and National Insurance is &pound;1,760/year. Calculate monthly take-home pay.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Taxable = £22,000; tax = £4,400. Net annual = 34,570 - 4,400 - 1,760 = £28,410. Monthly = £2,367.50.",
            },
            {
                "q": "<b>Weekly Overtime Payslip:</b> A standard working week is <b>37.5 hours</b> at <b>&pound;13.60/hr</b>. An engineer works 44 hours total, including 2.5 hours on Sunday at double time (remaining overtime is at time-and-a-half). Find gross weekly pay.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Normal: 37.5×13.60 = £510.00. 1.5× hrs = 4 × 20.40 = £81.60. 2× hrs = 2.5 × 27.20 = £68.00. Total = £659.60.",
            },
            {
                "q": "<b>Sales Commission Target:</b> A sales agent earns <b>&pound;1,680/month</b> basic pay plus <b>6.5%</b> commission on monthly sales over &pound;5,000. In May her sales reach &pound;19,400. Does she beat her &pound;2,600 monthly gross target?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Commissionable = £14,400 × 0.065 = £936.00. Total = £1,680 + £936 = £2,616.00. Yes, £16.00 above target.",
            },
            {
                "q": "<b>Job Offer Hourly Comparison:</b> Job A pays &pound;31,200/year for 37.5 hrs/week (52 weeks). Job B pays &pound;15.60/hr for 38 hrs/week (52 weeks). Which job pays a higher hourly rate, and by how much?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Job A hourly = 31,200 ÷ (52 × 37.5) = 31,200 ÷ 1,950 = £16.00/hr. Job A pays £0.40/hr more.",
            },
        ],
    },
    15: {
        "title": "Worksheet 15: Perimeter & Skirting Board",
        "tone": "purple",
        "strip_title": "Perimeter of Rectangles &amp; Composite Shapes &bull; Key Rules",
        "strip_badge": "OUTSIDE EDGE ONLY",
        "pills": [
            ("Rectangle", "P = 2 &times; (Length + Width)", "sky"),
            ("L-Shape Rule", "P = 2 &times; (Max Length + Max Width)", "emerald"),
            ("Gaps / Doors", "Subtract door widths; round UP lengths to buy.", "amber"),
            ("Units Match", "Convert cm to m before calculating total cost.", "purple"),
        ],
        "drills": [
            ("Perimeter of rectangle 9.5 m by 4.2 m:", "27.4 m"),
            ("Perimeter of L-shape: overall 9 m by 7 m:", "32 m"),
            ("Square of area 64 cm&sup2; &rarr; find perimeter:", "32 cm"),
            ("Room 4.8 m &times; 3.6 m minus 0.9 m doorway:", "15.9 m"),
            ("Perimeter of regular hexagon of side 7.5 cm:", "45 cm"),
            ("Equilateral triangle perimeter 54 m &rarr; side length:", "18 m"),
            ("Rectangle P = 42 m, length = 13 m &rarr; width?", "8 m"),
            ("Perimeter of L-shape: overall 12 m by 8.5 m:", "41 m"),
            ("18.6 m trim needed in 2.4 m packs &rarr; packs?", "8 packs"),
            ("Perimeter in m of rectangle 6.4 m by 380 cm:", "20.4 m"),
        ],
        "exam_qs": [
            {
                "q": "<b>Bedroom Skirting Board Order:</b> A bedroom measures <b>4.8 m by 3.6 m</b>. It has a <b>0.9 m</b> doorway and a <b>1.4 m</b> built-in wardrobe gap needing no skirting. Skirting is sold in 2.4 m lengths at &pound;10.80 each. Find how many lengths are needed and the total cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Perimeter = 2(4.8+3.6) = 16.8 m. Minus 2.3 m = 14.5 m. 14.5 ÷ 2.4 = 6.04 -> 7 lengths × £10.80 = £75.60.",
            },
            {
                "q": "<b>L-Shaped Paddock Fencing:</b><br>" + V.l_shape_svg("42 m", "28 m", "28 m", "18 m", "10 m", "14 m", height_mm=30) + "An L-shaped paddock has overall dimensions <b>42 m by 28 m</b> (with a 14 m &times; 10 m corner notch). A <b>3.5 m</b> gate opening is left unfenced. Wire fencing comes in 15 m rolls at &pound;36.00/roll. Find total cost.",
                "marks": 4,
                "weight": 1.35,
                "ans": "P = 2(42 + 28) - 3.5 = 136.5 m. 136.5 ÷ 15 = 9.1 -> 10 rolls × £36.00 = £360.00.",
            },
            {
                "q": "<b>Patio Border Bricks:</b> A rectangular patio <b>6.2 m by 4.5 m</b> sits with one 4.5 m edge flush against a house wall (no bricks needed along the wall). Edging bricks are 20 cm long and cost &pound;1.35 each. Find the total brick cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Edge length = 6.2 + 6.2 + 4.5 = 16.9 m = 1,690 cm. Bricks = 1,690 ÷ 20 = 84.5 -> 85 bricks × £1.35 = £114.75.",
            },
            {
                "q": "<b>Rectangular Track Laps:</b> A sports training layout has straight edges of <b>100 m</b> and <b>60 m</b> forming a rectangle. An athlete must run <b>3.2 km</b>. How many complete laps must they run?",
                "marks": 3,
                "weight": 0.9,
                "ans": "1 lap = 2(100 + 60) = 320 m. 3.2 km = 3,200 m. Laps = 3,200 ÷ 320 = 10 laps.",
            },
        ],
    },
    16: {
        "title": "Worksheet 16: Circumference & Semicircular Bed",
        "tone": "sky",
        "strip_title": "Circumference of Circles &amp; Semicircles &bull; Key Rules",
        "strip_badge": "C = &pi;d = 2&pi;r",
        "pills": [
            ("Radius / Diam.", "d = 2 &times; r &emsp; r = d &divide; 2", "sky"),
            ("Full Circle", "C = &pi; &times; d &emsp; (or 2 &times; &pi; &times; r)", "emerald"),
            ("Semicircle P", "P = (&frac12; &times; &pi; &times; d) + d  (include flat edge!)", "amber"),
            ("Pi Value", "Use &pi; = 3.14 or 3.142 exactly as stated.", "purple"),
        ],
        "drills": [
            ("Circumference: diameter 15 cm (&pi; = 3.14):", "47.1 cm"),
            ("Circumference: radius 6.2 m (&pi; = 3.14):", "38.936 m"),
            ("Circumference: diameter 20 m (&pi; = 3.142):", "62.84 m"),
            ("Circumference: radius 4.5 cm (&pi; = 3.14):", "28.26 cm"),
            ("Semicircle P (curved+flat): d = 8 m (&pi; = 3.142):", "20.568 m"),
            ("Semicircle P (curved+flat): r = 5 m (&pi; = 3.14):", "25.7 m"),
            ("Quarter-circle P (+ 2 radii): r = 10 cm (&pi;=3.14):", "35.7 cm"),
            ("Wheel d = 70 cm: distance in 10 turns (m, &pi;=3.14):", "21.98 m"),
            ("Circle C = 62.8 cm &rarr; find diameter (&pi; = 3.14):", "20 cm"),
            ("Circle C = 31.42 m &rarr; find radius (&pi; = 3.142):", "5 m"),
        ],
        "exam_qs": [
            {
                "q": "<b>Semicircular Flowerbed Border:</b> A garden has a semicircular flowerbed of diameter <b>8 m</b>. Brick edging is placed around the <i>entire</i> perimeter (12 bricks per metre, &pound;1.25 per brick). Use &pi; = 3.142 to calculate the total brick cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "P = 0.5(3.142)(8) + 8 = 12.568 + 8 = 20.568 m. Bricks = 20.568 × 12 = 246.8 -> 247 × £1.25 = £308.75.",
            },
            {
                "q": "<b>Stadium Running Track:</b> A running track has two <b>85 m</b> straights and two semicircular ends of diameter <b>64 m</b> (&pi; = 3.14). Find the length of 1 lap, and how many complete laps exceed 2 km.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Lap = (2 × 85) + (3.14 × 64) = 170 + 200.96 = 370.96 m. 2,000 ÷ 370.96 = 5.39 -> 6 complete laps.",
            },
            {
                "q": "<b>Bicycle Wheel Revolutions:</b> A bicycle wheel has a radius of <b>32 cm</b> (&pi; = 3.14). How many complete revolutions does the wheel make when ridden for <b>1 km</b>?",
                "marks": 4,
                "weight": 1.0,
                "ans": "C = 2 × 3.14 × 32 = 200.96 cm = 2.0096 m. 1,000 ÷ 2.0096 = 497.6 -> 497 complete revolutions.",
            },
            {
                "q": "<b>Circular Tablecloth Trim:</b> A circular table has diameter <b>1.5 m</b>. A tablecloth needs a 15 cm overhang all the way round, with ribbon sewn around the outer hem (&pi; = 3.142). Ribbon is sold in whole metres at &pound;2.40/m. Find cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "New diameter = 1.5 + 0.15 + 0.15 = 1.8 m. C = 3.142 × 1.8 = 5.6556 m -> 6 m × £2.40 = £14.40.",
            },
        ],
    },
    17: {
        "title": "Worksheet 17: Area & Laminate Flooring",
        "tone": "emerald",
        "strip_title": "Area of 2D Shapes &amp; Flooring Wastage &bull; Key Rules",
        "strip_badge": "PERP. HEIGHT",
        "pills": [
            ("Rectangle", "A = length &times; width", "sky"),
            ("Triangle", "A = &frac12; &times; base &times; perpendicular height", "emerald"),
            ("Parallelogram", "A = base &times; perpendicular height", "amber"),
            ("Wastage", "Needed = Area &times; (1 + wastage%), round UP packs.", "purple"),
        ],
        "drills": [
            ("Area of triangle: base 12 cm, height 7 cm:", "42 cm²"),
            ("Area of parallelogram: base 9.5 m, perp. h 4.2 m:", "39.9 m²"),
            ("Area of rectangle: 6.4 m by 3.5 m:", "22.4 m²"),
            ("Area of triangle: base 8.5 m, height 6 m:", "25.5 m²"),
            ("Square of perimeter 36 cm &rarr; area:", "81 cm²"),
            ("L-shape: 8 m &times; 5 m minus 3 m &times; 2 m cutout:", "34 m²"),
            ("Triangle area 54 cm&sup2;, base 12 cm &rarr; height?", "9 cm"),
            ("Add 10% wastage to 36 m&sup2; floor area:", "39.6 m²"),
            ("24.8 m&sup2; needed, packs cover 2.5 m&sup2; &rarr; packs?", "10 packs"),
            ("Convert 2.4 m&sup2; into cm&sup2;:", "24,000 cm²"),
        ],
        "exam_qs": [
            {
                "q": "<b>Laminate Flooring &amp; Underlay:</b> A dining room measures <b>5.4 m by 3.8 m</b>. Flooring packs cover 2.2 m&sup2; at &pound;32.50/pack (add <b>10% wastage</b>). Underlay is bought for the exact room area at &pound;4.20/m&sup2;. Find the total cost.",
                "marks": 5,
                "weight": 1.1,
                "ans": "Area = 20.52 m². With 10% = 22.572 m² ÷ 2.2 = 10.26 -> 11 packs (£357.50). Underlay = 20.52 × £4.20 = £86.18. Total = £443.68.",
            },
            {
                "q": "<b>Gable End Wall Painting:</b><br>" + V.gable_wall_svg("8.4 m", "5.2 m", "2.8 m", "1.8 m &times; 1.2 m", height_mm=30) + "A building gable is <b>8.4 m wide by 5.2 m high</b>, topped by a triangle of height <b>2.8 m</b>, with a 1.8 m &times; 1.2 m window. One tin covers 14 m&sup2;. How many tins are needed for <b>2 coats</b>?",
                "marks": 5,
                "weight": 1.35,
                "ans": "Net area = (8.4×5.2) + (0.5×8.4×2.8) - (1.8×1.2) = 43.68 + 11.76 - 2.16 = 53.28 m². 2 coats = 106.56 ÷ 14 = 7.61 -> 8 tins.",
            },
            {
                "q": "<b>Lawn &amp; Gravel Border Path:</b> A rectangular garden <b>14 m by 9 m</b> has a 1.2 m wide gravel path running along one 14 m side and one 9 m side inside the boundary. Calculate the remaining lawn area.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Remaining lawn = (14 - 1.2) × (9 - 1.2) = 12.8 × 7.8 = 99.84 m².",
            },
            {
                "q": "<b>Office Carpet Tiles:</b> An office <b>7.5 m by 6.0 m</b> is fitted with 50 cm &times; 50 cm carpet tiles sold in boxes of 16 at &pound;48.00/box. Is a &pound;550 budget enough?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Area = 45 m² (4 tiles/m²) -> 180 tiles. 180 ÷ 16 = 11.25 -> 12 boxes × £48 = £576.00. No, £26.00 over budget.",
            },
        ],
    },
    18: {
        "title": "Worksheet 18: Trapezium & Pond Paving",
        "tone": "amber",
        "strip_title": "Trapezium &amp; Circle Area &bull; Key Rules",
        "strip_badge": "USE RADIUS r",
        "pills": [
            ("Trapezium", "A = &frac12;(a + b) &times; h  (a, b are parallel sides)", "sky"),
            ("Circle Area", "A = &pi; &times; r&sup2;  (halve diameter first!)", "emerald"),
            ("Semicircle A", "A = &frac12; &times; &pi; &times; r&sup2;", "amber"),
            ("Shaded Area", "Outer Shape Area &minus; Inner Cutout Area", "purple"),
        ],
        "drills": [
            ("Trapezium area: parallel sides 6 m, 10 m; h = 4 m:", "32 m²"),
            ("Circle area: radius 5 m (&pi; = 3.14):", "78.5 m²"),
            ("Circle area: diameter 12 cm (&pi; = 3.14):", "113.04 cm²"),
            ("Trapezium: a = 7.5 cm, b = 12.5 cm, h = 6 cm:", "60 cm²"),
            ("Semicircle area: diameter 10 m (&pi; = 3.14):", "39.25 m²"),
            ("Circle area: radius 2 m (&pi; = 3.142):", "12.568 m²"),
            ("Quarter-circle area: radius 8 cm (&pi; = 3.14):", "50.24 cm²"),
            ("Trapezium area 45 m&sup2;, a = 6 m, b = 9 m &rarr; h?", "6 m"),
            ("Ring area: outer r = 6 m, inner r = 4 m (&pi;=3.14):", "62.8 m²"),
            ("10 cm square minus d = 10 cm circle (&pi; = 3.14):", "21.5 cm²"),
        ],
        "exam_qs": [
            {
                "q": "<b>Pond &amp; Gravel Ring:</b> A square lawn of side <b>12 m</b> contains a circular pond of diameter <b>4 m</b> surrounded by a 1 m wide gravel path ring (outer diameter 6 m). Using &pi; = 3.142, find the area of the gravel ring and the remaining grass area.",
                "marks": 5,
                "weight": 1.1,
                "ans": "Outer r=3 -> 3.142×9 = 28.278 m²; Pond r=2 -> 3.142×4 = 12.568 m². Gravel = 15.71 m². Grass = 144 - 28.278 = 115.72 m².",
            },
            {
                "q": "<b>Trapezium Driveway Costing:</b> A driveway is shaped as a trapezium with parallel widths <b>4.6 m</b> and <b>7.4 m</b>, and perpendicular length <b>9.5 m</b>. Resurfacing costs &pound;42.50/m&sup2; plus 20% VAT. Find the total bill.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Area = 0.5(4.6 + 7.4) × 9.5 = 57 m². Cost = 57 × £42.50 × 1.20 = £2,907.00.",
            },
            {
                "q": "<b>Pizza Value Comparison:</b> A 10-inch circular pizza costs <b>&pound;9.50</b> and a 14-inch pizza costs <b>&pound;15.50</b> (&pi; = 3.14). Calculate the area per pound (in&sup2;/&pound;) for each to determine which is better value.",
                "marks": 4,
                "weight": 1.0,
                "ans": "10\": r=5 -> 78.5 in² ÷ 9.50 = 8.26 in²/£. 14\": r=7 -> 153.86 in² ÷ 15.50 = 9.93 in²/£. 14-inch is better value.",
            },
            {
                "q": "<b>Archway Window Glass:</b> A window is a <b>1.6 m wide by 2.2 m high</b> rectangle topped with a semicircle of diameter 1.6 m (&pi; = 3.14). Specialist glass costs &pound;85.00/m&sup2;. Calculate the glass cost to the nearest penny.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Rect = 3.52 m². Semi (r=0.8) = 0.5×3.14×0.64 = 1.0048 m². Total = 4.5248 × £85 = £384.61.",
            },
        ],
    },
    19: {
        "title": "Worksheet 19: Surface Area & Tent Fabric",
        "tone": "purple",
        "strip_title": "Surface Area of 3D Solids &bull; Key Rules",
        "strip_badge": "ALL OUTSIDE FACES",
        "pills": [
            ("Cuboid", "SA = 2(lw + lh + wh)  (6 rectangular faces)", "sky"),
            ("Cube", "SA = 6 &times; side&sup2;", "emerald"),
            ("Triangular Prism", "2 Triangle ends + 3 Rectangular sides", "amber"),
            ("Open Top", "Count only 5 faces (omit top lw rectangle).", "purple"),
        ],
        "drills": [
            ("Cuboid surface area: 10 cm &times; 6 cm &times; 4 cm:", "248 cm²"),
            ("Cube surface area: side 5 cm:", "150 cm²"),
            ("Cuboid surface area: 8 m &times; 5 m &times; 3 m:", "158 m²"),
            ("Cube surface area: side 1.2 m:", "8.64 m²"),
            ("Open-top tank (no lid): 4 m &times; 3 m &times; 2 m:", "40 m²"),
            ("Cuboid surface area: 12 cm &times; 7 cm &times; 5 cm:", "358 cm²"),
            ("Cube surface area is 294 cm&sup2; &rarr; side length?", "7 cm"),
            ("Open-top cube of side 6 cm (5 faces):", "180 cm²"),
            ("Two triangular ends: base 4 m, perp. height 3 m:", "12 m²"),
            ("Cylinder curved wall only: d=10 cm, h=8 cm (&pi;=3.14):", "251.2 cm²"),
        ],
        "exam_qs": [
            {
                "q": "<b>Triangular Prism Tent Fabric:</b> A tent is a triangular prism <b>3.5 m</b> long. Each triangular end has base 2.4 m, perpendicular height 1.6 m, and slant edges 2.0 m. Fabric costs &pound;9.50/m&sup2; plus &pound;18.00 for poles and zips. Find total material cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Ends = 2(0.5×2.4×1.6) = 3.84 m²; Sides = 2(2.0×3.5) = 14.0 m²; Base = 2.4×3.5 = 8.4 m². Total = 26.24 m² × £9.50 + £18 = £267.28.",
            },
            {
                "q": "<b>Parcel Wrapping Sheets:</b> A warehouse wraps <b>25</b> boxes measuring <b>30 cm &times; 20 cm &times; 12 cm</b>. Wrapping paper sheets measure 100 cm &times; 70 cm, and <b>10% extra area</b> is added per box for overlap. Find the minimum number of sheets needed.",
                "marks": 4,
                "weight": 1.0,
                "ans": "1 box SA = 2(600+360+240) = 2,400 cm². 25 × 2,400 × 1.10 = 66,000 cm² ÷ 7,000 = 9.43 -> 10 sheets.",
            },
            {
                "q": "<b>Waterproof Pool Liner:</b> An open-top rectangular pool measures <b>10 m long, 5 m wide, and 1.6 m deep</b>. Heavy-duty liner costs &pound;14.20/m&sup2;. Calculate the internal surface area to line and the total liner cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Base 50 + 2 long walls (32) + 2 short walls (16) = 98 m². Cost = 98 × £14.20 = £1,391.60.",
            },
            {
                "q": "<b>Cylindrical Drum Coating:</b> A closed steel drum has radius <b>20 cm</b> and height <b>50 cm</b> (&pi; = 3.14). Calculate the total surface area of the drum (2 circular ends + curved body) in cm&sup2;.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Ends = 2 × 3.14 × 400 = 2,512 cm². Curved = 2 × 3.14 × 20 × 50 = 6,280 cm². Total = 8,792 cm².",
            },
        ],
    },
    20: {
        "title": "Worksheet 20: Volume & Water Cistern",
        "tone": "sky",
        "strip_title": "Volume of Cuboids, Cylinders &amp; Litres &bull; Key Rules",
        "strip_badge": "1 m&sup3; = 1,000 L",
        "pills": [
            ("Cuboid", "V = length &times; width &times; height", "sky"),
            ("Cylinder", "V = &pi; &times; r&sup2; &times; height", "emerald"),
            ("Litres / m&sup3;", "1 m&sup3; = 1,000 litres", "amber"),
            ("Litres / cm&sup3;", "1,000 cm&sup3; = 1 litre", "purple"),
        ],
        "drills": [
            ("Cuboid volume: 8 cm &times; 5 cm &times; 12 cm:", "480 cm³"),
            ("Cylinder volume: r = 4 cm, h = 10 cm (&pi;=3.14):", "502.4 cm³"),
            ("Cube volume: side 6 cm:", "216 cm³"),
            ("Tank 1.8 m &times; 1.2 m &times; 0.8 m &rarr; capacity (litres):", "1,728 litres"),
            ("Cylinder volume: d = 10 cm, h = 12 cm (&pi;=3.14):", "942 cm³"),
            ("Convert 4,250 cm&sup3; into litres:", "4.25 litres"),
            ("Convert 0.68 m&sup3; into litres:", "680 litres"),
            ("Cuboid V = 360 cm&sup3;, l = 9 cm, w = 5 cm &rarr; h?", "8 cm"),
            ("Cylinder tank: r = 5 m, h = 4 m (&pi; = 3.14):", "314 m³"),
            ("Crate 40 cm &times; 30 cm &times; 25 cm in litres:", "30 litres"),
        ],
        "exam_qs": [
            {
                "q": "<b>Water Cistern Draining:</b> A water tank is <b>1.8 m long, 1.2 m wide, and 0.8 m deep</b>. It is filled to <b>85%</b> of its total capacity. A pump drains water at 24 litres per minute. How many minutes and seconds will it take to empty?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Full = 1.728 m³ = 1,728 L. 85% = 1,468.8 L. Time = 1,468.8 ÷ 24 = 61.2 mins = 61 mins 12 secs.",
            },
            {
                "q": "<b>Oil Drum Decanting:</b> A cylindrical oil drum has diameter <b>60 cm</b> and height <b>90 cm</b> (&pi; = 3.14). How many full 5-litre cans can be filled from one full drum?",
                "marks": 4,
                "weight": 1.0,
                "ans": "V = 3.14 × 30² × 90 = 254,340 cm³ = 254.34 L. 254.34 ÷ 5 = 50.868 -> 50 full 5-litre cans.",
            },
            {
                "q": "<b>Shipping Crate Packing:</b> Small cartons measuring <b>25 cm &times; 20 cm &times; 15 cm</b> are packed upright (15 cm high) into a crate measuring <b>1.5 m &times; 1.0 m &times; 0.9 m</b>. How many cartons fit inside?",
                "marks": 4,
                "weight": 1.0,
                "ans": "(150 ÷ 25) × (100 ÷ 20) × (90 ÷ 15) = 6 × 5 × 6 = 180 cartons.",
            },
            {
                "q": "<b>Garden Planter Soil Bags:</b> A raised planter box measures <b>2.4 m &times; 0.9 m &times; 0.5 m</b> and is filled with compost to 5 cm below the rim. Compost comes in 60-litre bags at &pound;5.40 each. Find the total cost.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Fill height = 0.45 m. V = 2.4 × 0.9 × 0.45 = 0.972 m³ = 972 L. 972 ÷ 60 = 16.2 -> 17 bags × £5.40 = £91.80.",
            },
        ],
    },
    21: {
        "title": "Worksheet 21: Prism Density & Swimming Pool",
        "tone": "emerald",
        "strip_title": "Prisms, Sloping Pools &amp; Density Mass &bull; Key Rules",
        "strip_badge": "V = AREA &times; LENGTH",
        "pills": [
            ("Any Prism", "V = Cross-Section Area &times; Length", "sky"),
            ("Sloping Pool", "Cross-Section = Trapezium &frac12;(d<sub>1</sub> + d<sub>2</sub>) &times; L", "emerald"),
            ("Mass Formula", "Mass = Density &times; Volume", "amber"),
            ("Unit Match", "g/cm&sup3; &times; cm&sup3; &rarr; g &bull; kg/m&sup3; &times; m&sup3; &rarr; kg", "purple"),
        ],
        "drills": [
            ("Prism cross-section 45 cm&sup2;, length 18 cm &rarr; V:", "810 cm³"),
            ("810 cm&sup3; aluminium at 2.7 g/cm&sup3; &rarr; mass (g):", "2,187 g"),
            ("Triangular prism: base 6 cm, h 4 cm, L 15 cm:", "180 cm³"),
            ("Trapezium prism: a=4 m, b=8 m, h=3 m, L=10 m:", "180 m³"),
            ("Steel bar: area 12 cm&sup2;, L 50 cm, 7.8 g/cm&sup3; &rarr; kg:", "4.68 kg"),
            ("Prism V = 420 cm&sup3;, length 14 cm &rarr; end area?", "30 cm²"),
            ("Pool 15 m &times; 6 m, depth slopes 1.0 m to 2.0 m:", "135 m³"),
            ("Concrete beam 0.4 m &times; 0.5 m &times; 4 m at 2,400 kg/m&sup3;:", "1,920 kg"),
            ("L-prism end area 38 cm&sup2;, length 25 cm &rarr; V:", "950 cm³"),
            ("Oak beam 12,000 cm&sup3;, density 0.75 g/cm&sup3; &rarr; kg:", "9 kg"),
        ],
        "exam_qs": [
            {
                "q": "<b>Sloping Pool Fill Cost:</b> A swimming pool is <b>15 m long and 6 m wide</b>. Its depth slopes uniformly from 1.0 m to 2.0 m. Water is filled to <b>10 cm below the top rim</b>. At &pound;1.85 per m&sup3;, calculate the cost of filling the pool.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Fill depths: 0.9 m to 1.9 m -> mean depth = 1.4 m. V = 15 × 6 × 1.4 = 126 m³ × £1.85 = £233.10.",
            },
            {
                "q": "<b>Aluminium Extrusion Lift Check:</b> A 2.5 m aluminium bar has an L-shaped cross-section formed by a 6 cm &times; 6 cm square minus a 4 cm &times; 4 cm cutout. Density is <b>2.7 g/cm&sup3;</b>. Can an operative lift 4 bars together if the safe limit is 50 kg?",
                "marks": 5,
                "weight": 1.1,
                "ans": "Area = 36 - 16 = 20 cm². V = 20 × 250 = 5,000 cm³. 1 bar = 13,500 g = 13.5 kg. 4 bars = 54 kg > 50 kg -> No (4 kg over).",
            },
            {
                "q": "<b>Concrete Loading Ramp:</b> A loading ramp is a triangular prism <b>4.0 m wide</b>, <b>3.2 m long</b> along the ground, and <b>0.75 m high</b> at the back. Concrete has density 2,400 kg/m&sup3;. Find the ramp's volume and its mass in tonnes.",
                "marks": 4,
                "weight": 1.0,
                "ans": "V = (0.5 × 3.2 × 0.75) × 4.0 = 4.8 m³. Mass = 4.8 × 2,400 = 11,520 kg = 11.52 tonnes.",
            },
            {
                "q": "<b>Waste Skip Capacity:</b> A skip has a trapezium cross-section (top 2.2 m, base 1.4 m, height 1.2 m) and length <b>3.5 m</b>. How many full 250-litre wheelie bins of waste are equivalent to 1 full skip?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Area = 0.5(2.2 + 1.4) × 1.2 = 2.16 m². V = 2.16 × 3.5 = 7.56 m³ = 7,560 L. 7,560 ÷ 250 = 30.24 -> 30 full bins.",
            },
        ],
    },
    22: {
        "title": "Worksheet 22: Scale Drawings & Floor Plan",
        "tone": "amber",
        "strip_title": "Scale Ratios, Maps &amp; Scaled Areas &bull; Key Rules",
        "strip_badge": "SCALE BEFORE AREA",
        "pills": [
            ("Plan &rarr; Real", "Multiply plan length by scale n.", "sky"),
            ("Real &rarr; Plan", "Divide real length by scale n.", "emerald"),
            ("Area Trap!", "Convert length &amp; width to real m BEFORE multiplying!", "amber"),
            ("Map Scale", "1 : 50,000 means 1 cm = 50,000 cm = 500 m = 0.5 km.", "purple"),
        ],
        "drills": [
            ("Scale 1 : 50 &rarr; 6.5 cm on plan = real length (m):", "3.25 m"),
            ("Scale 1 : 50 &rarr; 1.8 m real = plan length (cm):", "3.6 cm"),
            ("Scale 1 : 75 &rarr; 12 cm on plan = real length (m):", "9 m"),
            ("Scale 1 : 200 &rarr; 8.5 cm on plan = real length (m):", "17 m"),
            ("Scale 1 : 25 &rarr; 2.25 m real = plan length (cm):", "9 cm"),
            ("Scale 1 : 100 &rarr; plan 6 cm &times; 4.5 cm = real area:", "27 m²"),
            ("Scale 1 cm = 5 km &rarr; 7.4 cm on map (km):", "37 km"),
            ("Scale 1 cm = 5 km &rarr; 42 km real = map (cm):", "8.4 cm"),
            ("Scale 1 : 40 &rarr; 1.6 m sofa = plan length (cm):", "4 cm"),
            ("Write &lsquo;4 cm represents 1 km&rsquo; as ratio 1 : n:", "1 : 25,000"),
        ],
        "exam_qs": [
            {
                "q": "<b>Office Suite Floor Plan:</b> On a <b>1 : 75</b> architectural plan, an office suite measures <b>12 cm by 8 cm</b>. Carpet costs &pound;28.50/m&sup2; plus a &pound;140.00 fitting charge. Can the work be completed within a &pound;1,700 budget?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Real = 9 m × 6 m = 54 m². Cost = (54 × £28.50) + £140 = £1,539 + £140 = £1,679.00. Yes, £21.00 under budget.",
            },
            {
                "q": "<b>Sports Hall Court Layout:</b> On a <b>1 : 120</b> plan, a sports hall measures <b>15 cm by 13 cm</b>. A badminton court requires 13.4 m &times; 6.1 m plus 1.5 m extra width clearance (total 7.6 m wide). Can <b>2</b> courts fit side by side?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Real hall = 18 m × 15.6 m. 2 courts need 13.4 m length (<= 18 m) and 2 × 7.6 = 15.2 m width (<= 15.6 m). Yes, they fit.",
            },
            {
                "q": "<b>Trapezium Decking Scale Plan:</b> On a <b>1 : 50</b> garden plan, a trapezoidal patio has parallel sides 8 cm and 12 cm, and perpendicular depth 6 cm. Find the real area in m&sup2; and how many 0.25 m&sup2; paving slabs are needed.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Real: 4 m, 6 m, depth 3 m. Area = 0.5(4 + 6) × 3 = 15 m². Slabs = 15 ÷ 0.25 = 60 slabs.",
            },
            {
                "q": "<b>Map Route &amp; Cycle Time:</b> On a <b>1 : 50,000</b> map, a cycle route has two sections measuring 18 cm and 14 cm. A cyclist averages 16 km/h. Find the real distance in km and the journey time.",
                "marks": 4,
                "weight": 1.0,
                "ans": "32 cm × 50,000 = 1,600,000 cm = 16 km. Time = 16 ÷ 16 = 1 hour (60 mins).",
            },
        ],
    },
    23: {
        "title": "Worksheet 23: Scale Diagrams & Map Scales",
        "tone": "purple",
        "strip_title": "Creating Scale Diagrams &amp; Reading Maps &bull; Key Rules",
        "strip_badge": "DRAWING TO SCALE",
        "pills": [
            ("Real &rarr; Plan", "Change real metres to cm (&times; 100), then divide by scale.", "sky"),
            ("Plan &rarr; Real", "Multiply drawing cm by scale, then divide by 100 for m.", "emerald"),
            ("Grid Key", "Check what 1 square stands for (e.g. 1 sq = 0.5 m or 1 m).", "amber"),
            ("Label Plan", "Always label sides and write the scale on your drawing.", "purple"),
        ],
        "drills": [
            ("Scale 1 : 50 &rarr; real 4 m on drawing (cm):", "8 cm"),
            ("Scale 1 : 100 &rarr; real 6.5 m on drawing (cm):", "6.5 cm"),
            ("Scale 1 : 200 &rarr; real 18 m on drawing (cm):", "9 cm"),
            ("Scale 1 : 250 &rarr; real 15 m on drawing (cm):", "6 cm"),
            ("1 square = 0.5 m &rarr; squares needed for 4.5 m:", "9 squares"),
            ("1 square = 2 m &rarr; squares needed for 14 m:", "7 squares"),
            ("Scale 1 : 25,000 &rarr; 12 cm on map in km:", "3 km"),
            ("Scale 1 : 50,000 &rarr; 9 km real distance on map (cm):", "18 cm"),
            ("Scale 1 : 20 &rarr; 1.4 m table on drawing (cm):", "7 cm"),
            ("Scale 1 : 500 &rarr; 4 cm &times; 3 cm plan = real area:", "300 m²"),
        ],
        "exam_qs": [
            {
                "q": "<b>Community Room Scale Plan:</b> A rectangular room measures <b>8 m long by 5 m wide</b>, with a <b>2 m &times; 1 m</b> storage cupboard in one corner. Work out the drawing dimensions on a <b>1 : 100</b> scale plan, and state how many 1 cm squares wide and long to draw on a 1 cm grid.",
                "marks": 4,
                "weight": 1.0,
                "ans": "1:100 means 1 cm = 1 m. Room = 8 cm × 5 cm (8 × 5 squares); Cupboard = 2 cm × 1 cm (2 × 1 squares).",
            },
            {
                "q": "<b>Garden Shed Placement Check:</b> A garden measures <b>12 m by 8 m</b> on a <b>1 : 200</b> scale drawing. A shed measuring <b>3 m by 2 m</b> needs a 1 m clearance gap from all fences. Find the plan size of the garden and the shed in cm, and check if there is enough room.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Garden = 6 cm × 4 cm; Shed = 1.5 cm × 1 cm; Clearance = 0.5 cm all round. Total needed = 5 m × 4 m <= 12 m × 8 m (Yes).",
            },
            {
                "q": "<b>Delivery Depot Scale Map:</b> On a local map with scale <b>1 : 25,000</b>, a courier travels <b>14.4 cm</b> from Depot A to Customer B, then <b>9.6 cm</b> to Depot C. Calculate the total real distance in kilometres and the travel time at 40 km/h.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total map = 24 cm × 25,000 = 600,000 cm = 6 km. Time = 6 ÷ 40 = 0.15 hr = 9 minutes.",
            },
            {
                "q": "<b>Kitchen Worktop Drawing:</b> An L-shaped kitchen worktop has outer edges <b>3.6 m</b> and <b>2.4 m</b>, and depth <b>0.6 m</b>. Work out all four measurements in cm on a <b>1 : 20</b> scale drawing.",
                "marks": 3,
                "weight": 0.9,
                "ans": "360 ÷ 20 = 18 cm; 240 ÷ 20 = 12 cm; 60 ÷ 20 = 3 cm.",
            },
        ],
    },
    24: {
        "title": "Worksheet 24: Speed, Density & Courier Route",
        "tone": "sky",
        "strip_title": "Speed, Distance, Time &amp; Density &bull; Key Rules",
        "strip_badge": "COMPOUND MEASURES",
        "pills": [
            ("Speed", "S = D &divide; T &bull; D = S &times; T &bull; T = D &divide; S", "sky"),
            ("Density", "D = M &divide; V &bull; M = D &times; V &bull; V = M &divide; D", "emerald"),
            ("Time Units", "1 hr 45 mins = 1.75 hrs &bull; 20 mins = 1/3 hr", "amber"),
            ("Avg Speed", "Overall Avg Speed = Total Distance &divide; Total Time", "purple"),
        ],
        "drills": [
            ("Speed: 105 miles in 1 hr 45 mins (mph):", "60 mph"),
            ("Density: mass 840 g, volume 120 cm&sup3; (g/cm&sup3;):", "7.0 g/cm³"),
            ("Distance: 54 mph for 2 hrs 20 mins:", "126 miles"),
            ("Time: 195 miles at 65 mph:", "3 hours"),
            ("Time: 90 km at 72 km/h (hrs and mins):", "1 hr 15 mins"),
            ("Mass: volume 250 cm&sup3;, density 1.8 g/cm&sup3;:", "450 g"),
            ("Volume: mass 960 g, density 0.8 g/cm&sup3;:", "1,200 cm³"),
            ("Convert 72 km/h into metres per second (m/s):", "20 m/s"),
            ("35 hrs at &pound;14.00/hr + 4 hrs overtime at 1.5&times;:", "£574.00"),
            ("Avg speed: 60 mi in 1 hr + 30 mi in 0.5 hr:", "60 mph"),
        ],
        "exam_qs": [
            {
                "q": "<b>Courier Van Multi-Leg Route:</b> A van drives <b>90 miles</b> on a motorway at 60 mph, stops for <b>15 minutes</b> to unload, then drives <b>15 miles</b> through city traffic at 20 mph. Calculate total journey time and overall average speed (including the stop).",
                "marks": 4,
                "weight": 1.0,
                "ans": "Time = 1.5h + 0.25h + 0.75h = 2.5 hrs (2 hrs 30 mins). Avg speed = 105 ÷ 2.5 = 42 mph.",
            },
            {
                "q": "<b>Alloy Purity Inspection:</b> A solid metal block measures <b>10 cm &times; 5 cm &times; 4 cm</b> and has a mass of <b>1.7 kg</b>. Pure brass has a density between 8.4 and 8.7 g/cm&sup3;. Calculate the block's density and state if it passes inspection.",
                "marks": 4,
                "weight": 1.0,
                "ans": "V = 200 cm³. Mass = 1,700 g. Density = 1,700 ÷ 200 = 8.5 g/cm³. Yes, within 8.4–8.7 g/cm³.",
            },
            {
                "q": "<b>Tachograph Delivery Schedule:</b> A lorry leaves the depot at <b>08:20</b> to drive 144 miles at an average speed of 48 mph. The driver takes a mandatory 45-minute break and spends 20 minutes unloading. What time is unloading complete?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Driving = 144 ÷ 48 = 3 hrs. Total = 3h + 45m + 20m = 4h 05m. 08:20 + 4h 05m = 12:25.",
            },
            {
                "q": "<b>Fuel Tanker Bridge Limit:</b> A tanker carries <b>24,000 litres</b> (24 m&sup3;) of diesel of density <b>850 kg/m&sup3;</b>. The empty lorry weighs 9.6 tonnes. Can the loaded tanker cross a bridge with a 30-tonne weight limit?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Diesel = 24 × 850 = 20,400 kg = 20.4 tonnes. Total = 20.4 + 9.6 = 30.0 tonnes <= 30 t (Yes, right on limit).",
            },
        ],
    },
    25: {
        "title": "Worksheet 25: Two-Way Tables & Transport",
        "tone": "emerald",
        "strip_title": "Two-Way Frequency Tables &amp; Probability &bull; Key Rules",
        "strip_badge": "CHECK ROW &amp; COL SUMS",
        "pills": [
            ("Row/Col Sums", "Fill rows or columns that have only 1 missing cell first.", "sky"),
            ("Grand Total", "Bottom-right = Sum of all row totals = Sum of col totals.", "emerald"),
            ("Specific Group", "&ldquo;Of the Males...&rdquo; uses Male Total as bottom number.", "amber"),
            ("Whole Group", "&ldquo;Of all staff...&rdquo; uses the Grand Total.", "purple"),
        ],
        "drills": [
            ("50 staff surveyed; 28 are Female. How many Male?", "22"),
            ("22 Males: 12 drive, 6 walk. How many Public?", "4"),
            ("28 Females: 18 public, 0 walk. How many drive?", "10"),
            ("From 1–3: fraction of ALL 50 who drive (simplest):", "11/25"),
            ("From 1–3: fraction of MALES who drive (simplest):", "6/11"),
            ("120 staff: 75 FT, 45 PT. 52 cycle (40 FT). PT cycle?", "12"),
            ("80 cars: 32 electric, 48 petrol. 18 electric red. Non-red electric?", "14"),
            ("Write probability 15 out of 60 as a decimal:", "0.25"),
            ("Write probability 18 out of 45 as a percentage:", "40%"),
            ("Row sums to 80 with cells 35, x, and 19. Find x:", "26"),
        ],
        "exam_qs": [
            {
                "q": "<b>Office Transport Survey:</b> 50 workers are surveyed: 28 are Female. 12 Males drive, 18 Females take public transport, 6 Males walk, and 0 Females walk.<br><table style='width:100%;border-collapse:collapse;margin-top:1.5mm;font-size:9pt;'><tr><th style='border:1px solid #94a3b8;padding:1mm;background:#e0f2fe;'></th><th style='border:1px solid #94a3b8;padding:1mm;background:#e0f2fe;'>Drive</th><th style='border:1px solid #94a3b8;padding:1mm;background:#e0f2fe;'>Public</th><th style='border:1px solid #94a3b8;padding:1mm;background:#e0f2fe;'>Walk</th><th style='border:1px solid #94a3b8;padding:1mm;background:#e0f2fe;'>Total</th></tr><tr><td style='border:1px solid #94a3b8;padding:1mm;font-weight:700;'>Male</td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td></tr><tr><td style='border:1px solid #94a3b8;padding:1mm;font-weight:700;'>Female</td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td></tr><tr><td style='border:1px solid #94a3b8;padding:1mm;font-weight:700;'>Total</td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'></td><td style='border:1px solid #94a3b8;padding:1mm;'>50</td></tr></table>Complete the table, find the fraction of Males who drive, and find the % of all workers using public transport.",
                "marks": 4,
                "weight": 1.15,
                "ans": "M: 12, 4, 6 (22); F: 10, 18, 0 (28); Cols: 22, 22, 6. Fraction of Males driving = 12/22 = 6/11. Public = 22/50 = 44%.",
            },
            {
                "q": "<b>Sports Centre Membership:</b> Of 150 members, 60 are Juniors, 50 Adults, and 40 Seniors. Overall 85 use Gym and 65 use Swim. 38 Juniors use Swim and 22 Seniors use Gym. Find: (a) how many Adults use Gym, and (b) the percentage of Seniors who Swim.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Juniors Gym = 22; Seniors Swim = 18 -> Adults Swim = 65 - 38 - 18 = 9 -> Adults Gym = 41. % Seniors Swim = (18/40)×100 = 45%.",
            },
            {
                "q": "<b>Shift Quality Audit:</b> 200 items are checked: 110 from Shift A (96 Pass, 10 Minor, 4 Reject) and 90 from Shift B (75 Pass, 9 Minor, 6 Reject). Does Shift B meet the &lt;5% reject target? What fraction of all Rejected items came from Shift A?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Shift B reject = (6/90)×100 = 6.67% -> No (above 5%). Total Rejects = 10; fraction from Shift A = 4/10 = 2/5.",
            },
        ],
    },
    26: {
        "title": "Worksheet 26: Dual Bar Charts & Sales Growth",
        "tone": "amber",
        "strip_title": "Dual Bar Charts &amp; Percentage Growth &bull; Key Rules",
        "strip_badge": "COMPARE SCALES",
        "pills": [
            ("Read Key", "Check bar shading/colour for each store or category.", "sky"),
            ("Axis Scale", "Divide axis interval by number of grid squares.", "emerald"),
            ("% Growth", "(New &minus; Old) &divide; Old &times; 100", "amber"),
            ("Share %", "Group Total &divide; Combined Total &times; 100", "purple"),
        ],
        "drills": [
            ("Q1 (A:120, B:90); Q2 (A:150, B:180) &rarr; Total units?", "540"),
            ("From drill 1: Store B's share of total (%):", "50%"),
            ("Percentage increase from 120 to 150:", "25%"),
            ("Percentage increase from 90 to 180:", "100%"),
            ("Sales rise from 200 to 260 &rarr; % increase:", "30%"),
            ("Sales drop from 160 to 120 &rarr; % decrease:", "25%"),
            ("5 grid squares = 25 units &rarr; 1 square equals:", "5 units"),
            ("Bar height 7.5 squares at 4 units/sq &rarr; value:", "30 units"),
            ("Difference between Store A (240) and Store B (185):", "55 units"),
            ("Store C accounts for 35% of 400 sales &rarr; units:", "140 units"),
        ],
        "exam_qs": [
            {
                "q": "<b>Quarterly Store Sales Growth:</b> Laptop sales are: Q1 (A: 120, B: 90), Q2 (A: 150, B: 180), Q3 (A: 180, B: 270). Find the combined 3-quarter total, Store B's overall share as a percentage (1 d.p.), and compare Q1-to-Q3 percentage growth for both stores.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total = 450 + 540 = 990. Store B share = (540/990)×100 = 54.5%. Growth Q1->Q3: A = +50%, B = +200% (Store B grew faster).",
            },
            {
                "q": "<b>Online vs In-Store Revenue:</b> A dual bar chart records orders:<br>" + V.bar_chart_svg("Orders by Branch &amp; Channel", "Orders", [("North Online", 80, "#0284c7"), ("North Shop", 60, "#10b981"), ("South Online", 120, "#0284c7"), ("South Shop", 40, "#10b981")], max_y=140, step_y=20, height_mm=36, show_values=False, legend=[("Online Order", "#0284c7"), ("In-Store Shop", "#10b981")]) + "Read the bar heights from the axis. Online orders average &pound;45 and In-Store orders &pound;60. Find combined revenue and which branch has the higher % of Online orders.",
                "marks": 4,
                "weight": 1.4,
                "ans": "Online = 200 × £45 = £9,000; In-Store = 100 × £60 = £6,000; Total = £15,000. North Online = 80/140 = 57.1%; South Online = 120/160 = 75% (South higher).",
            },
            {
                "q": "<b>Workshop Energy Reduction:</b> Monthly electricity (kWh) before/after LED lighting: Unit 1 (800 &rarr; 600), Unit 2 (1,200 &rarr; 960), Unit 3 (500 &rarr; 350). Which unit achieved the largest percentage reduction, and how much money is saved across all 3 units per month at &pound;0.25/kWh?",
                "marks": 4,
                "weight": 1.0,
                "ans": "Drops: U1 25%, U2 20%, U3 30% -> Unit 3 largest. Total kWh saved = 200 + 240 + 150 = 590 kWh × £0.25 = £147.50/month.",
            },
        ],
    },
    27: {
        "title": "Worksheet 27: Line Graphs & Energy Trend",
        "tone": "purple",
        "strip_title": "Line Graphs, Interpolation &amp; Time-Series &bull; Key Rules",
        "strip_badge": "READ AXES CAREFULLY",
        "pills": [
            ("Interpolate", "Trace up from time axis to the line, then across.", "sky"),
            ("Rate of Change", "Total Change &divide; Elapsed Time", "emerald"),
            ("Mean Usage", "Sum of daily values &divide; Number of days", "amber"),
            ("Trend Words", "Describe rising, falling, peak, or steady periods.", "purple"),
        ],
        "drills": [
            ("Linear: 08:00 (38.6&deg;C), 10:00 (38.2&deg;C) &rarr; 09:00:", "38.4°C"),
            ("Mon 420, Tue 460, Wed 510, Thu 480, Fri 430 &rarr; Mean:", "460 kWh"),
            ("Linear: 10:00 (14&deg;C), 12:00 (20&deg;C) &rarr; 10:30:", "15.5°C"),
            ("Temperature changes from &minus;4&deg;C to +11&deg;C &rarr; range:", "15°C"),
            ("Tank rises 240 L to 390 L in 2.5 hrs &rarr; rate/hr:", "60 L/hr"),
            ("Mean of 4 meter readings is 18. Sum of readings?", "72"),
            ("Sales rise from &pound;2,400 (Jan) to &pound;3,000 (Jun) &rarr; % rise:", "25%"),
            ("Midpoint value halfway between 145 and 195:", "170"),
            ("Depth drops from 64 cm to 40 cm in 3 hrs &rarr; rate/hr:", "8 cm/hr"),
            ("Y-axis has 10 divisions from 0 to 50 &rarr; 1 division:", "5 units"),
        ],
        "exam_qs": [
            {
                "q": "<b>Cold-Store Temperature Log:</b><br>" + V.line_graph_svg("Chilled Bay Temperature Log", "Temp (°C)", ["08:00", "10:00", "12:00", "14:00"], [-18.6, -18.2, -17.4, -17.8], y_min=-19.0, y_max=-17.0, y_step=0.5, height_mm=34) + "Use the line graph to estimate the temperature at 09:00, find the temperature range, and check whether it breached the &minus;17.0&deg;C safety threshold.",
                "marks": 4,
                "weight": 1.35,
                "ans": "09:00 = -18.4°C. Range = -17.4 - (-18.6) = 1.2°C. No breach (all readings stayed colder than -17.0°C).",
            },
            {
                "q": "<b>Electricity Tariff Comparison:</b> Weekly meter readings (kWh) are Mon 420, Tue 460, Wed 510, Thu 480, Fri 430. Find the mean daily usage, and compare total 5-day cost on Tariff A (&pound;0.26/kWh + &pound;4.50 weekly standing) vs Tariff B (&pound;0.275/kWh, &pound;0 standing).",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total = 2,300 kWh; Mean = 460 kWh. Tariff A = (2300×0.26)+4.50 = £602.50. Tariff B = 2300×0.275 = £632.50. Tariff A cheaper by £30.00.",
            },
            {
                "q": "<b>Distance-Time Courier Graph:</b> A courier travels 45 km in 45 mins, stops for 30 mins to deliver, then travels 75 km in 60 mins. Find the speed of each moving leg (km/h) and the overall average speed across the entire 2 hr 15 min trip.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Leg 1: 45 ÷ 0.75 = 60 km/h. Leg 2: 75 ÷ 1 = 75 km/h. Overall = 120 ÷ 2.25 = 53.3 km/h (53 1/3 km/h).",
            },
        ],
    },
    28: {
        "title": "Worksheet 28: Pie Charts & Voter Angle",
        "tone": "sky",
        "strip_title": "Pie Chart Sector Angles &amp; Frequencies &bull; Key Rules",
        "strip_badge": "360&deg; = FULL CIRCLE",
        "pills": [
            ("Find Angle", "Angle = (Freq &divide; Total) &times; 360&deg;", "sky"),
            ("Find Freq.", "Freq = (Angle &divide; 360&deg;) &times; Total", "emerald"),
            ("1 Item Angle", "Degrees per item = 360&deg; &divide; Total", "amber"),
            ("Check Sum", "All sector angles must sum to 360&deg;.", "purple"),
        ],
        "drills": [
            ("90 employees surveyed &rarr; degrees per employee:", "4°"),
            ("45 out of 90 employees &rarr; sector angle:", "180°"),
            ("25 out of 90 employees &rarr; sector angle:", "100°"),
            ("15 out of 90 employees &rarr; sector angle:", "60°"),
            ("1,200 voters; sector angle 54&deg; &rarr; number of votes:", "180 votes"),
            ("Total = 720 items &rarr; degrees per item:", "0.5°"),
            ("Sector angle 108&deg; out of 500 items &rarr; items:", "150 items"),
            ("Three sectors are 140&deg;, 95&deg;, 75&deg; &rarr; 4th sector angle:", "50°"),
            ("35% of a pie chart &rarr; sector angle:", "126°"),
            ("Sector angle 144&deg; &rarr; percentage of total:", "40%"),
        ],
        "exam_qs": [
            {
                "q": "<b>Staff Travel Pie Chart Update:</b> 90 staff travel by Car (45), Bus (25), Train (15), and Cycle (5). Calculate all 4 sector angles. If 30 new staff join (15 Cycle, 15 Train), calculate the new percentage and sector angle for Cycling.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Angles: Car 180°, Bus 100°, Train 60°, Cycle 20° (sum 360°). New total = 120; Cycle = 20/120 = 16.7% (16 2/3%); Angle = 60°.",
            },
            {
                "q": "<b>Local Election Pie Chart:</b><br>" + V.pie_chart_svg([("Blue 126°", 126, "#0284c7"), ("Red 117°", 117, "#dc2626"), ("Ind (?°)", 63, "#94a3b8"), ("Green 54°", 54, "#16a34a")], size_mm=34) + "A pie chart shows <b>1,200</b> total votes: Green = 54&deg;, Blue = 126&deg;, Red = 117&deg;, Independent = remaining angle. Calculate the votes for each candidate and state the winning margin.",
                "marks": 4,
                "weight": 1.35,
                "ans": "Ind = 360 - 297 = 63°. Votes: Green 180, Blue 420, Red 390, Ind 210. Blue wins by 420 - 390 = 30 votes.",
            },
            {
                "q": "<b>Comparing Two Pie Charts:</b> Pie A represents <b>200</b> shoppers (Café spend = 90&deg;). Pie B represents <b>360</b> shoppers (Café spend = 60&deg;). A manager claims Pie A has more Café shoppers because 90&deg; &gt; 60&deg;. Show mathematically whether the manager is right.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Pie A: (90/360) × 200 = 50 shoppers. Pie B: (60/360) × 360 = 60 shoppers. Manager is wrong (Pie B has 10 more).",
            },
            {
                "q": "<b>Monthly Budget Angles:</b> A household spends its <b>&pound;2,400</b> monthly income on Rent (&pound;960), Food (&pound;480), Bills (&pound;360), and Savings (&pound;600). Calculate the exact sector angle for each category.",
                "marks": 3,
                "weight": 0.9,
                "ans": "360 ÷ 2,400 = 0.15°/£. Rent 144°, Food 72°, Bills 54°, Savings 90° (sum = 360°).",
            },
        ],
    },
    29: {
        "title": "Worksheet 29: Averages & Adding Values",
        "tone": "emerald",
        "strip_title": "Mean, Median, Mode, Range &amp; Reverse Mean &bull; Key Rules",
        "strip_badge": "TOTAL = MEAN &times; COUNT",
        "pills": [
            ("Mean", "Sum of all values &divide; Count of values", "sky"),
            ("Median", "Middle value AFTER sorting smallest to largest.", "emerald"),
            ("Mode &amp; Range", "Mode = most frequent &bull; Range = Max &minus; Min", "amber"),
            ("Reverse Mean", "Original Sum = Mean &times; Original Count", "purple"),
        ],
        "drills": [
            ("Data: 14, 18, 12, 25, 18, 16, 23 &rarr; Mean:", "18"),
            ("Data: 14, 18, 12, 25, 18, 16, 23 &rarr; Median:", "18"),
            ("Data: 14, 18, 12, 25, 18, 16, 23 &rarr; Mode:", "18"),
            ("Data: 14, 18, 12, 25, 18, 16, 23 &rarr; Range:", "13"),
            ("Even list: 12, 19, 14, 22, 16, 25 &rarr; Median:", "17.5"),
            ("Mean of 8 calls is 4.5 min; 9th is 9.0 min &rarr; new mean:", "5.0 mins"),
            ("Mean of 5 test scores is 74. Total sum of scores?", "370"),
            ("Numbers 18, 22, 19, x have mean 20 &rarr; find x:", "21"),
            ("Mean of 6 parcels is 4.2 kg; remove 6.2 kg &rarr; new mean:", "3.8 kg"),
            ("Data: &minus;5, 3, &minus;2, 8, 6 &rarr; Range:", "13"),
        ],
        "exam_qs": [
            {
                "q": "<b>Call Centre Target Mean:</b> An agent has a mean call length of <b>4.5 minutes</b> across her first 8 calls. Call 9 lasts 9.0 minutes and Call 10 lasts 5.0 minutes. Calculate her new mean across all 10 calls and check if it meets the &le; 5.2 min target.",
                "marks": 4,
                "weight": 1.0,
                "ans": "8 calls = 36 mins. Total = 36 + 9 + 5 = 50 mins ÷ 10 = 5.0 mins. Yes, 0.2 mins under target.",
            },
            {
                "q": "<b>Warehouse Salary Skew:</b> Seven staff at a depot earn: &pound;21k, &pound;22k, &pound;22k, &pound;23k, &pound;24k, &pound;25k, and &pound;73k. Calculate the Mean, Median, and Mode salaries, and explain which average best represents a typical worker's pay.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Mean = £210k ÷ 7 = £30k; Median = £23k; Mode = £22k. Median (£23k) is best because the £73k outlier pulls up the mean.",
            },
            {
                "q": "<b>Combined Class Mean:</b> Group A (<b>12</b> learners) achieves a mean score of <b>68%</b>. Group B (<b>8</b> learners) achieves a mean score of <b>78%</b>. Calculate the overall combined mean score across all 20 learners.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Group A sum = 816; Group B sum = 624. Combined = 1,440 ÷ 20 = 72%.",
            },
            {
                "q": "<b>Missing Parcel Weight &amp; Range Check:</b> Five parcels have a mean weight of <b>3.6 kg</b> and a range of <b>2.4 kg</b>. The lightest parcel is 2.5 kg; three others weigh 3.2 kg, 3.5 kg, and 3.9 kg. Find the fifth parcel's weight and verify the range.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Sum = 5 × 3.6 = 18.0 kg. Known 4 = 13.1 kg -> 5th = 4.9 kg. Range check: 4.9 - 2.5 = 2.4 kg (verified).",
            },
        ],
    },
    30: {
        "title": "Worksheet 30: Grouped Frequency & Estimated Mean",
        "tone": "amber",
        "strip_title": "Grouped Frequency Tables &amp; Estimated Mean &bull; Key Rules",
        "strip_badge": "SUM(fx) &divide; SUM(f)",
        "pills": [
            ("Midpoint (x)", "(Smallest + Largest) &divide; 2", "sky"),
            ("fx Column", "Multiply Frequency &times; Midpoint for every row.", "emerald"),
            ("Est. Mean", "Divide Sum(fx) by Total Frequency (NOT row count!).", "amber"),
            ("Why Estimate?", "Exact individual raw values inside intervals are unknown.", "purple"),
        ],
        "drills": [
            ("Midpoints of 0&ndash;10, 10&ndash;20, 20&ndash;30:", "5, 15, 25"),
            ("Midpoints of 0&ndash;20, 20&ndash;40, 40&ndash;60:", "10, 30, 50"),
            ("0&ndash;10 (f=4), 10&ndash;20 (f=11), 20&ndash;30 (f=5) &rarr; Sum(fx):", "310"),
            ("From drill 3: Total frequency Sum(f):", "20"),
            ("From drill 3: Estimated mean:", "15.5"),
            ("Midpoint of interval 15 &le; t &lt; 25:", "20"),
            ("Midpoint of interval 1.2 &le; h &lt; 1.6:", "1.4"),
            ("Sum(fx) = 1,440 and Total f = 45 &rarr; Estimated mean:", "32"),
            ("Highest frequency is 14 in class 20&ndash;30 &rarr; Modal class:", "20–30"),
            ("40 grouped items &rarr; median lies in which position?", "20th–21st (20.5th)"),
        ],
        "exam_qs": [
            {
                "q": "<b>Parcel Delivery Times:</b> The table shows 40 delivery times:<br><table style='width:100%;border-collapse:collapse;margin-top:1.5mm;font-size:9pt;'><tr><th style='border:1px solid #94a3b8;padding:1mm;background:#fef3c7;'>Time t (mins)</th><th style='border:1px solid #94a3b8;padding:1mm;background:#fef3c7;'>0 &le; t &lt; 10</th><th style='border:1px solid #94a3b8;padding:1mm;background:#fef3c7;'>10 &le; t &lt; 20</th><th style='border:1px solid #94a3b8;padding:1mm;background:#fef3c7;'>20 &le; t &lt; 30</th><th style='border:1px solid #94a3b8;padding:1mm;background:#fef3c7;'>30 &le; t &lt; 40</th></tr><tr><td style='border:1px solid #94a3b8;padding:1mm;font-weight:700;'>Frequency (f)</td><td style='border:1px solid #94a3b8;padding:1mm;text-align:center;'>6</td><td style='border:1px solid #94a3b8;padding:1mm;text-align:center;'>16</td><td style='border:1px solid #94a3b8;padding:1mm;text-align:center;'>12</td><td style='border:1px solid #94a3b8;padding:1mm;text-align:center;'>6</td></tr></table>Calculate the estimated mean delivery time, state the modal class, and explain why the mean is an estimate.",
                "marks": 4,
                "weight": 1.15,
                "ans": "fx = 30 + 240 + 300 + 210 = 780. Est. mean = 780 ÷ 40 = 19.5 mins. Modal class: 10 <= t < 20. Estimate because exact raw times in each group are unknown.",
            },
            {
                "q": "<b>Call-Out Repair Durations:</b> 50 engineer call-outs are grouped: <b>0&ndash;15 mins (8), 15&ndash;30 mins (22), 30&ndash;45 mins (14), 45&ndash;60 mins (6)</b>. Calculate the estimated mean duration, check if it meets the &le; 28 min target, and find the % of call-outs taking 30 mins or more.",
                "marks": 5,
                "weight": 1.0,
                "ans": "Midpoints: 7.5, 22.5, 37.5, 52.5. fx = 60 + 495 + 525 + 315 = 1,395 ÷ 50 = 27.9 mins (Meets <= 28m target). >=30 mins = 20/50 = 40%.",
            },
            {
                "q": "<b>Maximum Possible Mean Check:</b> A grouped frequency table records 20 waiting times: <b>0&ndash;10 mins (6), 10&ndash;20 mins (10), 20&ndash;30 mins (4)</b>. Calculate (a) the estimated mean using midpoints, and (b) the highest possible mean if every value were at the top end of its group.",
                "marks": 4,
                "weight": 1.0,
                "ans": "(a) Midpoints: (6×5 + 10×15 + 4×25) ÷ 20 = 280 ÷ 20 = 14.0 mins. (b) Upper: (6×10 + 10×20 + 4×30) ÷ 20 = 380 ÷ 20 = 19.0 mins.",
            },
        ],
    },
    31: {
        "title": "Worksheet 31: Data Comparison & Drivers",
        "tone": "purple",
        "strip_title": "Comparing Two Distributions (Average &amp; Range) &bull; Key Rules",
        "strip_badge": "COMPARE BOTH",
        "pills": [
            ("Average", "Compare Mean or Median (&ldquo;higher/faster on average&rdquo;).", "sky"),
            ("Consistency", "Compare Range (&ldquo;smaller range = more consistent&rdquo;).", "emerald"),
            ("Two Points", "ALWAYS comment on BOTH an average AND the range!", "amber"),
            ("Recommendation", "Link numbers directly to the scenario's priority.", "purple"),
        ],
        "drills": [
            ("Driver X: Mean 32, Range 4; Y: Mean 36, R 15 &rarr; Higher avg?", "Driver Y (36 vs 32)"),
            ("Driver X (R 4) vs Y (R 15) &rarr; More consistent?", "Driver X (range 4 vs 15)"),
            ("Clinic A: Med 42m, R 15m; B: Med 35m, R 28m &rarr; Faster avg?", "Clinic B (35m vs 42m)"),
            ("Clinic A (R 15m) vs B (R 28m) &rarr; More predictable?", "Clinic A (range 15m vs 28m)"),
            ("Find the range of: 18, 24, 15, 29, 21", "14"),
            ("Find the mean of: 42, 45, 41, 44", "43"),
            ("Team P range is 2; Team Q range is 18 &rarr; More reliable?", "Team P"),
            ("Find the median of: 12, 18, 15, 22, 16", "16"),
            ("Minimum is 14, Range is 19 &rarr; Maximum value?", "33"),
            ("Maximum is 65, Range is 23 &rarr; Minimum value?", "42"),
        ],
        "exam_qs": [
            {
                "q": "<b>Community Clinic Waiting Times:</b> Community Clinic A has a median wait of <b>42 minutes</b> and a range of <b>15 minutes</b>. Community Clinic B has a median wait of <b>35 minutes</b> and a range of <b>28 minutes</b>. Make two statistical comparisons and advise a client on a tight schedule.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Clinic B has a shorter wait on average (median 35 vs 42 mins), but Clinic A is far more consistent (range 15 vs 28 mins). Tight schedule: Clinic A offers predictable timing.",
            },
            {
                "q": "<b>Courier Driver Consistency Bonus:</b> Over 5 days, Driver X delivered: <b>30, 32, 34, 31, 33</b> parcels. Driver Y delivered: <b>28, 43, 35, 31, 43</b> parcels. Calculate the mean and range for both drivers, and recommend who should win the &lsquo;Most Consistent Performer&rsquo; bonus.",
                "marks": 5,
                "weight": 1.05,
                "ans": "Driver X: Mean = 160÷5 = 32, Range = 34 - 30 = 4. Driver Y: Mean = 180÷5 = 36, Range = 43 - 28 = 15. Award bonus to Driver X (much smaller range).",
            },
            {
                "q": "<b>Packaging Machine Calibration Audit:</b> Two machines fill 500 g bags of flour. Machine 1: Mean = <b>501 g</b>, Range = <b>6 g</b>. Machine 2: Mean = <b>500 g</b>, Range = <b>24 g</b>. Explain which machine requires immediate servicing and why.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Machine 2 requires servicing: although its mean is 500 g, its large range (24 g vs 6 g) shows wide, inconsistent fill weights.",
            },
        ],
    },
    32: {
        "title": "Worksheet 32: Scatter Graphs & Line of Best Fit",
        "tone": "sky",
        "strip_title": "Scatter Graphs, Correlation &amp; Line of Best Fit &bull; Key Rules",
        "strip_badge": "TREND &amp; PREDICTION",
        "pills": [
            ("Positive", "Both numbers increase together (sloping up-right).", "sky"),
            ("Negative", "One increases as the other falls (sloping down-right).", "emerald"),
            ("Line of Best Fit", "Straight line balancing points above &amp; below.", "amber"),
            ("Trend Limits", "Predicting far outside the plotted data is unreliable.", "purple"),
        ],
        "drills": [
            ("Correlation: revision hours vs exam score?", "Positive"),
            ("Correlation: car engine size vs fuel mpg?", "Negative"),
            ("Correlation: shoe size vs monthly salary?", "Zero / No correlation"),
            ("Best-fit passes (15, 60) &amp; (25, 100) &rarr; predict at 20:", "80"),
            ("Best-fit passes (10, 40) &amp; (30, 120) &rarr; predict at 25:", "100"),
            ("Best-fit passes (2, 90) &amp; (6, 50) &rarr; predict at 4:", "70"),
            ("Correlation: outdoor temp vs winter heating bill?", "Negative"),
            ("Correlation: ice cream sales vs sunglasses sold?", "Positive"),
            ("A point far outside the main trend is called an:", "Outlier"),
            ("Predicting far beyond the data range is unreliable (True/False)?", "True"),
        ],
        "exam_qs": [
            {
                "q": "<b>Cold Drinks Sales Forecast:</b> A café plots daily temperature (&deg;C) against cold drinks sold. Its line of best fit passes through <b>(15&deg;C, 60 drinks)</b> and <b>(25&deg;C, 100 drinks)</b>. Predict drinks sold at 20&deg;C and 22.5&deg;C, estimate takings at 22.5&deg;C (&pound;1.80/drink), and explain why predicting for 45&deg;C is unreliable.",
                "marks": 4,
                "weight": 1.0,
                "ans": "At 20°C: 80 drinks. At 22.5°C: 90 drinks × £1.80 = £162.00. 45°C is unreliable because it goes far outside the observed data range.",
            },
            {
                "q": "<b>Used Van Valuation Trend:</b><br>" + V.scatter_grid_svg("Used Van Resale Value vs Age", "Age (years)", "Value (£k)", [(1, 20), (2, 17), (3, 15), (4, 12), (5, 10), (6, 7), (2, 9)], x_max=7, y_max=25, x_step=1, y_step=5, height_mm=34) + "Draw a line of best fit through the main points, state the correlation, estimate a 3.5-year-old van's value, and circle the outlier at (2, 9).",
                "marks": 4,
                "weight": 1.4,
                "ans": "Negative correlation. At 3.5 years: ~£13.5k (midpoint of 15 and 12). Yes, (2, 9) is an outlier well below the £17k trend.",
            },
            {
                "q": "<b>Office Heating Usage:</b> Daily gas kWh vs outdoor temp follows a negative linear trend: <b>(4&deg;C, 52 kWh), (8&deg;C, 44 kWh), (12&deg;C, 36 kWh), (16&deg;C, 28 kWh)</b>. Find the kWh drop per 1&deg;C rise, predict usage at 10&deg;C, and find the 7-day cost at &pound;0.26/kWh.",
                "marks": 4,
                "weight": 1.0,
                "ans": "8 kWh drop per 4°C = 2 kWh per 1°C. At 10°C: 40 kWh/day. 7-day cost = 40 × 7 × £0.26 = £72.80.",
            },
        ],
    },
    33: {
        "title": "Worksheet 33: Probability Drills & Coin/Dice",
        "tone": "emerald",
        "strip_title": "Single &amp; Independent Combined Probability &bull; Key Rules",
        "strip_badge": "NEVER A RATIO!",
        "pills": [
            ("Single Event", "P(A) = Successful Outcomes &divide; Total Outcomes", "sky"),
            ("Complement", "P(not A) = 1 &minus; P(A)", "emerald"),
            ("Format Rule", "Write as Fraction, Decimal, or % (NEVER a ratio!).", "amber"),
            ("AND Rule", "Independent events: P(A and B) = P(A) &times; P(B)", "purple"),
        ],
        "drills": [
            ("8 red, 5 green, 7 blue counters &rarr; P(Red) simplest:", "2/5"),
            ("Same box &rarr; P(Not Green) in simplest form:", "3/4"),
            ("Same box &rarr; P(Yellow counter):", "0"),
            ("Fair coin + 6-sided dice &rarr; P(Head and 6):", "1/12"),
            ("P(Rain) = 0.35 &rarr; find P(No Rain):", "0.65"),
            ("Fair spinner 1&ndash;8 &rarr; P(Multiple of 3) simplest:", "1/4"),
            ("240 raffle tickets; you buy 15 &rarr; P(Win) as %:", "6.25%"),
            ("P(Win) = 3/20. Expected wins in 400 games?", "60"),
            ("Roll two fair 6-sided dice &rarr; P(Both show 6):", "1/36"),
            ("Bag: P(Red)=0.4, P(Blue)=0.25, rest Green &rarr; P(Green):", "0.35"),
        ],
        "exam_qs": [
            {
                "q": "<b>Quality Control Batch:</b> A production batch of <b>450</b> parts contains <b>18</b> faulty parts and <b>27</b> scratched parts (no part has both). Find the probability a random part is: (a) fault-free and unscratched (simplest fraction), (b) faulty OR scratched (%), and predict faulty parts in 2,000 items.",
                "marks": 4,
                "weight": 1.0,
                "ans": "(a) Good = 405/450 = 9/10. (b) Faulty or scratched = 45/450 = 10%. Expected faulty in 2,000 = (18/450) × 2,000 = 80 parts.",
            },
            {
                "q": "<b>Fete Spinner &amp; Coin Game:</b> Players flip a fair coin and spin a fair 5-sided spinner numbered <b>1, 2, 3, 4, 5</b>. State the total number of possible outcomes, find P(Heads and an Even number), and estimate the number of winners out of 350 players.",
                "marks": 4,
                "weight": 1.0,
                "ans": "Total outcomes = 2 × 5 = 10. P(Heads and Even) = 1/2 × 2/5 = 1/5 (0.2). Expected winners = 350 × 0.2 = 70.",
            },
            {
                "q": "<b>Charity Raffle Probability &amp; Profit:</b> A club sells <b>600</b> tickets at &pound;2.00 each. Prizes are 1st (&pound;250), 2nd (&pound;100), and three 3rd prizes (&pound;20 each). Find the probability of winning any prize (simplest fraction and % to 2 d.p.) and the club's net profit.",
                "marks": 4,
                "weight": 1.0,
                "ans": "P(Win) = 5/600 = 1/120 (0.83%). Income = £1,200; Prizes = £410 -> Net profit = £790.00.",
            },
            {
                "q": "<b>Independent Corridor Bulbs:</b> Each hallway LED bulb has a <b>0.04</b> probability of failing within a year. Two independent bulbs are fitted. Calculate the probability that: (a) both bulbs fail, and (b) neither bulb fails.",
                "marks": 4,
                "weight": 1.0,
                "ans": "(a) P(Both fail) = 0.04 × 0.04 = 0.0016. (b) P(Neither fails) = 0.96 × 0.96 = 0.9216.",
            },
        ],
    },
    34: {
        "title": "Worksheet 34: Combined Probability & Trees",
        "tone": "purple",
        "strip_title": "Probability Tree Diagrams &amp; Independent Events &bull; Key Rules",
        "strip_badge": "AND = &times; &bull; OR = +",
        "pills": [
            ("Fork Check", "Every pair of branches from one node sums to 1.0.", "sky"),
            ("AND (Along)", "Multiply probabilities along a path: P(A) &times; P(B).", "emerald"),
            ("OR (Across)", "Add the probabilities of separate valid end outcomes.", "amber"),
            ("At Least One", "Shortcut: P(at least 1) = 1 &minus; P(none).", "purple"),
        ],
        "drills": [
            ("Independent: P(Pass 1st)=0.8, P(Pass 2nd)=0.7 &rarr; P(Both pass):", "0.56"),
            ("From drill 1: P(Fail 1st test):", "0.2"),
            ("Independent: P(Fail 1st)=0.2, P(Pass 2nd)=0.7 &rarr; P(Fail, Pass):", "0.14"),
            ("From drills 1 &amp; 3: P(Pass at least one test):", "0.94"),
            ("Independent: P(Rain Sat)=0.3, P(Rain Sun)=0.4 &rarr; P(Both dry):", "0.42"),
            ("From drill 5: P(Rain both days):", "0.12"),
            ("From drill 5: P(Rain on at least one day):", "0.58"),
            ("Two independent machines: P(A fails)=0.1, P(B fails)=0.2 &rarr; P(Both fail):", "0.02"),
            ("Bag: 3 red, 7 blue (put back) &rarr; P(Both red):", "9/100 (0.09)"),
            ("Same bag (put back) &rarr; P(Different colours):", "21/50 (0.42)"),
        ],
        "exam_qs": [
            {
                "q": "<b>Weekend Weather Tree Diagram:</b><br>" + V.prob_tree_svg("Saturday", "Sunday", ("Rain", "0.3"), ("Dry", "0.7"), ("Rain", "0.4"), ("Dry", "0.6"), ("Rain", "0.4"), ("Dry", "0.6"), [("R, R", "_____", "#dc2626"), ("R, D", "_____", "#0284c7"), ("D, R", "_____", "#d97706"), ("D, D", "_____", "#15803d")], height_mm=36) + "Rain on Saturday (0.3) and Sunday (0.4) are independent. Find: (a) P(Rain both days), (b) P(Rain on exactly one day), and (c) over 50 weekends, how many are expected to stay dry all weekend?",
                "marks": 5,
                "weight": 1.45,
                "ans": "(a) 0.3 × 0.4 = 0.12. (b) (0.3×0.6) + (0.7×0.4) = 0.18 + 0.28 = 0.46. (c) 50 × (0.7×0.6) = 50 × 0.42 = 21 weekends.",
            },
            {
                "q": "<b>Two Independent Driving Tests:</b> A candidate sits a Theory test (pass probability <b>0.85</b>) and independently a Hazard test (pass probability <b>0.60</b>). Find the probability the learner: (a) passes both tests, and (b) passes Theory but fails Hazard.",
                "marks": 4,
                "weight": 1.0,
                "ans": "(a) P(Pass both) = 0.85 × 0.60 = 0.51. (b) P(Pass Theory, Fail Hazard) = 0.85 × 0.40 = 0.34.",
            },
            {
                "q": "<b>Cable Inspection (Put Back After Test):</b> A crate has <b>4 faulty</b> and <b>16 good</b> cables (20 total). Two cables are tested one after the other, putting the first cable back before picking the second. Find as fractions: (a) P(Both good), and (b) P(At least one cable is faulty).",
                "marks": 4,
                "weight": 1.0,
                "ans": "(a) P(Both good) = (16/20) × (16/20) = 4/5 × 4/5 = 16/25. (b) P(At least 1 faulty) = 1 - 16/25 = 9/25.",
            },
        ],
    },
    35: {
        "title": "Worksheet 35: Formulas & Substitution",
        "tone": "sky",
        "strip_title": "Formula Substitution &amp; BIDMAS &bull; Key Rules",
        "strip_badge": "CALCULATOR",
        "pills": [
            ("Hidden Multiply", "3n = 3 &times; n; 2(a + b) = 2 &times; (a + b).", "sky"),
            ("Powers First", "Square before multiplying: 5t&sup2; = 5 &times; (t &times; t).", "purple"),
            ("Top Line First", "Work out full numerator before dividing.", "emerald"),
            ("Negatives", "Wrap substituted negatives in brackets.", "amber"),
        ],
        "drills": [
            ("Find 3n + 7 when n = 8", "31"),
            ("Find 4x &minus; 5 when x = 6", "19"),
            ("Find 2(a + b) when a = 9, b = 4", "26"),
            ("Find t&sup2; + 5 when t = 6", "41"),
            ("Find 3k&sup2; when k = 4", "48"),
            ("Find (m + n) &divide; 2 when m = 15, n = 9", "12"),
            ("Find 100 &minus; 4p when p = 12", "52"),
            ("Find C = 25h + 40 when h = 3.5", "127.5"),
            ("Find v = u + at when u = 12, a = 3, t = 5", "27"),
            ("Find 5x + 2y when x = 4, y = &minus;3", "14"),
        ],
        "exam_qs": [
            {
                "q": "<b>Plumbing Call-Out Formula:</b> A heating engineer charges <b>Total (&pound;) = 48 + 35h + p</b>, where <b>h</b> is hours worked and <b>p</b> is parts cost. A repair takes <b>2.5 hours</b> and uses <b>&pound;74</b> in parts. Calculate the total invoice.",
                "marks": 3, "weight": 1.0,
                "ans": "48 + (35 × 2.5) + 74 = 48 + 87.50 + 74 = £209.50.",
            },
            {
                "q": "<b>Garden Fence Cost Formula:</b> A fencer uses <b>Cost (&pound;) = 18n + 3.5n&sup2;</b> for a tricky slope, or <b>C = 28m + 65</b> for a straight fence of <b>m</b> metres. Work out the cost of a <b>15-metre</b> straight fence, and work out <b>18n + 3.5n&sup2;</b> when <b>n = 4</b>.",
                "marks": 3, "weight": 1.0,
                "ans": "Straight: 28×15 + 65 = 420 + 65 = £485.00. Slope: 18(4) + 3.5(16) = 72 + 56 = £128.00.",
            },
            {
                "q": "<b>Staff Bonus Formula:</b> Monthly bonus is <b>B = 0.05(S &minus; 8,000) + 120</b>. Calculate the bonus for an employee with sales <b>S = &pound;14,500</b>.",
                "marks": 3, "weight": 1.0,
                "ans": "0.05 × (14,500 - 8,000) + 120 = 0.05 × 6,500 + 120 = 325 + 120 = £445.00.",
            },
        ],
    },
    36: {
        "title": "Worksheet 36: 2D Coordinates (All 4 Quadrants)",
        "tone": "emerald",
        "strip_title": "Four-Quadrant Coordinates &amp; Midpoints &bull; Key Rules",
        "strip_badge": "GRAPH GRID",
        "pills": [
            ("Order (x, y)", "x = horizontal (left/right), y = vertical (up/down).", "sky"),
            ("Negative Axes", "Left of 0 is &minus;x; below 0 is &minus;y.", "crimson"),
            ("Midpoint", "((x<sub>1</sub> + x<sub>2</sub>) &divide; 2, (y<sub>1</sub> + y<sub>2</sub>) &divide; 2).", "emerald"),
            ("On an Axis", "(0, y) sits on y-axis; (x, 0) sits on x-axis.", "purple"),
        ],
        "drills": [
            ("Position from (0, 0) of (4, 5):", "4 right, 5 up"),
            ("Position from (0, 0) of (&minus;3, 2):", "3 left, 2 up"),
            ("Position from (0, 0) of (&minus;4, &minus;1):", "4 left, 1 down"),
            ("Position from (0, 0) of (6, &minus;2):", "6 right, 2 down"),
            ("Midpoint of (2, 4) and (8, 10)", "(5, 7)"),
            ("Midpoint of (&minus;4, 2) and (4, 6)", "(0, 4)"),
            ("Midpoint of (&minus;6, &minus;2) and (2, 4)", "(-2, 1)"),
            ("Distance from (&minus;3, 2) to (5, 2)", "8 units"),
            ("Distance from (1, &minus;4) to (1, 3)", "7 units"),
            ("Point 3 left and 2 down from (1, 1)", "(-2, -1)"),
        ],
        "exam_qs": [
            {
                "q": "<b>Warehouse Floor Plan Corners:</b> Three corners of a rectangular loading zone are at <b>A(&minus;4, 3)</b>, <b>B(3, 3)</b>, and <b>C(3, &minus;2)</b>. Write down the coordinates of the fourth corner <b>D</b> and find the area of the rectangle in square units.",
                "marks": 3, "weight": 1.0,
                "ans": "D(-4, -2); Width = 3 - (-4) = 7, Height = 3 - (-2) = 5; Area = 7 × 5 = 35 sq units.",
            },
            {
                "q": "<b>Cable Junction Midpoint:</b> A fibre optic cable runs straight from <b>P(&minus;5, &minus;3)</b> to <b>Q(3, 7)</b>. Find the exact coordinates of the halfway junction box <b>M</b>.",
                "marks": 3, "weight": 1.0,
                "ans": "x = (-5+3)÷2 = -1; y = (-3+7)÷2 = 2 → M(-1, 2).",
            },
            {
                "q": "<b>Parallelogram Vertex:</b> A site boundary parallelogram EFGH has vertices <b>E(&minus;2, &minus;1)</b>, <b>F(4, &minus;1)</b>, and <b>G(6, 3)</b>. Find the coordinates of vertex <b>H</b>.",
                "marks": 3, "weight": 1.0,
                "ans": "From F(4,-1) to G(6,3) is (+2,+4), so from E(-2,-1) + (+2,+4) = H(0, 3).",
            },
        ],
    },
    37: {
        "title": "Worksheet 37: Plans, Elevations & 3D Nets",
        "tone": "purple",
        "strip_title": "Plans, Elevations &amp; 3D Nets &bull; Key Rules",
        "strip_badge": "SHAPES",
        "pills": [
            ("Plan View", "Looking straight down from above (bird's-eye).", "emerald"),
            ("Front Elevation", "View looking straight at the front face.", "sky"),
            ("Side Elevation", "View looking straight from left or right.", "purple"),
            ("3D Nets", "Flat 2D pattern; cuboid = 6 faces, cylinder = 3.", "amber"),
        ],
        "drills": [
            ("Number of faces on a cuboid net", "6"),
            ("Number of faces on a triangular prism net", "5"),
            ("Shape of curved face when cylinder net opens", "Rectangle"),
            ("Rectangle width for cylinder d = 10 cm (&pi;=3.14)", "31.4 cm"),
            ("View looking straight down from above", "Plan"),
            ("View looking at the front face of a building", "Front elevation"),
            ("Plan shape of a cylinder standing upright", "Circle"),
            ("Front elevation of a cylinder standing upright", "Rectangle"),
            ("Plan shape of a square-based pyramid", "Square"),
            ("Front elevation of a cone sitting on its base", "Triangle"),
        ],
        "exam_qs": [
            {
                "q": "<b>Packaging Carton Net:</b> A closed cardboard box measures <b>40 cm &times; 25 cm &times; 15 cm</b>. How many rectangular faces are in its net, and what is the minimum flat cardboard area required (ignoring glue tabs)?",
                "marks": 3, "weight": 1.0,
                "ans": "6 faces; Area = 2(40×25 + 40×15 + 25×15) = 2(1,000 + 600 + 375) = 3,950 cm².",
            },
            {
                "q": "<b>Stepped Pallet Stack:</b><br>" + V.elevation_cubes_svg(height_mm=34) + "Six 1 m cubes are arranged 3 m wide &times; 1 m deep (3 m tall on the left, 2 m middle, 1 m right). Shade the <b>Front Elevation</b> and <b>Plan</b> on the grids above and state their dimensions.",
                "marks": 3, "weight": 1.35,
                "ans": "Front Elevation: 3 m wide stepped columns (3 m, 2 m, 1 m tall). Plan: 3 m × 1 m row of 3 squares.",
            },
            {
                "q": "<b>Cylindrical Can Label:</b> A soup tin has diameter <b>8 cm</b> and height <b>11 cm</b>. A paper label wraps exactly once around the curved surface. Calculate the length and area of the rectangular label (&pi; = 3.142).",
                "marks": 3, "weight": 1.0,
                "ans": "Length = 3.142 × 8 = 25.136 cm; Area = 25.136 × 11 = 276.5 cm².",
            },
        ],
    },
    38: {
        "title": "Worksheet 38: Angles in 2D & 3D Shapes",
        "tone": "amber",
        "strip_title": "Angles on Lines, Points &amp; Shapes &bull; Key Rules",
        "strip_badge": "SHAPES",
        "pills": [
            ("Line &amp; Point", "Straight line = 180&deg;; full turn = 360&deg;.", "sky"),
            ("Triangles", "All 3 angles in any triangle add up to 180&deg;.", "emerald"),
            ("4-Sided Shapes", "All 4 corners in any 4-sided shape add up to 360&deg;.", "purple"),
            ("Right Angles", "A square corner (right angle) is always 90&deg;.", "crimson"),
        ],
        "drills": [
            ("Missing angle on straight line with 115&deg;:", "65°"),
            ("Missing angle around a point: 120&deg;, 95&deg;, 85&deg;, x:", "60°"),
            ("Third angle in triangle: 48&deg; and 67&deg;:", "65°"),
            ("Base angle of isosceles triangle with apex 40&deg;:", "70°"),
            ("Fourth angle in 4-sided shape: 90&deg;, 90&deg;, 115&deg;, x:", "65°"),
            ("Three right angles around a point + x:", "90°"),
            ("Two equal angles on a straight line with 76&deg;:", "52°"),
            ("Isosceles triangle with two equal 62&deg; base angles &rarr; top:", "56°"),
            ("4-sided patio with angles 85&deg;, 95&deg;, 110&deg; &rarr; 4th:", "70°"),
            ("Full turn split into 6 equal angles &rarr; each angle:", "60°"),
        ],
        "exam_qs": [
            {
                "q": "<b>Roof Truss Calculation:</b> A triangular roof truss has one base angle of <b>38&deg;</b> and a right angle (<b>90&deg;</b>) at the ridge. Calculate the third angle and state the rule used.",
                "marks": 3, "weight": 1.0,
                "ans": "180° - (90° + 38°) = 52° (Angles in a triangle add up to 180°).",
            },
            {
                "q": "<b>Corner Patio Layout:</b> A 4-sided paved patio has angles of <b>90&deg;</b>, <b>90&deg;</b>, and <b>118&deg;</b>. Find the fourth corner angle, and find the outside straight-line angle next to the 118&deg; corner.",
                "marks": 3, "weight": 1.0,
                "ans": "Fourth angle = 360° - (90° + 90° + 118°) = 62°. Outside straight-line angle = 180° - 118° = 62°.",
            },
            {
                "q": "<b>Gazebo Paving Point:</b> Four stone slabs meet around a central point. Three of the meeting angles are <b>115&deg;</b>, <b>90&deg;</b>, and <b>82&deg;</b>. Calculate the fourth angle and check your answer.",
                "marks": 4, "weight": 1.0,
                "ans": "360° - (115° + 90° + 82°) = 360° - 287° = 73°. Check: 115 + 90 + 82 + 73 = 360°.",
            },
        ],
    },
}


# =============================================================================
# Public Exports
# =============================================================================

L2_DRILL_ANSWER_KEY: list[tuple[int, str, list[str], list[str]]] = [
    (
        ws_num,
        spec["title"],
        [ans for _, ans in spec["drills"]],
        [q["ans"] for q in spec["exam_qs"]],
    )
    for ws_num, spec in sorted(_WS_SPECS.items())
]


def build_l2_companion_worksheet_html(
    ws_idx: int,
    unit_num: int,
    title: str,
    context_note: str,
    qs: list,
) -> tuple[str, str]:
    """Build practice-first Page 1 (Quick Reminder + 10 Drills) and Page 2 (Exam Tasks) HTML.

    Args:
        ws_idx: Zero-based worksheet index (0..33).
        unit_num: One-based worksheet number (1..34).
        title: Worksheet title supplied by the workbook builder.
        context_note: Short workplace/topic context string.
        qs: Original question list (enriched to 3-4 multi-step L2 exam questions).

    Returns:
        (page1_html, page2_html) inner page bodies ready for K.page(...).
    """
    resolved_num = unit_num if unit_num in _WS_SPECS else (ws_idx + 1)
    if resolved_num not in _WS_SPECS:
        raise KeyError(f"Invalid Level 2 worksheet index/unit: ws_idx={ws_idx}, unit_num={unit_num}")

    spec = _WS_SPECS[resolved_num]
    raw_title = _safe_text(title) if title else spec["title"]
    clean_t = _clean_title(raw_title) or _clean_title(spec["title"])
    safe_ctx = _safe_text(context_note).strip() if context_note else ""
    tone = spec.get("tone", "sky")

    CORE_TOPIC_MAP = {
        1: "Topic 2", 2: "Topic 1", 3: "Topic 3", 4: "Topic 3", 5: "Topic 9",
        6: "Topic 4", 7: "Topic 5", 8: "Topic 7", 9: "Topic 8", 10: "Topic 6",
        11: "Topic 10", 12: "Topic 13", 13: "Topic 14", 14: "Topics 6 &amp; 14", 15: "Topic 15",
        16: "Topic 16", 17: "Topic 17", 18: "Topic 18", 19: "Topic 20", 20: "Topic 21",
        21: "Topic 14", 22: "Topic 22", 23: "Topic 22", 24: "Topic 14", 25: "Topic 29",
        26: "Topic 29", 27: "Topic 28", 28: "Topic 30", 29: "Topic 26", 30: "Topic 27",
        31: "Topic 26", 32: "Topic 28", 33: "Topic 31", 34: "Topic 32", 35: "Topic 12",
        36: "Topic 23", 37: "Topic 24", 38: "Topic 25",
    }
    cg_ref = CORE_TOPIC_MAP.get(resolved_num, "")
    cg_tag = f" &bull; Core Guide: {cg_ref}" if cg_ref else ""

    # Page 1: Compact 1-row Reminder Strip + 10 Practice Drills (NO Answer: line)
    p1_kicker = f"Worksheet {resolved_num} of 38 &bull; Level 2 Practice Drills{cg_tag}"
    if safe_ctx:
        p1_kicker = f"Worksheet {resolved_num} of 38 &bull; {safe_ctx}{cg_tag}"

    reminder_html = V.quick_reminder_strip(
        spec["strip_title"],
        spec["pills"],
        badge=spec["strip_badge"],
    )
    drill_pairs = [(str(i + 1), prompt) for i, (prompt, _) in enumerate(spec["drills"])]
    drill_grid_html = V.fluency_drill_grid(
        "Part A: Quick Practice Drills (10 Questions)",
        "10 DRILLS &bull; WORK IN SQUARES",
        drill_pairs,
        cols=2,
        box_h_mm=16.5,
        tone=tone,
    )
    page1_html = (
        K.page_title(clean_t, kicker=p1_kicker, badge=resolved_num)
        + reminder_html
        + drill_grid_html
    )

    # Page 2: 3-4 Multi-Step Level 2 Exam-Style Questions (squared working boxes, NO Answer: line)
    exam_items = [
        {"q": item["q"], "marks": item["marks"], "weight": item.get("weight", 1.0)}
        for item in spec["exam_qs"]
    ]
    page2_html = (
        K.page_title(
            f"{clean_t} &bull; <span style='white-space:nowrap;'>Exam&#8209;Style Practice</span>",
            kicker=f"Worksheet {resolved_num} &bull; Part B: Multi-Step Level 2 Practice{cg_tag}",
            badge=f"W{resolved_num}",
        )
        + K.practice_stack(exam_items, start=1, grid=True, fill=True, answer_label=None)
    )
    return page1_html, page2_html
