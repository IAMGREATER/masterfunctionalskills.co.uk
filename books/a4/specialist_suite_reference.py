"""
specialist_suite_reference.py
=============================================================================
Reference data, worked solutions, mark schemes, formulas, glossaries, and
indices for the 4 Master Functional Skills Specialist Publications:
  1. Mock Pack Maths Level 2
  2. Mock Pack English Level 2
  3. Digital Skills Handbook
  4. BKSB & OneAdvanced Gap-Fixing Workbook

Zero generic filler. Condensed reference typography compatible with K.ref_pages().
=============================================================================
"""

# =============================================================================
# 1. MATHS LEVEL 2 MOCK PACK REFERENCE DATA
# =============================================================================

MATHS_L2_FORMULAS = r"""<div style='font-size:10pt; line-height:1.4;'>
<p><b>Perimeter, Area &amp; Circumference:</b><br>
&bull; Area of rectangle = Length × Width &emsp; Perimeter = 2 × (Length + Width)<br>
&bull; Area of triangle = (Base × Height) ÷ 2<br>
&bull; Area of parallelogram = Base × Height &emsp; Area of trapezium = ((Top + Bottom) ÷ 2) × Height<br>
&bull; Circle Circumference = 3.142 × Diameter &emsp; Circle Area = 3.142 × Radius² (Use π = 3.142 or 3.14)</p>

<p><b>3D Solids, Volume &amp; Surface Area:</b><br>
&bull; Volume of cuboid = Length × Width × Height &emsp; Surface Area = 2 × (LW + LH + WH)<br>
&bull; Volume of prism = Cross-sectional Area × Length<br>
&bull; Volume of cylinder = 3.142 × Radius² × Height &emsp; Curved Surface Area = 2 × 3.142 × Radius × Height</p>

<p><b>Compound Measures &amp; Rates:</b><br>
&bull; Speed = Distance ÷ Time &emsp; Distance = Speed × Time &emsp; Time = Distance ÷ Speed<br>
&bull; Density = Mass ÷ Volume &emsp; Mass = Density × Volume<br>
&bull; Percentage Change = (Actual Change ÷ Original Value) × 100%<br>
&bull; Reverse Percentage: Original = New Value ÷ Decimal Multiplier</p>

<p><b>Statistics &amp; Conversions:</b><br>
&bull; Estimated Mean = Total of (Midpoint × Frequency) ÷ Total Frequency<br>
&bull; 1 m³ = 1,000 litres &emsp; 1 gallon ≈ 4.55 litres &emsp; 1 mile ≈ 1.6 km &emsp; 5 miles ≈ 8 km</p>
</div>"""

MATHS_L2_GLOSSARY = [
    ("Compound Interest", "Interest computed on the initial principal and on all previous accumulated interest."),
    ("Critical Path", "The sequence of project stages which determine the minimum time needed for an operation."),
    ("Decimal Multiplier", "A single factor used to calculate percentage increase (e.g. 1.15 for +15%) or decrease (0.85 for -15%)."),
    ("Density", "Mass per unit volume (e.g. grams per cubic centimetre or kilograms per cubic metre)."),
    ("Estimated Mean", "An estimate of the arithmetic average for grouped continuous data using class interval midpoints."),
    ("Line of Best Fit", "A straight trend line drawn on a scatter diagram representing the balance of points."),
    ("Margin of Error", "The allowable deviation or tolerance in practical measurements or financial forecasts."),
    ("Process Mark [P]", "A mark awarded by Pearson examiners for adopting an appropriate mathematical problem-solving method."),
    ("Range", "The difference between the highest and lowest values in a numerical data set, representing spread."),
    ("Reverse Percentage", "The mathematical technique to recover an original quantity before a percentage tax, markup, or discount was applied."),
    ("Scale Factor", "The ratio of linear dimensions on a technical plan or map to the true real-world dimensions (e.g. 1:50)."),
    ("Surface Area", "The total exterior area of all faces of a 3D solid, measured in square units (e.g. m² or cm²)."),
    ("Tolerance", "The permissible limit of variation in a physical dimension or specification (e.g. 250 mm ± 2 mm)."),
    ("Trapezium", "A quadrilateral with one pair of parallel sides; Area = ½(a + b) × perpendicular height.")
]

MATHS_L2_INDEX = [
    ("A", [("Area of circle, trapezium & cylinder", "3, 11, 27"), ("Average speed & distance", "4, 15, 31")]),
    ("B", [("Best buy & supplier analysis", "14, 22, 30"), ("Budgeting & payroll wage costs", "10, 18, 26")]),
    ("C", [("Compound interest & depreciation", "4, 18"), ("Conversion of units (metric/imperial)", "4, 21, 37"), ("Cylinder volume & capacity", "3, 18, 50")]),
    ("D", [("Decimals & long multiplication", "7, 23, 39"), ("Density, mass & volume", "4, 29, 69")]),
    ("E", [("Estimated mean (grouped data)", "4, 11, 27"), ("Exam strategy & process marks", "5")]),
    ("F", [("Fractions: mixed numbers & operations", "8, 16, 24"), ("Freight & transport logistics", "15, 22")]),
    ("G", [("Geometry & 3D mensuration", "3, 13, 29"), ("Grade boundaries & scaling", "83")]),
    ("I", [("Inverse calculation checks", "5, 8, 16"), ("Invoices & commercial purchasing", "7, 15, 23")]),
    ("M", [("Mark schemes for Mocks 1-8", "77-81"), ("Mean, median, mode & range", "4, 11, 27")]),
    ("P", [("Percentage increase, decrease & reverse", "8, 12, 24"), ("Probability of independent events", "4, 13, 29"), ("Prisms & composite area", "3, 29, 45")]),
    ("R", [("Radius, diameter & circumference", "3, 9, 16"), ("Ratio sharing in practical contexts", "9, 17, 25")]),
    ("S", [("Scatter diagrams & correlation", "75"), ("Speed, distance & arrival times", "4, 19, 35"), ("Surface area of cuboids & cylinders", "3, 21, 53")]),
    ("T", [("Tolerance & engineering limits", "55"), ("Trapezium & triangular prism capacity", "3, 13, 29")])
]

MATHS_L2_MOCK_SOLUTIONS = {
    1: [
        ("Mock 1 &bull; Section A (Non-Calculator &bull; 16 Marks)",
         "<b>Q1. Commercial Invoice [3m]:</b> 14 runners at £18.50 = £259.00; 6 lecterns at £75.00 = £450.00. Subtotal = £709.00. 5% rebate = £35.45. Net payable = 709.00 - 35.45 = <b>£673.55</b> [M1, M1, A1].<br>"
         "<b>Q2. L-Shape Perimeter &amp; Skirting [3m]:</b> Perimeter = 18 + 12 + 8 + 5 + 10 + 7 = 60 m. Cost = 60 × £4.20 = <b>£252.00</b> [P1, M1, A1].<br>"
         "<b>Q3. Mixed Fractions [2m]:</b> 2 1/4 + 1 2/3 - 5/6 = 9/4 + 5/3 - 5/6 = (27 + 20 - 10)/12 = 37/12 = <b>3 1/12</b> [M1 for LCD 12, A1 for 3 1/12].<br>"
         "<b>Q4. Reverse Discount [3m]:</b> £408.00 = 85% (0.85). Original fee = 408 ÷ 0.85 = <b>£480.00</b>. Check: 480 × 0.85 = £408.00 [P1, A1, B1].<br>"
         "<b>Q5. Banquet Recipe Scaling [3m]:</b> Scale factor = 45 ÷ 12 = 3.75. Rice = 450 × 3.75 = 1,687.5 g = <b>1.6875 kg</b>. Truffle oil = 60 × 3.75 = <b>225 ml</b> [M1, A1, A1].<br>"
         "<b>Q6. Semicircular Patio Area [2m]:</b> r = 3.5 m. Area = ½ × 3.14 × 3.5² = 0.5 × 3.14 × 12.25 = <b>19.2325 m² (or 19.23 m²)</b> [M1, A1]."),
        ("Mock 1 &bull; Section B (Calculator Permitted &bull; Part 1)",
         "<b>Q7. Staffing Payroll [5m]:</b> Stewards = 12 × 8.5 × £11.44 = £1,166.88. Managers = 2 × 9.0 × £16.50 = £297.00. Total = <b>£1,463.88</b> [P1, M1, P1, M1, A1].<br>"
         "<b>Q8. Water Cistern Capacity [5m]:</b> Volume = 3.2 × 2.4 × 1.8 = 13.824 m³. 85% full = 13.824 × 0.85 = 11.7504 m³. Litres = 11.7504 × 1,000 = <b>11,750.4 litres</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q9. Generator Fuel Logistics [5m]:</b> Total litres = 4.2 × 72 = 302.4 L. Expenditure = 302.4 × £1.42 = <b>£429.41</b> (£429.408) [P1, M1, M1, A1, B1].<br>"
         "<b>Q10. Grouped Mean Ratings [5m]:</b> Midpoints: 1.5×4=6; 3.5×12=42; 5.5×16=88; 7.5×8=60. Σfx = 196, N = 40. Mean = 196 ÷ 40 = <b>4.9 stars</b> [P1, M1, M1, M1, A1]."),
        ("Mock 1 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
         "<b>Q11. Architectural Scale Plan [6m]:</b> Real dims = 14.5 × 2 = 29 m and 9.0 × 2 = 18 m. Area = 29 × 18 = 522 m². Cost = 522 × £26 = <b>£13,572.00</b> [P1, M1, M1, M1, M1, A1].<br>"
         "<b>Q12. Commercial Margin [5m]:</b> Profit = 24,000 - 16,500 = £7,500. Margin = (7,500 ÷ 24,000) × 100 = 31.25% → <b>31.3%</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q13. Quality Audit Probability [5m]:</b> P(no fault A) = 24/25 = 0.96; P(no fault B) = 39/40 = 0.975. Both OK = 0.96 × 0.975 = <b>0.936 (93.6%)</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q14. Stage Apron Trapezium Area [6m]:</b> Area = ½(8.4 + 5.6) × 3.2 = 7.0 × 3.2 = 22.4 m². Cost = 22.4 × £22.50 = <b>£504.00</b> [P1, M1, M1, M1, M1, A1].<br>"
         "<b>Q15. Supplier Evaluation [6m]:</b> Supplier A = (120 × £45 × 0.85) + £65 = £4,590 + £65 = £4,655.00. Supplier B = (120 ÷ 5 × 4) × £45 = 96 × £45 = £4,320.00. <b>Supplier B is cheaper by £335.00</b> [P1, M1, P1, M1, A1, B1].")
    ],
    2: [
        ("Mock 2 &bull; Section A (Non-Calculator &bull; 16 Marks)",
         "<b>Q1. Haulage Delivery Charges [3m]:</b> 16 × £12.50 = £200.00. Total = £200.00 + £34.80 = <b>£234.80</b> [P1, M1, A1].<br>"
         "<b>Q2. Square Compound Fencing [3m]:</b> Perimeter = 4 × 22.5 = 90 m. Cost = 90 × £18.00 = <b>£1,620.00</b> [M1, M1, A1].<br>"
         "<b>Q3. Freight Pallet Weight [2m]:</b> 3 1/2 + 1 5/8 + 3/4 = 28/8 + 13/8 + 6/8 = 47/8 = <b>5 7/8 tonnes</b> [M1, A1].<br>"
         "<b>Q4. Reverse VAT [3m]:</b> £288.00 = 120% (1.20). Pre-VAT = 288 ÷ 1.20 = <b>£240.00</b>. Check: 240 × 1.20 = £288.00 [P1, A1, B1].<br>"
         "<b>Q5. Bio-Additive Ratio [3m]:</b> Total parts = 15 + 1 = 16. Bio-additive = 480 ÷ 16 = <b>30 litres</b> [M1, M1, A1].<br>"
         "<b>Q6. Turning Circle Circumference [2m]:</b> C = 2 × 3.14 × 6.0 = <b>37.68 m</b> [M1, A1]."),
        ("Mock 2 &bull; Section B (Calculator Permitted &bull; Part 1)",
         "<b>Q7. Driver Shift Payroll [5m]:</b> Weekday = 38 × £13.20 = £501.60. Overtime = 6 × £19.80 = £118.80. Total = <b>£620.40</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q8. Cylindrical Tanker Capacity [5m]:</b> V = 3.142 × 1.2² × 6.5 = 29.409 m³. 75% full = 29.409 × 0.75 = 22.057 m³ = <b>22,056.8 litres</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q9. Delivery Schedule Arrival [5m]:</b> Time = 145 ÷ 52 = 2.7885 hrs = 2 hrs 47 mins. 08:35 + 2h 47m = <b>11:22</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q10. Courier Stop Times [5m]:</b> Midpoints: 3×12=36; 8×22=176; 13×11=143; 18×5=90. Σfx = 445, N = 50. Mean = 445 ÷ 50 = <b>8.9 mins</b> [P1, M1, M1, M1, A1]."),
        ("Mock 2 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
         "<b>Q11. Depot Parking Grid [6m]:</b> Real dims = 18.0 × 5 = 90 m and 11.0 × 5 = 55 m. Area = 90 × 55 = 4,950 m². Cost = 4,950 × £3.50 = <b>£17,325.00</b> [P1, M1, M1, M1, M1, A1].<br>"
         "<b>Q12. Haulage Profit Margin [5m]:</b> Profit = 52,000 - 39,500 = £12,500. Margin = (12,500 ÷ 52,000) × 100 = <b>24.0%</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q13. Delayed Delivery Probability [5m]:</b> P(delay N) = 0.08; P(delay S) = 0.12. Both delayed = 0.08 × 0.12 = <b>0.0096 (0.96%)</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q14. Export Crate Surface Area [6m]:</b> SA = 2(2.4×1.5 + 2.4×1.2 + 1.5×1.2) = 2(3.60 + 2.88 + 1.80) = 16.56 m². Tins = 16.56 ÷ 8 = 2.07 → 3 tins. Cost = 3 × £14.50 = <b>£43.50</b> [P1, M1, M1, M1, M1, A1].<br>"
         "<b>Q15. Vehicle Lease Comparison [6m]:</b> Alpha = 5 × (£2,500 + 36 × £340) = 5 × £14,740 = £73,700. Beta = 5 × (36 × £415 - 3 × £500) = 5 × £13,440 = £67,200. <b>Option Beta is cheaper by £6,500</b> [P1, M1, P1, M1, A1, B1].")
    ],
    3: [
        ("Mock 3 &bull; Section A (Non-Calculator &bull; 16 Marks)",
         "<b>Q1. Materials Invoice [3m]:</b> 45 &times; &pound;8.40 = &pound;378.00; 8 &times; &pound;14.50 = &pound;116.00. Total = 378 + 116 + 35 = <b>&pound;529.00</b> [M1, M1, A1].<br>"
         "<b>Q2. Plot Hoarding [3m]:</b> Perimeter = 24 + 16 + 10 + 6 + 14 + 10 = 80 m. Cost = 80 &times; &pound;15.50 = <b>&pound;1,240.00</b> [P1, M1, A1].<br>"
         "<b>Q3. Mixed Numbers [2m]:</b> 3<sup>1</sup>/<sub>3</sub> &minus; 1<sup>3</sup>/<sub>4</sub> = <sup>10</sup>/<sub>3</sub> &minus; <sup>7</sup>/<sub>4</sub> = <sup>(40 &minus; 21)</sup>/<sub>12</sub> = <sup>19</sup>/<sub>12</sub> = <b>1<sup>7</sup>/<sub>12</sub></b> [M1, A1].<br>"
         "<b>Q4. Reverse Discount [3m]:</b> &pound;540.00 = 75% (0.75). Original = 540 &divide; 0.75 = <b>&pound;720.00</b>. Check: 720 &times; 0.75 = &pound;540.00 [P1, A1, B1].<br>"
         "<b>Q5. Concrete Mortar Ratio [3m]:</b> Total parts = 1 + 2 + 4 = 7. 1 part = 840 &divide; 7 = 120 kg. Sand = 2 &times; 120 = <b>240 kg</b> [M1, M1, A1].<br>"
         "<b>Q6. Manhole Cover Area [2m]:</b> r = 0.40 m. Area = 3.14 &times; 0.40&sup2; = 3.14 &times; 0.16 = <b>0.5024 m&sup2; (0.50 m&sup2;)</b> [M1, A1]."),
        ("Mock 3 &bull; Section B (Calculator Permitted &bull; Part 1)",
         "<b>Q7. Crew Payroll [5m]:</b> Masons = 8 &times; 40 &times; &pound;22.50 = &pound;7,200.00; Apprentices = 4 &times; 40 &times; &pound;12.80 = &pound;2,048.00. Total = <b>&pound;9,248.00</b> [P1, M1, P1, M1, A1].<br>"
         "<b>Q8. Concrete Slab Volume [5m]:</b> V = 16.5 &times; 8.4 &times; 0.45 = 62.37 m&sup3;. Cost = 62.37 &times; &pound;115 = <b>&pound;7,172.55</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q9. Soil Core Mean Depth [5m]:</b> Midpoints: 1.45(&times;8)=11.6; 2.45(&times;15)=36.75; 3.45(&times;12)=41.4; 4.45(&times;5)=22.25. &Sigma;fx = 112.0, N = 40. Mean = <b>2.8 m</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q10. Scale Oak Flooring [5m]:</b> 1:100 &rarr; 8.5 m &times; 6.2 m = 52.7 m&sup2;. Cost = 52.7 &times; &pound;38.00 = <b>&pound;2,002.60</b> [P1, M1, M1, A1, B1]."),
        ("Mock 3 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
         "<b>Q11. Waste Skip Logistics [6m]:</b> 54 &divide; 6.1 = 8.85 &rarr; round up to <b>9 skips</b>. Cost = 9 &times; &pound;240 = <b>&pound;2,160.00</b> [P1, M1, M1, A1, B1, B1].<br>"
         "<b>Q12. Tender Profit Margin [5m]:</b> Profit = 85,000 &minus; 66,300 = &pound;18,700. Margin = (18,700 &divide; 85,000) &times; 100 = <b>22.0%</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q13. Inspection Failure Probability [5m]:</b> P(pass both) = 0.95 &times; 0.90 = 0.855. P(fail at least one) = 1 &minus; 0.855 = <b>0.145 (14.5%)</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q14. Loft Roof Prism Volume [6m]:</b> Base triangle = &frac12; &times; 8.0 &times; 2.5 = 10 m&sup2;. V = 10 &times; 14.0 = <b>140 m&sup3;</b>. Air mass = 140 &times; 1.225 = <b>171.5 kg</b> [P1, M1, M1, M1, A1, B1].<br>"
         "<b>Q15. Scaffolding Comparison [6m]:</b> Contractor 1 = 3,200 + (12 &times; 480) = &pound;8,960. Contractor 2 = 1,800 + (12 &times; 620 &times; 0.90) = &pound;8,496. <b>Contractor 2 saves &pound;464.00</b> [P1, M1, P1, M1, A1, B1].")
    ],
    4: [
        ("Mock 4 &bull; Section A (Non-Calculator &bull; 16 Marks)",
         "<b>Q1. Clinical Order [3m]:</b> 25 &times; &pound;16.40 = &pound;410.00; 18 &times; &pound;8.50 = &pound;153.00. Total = <b>&pound;563.00</b> [M1, M1, A1].<br>"
         "<b>Q2. Guard Rails Perimeter [3m]:</b> P = 2(14.5 + 8.5) = 46 m. Cost = 46 &times; &pound;12.00 = <b>&pound;552.00</b> [P1, M1, A1].<br>"
         "<b>Q3. Elixir Bottles [2m]:</b> 4<sup>1</sup>/<sub>2</sub> &divide; <sup>3</sup>/<sub>8</sub> = <sup>9</sup>/<sub>2</sub> &times; <sup>8</sup>/<sub>3</sub> = <sup>72</sup>/<sub>6</sub> = <b>12 full bottles</b> [M1, A1].<br>"
         "<b>Q4. Reverse Discount [3m]:</b> &pound;720.00 = 80% (0.80). Original = 720 &divide; 0.80 = <b>&pound;900.00</b>. Check: 900 &times; 0.80 = &pound;720.00 [P1, A1, B1].<br>"
         "<b>Q5. Saline Ratio [3m]:</b> Total parts = 1 + 9 = 10. Sterilising fluid = 45 &divide; 10 = <b>4.5 litres</b> [M1, M1, A1].<br>"
         "<b>Q6. Surgical Light Area [2m]:</b> r = 2.4 &divide; 2 = 1.2 m. Area = 3.14 &times; 1.2&sup2; = 3.14 &times; 1.44 = <b>4.5216 m&sup2; (4.52 m&sup2;)</b> [M1, A1]."),
        ("Mock 4 &bull; Section B (Calculator Permitted &bull; Part 1)",
         "<b>Q7. Ward Staffing [5m]:</b> Nurses = 6 &times; 11.5 &times; &pound;18.40 = &pound;1,269.60; HCAs = 4 &times; 11.5 &times; &pound;12.20 = &pound;561.20. Total = <b>&pound;1,830.80</b> [P1, M1, P1, M1, A1].<br>"
         "<b>Q8. Oxygen Cylinder Capacity [5m]:</b> V = 3.142 &times; 0.25&sup2; &times; 1.6 = 0.3142 m&sup3; = <b>314.2 litres</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q9. Triage Wait Mean [5m]:</b> Midpoints 14.5, 44.5, 74.5, 104.5. &Sigma;fx = 2,375, N = 50. Mean = <b>47.5 mins</b> (accept 48.0 mins with 15/45/75/105) [P1, M1, M1, M1, A1].<br>"
         "<b>Q10. Dispensary Scale Plan [5m]:</b> 1:50 &rarr; 8 m &times; 6 m = 48 m&sup2;. Flooring cost = 48 &times; &pound;42.00 = <b>&pound;2,016.00</b> [P1, M1, M1, A1, B1]."),
        ("Mock 4 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
         "<b>Q11. Vaccine Wastage [6m]:</b> Expired = 1,200 &minus; 1,092 = 108 doses. Wastage = (108 &divide; 1,200) &times; 100 = <b>9.0%</b> [P1, M1, M1, M1, A1, B1].<br>"
         "<b>Q12. Screening Probability [5m]:</b> Positive total = 30 + 20 = 50 out of 200. P(positive) = <sup>50</sup>/<sub>200</sub> = <b>0.25 (<sup>1</sup>/<sub>4</sub> or 25%)</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q13. Ambulance Transit [5m]:</b> Time = 24 &divide; 36 = <sup>2</sup>/<sub>3</sub> hr = 40 mins. Arrival = 14:22 + 40m = <b>15:02</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q14. Semicircle Garden Edging [6m]:</b> Curved arc = &frac12; &times; 3.14 &times; 12 = 18.84 m. Full perimeter = 18.84 + 12 = 30.84 m &rarr; 31 m. Cost = 31 &times; &pound;16.50 = <b>&pound;511.50</b> [P1, M1, M1, M1, A1, B1].<br>"
         "<b>Q15. PPE Comparison [6m]:</b> Supplier A = (500 &times; &pound;28 &times; 0.88) + &pound;150 = &pound;12,470. Supplier B = (500 &divide; 5 &times; 4) &times; &pound;30 = &pound;12,000. <b>Supplier B saves &pound;470.00</b> [P1, M1, P1, M1, A1, B1].")
    ],
    5: [
        ("Mock 5 &bull; Section A (Non-Calculator &bull; 16 Marks)",
         "<b>Q1. Hotel Beverage Order [3m]:</b> 35 &times; &pound;14.80 = &pound;518.00; 12 &times; &pound;95.00 = &pound;1,140.00. Total = <b>&pound;1,658.00</b> [M1, M1, A1].<br>"
         "<b>Q2. Ballroom Trim [3m]:</b> P = 2(15.0 + 9.5) = 49 m. Cost = 49 &times; &pound;6.50 = <b>&pound;318.50</b> [P1, M1, A1].<br>"
         "<b>Q3. Mixed Multiplication [2m]:</b> 2<sup>2</sup>/<sub>5</sub> &times; 1<sup>1</sup>/<sub>4</sub> = <sup>12</sup>/<sub>5</sub> &times; <sup>5</sup>/<sub>4</sub> = <sup>60</sup>/<sub>20</sub> = <b>3</b> [M1, A1].<br>"
         "<b>Q4. Reverse Package Discount [3m]:</b> &pound;3,400 = 85% (0.85). Original = 3,400 &divide; 0.85 = <b>&pound;4,000.00</b>. Check: 4,000 &times; 0.85 = &pound;3,400 [P1, A1, B1].<br>"
         "<b>Q5. Cocktail Punch Ratio [3m]:</b> Total parts = 4 + 2 + 1 = 7. Fruit juice = (35 &divide; 7) &times; 4 = <b>20 litres</b> [M1, M1, A1].<br>"
         "<b>Q6. Dining Tabletop Area [2m]:</b> r = 0.9 m. Area = 3.14 &times; 0.9&sup2; = 3.14 &times; 0.81 = <b>2.5434 m&sup2; (2.54 m&sup2;)</b> [M1, A1]."),
        ("Mock 5 &bull; Section B (Calculator Permitted &bull; Part 1)",
         "<b>Q7. Restaurant Payroll [5m]:</b> Waitstaff = 8 &times; 6.5 &times; &pound;11.44 = &pound;594.88; Supervisors = 2 &times; 7.0 &times; &pound;15.50 = &pound;217.00. Total = <b>&pound;811.88</b> [P1, M1, P1, M1, A1].<br>"
         "<b>Q8. Fountain Volume [5m]:</b> V = 3.142 &times; 2.0&sup2; &times; 0.85 = 10.6828 m&sup3; = <b>10,682.8 litres</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q9. Guest Satisfaction Mean [5m]:</b> Midpoints 2, 5, 7.5, 9.5. &Sigma;fx = 12 + 90 + 180 + 114 = 396, N = 60. Mean = <b>6.6 points</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q10. Marquee Scale Turf [5m]:</b> 1:250 &rarr; 30 m &times; 20 m = 600 m&sup2;. Turf cost = 600 &times; &pound;18.50 = <b>&pound;11,100.00</b> [P1, M1, M1, A1, B1]."),
        ("Mock 5 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
         "<b>Q11. Food Cost Percentage [6m]:</b> (&pound;18.20 &divide; &pound;65.00) &times; 100 = <b>28.0%</b> [P1, M1, M1, M1, A1, B1].<br>"
         "<b>Q12. Neither Cancelled Probability [5m]:</b> P(not cancelled) = 1 &minus; 0.08 = 0.92. Both active = 0.92 &times; 0.92 = <b>0.8464 (84.64%)</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q13. Coach Transfer Arrival [5m]:</b> Time = 68 &divide; 40 = 1.7 hrs = 1 hr 42 mins. Arrival = 17:15 + 1h 42m = <b>18:57</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q14. L-Shaped Terrace Decking [6m]:</b> Area = (12 &times; 5) + (4 &times; 3.5) = 74 m&sup2;. +10% wastage = 81.4 m&sup2;. Cost = 81.4 &times; &pound;42.00 = <b>&pound;3,418.80</b> [P1, M1, M1, M1, A1, B1].<br>"
         "<b>Q15. Laundry Contract [6m]:</b> Contractor A = 800 &times; 52 &times; 0.95 &times; 0.95 = &pound;37,544.00. Contractor B = (800 &times; 52 &times; 0.85) + (52 &times; 65) = &pound;38,740.00. <b>Contractor A saves &pound;1,196.00</b> [P1, M1, P1, M1, A1, B1].")
    ],
    6: [
        ("Mock 6 &bull; Section A (Non-Calculator &bull; 16 Marks)",
         "<b>Q1. Solar Invoice [3m]:</b> 16 &times; &pound;85.00 = &pound;1,360.00; 4 &times; &pound;65.00 = &pound;260.00. Total = <b>&pound;1,620.00</b> [M1, M1, A1].<br>"
         "<b>Q2. Array Mesh Skirting [3m]:</b> P = 2(18.5 + 6.0) = 49 m. Cost = 49 &times; &pound;8.40 = <b>&pound;411.60</b> [P1, M1, A1].<br>"
         "<b>Q3. Mixed Division [2m]:</b> 5<sup>1</sup>/<sub>2</sub> &divide; 1<sup>3</sup>/<sub>8</sub> = <sup>11</sup>/<sub>2</sub> &divide; <sup>11</sup>/<sub>8</sub> = <sup>11</sup>/<sub>2</sub> &times; <sup>8</sup>/<sub>11</sub> = <b>4</b> [M1, A1].<br>"
         "<b>Q4. Reverse Eco-Grant [3m]:</b> &pound;4,250 = 85% (0.85). Original = 4,250 &divide; 0.85 = <b>&pound;5,000.00</b>. Check: 5,000 &times; 0.85 = &pound;4,250 [P1, A1, B1].<br>"
         "<b>Q5. Glycol Mix Ratio [3m]:</b> Total parts = 2 + 5 = 7. Glycol = (35 &divide; 7) &times; 2 = <b>10 litres</b> [M1, M1, A1].<br>"
         "<b>Q6. Wind Rotor Swept Area [2m]:</b> r = 2.0 m. Area = 3.14 &times; 2.0&sup2; = <b>12.56 m&sup2;</b> [M1, A1]."),
        ("Mock 6 &bull; Section B (Calculator Permitted &bull; Part 1)",
         "<b>Q7. Solar Crew Payroll [5m]:</b> Techs = 4 &times; 7.5 &times; &pound;26.00 = &pound;780.00; Apprentices = 2 &times; 7.5 &times; &pound;18.00 = &pound;270.00. Total = <b>&pound;1,050.00</b> [P1, M1, P1, M1, A1].<br>"
         "<b>Q8. Thermal Buffer Tank [5m]:</b> V = 3.142 &times; 0.60&sup2; &times; 1.75 = 1.9795 m&sup3; = <b>1,979.5 litres</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q9. Daily Solar Generation Mean [5m]:</b> Midpoints 12, 17, 22, 27. &Sigma;fx = 120 + 306 + 308 + 216 = 950, N = 50. Mean = <b>19.0 kWh</b> [P1, M1, M1, M1, A1].<br>"
         "<b>Q10. Rooftop Solar Capacity [5m]:</b> 1:100 &rarr; 12.4 m &times; 7.5 m = 93 m&sup2;. Output = 93 &times; 200 W = 18,600 W = <b>18.6 kW</b> [P1, M1, M1, A1, B1]."),
        ("Mock 6 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
         "<b>Q11. Energy Bill Reduction [6m]:</b> Annual saving = 2,400 &minus; 840 = &pound;1,560. % reduction = (1,560 &divide; 2,400) &times; 100 = <b>65%</b> [P1, M1, M1, M1, A1, B1].<br>"
         "<b>Q12. Inverter Failure Probability [5m]:</b> P(neither fails) = 0.96 &times; 0.96 = 0.9216. P(at least one fails) = 1 &minus; 0.9216 = <b>0.0784 (7.84%)</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q13. EV Fleet Range &amp; Time [5m]:</b> Time = 144 &divide; 48 = <b>3 hours</b>. Energy used = 144 &divide; 3.2 = 45 kWh. Remaining = 65 &minus; 45 = <b>20 kWh</b> [P1, M1, M1, A1, B1].<br>"
         "<b>Q14. Cylinder Tank Insulation [6m]:</b> Curved SA = &pi; &times; d &times; h = 3.142 &times; 1.6 &times; 2.5 = <b>12.568 m&sup2;</b>. Cost = 12.568 &times; &pound;18.00 = <b>&pound;226.22</b> [P1, M1, M1, M1, A1, B1].<br>"
         "<b>Q15. Battery Payback Comparison [6m]:</b> Alpha = 8,500 &divide; 1,250 = 6.8 years. Beta = (9,800 &minus; 400) &divide; 1,600 = 5.875 years. Diff = 0.925 yrs = <b>System Beta faster by 11.1 months</b> [P1, M1, P1, M1, A1, B1].")
    ]
}


# =============================================================================
# 2. ENGLISH LEVEL 2 MOCK PACK REFERENCE DATA
# =============================================================================

ENGLISH_L2_GLOSSARY = [
    ("Alliteration", "Repetition of identical initial consonant sounds in consecutive words to create rhythm or emphasis."),
    ("Bias", "A one-sided inclination or perspective that prevents impartial consideration of an issue."),
    ("Call to Action", "A concluding directive urging the reader to take immediate, specific action."),
    ("Colloquial Language", "Informal conversational expressions used to establish familiarity with the reader."),
    ("Emotive Language", "Deliberate word choices designed to evoke strong feelings (sympathy, indignation, urgency) in the reader."),
    ("Hyperbole", "Intentional exaggeration used for rhetorical effect, emphasis, or humour."),
    ("Imperative Verb", "A command verb instructing the reader what to do (e.g. 'Register', 'Inspect', 'Submit')."),
    ("Juxtaposition", "Placing contrasting ideas, images, or arguments side by side to highlight differences."),
    ("Organisational Features", "Visual and structural tools including subheadings, bullet points, callout boxes, and bold text."),
    ("Passive Voice", "Grammatical construction where the object of an action becomes the subject, establishing an objective formal tone."),
    ("Rhetorical Question", "A question posed for persuasive effect where no verbal response is expected from the audience."),
    ("Rule of Three (Tricolon)", "Grouping three words, phrases, or arguments together to make them memorable and impactful."),
    ("Statistics & Evidence", "Factual data, numerical percentages, and survey findings cited to bolster credibility."),
    ("Tone", "The overall attitude or mood conveyed by the writer (e.g. authoritative, empathetic, critical, impassioned).")
]

ENGLISH_L2_INDEX = [
    ("A", [("Alliteration & sound devices", "4, 18"), ("Articles (workplace & community)", "2, 10, 22"), ("Audience & purpose analysis", "3, 12, 24")]),
    ("B", [("Bias detection & balanced reporting", "3, 8, 20"), ("Bullet points & formatting", "4, 14, 26")]),
    ("C", [("Call to action techniques", "4, 16"), ("Colloquial vs formal register", "3, 11, 23"), ("Comparative reading questions (Q6-9)", "9, 21, 33")]),
    ("D", [("Direct address ('You')", "4, 15"), ("Discursive essays & balance", "2, 12, 24")]),
    ("E", [("Emails (professional & formal)", "2, 10, 22"), ("Emotive language analysis", "3, 8, 20")]),
    ("F", [("Formal letters & layout conventions", "2, 10, 22"), ("Functional Skills Level 2 Criteria", "3-5")]),
    ("G", [("Glossary of linguistic techniques", "78"), ("Grade boundaries & scaling", "80")]),
    ("H", [("Headings & subheadings in reports", "4, 14, 26"), ("Hyperbole & emphasis", "4, 18")]),
    ("I", [("Imperative verbs in guidance leaflets", "4, 16, 28"), ("Implicit vs explicit meaning", "3, 7, 19")]),
    ("M", [("Mark schemes for Mocks 1-6", "71-79"), ("Model writing example answers (Tasks 1 & 2)", "71-77")]),
    ("O", [("Organisational features identification", "3, 8, 20")]),
    ("P", [("Paragraph linking & cohesive devices", "4, 14, 26"), ("Persuasive rhetoric (AFOREST)", "4, 18, 30")]),
    ("R", [("Reading Section criteria & question types", "3"), ("Reports (formal workplace)", "2, 10, 22"), ("Rhetorical questions", "4, 18")]),
    ("S", [("SPaG marking guides & bands", "5"), ("Speeches & presentations", "2, 12, 24"), ("Synthesis of two texts", "9, 21, 33")]),
    ("T", [("Tone & register analysis", "3, 8, 20"), ("Topic sentences in essays", "4, 14")])
]

ENGLISH_L2_MOCK_SOLUTIONS = {
    1: [
        ("Mock 1 &bull; Reading Section Model Answers (Q1&ndash;Q9)",
         "<b>Q1. Health Impact Statistics (Text A):</b> 36,000 premature deaths annually; &pound;20 billion burden on hospital wards and clinics (also accept 37% NO<sub>2</sub> reduction or 22% drop in childhood asthma admissions).<br>"
         "<b>Q2. Implicit Meaning (Text A):</b> <i>'Luxury for the privileged'</i> means clean, breathable air should be a basic right for everyone regardless of income, not something only wealthy residents in leafy suburbs can afford.<br>"
         "<b>Q3. Fact &amp; Opinions (Text B):</b> Fact: A second-hand compliant diesel van costs upwards of &pound;16,000 (or 68% of surveyed tradespeople report declining contracts). Opinions: <i>'reckless disregard for economic reality'</i>; <i>'it is a punitive stealth tax'</i>.<br>"
         "<b>Q4. Economic Challenges (Text B):</b> Rising interest rates, skyrocketing business insurance premiums, or extortionate commercial fuel bills (any two).<br>"
         "<b>Q5. Language Technique (Text B):</b> Emotive metaphor/hyperbole such as <i>'punitive stealth tax'</i> or <i>'bankrupting local trade'</i>, evoking sympathy for small tradespeople.<br>"
         "<b>Q6. Comparing Perspectives on Fairness:</b> Text A presents Clean Air Zones as fair and life-saving, citing a <i>'22%'</i> drop in childhood asthma and <i>'&pound;45 million'</i> in grants, whereas Text B condemns charges as <i>'a punitive stealth tax'</i> that leaves <i>'68%'</i> of tradespeople turning down inner-city work.<br>"
         "<b>Q7. Organisational Devices (Text A):</b> Bold headline/subheadline framing the health benefit, expert authority quotation from Mayor Richard Cole, and verifiable statistical evidence.<br>"
         "<b>Q8. Point of Agreement:</b> Both authors agree that cleaner urban air is desirable and that electric transition requires charging infrastructure and financial support.<br>"
         "<b>Q9. Synthesising Solutions:</b> Text A advocates accelerating zero-emission zones backed by retrofit grants and EV subsidies; Text B proposes overnight depot chargers and zero-interest loan guarantees instead of daily fines."),
        ("Mock 1 &bull; Writing Example Answer &bull; Task 1 (Formal Letter to City Council Leader)",
         "<div style='text-align:right;'>42 Oakwood Terrace<br>Greenfield, GF2 4LP<br>14 October 2026</div>"
         "Councillor David Sterling, Leader of the Council<br>"
         "City Hall, Market Square<br>Greenfield, GF1 1AA<br><br>"
         "<b>Dear Councillor Sterling,</b><br><br>"
         "<b>Re: Proposed Clean Air Zone Charging Timetable and Support for Independent Traders</b><br><br>"
         "I am writing as a local resident and small business coordinator regarding the Council's proposal to introduce daily Clean Air Zone charges across the town centre within six months. While our community firmly supports cutting harmful vehicle emissions and protecting children's lung health, implementing daily fees without a realistic transition timetable threatens the survival of small independent traders.<br><br>"
         "Across our district, self-employed plumbers, electricians, and local couriers are already absorbing sharp increases in fuel, insurance, and borrowing costs. Replacing an older commercial van with a compliant diesel or electric vehicle requires between &pound;16,000 and &pound;38,000 of upfront capital, far exceeding current local scrappage support. When small firms cannot afford new vehicles, many turn down inner-city repair contracts, leaving householders and small shops facing long waits for urgent maintenance.<br><br>"
         "Cleaner urban air and thriving local enterprise do not need to conflict. To help tradespeople modernise smoothly without passing sudden costs onto families, I respectfully urge the Council to introduce three practical compromise measures. First, grant a 12-month transition grace period for registered local sole traders employing fewer than five staff. Second, expand vehicle upgrade subsidies through zero-interest equipment loans managed locally. Third, install dedicated, reliable overnight rapid-charging bays on outer industrial estates so commercial vans can recharge safely before morning shifts.<br><br>"
         "By combining clear health targets with fair practical backing for independent workers, Greenfield can cut roadside pollution rapidly while keeping local businesses open. Thank you for considering these proposals, and I look forward to your reply.<br><br>"
         "<b>Yours sincerely,</b><br>Subi"),
        ("Mock 1 &bull; Writing Example Answer &bull; Task 2 (Workplace Information Article)",
         "<b>Title: Cleaner Commutes, Healthier Wallets: Join Our Zero-Emission Challenge!</b><br><br>"
         "Did you know that switching just two car journeys a week to cycling, rail, or car-sharing can cut your annual travel costs by over &pound;900 while noticeably improving daily air quality around our workplace?<br><br>"
         "<b>Why Rethink Your Daily Journey?</b><br>"
         "Solo driving in rush-hour traffic drains both energy and household budgets through fuel bills, parking fees, and vehicle wear. Walking, cycling, or taking local public transport builds gentle daily fitness, lowers morning stress, and reduces congestion near school gates and site entrances. Better still, car-sharing with a nearby colleague splits petrol bills in half while building stronger team spirit.<br><br>"
         "<b>Practical Incentives Available Now</b><br>"
         "&bull; <b>Cycle-to-Work Loan Scheme:</b> Save up to 32% on a commuter bicycle or electric bike through tax-free, interest-free monthly payroll deductions, including helmets and bright lights.<br>"
         "&bull; <b>Discounted Railcards &amp; Bus Passes:</b> Claim an interest-free annual season-ticket loan via HR to lock in cheaper fares.<br>"
         "&bull; <b>EV Pool Fleet &amp; Secure Bike Lockers:</b> Book zero-emission company cars free of charge for off-site meetings, and enjoy dry changing showers on site.<br><br>"
         "<b>Take Part in Our Zero-Emission Commute Challenge!</b><br>"
         "Sign up on the staff intranet before Friday afternoon to record every green mile next month. Teams logging the highest share of sustainable journeys will win eco-travel vouchers for all members. Let us build a healthier workplace together!")
    ],
    2: [
        ("Mock 2 &bull; Reading Section Model Answers (Q1&ndash;Q9)",
         "<b>Q1. Statistical Benefits (Text A):</b> 19% average increase in task completion rates; 32% decrease in sickness absence (or 40% surge in recruitment applications).<br>"
         "<b>Q2. Implicit Meaning (Text A):</b> <i>'Autonomy is not abandonment'</i> means giving staff flexible working freedom must still include proper support, digital tools, and regular mentorship rather than leaving workers isolated.<br>"
         "<b>Q3. Fact &amp; Opinions (Text B):</b> Fact: 64% of remote workers experience chronic professional isolation (or 58% report anxiety/burnout). Opinions: corporate leaders prioritise <i>'downsized office leases'</i>; home sanctuary has been <i>'utterly eroded'</i>.<br>"
         "<b>Q4. Disproportionately Affected Group (Text B):</b> Junior apprentices and new graduates suffer most because they lose spontaneous desk-side learning and informal mentorship.<br>"
         "<b>Q5. Negative Vocabulary (Text B):</b> <i>'Intrusive culture of hyper-connectivity'</i>, <i>'coerced'</i>, <i>'utterly eroded'</i>, or <i>'digital burnout'</i> (any two).<br>"
         "<b>Q6. Comparing Language &amp; Evidence:</b> Text A adopts an optimistic, evidence-led tone citing CIPD data (<i>'74%'</i>, <i>'19% increase'</i>) and improved sleep, whereas Text B uses stark emotional language (<i>'psychological fallout'</i>, <i>'coerced'</i>) and union survey data (<i>'64%'</i> isolation) to highlight mental health harm.<br>"
         "<b>Q7. Rhetorical Devices &amp; Testimony (Text B):</b> Emotive triadic headline (<i>'Isolation, Burnout and Blurred Lines'</i>) paired with a trainee engineer's vivid quote (<i>'pixelated webcam grid'</i>) makes the mentoring loss concrete and persuasive.<br>"
         "<b>Q8. Similarity on Employer Responsibility:</b> Both texts agree employers must actively support staff rather than leaving them unsupported—through equipment/mentorship (Text A) or funded team hubs and protected hours (Text B).<br>"
         "<b>Q9. Recommended Interventions:</b> Provide ergonomic equipment stipends, structured mentorship, a formal 'Right to Disconnect' outside working hours, and dedicated in-person collaboration hubs."),
        ("Mock 2 &bull; Writing Example Answer &bull; Task 1 (Formal Workplace Policy Report)",
         "<b>To:</b> Board of Directors &emsp;|&emsp; <b>From:</b> Subi, HR Strategy Lead &emsp;|&emsp; <b>Date:</b> 18 October 2026<br>"
         "<b>Subject:</b> Hybrid Working Policy Review &amp; Employee Wellbeing Framework<br><br>"
         "<b>1. Executive Summary</b><br>"
         "Following extensive staff consultation across four departments, this report evaluates our current hybrid working model and recommends clear safeguards to prevent digital overload, loneliness, and lost mentoring while preserving flexible productivity gains.<br><br>"
         "<b>2. Strengths and Emerging Risks</b><br>"
         "Hybrid schedules have lowered commuting exhaustion, reduced short-term sickness absence by nearly a third, and widened recruitment access for working parents and disabled colleagues. However, staff surveys show worrying strains beneath these headlines. Over half of remote respondents feel pressured to answer messages late at night, turning flexible freedom into exhausting round-the-clock availability. Junior apprentices and recent graduates are particularly vulnerable because solitary working days strip away informal desk-side coaching and everyday peer learning.<br><br>"
         "<b>3. Clear Policy Recommendations</b><br>"
         "&bull; <b>Core Collaboration Days:</b> Designate Tuesdays and Thursdays as anchor office days for cross-team projects, training workshops, and regular one-to-one catch-ups, while limiting solitary home working for first-year apprentices.<br>"
         "&bull; <b>Right to Disconnect Rule:</b> Switch off non-urgent email alerts between 18:30 and 08:00 so home remains a genuine place of rest.<br>"
         "&bull; <b>Mentorship Buddies &amp; Equipment Kit:</b> Pair every new starter with a named senior buddy and supply ergonomic chairs, monitors, and lighting within two weeks.<br><br>"
         "<b>4. Conclusion and Implementation</b><br>"
         "Adopting these balanced, practical measures within 30 days will safeguard colleague mental wellbeing, support emerging apprentices, lower avoidable staff turnover, and sustain reliable, responsive customer service standards across the entire working year."),
        ("Mock 2 &bull; Writing Example Answer &bull; Task 2 (Persuasive Speech to Staff Forum)",
         "Good morning colleagues and members of the leadership team.<br><br>"
         "Let us speak openly about the silent pressure many of us carry every working week: back-to-back video calls, overflowing inboxes, and rushed lunches eaten beside a glowing screen. We take immense pride in serving our clients well, yet genuine commitment should never cost us our mental health or quiet family evenings.<br><br>"
         "That is why I am asking everyone in this room to back two practical, overdue changes: protected 45-minute screen-free lunch breaks every single day, and one dedicated monthly wellbeing hour for every staff member. Ask yourselves honestly: can any team deliver sharp thinking, creative solutions, and patient customer care when every battery runs permanently on empty? Of course not!<br><br>"
         "A thriving organisation is built on respect, balance, and everyday kindness. When senior managers step away cleanly at lunch, junior colleagues gain the confidence to rest and recharge without guilt. When we pause each week to listen, check in properly, and share heavy workloads fairly, quiet isolation vanishes and shared pride returns.<br><br>"
         "Today, we have the chance to choose health over burnout, connection over silence, and lasting energy over exhaustion. Please vote yes to protect our lunch breaks, back our monthly wellbeing hours, and care for one another every day. Thank you.")
    ],
    3: [
        ("Mock 3 &bull; Reading Section Model Answers (Q1&ndash;Q9)",
         "<b>Q1. Financial Advantages (Text A):</b> Debt-free tuition funded by the Apprenticeship Levy, plus a competitive monthly salary earning over &pound;75,000 across four years.<br>"
         "<b>Q2. Implicit Meaning (Text A):</b> <i>'Premier social mobility vehicle'</i> means the most effective route allowing people from any background to climb into well-paid professional careers without debt.<br>"
         "<b>Q3. Lifetime Benefits (Text B):</b> Critical reasoning and research skills that adapt across five-decade careers, plus a lifetime earnings premium exceeding &pound;130,000 (men) / &pound;100,000 (women) and cultural broadening.<br>"
         "<b>Q4. Fact &amp; Opinions (Text B):</b> Fact: Graduate debt repayments are income-contingent. Opinions: university is an <i>'intellectual laboratory'</i>; narrow vocational specialisms will become <i>'obsolete'</i>.<br>"
         "<b>Q5. Contrast (Text A):</b> Lecture halls offer theoretical essays, whereas live workplaces build practical troubleshooting, commercial awareness, and hands-on mastery.<br>"
         "<b>Q6. Comparing Language, Stats &amp; Tone:</b> Text A uses urgent commercial rhetoric (<i>'saddled with &pound;48,000'</i>, <i>'91%'</i> employment) to champion immediate earning, whereas Text B uses elevated academic prose (<i>'intellectual laboratory'</i>, IFS <i>'&pound;130,000'</i> premium) to defend lifelong adaptability.<br>"
         "<b>Q7. Quotation Effectiveness (Text A):</b> Aerospace Director Claire Bennett provides authoritative employer credibility, using concrete hangar imagery (<i>'troubleshoot a turbine'</i>) to prove industry values practical capability over essays.<br>"
         "<b>Q8. Shared Concern on Future of Work:</b> Both authors express concern about technological change/automation and the need for workers to stay adaptable and resilient across long careers.<br>"
         "<b>Q9. Career Counsellor Synthesis:</b> Recommend apprenticeships for learners wanting debt-free income and practical workplace mentoring (e.g. engineering/digital), and university for careers legally requiring degrees (medicine/law) or broad academic exploration."),
        ("Mock 3 &bull; Writing Example Answer &bull; Task 1 (Formal Article for Future Pathways)",
         "<b>Title: Degree Apprenticeship or University Campus? Choosing Your Future Pathway</b><br>"
         "<b>Byline:</b> Subi, Vocational Careers Adviser<br><br>"
         "Deciding what comes after school, college, or a mid-career break has never offered richer educational choices—or raised tougher financial questions for students and families across the UK.<br><br>"
         "<b>Counting the Real Cost: Debt vs Day-One Salary</b><br>"
         "University degrees remain essential gateways into regulated professions such as medicine, architecture, and academic research, often delivering strong long-term earnings. Yet average tuition and maintenance loans now top &pound;48,000 before interest. Degree apprenticeships eliminate tuition debt altogether because employers and national levy funds cover every course fee while paying trainees a reliable monthly salary from day one. Although top engineering and digital vacancies attract keen competition, debt-free earning holds undeniable appeal.<br><br>"
         "<b>Campus Independence vs Workplace Mastery</b><br>"
         "Full-time campus study offers broad theoretical depth, lively societies, library research skills, and independent living with peers from diverse backgrounds. Apprenticeships instead combine practical four-day teamwork with one protected day of formal college or university study each week, building genuine commercial confidence and workplace resilience alongside accredited qualifications.<br><br>"
         "<b>Your 4-Step Decision Checklist</b><br>"
         "1. Check whether your target career legally requires an academic degree or actively welcomes vocational Level 4–6 routes.<br>"
         "2. Reflect honestly on whether you thrive in fast-paced, hands-on workplaces or extended academic reading and library essays.<br>"
         "3. Compare live regional employers on GOV.UK Find an Apprenticeship alongside accredited UCAS course syllabuses and modules.<br>"
         "4. Weigh short-term salary independence and day-one mentoring against long-term sector mobility so your final choice suits both your budget and personal career ambitions."),
        ("Mock 3 &bull; Writing Example Answer &bull; Task 2 (Persuasive Email to Chamber of Commerce)",
         "<b>To:</b> chairperson@regionalchamber.org.uk &emsp;|&emsp; <b>Subject:</b> Proposal: Regional SME Apprentice Mentorship Network<br><br>"
         "Dear Chairperson,<br><br>"
         "Across our region, local engineering, logistics, and digital firms regularly tell us that skills shortages are holding back new customer orders and business expansion. Yet many small and medium-sized enterprises (SMEs) still hesitate to recruit an apprentice because they worry about off-the-job training paperwork and mentoring time.<br><br>"
         "Welcoming an apprentice is not an act of charity; it is a proven, practical investment in your future workforce. Businesses that offer structured apprenticeships enjoy stronger long-term staff loyalty, fresher digital skills, and a 91% completion rate into permanent skilled posts. Better still, large employers frequently transfer unused Apprenticeship Levy funds to cover up to 100% of external training costs for smaller local firms, making recruitment genuinely affordable.<br><br>"
         "That is why I strongly encourage the Chamber of Commerce to launch a Regional SME Apprentice Mentorship Network. By pairing first-time small employers with experienced local mentors and providing one-page guides to funding and college release days, the Chamber can remove needless red tape overnight. Together, we can give local school leavers real careers without heavy debt while building the skilled teams our region desperately needs.<br><br>"
         "I would welcome ten minutes at your next committee meeting to share a concise launch outline.<br><br>"
         "Yours sincerely,<br>Subi, Skills Development Coordinator")
    ],
    4: [
        ("Mock 4 &bull; Reading Section Model Answers (Q1&ndash;Q9)",
         "<b>Q1. Tasks Automated by AI (Text A):</b> Data entry, diary scheduling, and routine document drafting (any two).<br>"
         "<b>Q2. Implicit Meaning (Text A):</b> <i>'Augment human capabilities rather than replace staff'</i> means AI acts as an assistive tool that makes workers faster and more effective without eliminating human jobs.<br>"
         "<b>Q3. Historical Data Risks (Text B):</b> Perpetuating systemic biases against women, minority applicants, and neurodiverse workers behind corporate opacity.<br>"
         "<b>Q4. Fact &amp; Opinions (Text B):</b> Fact: AI tools are used in recruitment and mortgage underwriting (or produce hallucinations). Opinions: adoption is <i>'unchecked'</i> and <i>'corrosive'</i>; staff become <i>'passive button-pushers'</i>.<br>"
         "<b>Q5. Vocabulary in Context (Text B):</b> <i>'Atrophy'</i> means to weaken, waste away, or decline from lack of regular practice.<br>"
         "<b>Q6. Comparing Examples &amp; Language:</b> Text A uses positive medical/service examples (<i>'10,000 scans per minute'</i>, <i>'reclaim 6.5 hours'</i>) and empowering diction, whereas Text B uses warning examples (biased recruitment, <i>'hallucinations'</i>) and cautionary metaphors (<i>'sleepwalking'</i>, <i>'corrosive'</i>).<br>"
         "<b>Q7. Emotive &amp; Cautionary Language (Text B):</b> Words such as <i>'insidious deskilling'</i>, <i>'blindly'</i>, <i>'catastrophic blunders'</i>, and <i>'sleepwalking'</i> create urgency and fear of losing human judgement.<br>"
         "<b>Q8. Area of Agreement:</b> Both texts agree human judgement/upskilling remains essential—AI should support human experts (Text A) with human-in-the-loop oversight (Text B).<br>"
         "<b>Q9. Synthesising Safeguards:</b> Continuous digital upskilling for staff, public regulation, transparent algorithmic bias audits, and mandatory human sign-off on automated decisions."),
        ("Mock 4 &bull; Writing Example Answer &bull; Task 1 (Government Consultation Submission)",
         "<b>Submission to:</b> Department for Science, Innovation and Technology<br>"
         "<b>Topic:</b> Artificial Intelligence in the UK Workplace: Opportunities &amp; Governance<br><br>"
         "<b>1. Executive Overview</b><br>"
         "Artificial Intelligence (AI) offers real productivity benefits across British workplaces when paired with clear, enforceable rules. Delegating routine scheduling, form triage, and initial document sorting frees busy employees to focus on complex judgement and direct personal customer care. However, rushing out unregulated tools across key services risks reinforcing hidden bias, deskilling younger workers, and seriously compromising sensitive personal data.<br><br>"
         "<b>2. Productivity Gains Versus Ethical Risks</b><br>"
         "Well-designed AI tools help busy teams save up to six administrative hours each week and speed up diagnostic reviews. Yet algorithms trained on outdated recruitment records can quietly reject women, ethnic minorities, and neurodiverse applicants without transparent explanations. Equally concerning, staff who accept automated summaries uncritically lose vital checking skills and miss invented errors, often known as software hallucinations. Furthermore, uploading unredacted client notes into unapproved public models threatens UK GDPR duties.<br><br>"
         "<b>3. Three Essential Safeguards</b><br>"
         "1. <b>Mandatory Staff Training:</b> Provide funded, practical workplace training teaching employees how to spot AI errors, verify primary sources, and protect confidential client records before software rollout begins.<br>"
         "2. <b>Annual Bias Audits:</b> Require all UK employers using AI in recruitment, credit scoring, or workplace monitoring to commission independent yearly fairness testing and publish clear summary reports.<br>"
         "3. <b>Human Sign-Off Protocol:</b> Guarantee by firm regulation that a trained, accountable human manager always reviews and signs off every automated decision affecting employment, pay, welfare support, or public healthcare access.<br><br>"
         "Adopting these balanced safeguards now will unlock sustainable workplace efficiency while keeping public trust, equality, and transparent accountability firmly protected across every sector."),
        ("Mock 4 &bull; Writing Example Answer &bull; Task 2 (Informative Staff Guide / Review)",
         "<b>Title: Working Smarter with AI: Your Practical Office Guide</b><br><br>"
         "Our new internal AI drafting assistant can turn rough meeting notes into structured, readable summaries in seconds—provided we use it safely, wisely, and always apply our own careful human judgement.<br><br>"
         "<b>How AI Supports Your Daily Work</b><br>"
         "Use the tool to organise messy brainstorm points, draft clear initial email outlines, and tighten plain English structure. Saving ten minutes on routine admin paperwork gives our whole team valuable extra breathing room for thoughtful customer care and trickier problem-solving.<br><br>"
         "<b>Golden Do and Don't Checklist</b><br>"
         "&bull; <b>DO</b> check every figure, date, policy detail, and web reference against verified company documents before pressing send.<br>"
         "&bull; <b>DO</b> rewrite stiff, repetitive phrases so client replies still sound warm, polite, and genuinely human.<br>"
         "&bull; <b>DON'T</b> ever type customer names, addresses, medical details, or bank figures into external public AI websites, as doing so seriously breaches UK GDPR data protection rules.<br><br>"
         "<b>Real Task Review: Weekly Client Update</b><br>"
         "In last week's team trial, asking the assistant for a clear three-bullet opening cut initial drafting time from 25 minutes to just 8. Crucially, human checking caught an out-of-date delivery fee and added a reassuring closing paragraph—proving human care plus smart software delivers the strongest results.")
    ],
    5: [
        ("Mock 5 &bull; Reading Section Model Answers (Q1&ndash;Q9)",
         "<b>Q1. Return on Investment (Text A):</b> &pound;3.91 in combined social and economic value for every &pound;1 invested (including &pound;1.20 in direct healthcare savings).<br>"
         "<b>Q2. Community Groups Benefiting (Text A):</b> Local teenagers/youths (boxing, football, gymnastics), elderly residents (mobility classes), and neurodivergent children (sensory play) (any two).<br>"
         "<b>Q3. Core Services Compromised (Text B):</b> Adult social care, child protection, and special educational needs provision (any two).<br>"
         "<b>Q4. Fact &amp; Opinions (Text B):</b> Fact: Council taxes increased by 28% over four years (or &pound;4.2m capital / &pound;380k subsidy). Opinions: centres are <i>'notorious financial black holes'</i>; <i>'profound fiscal irresponsibility'</i>.<br>"
         "<b>Q5. Meaning of 'Vanity Projects' (Text B):</b> Expensive, showy council schemes built for political prestige rather than essential public need.<br>"
         "<b>Q6. Comparing Language, Stats &amp; Tone:</b> Text A uses an inspiring, civic-minded tone backed by Sport England data (<i>'&pound;3.91'</i> return, <i>'44%'</i> ASB drop), whereas Text B uses sharp, sceptical rhetoric (<i>'financial black holes'</i>, <i>'28%'</i> tax hike) to argue for fiscal restraint.<br>"
         "<b>Q7. Persuasive Devices (Text A):</b> Antithesis (<i>'never... optional civic indulgence; it is... preventative health'</i>), emotive youth testimony from coach Marcus Adeleke, and hard statistical proof.<br>"
         "<b>Q8. Common Goal:</b> Both authors recognise that healthy physical recreation and community wellbeing are valuable in principle.<br>"
         "<b>Q9. Alternative Delivery Models:</b> Text A backs direct municipal/public investment in multi-generational hubs; Text B proposes independent sports trusts or commercial budget operators without ratepayer subsidies."),
        ("Mock 5 &bull; Writing Example Answer &bull; Task 1 (Grant Proposal Letter for Sports Pavilion)",
         "<div style='text-align:right;'>Redgrave Community Sports Trust<br>14 Pavilion Lane<br>Redgrave, RG4 2AB<br>28 October 2026</div>"
         "The Grant Assessment Committee<br>"
         "National Lottery Community Fund<br>100 Wharf Road, London, SE1 7NN<br><br>"
         "<b>Dear Members of the Committee,</b><br><br>"
         "<b>Re: Capital Grant Application: Redgrave Community Sports Pavilion Modernisation (&pound;48,500)</b><br><br>"
         "I am writing on behalf of Redgrave Community Sports Trust to apply for a &pound;48,500 capital grant to rescue and modernise our local sports pavilion. Without urgent structural repairs before winter, damp roof leaks, broken heating boilers, and narrow changing doorways will force the building to close permanently within six months.<br><br>"
         "Over 350 local teenagers, older residents attending gentle morning mobility sessions, and neurodivergent children rely on this hub every single week. Independent police figures confirm that youth anti-social incidents in our ward fell by 44% once our floodlit community pitch opened, while public health partners recognise that affordable local sport prevents obesity and reduces loneliness across all ages. Closing the pavilion would strip Redgrave of its only safe, accessible gathering space.<br><br>"
         "Your grant will fund three targeted improvements: thermal roof repairs and heat-pump boilers (&pound;24,000), step-free accessible showers and toilets (&pound;14,500), and durable multi-sport youth equipment (&pound;10,000). Once modernised, the facility will remain financially self-sustaining without ongoing council bailouts, funded by evening five-a-side pitch hire, affordable &pound;12 monthly community memberships, daytime clinic room rentals, and 40 dedicated trained local volunteers.<br><br>"
         "We enclose our audited trust accounts, long-term lease, and builder quotes. Thank you warmly for considering this vital investment in Redgrave's future.<br><br>"
         "<b>Yours faithfully,</b><br>Subi, Chair, Redgrave Community Sports Trust"),
        ("Mock 5 &bull; Writing Example Answer &bull; Task 2 (Local Gazette Volunteer Appeal)",
         "<b>Title: Step Onto the Pitch: Help Launch Redgrave's Weekend Youth Sports Academy!</b><br>"
         "<b>Byline:</b> Community Sport Correspondent<br><br>"
         "Every Saturday morning, something inspiring happens when local youngsters lace up their trainers on a floodlit pitch: shy beginners find their voice, lifelong friendships grow, and restless energy turns into teamwork and quiet pride.<br><br>"
         "Volunteer-run sport transforms lives across our neighbourhoods—and now Redgrave Community Sports Club is ready to launch an exciting new Weekend Youth Sports Academy. We have the pitches and young players waiting; all we need now is enthusiastic adults and local businesses like YOU!<br><br>"
         "<b>How You Can Make a Real Difference</b><br>"
         "&bull; <b>Assistant Coaches &amp; Referees:</b> Spare two hours on Saturday mornings to encourage 8–16 year olds (free coaching courses funded!).<br>"
         "&bull; <b>Matchday Cafe &amp; Kit Helpers:</b> Serve hot drinks to parents and keep bibs, cones, and footballs ready.<br>"
         "&bull; <b>Local Business Sponsors:</b> Back a youth squad with &pound;250 team kits or &pound;100 match-ball bundles with pitch-side banners.<br><br>"
         "You do not need Olympic medals, formal teaching certificates, or spare weekends every week to inspire a child—only reliability, patience, and heart. Come along to our open Launch Evening at Redgrave Pavilion this Thursday at 19:00, meet the friendly coaching team, bring a neighbour, and help give every local youngster a bright, confident sporting start!")
    ],
    6: [
        ("Mock 6 &bull; Reading Section Model Answers (Q1&ndash;Q9)",
         "<b>Q1. Operational Scale Statistics (Text A):</b> Over 3.2 million non-emergency consultations annually in England; 44% of routine post-operative follow-ups safely conducted via video (also accept non-attendance dropping from 11.8% to 4.2%).<br>"
         "<b>Q2. 'The Digital Divide' (Text B):</b> The gap between people who own modern devices and fast broadband and vulnerable groups (elderly/low-income) who lack digital access or skills.<br>"
         "<b>Q3. Writer's Tone (Text A):</b> Measured, optimistic, and clinically authoritative—balancing praise with caution: <i>'virtual care cannot serve as an indiscriminate universal replacement for bedside medicine.'</i><br>"
         "<b>Q4. Organisational Features (Text B):</b> Bold headline and sub-source attribution, bullet-free structured thematic paragraphs, and an embedded direct quotation from an advocacy director.<br>"
         "<b>Q5. 'Restore Personal Dignity' (Text A):</b> Video appointments spare disabled or rural patients exhausting, expensive multi-hour journeys for brief routine check-ups, giving them control and comfort.<br>"
         "<b>Q6. Comparing Impact of Digital Healthcare:</b> Text A highlights convenience, lower non-attendance (<i>'4.2%'</i>), and freed clinic capacity, whereas Text B exposes exclusion among the <i>'28%'</i> of over-70s lacking devices or broadband and warns against <i>'coercive digital pathways'</i>.<br>"
         "<b>Q7. Evidence for Human Support:</b> Text A states physical examinations remain <i>'irreducibly tactile'</i> and digital tools cannot replace <i>'human nursing'</i>; Text B calls for <i>'digital inclusion coordinators'</i> and staffed walk-in clinics.<br>"
         "<b>Q8. Conveying Urgency (Text B):</b> Stark statistics (<i>'28% of patients aged 70+'</i>) combined with vivid emotive imagery of <i>'a patient in acute pain'</i> struggling with forgotten passwords.<br>"
         "<b>Q9. Fair Telemedicine Steps:</b> Use video appointments strictly for suitable routine follow-ups, keep telephone helplines and face-to-face walk-in clinics open, and station digital inclusion coordinators inside GP practices."),
        ("Mock 6 &bull; Writing Example Answer &bull; Task 1 (Briefing Memo to Hospital Board)",
         "<b>MEMORANDUM</b><br>"
         "<b>To:</b> Hospital Management Board &emsp;|&emsp; <b>From:</b> Subi, Outpatient Strategy Manager<br>"
         "<b>Date:</b> 30 October 2026 &emsp;|&emsp; <b>Subject:</b> Balanced Hybrid Model for Outpatient Video &amp; Face-to-Face Clinics<br><br>"
         "<b>1. Purpose and Context</b><br>"
         "This briefing reviews our outpatient appointment strategy and recommends a balanced hybrid framework that protects digitally excluded patients while retaining the convenience and cost savings of encrypted video consultations.<br><br>"
         "<b>2. Clinical and Operational Benefits of Video Clinics</b><br>"
         "Audited outcome data demonstrates that 44% of routine post-operative reviews and stable dermatology check-ups can be handled safely via video. Expanding virtual slots for appropriate pathways reduces average patient waiting times, eliminates tiring multi-hour public transport trips for working carers and disabled patients, and has lowered missed appointments from 11.8% to 4.2%, freeing precious clinic rooms for urgent examinations.<br><br>"
         "<b>3. Access Risks and Patient Exclusion</b><br>"
         "However, surveys show that over 28% of patients aged 70 and above lack modern smartphones, fast home broadband, or digital confidence. Moving exclusively to app-based booking or QR self-check-in risks delaying vital care for elderly, low-income, or acutely unwell people who need calm human assistance or hands-on physical assessment.<br><br>"
         "<b>4. Concrete Recommendations</b><br>"
         "&bull; <b>Opt-In Hybrid Choice:</b> Guarantee unconditional patient choice between video calls, staffed telephone clinics, and traditional face-to-face hospital appointments, keeping urgent diagnostic and surgical triage strictly in person.<br>"
         "&bull; <b>Onsite Digital Navigators:</b> Station trained support coordinators in outpatient clinic foyers for at least 15 hours weekly to assist willing patients safely.<br>"
         "&bull; <b>Protected Telephone Helplines:</b> Retain dedicated toll-free receptionist phone lines across every outpatient department so no vulnerable patient ever feels locked out of timely care."),
        ("Mock 6 &bull; Writing Example Answer &bull; Task 2 (Persuasive Opinion Article)",
         "<b>Title: Screens Cannot Replace Smiles: Keep Real Receptionists in Our Health Centres!</b><br>"
         "<b>Byline:</b> Local Health &amp; Community Columnist<br><br>"
         "Walk into a local medical clinic today and you may be greeted not by a reassuring human voice, but by a cold glowing touchscreen demanding your postcode, personal symptoms, and date of birth.<br><br>"
         "Modern technology certainly helps busy clinics run smoothly, and confident smartphone users often appreciate quick digital check-in queues. Yet what happens to an anxious 80-year-old with trembling hands, poor eyesight, or severe hearing loss? What happens to a frightened patient arriving in sudden pain who gets stuck on a frozen password screen while nobody looks up to help? Genuine healthcare is built on human compassion, never algorithms.<br><br>"
         "A skilled receptionist hears worry in a caller's voice, notices subtle distress immediately, and reassures worried families within seconds—no glowing tablet can replicate that everyday kindness.<br><br>"
         "Of course we should welcome online booking for residents who choose it, provided technology remains a helpful option rather than a locked barrier. Let us insist that our regional health centre preserves staffed reception desks, toll-free telephone lines, and friendly digital helpers ready beside self-service kiosks. Join next week's open patient forum and demand fair, inclusive care for every generation!")
    ]
}

# =============================================================================
# 3. DIGITAL SKILLS REFERENCE DATA & WORKED SOLUTIONS
# Refined Plain English Edition (Entry 3 & Level 1) with Specialist Terminology
# =============================================================================

DIGITAL_SKILLS_SOLUTIONS = {
    "units": [
        ("Unit 1 &bull; File Organisation &amp; Cloud Storage Solution",
         "<b>Folder Architecture:</b> <code>Documents / Clinic_Records / 01_Patient_Feedback / 2026-10-25_Feedback_Survey_v1.docx</code>.<br>"
         "<b>Standard Naming Rule:</b> Use clear topics, ISO dates (<code>YYYY-MM-DD</code>), and version numbers (v1, v2). Never use vague names like 'doc1'.<br>"
         "<b>Desktop Risk:</b> Saving files on the desktop clutters the computer, risks accidental deletion, and prevents colleagues from accessing files.<br>"
         "<b>Cloud Benefit:</b> Saving to cloud drives (OneDrive, Google Drive) backs up files automatically and syncs work across all your devices.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (.pdf) &bull; 2: B (Version 2) &bull; 3: B (Backed up safely online and accessible anywhere)."),

        ("Unit 2 &bull; Search Operators &amp; Information Verification Solution",
         "<b>Search Operators:</b> Use quotation marks for exact phrases (<code>&quot;apprenticeship minimum wage rates&quot;</code>) and domain filters (<code>site:.gov.uk</code>).<br>"
         "<b>Trustworthy Domain:</b> Official UK government websites strictly end in <code>.gov.uk</code>. Commercial websites (<code>.com</code>) often contain advertising.<br>"
         "<b>Spotting Misinformation:</b> Check who wrote the article (Authority), check the date (Currency), look for evidence/citations, and verify with two independent sources.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (Exact phrase search) &bull; 2: B (.gov.uk) &bull; 3: B (Currency / up to date)."),

        ("Unit 3 &bull; Word Processing, Styles &amp; Accessibility Solution",
         "<b>Typography:</b> Use clean sans-serif fonts (Arial, Calibri, or Lexend at 11pt/12pt) with 1.15 line spacing and left alignment.<br>"
         "<b>Styles Benefit:</b> Built-in Heading Styles (Heading 1, Heading 2) ensure consistent styling, allow screen readers to navigate, and create automatic Tables of Contents.<br>"
         "<b>Alt-Text Example:</b> <i>'Green and white emergency fire exit sign with an arrow pointing right towards the main clinic exit door.'</i><br>"
         "<b>Page Breaks:</b> Always use <code>Ctrl + Enter</code> to start a new page cleanly without pressing Enter repeatedly.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (Ctrl + Enter) &bull; 2: B (Even spacing for readability) &bull; 3: B (Screen reader image description)."),

        ("Unit 4 &bull; Spreadsheet Formulas &amp; Cell Referencing Solution",
         "<b>Row Calculation:</b> Subtotal formula in cell D2: <code>=B2*C2</code> (multiplies quantity by price).<br>"
         "<b>Absolute Reference:</b> VAT formula: <code>=D2*$H$1</code> (the dollar signs lock cell H1 so the tax rate does not shift when dragged down).<br>"
         "<b>Summary Functions:</b> Grand total: <code>=SUM(D2:D13)</code> &bull; Average price: <code>=AVERAGE(C2:C13)</code>.<br>"
         "<b>Formatting:</b> Highlight cells and click <b>Currency (£)</b> on the ribbon to display two decimal places (e.g. £14.50). Never type £ inside a calculation cell.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (= sign) &bull; 2: B (=AVERAGE) &bull; 3: B (Locks cell coordinate as absolute reference)."),

        ("Unit 5 &bull; Presentation Design &amp; Multimedia Solution",
         "<b>Slide Layout (6x6 Rule):</b> Maximum 6 bullet points per slide, with roughly 6 words per bullet point so slides remain clean and easy to read.<br>"
         "<b>Accessibility Choices:</b> High contrast (navy/black text on light background), 24pt+ font size, descriptive Alt-Text on images, and closed captions on videos.<br>"
         "<b>Presenter View:</b> Use Presenter View so your speaker notes appear on your private screen while the audience sees only the slides on the projector.<br>"
         "<b>Transitions:</b> Use simple 'Fade' transitions; avoid distracting spinning animations or loud sound effects.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (6 bullets with 6 words) &bull; 2: B (Low contrast / hard to read) &bull; 3: B (View notes privately while presenting)."),

        ("Unit 6 &bull; Professional Email Etiquette &amp; BCC Solution",
         "<b>Email Layout:</b> Clear subject line (<code>Course Confirmation: Adult Digital Skills Induction &ndash; 12 Nov</code>), polite greeting, concise bulleted body, and professional sign-off.<br>"
         "<b>BCC Privacy Rule:</b> When emailing 35 students, their email addresses <b>must be placed in BCC (Blind Carbon Copy)</b> so they cannot see each other's details.<br>"
         "<b>UK GDPR Compliance:</b> Revealing private customer or student email addresses without consent in 'To' or 'CC' is an unlawful personal data breach.<br>"
         "<b>Attachment Hygiene:</b> Compress large attachments or send secure cloud links; keep attachments under 10 MB.<br>"
         "<b>Knowledge Check Answers:</b> 1: C (BCC hides recipient addresses) &bull; 2: B (Interpreted as shouting / rude) &bull; 3: C (Concise summary of topic and deadline)."),

        ("Unit 7 &bull; Video Conferencing &amp; Online Meetings Solution",
         "<b>Pre-Meeting Setup:</b> Test microphone and headset audio, check camera framing and lighting, and turn on Background Blur to keep home life private.<br>"
         "<b>Screen Sharing Privacy:</b> Choose <b>Share Window</b> (only your specific document) instead of Share Entire Screen to prevent accidental display of personal emails.<br>"
         "<b>Meeting Etiquette:</b> Keep microphone muted when not speaking to eliminate background noise; use the digital 'Raise Hand' button to ask questions.<br>"
         "<b>Chat Etiquette:</b> Use the in-meeting chat box to post helpful links or type comments without interrupting the speaker.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (Eliminate background noise) &bull; 2: B (Prevents private desktop notifications from being seen) &bull; 3: B (Background Blur)."),

        ("Unit 8 &bull; E-Commerce Navigation &amp; Secure Payments Solution",
         "<b>Security Checks:</b> (1) Web address begins with <code>https://</code>; (2) Locked padlock symbol in address bar; (3) Verified UK physical address and phone number; (4) Clear return policy and positive reviews.<br>"
         "<b>Padlock Meaning:</b> The connection is encrypted with SSL/TLS security so bank card details cannot be intercepted by hackers.<br>"
         "<b>Strong Customer Authentication (3D Secure):</b> Two-step bank verification (SMS code or banking app approval) before money leaves your account.<br>"
         "<b>Order Confirmation:</b> Always save the order confirmation screen and download the PDF receipt with the reference code for accounting records.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (Secure encrypted connection) &bull; 2: B (Bank verifies transaction via app/SMS) &bull; 3: B (Does not reveal card numbers to seller)."),

        ("Unit 9 &bull; Public Digital Services &amp; GOV.UK Portals Solution",
         "<b>Official Domain:</b> Official UK government and council services strictly end in <code>.gov.uk</code>.<br>"
         "<b>Avoiding Copycat Scams:</b> Never use commercial third-party websites that charge £30–£80 'admin fees' for services that are free or standard price on GOV.UK.<br>"
         "<b>Form Completion:</b> Fill in mandatory fields marked with a red asterisk (*); correct data formatting errors highlighted in red (e.g. postcode spacing).<br>"
         "<b>Document Uploads:</b> Upload clear, readable photos or PDF scans of required proof-of-identity documents within allowed file size limits (under 5 MB).<br>"
         "<b>Knowledge Check Answers:</b> 1: A (.gov.uk) &bull; 2: B (Mandatory field) &bull; 3: B (Avoid unnecessary third-party handling fees)."),

        ("Unit 10 &bull; Cybersecurity, Passwords &amp; UK GDPR Solution",
         "<b>Phishing Red Flags:</b> (1) Artificial urgency ('Account suspended tonight!'); (2) Mismatched sender email address; (3) Generic greeting ('Dear Customer'); (4) Suspicious links.<br>"
         "<b>Passphrase Method:</b> Three random, memorable words (e.g. <code>Purple$Pebble72Blanket!</code>) creates a strong password that is easy to remember and hard to hack.<br>"
         "<b>Multi-Factor Authentication (MFA):</b> Requires password PLUS a temporary code sent to your phone to log in, protecting accounts even if passwords leak.<br>"
         "<b>UK GDPR Rules:</b> Lock computer screens (<code>Win + L</code>) when leaving desks; report serious personal data breaches to the ICO within 72 hours.<br>"
         "<b>20-20-20 Rule:</b> Every 20 minutes, look at an object 20 feet away for 20 seconds to prevent eye fatigue.<br>"
         "<b>Knowledge Check Answers:</b> 1: B (Three random words method) &bull; 2: B (Two verification steps to log in) &bull; 3: B (72 hours).")
    ],
    "mocks": [
        ("Mock 1 &bull; Medical Practice Administrative Operations Solution",
         "<b>Task 1 (Hierarchy &amp; Storage):</b> Created 3 subfolders: <code>01_General_Practice</code>, <code>02_Phlebotomy</code>, <code>03_Physiotherapy</code>. Named files using ISO format (e.g. <code>2026-10-25_Patient_Guide_v1.docx</code>). Storing on secure cloud servers protects confidential data and complies with healthcare governance.<br>"
         "<b>Task 2 (Word Processing):</b> Applied Heading 1 to primary topics, Heading 2 to sub-sections, generated automatic Table of Contents, formatted 4-column appointment schedule table with bold header row, and added descriptive Alt-Text to clinic logo.<br>"
         "<b>Task 3 (Research &amp; CRAAP):</b> Formulated query <code>&quot;flu vaccine eligibility&quot; site:.gov.uk</code>; verified source currency and authority directly from official public guidance.<br>"
         "<b>Task 4 (Email &amp; BCC):</b> Drafted polite formal invitation; placed all 40 patient email addresses in <b>BCC</b> to prevent unlawful disclosure of patient medical contacts under UK GDPR; attached encrypted PDF clinic map."),

        ("Mock 2 &bull; Community Food Bank Logistics &amp; Stock Tracking Solution",
         "<b>Task 1 (Spreadsheet Modelling):</b> Line Total formula: <code>=B4*C4</code>; Total Weight function: <code>=SUM(D4:D18)</code>; Average Weight: <code>=AVERAGE(D4:D18)</code>.<br>"
         "<b>Task 2 (Conditional Alerts):</b> Threshold formula in cell G4: <code>=IF(B4&lt;20, &quot;RESTOCK URGENT&quot;, &quot;ADEQUATE&quot;)</code>; formatted numbers with 1 decimal place and currency as £0.00.<br>"
         "<b>Task 3 (Data Visualisation):</b> Generated Clustered Column Chart; added clear title <i>'Current Food Bank Stock Levels by Category'</i>; labelled X-axis (Food Category) and Y-axis (Units in Stock); added data labels above bars.<br>"
         "<b>Task 4 (Communication &amp; Versioning):</b> Composed volunteer update using BCC for volunteer privacy; explained how to restore lost data using Cloud Version History (<code>File &rarr; Info &rarr; Version History</code>)."),

        ("Mock 3 &bull; Apprentice Training Hub &amp; E-Learning Administration Solution",
         "<b>Task 1 (Virtual Induction):</b> Scheduled MS Teams meeting; configured Presenter role for tutors and Attendee role for apprentices; wrote clear agenda with video call etiquette (mute when not speaking, background blur on).<br>"
         "<b>Task 2 (Presentation Design):</b> Created 4-slide deck following 6x6 rule; Slide 2 bullet points on passphrases and 2FA; applied high contrast navy text on cream and added Alt-Text.<br>"
         "<b>Task 3 (Phishing Triage):</b> Identified 4 red flags: mismatched sender domain, urgent threat of account cancellation, generic greeting, suspicious hyperlink. Disconnected network cable immediately and logged incident.<br>"
         "<b>Task 4 (GDPR Subject Access Request):</b> Outlined 4 steps: verify apprentice identity, log official 1 calendar month deadline, redact third-party data, provide digital copy free of charge."),

        ("Mock 4 &bull; Digital Library Archive &amp; Asset Loan Management Solution",
         "<b>Task 1 (Equipment Loan Spreadsheet):</b> Used locked reference <code>=$H$1*E2</code> to calculate overdue penalty charges; applied Data Validation list (Available, On Loan, Under Repair) to prevent typing errors; formatted totals as Currency (£).<br>"
         "<b>Task 2 (E-Commerce &amp; Payment Security):</b> Verified requirements for online payments: SSL/TLS padlock encryption (HTTPS), 3D Secure customer verification, and compliance with data security standards.<br>"
         "<b>Task 3 (Copyright &amp; Licensing):</b> Explained that commercial reuse of historic photos requires copyright owner permission; Public Domain images can be freely used; Creative Commons (CC-BY) requires attribution of creator.<br>"
         "<b>Task 4 (Ergonomics DSE Audit):</b> Verified monitor at eye level 50–70 cm away, chair lumbar support, wrists horizontal, and implemented the 20-20-20 visual rest rule.")
    ]
}

# =============================================================================

DIGITAL_SKILLS_SHORTCUTS = r"""<div style='font-size:10pt; line-height:1.4;'>
<p><b>Universal Operating System Shortcuts (Windows / macOS):</b><br>
&bull; Copy: <code>Ctrl + C</code> (Win) / <code>Cmd + C</code> (Mac)<br>
&bull; Paste: <code>Ctrl + V</code> (Win) / <code>Cmd + V</code> (Mac)<br>
&bull; Cut: <code>Ctrl + X</code> (Win) / <code>Cmd + X</code> (Mac)<br>
&bull; Undo / Redo: <code>Ctrl + Z</code> / <code>Ctrl + Y</code><br>
&bull; Select All: <code>Ctrl + A</code><br>
&bull; Find in Document or Page: <code>Ctrl + F</code><br>
&bull; Save Document: <code>Ctrl + S</code><br>
&bull; Print / Save as PDF: <code>Ctrl + P</code><br>
&bull; Lock Workstation Screen: <code>Win + L</code><br>
&bull; Open File Explorer: <code>Win + E</code><br>
&bull; Task Manager (Force Close Frozen App): <code>Ctrl + Shift + Esc</code></p>

<p><b>Web Browser Shortcuts (Chrome / Edge / Firefox):</b><br>
&bull; New Tab: <code>Ctrl + T</code> &emsp; Close Tab: <code>Ctrl + W</code><br>
&bull; Reopen Closed Tab: <code>Ctrl + Shift + T</code><br>
&bull; Private / Incognito Window: <code>Ctrl + Shift + N</code><br>
&bull; Bookmark Current Page: <code>Ctrl + D</code><br>
&bull; Refresh Page: <code>F5</code> &emsp; Hard Refresh (Clear Cache): <code>Ctrl + F5</code><br>
&bull; Zoom In / Out / Reset: <code>Ctrl + Plus</code> / <code>Ctrl + Minus</code> / <code>Ctrl + 0</code></p>

<p><b>Spreadsheet Modelling Shortcuts (Excel / Google Sheets):</b><br>
&bull; Edit Active Cell: <code>F2</code><br>
&bull; Toggle Absolute Reference ($): <code>F4</code> (cycles A1 &rarr; $A$1 &rarr; A$1 &rarr; $A1)<br>
&bull; AutoSum Selected Range: <code>Alt + =</code><br>
&bull; Insert Current Date: <code>Ctrl + ;</code><br>
&bull; Fill Down / Fill Right: <code>Ctrl + D</code> / <code>Ctrl + R</code><br>
&bull; Format as Currency (£): <code>Ctrl + Shift + 4</code><br>
&bull; Format as Percentage (%): <code>Ctrl + Shift + 5</code></p>
</div>"""

DIGITAL_SKILLS_GLOSSARY = [
    ("Absolute Cell Reference ($A$1)", "A locked cell coordinate in a spreadsheet formula using dollar signs ($). It stays fixed on that exact cell when autofilled down a column."),
    ("Alt-Text (Alternative Text)", "A short written description added to an image or chart. A screen reader reads this aloud to visually impaired readers so they know what the picture displays."),
    ("Cloud Storage & Syncing", "Saving your files on secure internet servers (like OneDrive, Google Drive, or iCloud). Files update (sync) automatically across all your devices and are safe from loss."),
    ("Cybersecurity Hygiene", "Everyday security habits that protect your data, such as using strong passphrases, never sharing logins, locking your screen, and running software updates."),
    ("Data Protection / UK GDPR", "UK law that protects individuals' personal data (names, medical notes, bank details). Organisations must keep data confidential and report breaches within 72 hours."),
    ("DSE & Ergonomics", "Display Screen Equipment health rules for setting up your desk, chair, and monitor to avoid back, neck, and eye strain, including the 20-20-20 visual rest rule."),
    ("E-Commerce", "Buying, selling, or paying for goods and services over the internet, such as online shopping, booking tickets, or paying bills through secure payment systems."),
    ("File Hierarchy & Extensions", "Organising files into labelled folders and subfolders. File extensions (.docx, .xlsx, .pdf, .jpg) are codes after the dot that tell computers which software opens the file."),
    ("Multi-Factor Authentication (MFA)", "A security system that requires two steps to log in: your password PLUS a temporary code sent to your phone or app. Keeps accounts safe even if passwords leak."),
    ("Netiquette", "Polite and respectful rules of digital communication, such as using clear email subject lines, avoiding ALL CAPS (which feels like shouting), and muting on video calls."),
    ("Phishing", "A fake email or text pretending to be from a trusted company (like your bank or Royal Mail) to trick you into clicking a link, downloading a virus, or giving away passwords."),
    ("SSL / HTTPS & Padlock", "A locked padlock symbol and 'https://' in your browser showing that your connection is encrypted, scrambling your card numbers and passwords so thieves cannot steal them."),
    ("Subject Access Request (SAR)", "A legal right under UK GDPR allowing any individual to request a free copy of all personal records and data an organisation holds about them within 1 month.")
]

DIGITAL_SKILLS_INDEX = [
    ("A", [("Absolute cell references ($A$1)", "20, 66, 77"), ("Access permissions (View, Comment, Edit)", "28, 64"), ("Accessibility tools (Zoom, Screen Reader)", "4, 16, 24"), ("Alt-Text for images and diagrams", "16, 24, 72")]),
    ("B", [("Backup strategies (3-2-1 rule)", "4, 79"), ("BCC (Blind Carbon Copy) privacy rule", "28, 48, 52, 68"), ("Browser shortcuts & navigation", "82"), ("Budget spreadsheets & calculations", "20, 52, 66")]),
    ("C", [("Cell references & coordinates (B4)", "20, 77"), ("Cloud storage & syncing (OneDrive, Drive)", "4, 8, 64"), ("CRAAP test for source evaluation", "12, 74"), ("Cybersecurity essentials & passphrases", "44, 70, 78")]),
    ("D", [("Data Protection Act & UK GDPR", "44, 78"), ("Data validation dropdown lists", "66"), ("Digital footprint & online reputation", "44"), ("DSE workstation ergonomics (20-20-20 rule)", "44, 79")]),
    ("E", [("E-Commerce & secure online shopping", "36"), ("Email etiquette & professional register", "28, 68"), ("Excel / Sheets formulas (=SUM, =AVERAGE)", "20, 52, 66, 77"), ("Extensions for files (.pdf, .docx, .xlsx)", "8, 76")]),
    ("F", [("File folder hierarchy & nested folders", "8, 48, 64"), ("File naming standards & versions", "8, 48"), ("Fire exit alt-text & diagrams", "16, 72"), ("Formulas vs built-in functions", "20, 77")]),
    ("G", [("GOV.UK official public services", "40"), ("Green checkmark cloud sync icon", "8, 64")]),
    ("H", [("Hardware input & output peripherals", "4"), ("Heading styles (Heading 1, Heading 2)", "16, 72"), ("HTTPS & SSL padlock encryption", "36, 78")]),
    ("I", [("IF statements & logical conditions", "20, 52, 66"), ("Information Commissioner's Office (ICO)", "44, 78"), ("Input devices vs Output devices", "4")]),
    ("M", [("Margins & page setup (2.54 cm)", "16, 72"), ("Mocks 1-4 workplace scenarios", "48-63"), ("Multi-Factor Authentication (MFA / 2FA)", "44, 78, 79")]),
    ("N", [("Netiquette & online communication", "28, 32, 68"), ("Online healthcare & public portals", "40, 48")]),
    ("O", [("Operating Systems (Windows, macOS, ChromeOS)", "4, 8"), ("Order verification & digital receipts", "36")]),
    ("P", [("Page Breaks (Ctrl + Enter)", "16, 72"), ("Passphrases (three random words method)", "44, 79"), ("Phishing detection & red flags", "44, 70"), ("Presenter View in slide presentations", "24")]),
    ("Q", [("Quotation marks in search queries", "12, 74")]),
    ("R", [("Relative vs absolute cell references", "20, 66"), ("Reply All warnings & etiquette", "28, 68"), ("Restoring older versions (Version History)", "64")]),
    ("S", [('Search operators ("...", -, site:.gov.uk)', "12, 74"), ("Shortcuts matrix (OS, Browser, Sheets)", "82"), ("Six-by-six rule for clean slides", "24"), ("Solutions for Units 1-10 Drills", "80-81"), ("Solutions for Mocks 1-4", "81")]),
    ("T", [("Tables formatting & header rows", "16, 20"), ("To vs CC vs BCC address fields", "28, 68"), ("Transitions & animations on slides", "24"), ("Troubleshooting spreadsheet errors (#VALUE!, #REF!)", "77")]),
    ("U", [("Units 1-10 comprehensive study guides", "8-47")]),
    ("V", [("Version control in cloud documents", "8, 64"), ("Video conferencing etiquette & muting", "32"), ("Virtual backgrounds & background blur", "32")]),
    ("W", [("Window sharing vs entire desktop sharing", "32"), ("Word processing professional layout", "16, 72"), ("Workstation setup & posture", "44, 79")])
]


# =============================================================================
# 4. BKSB REMEDIATION WORKBOOK REFERENCE DATA
# =============================================================================

BKSB_GOLDEN_RULES = r"""<div style='font-size:10pt; line-height:1.4;'>
<p><b>Master Diagnostic Golden Rules (Maths &amp; English):</b><br>
&bull; <b>Rule 1 (Reverse Percentage):</b> Never multiply the final discounted price by the discount percent. Always divide by the decimal multiplier (1.00 − discount rate).<br>
&bull; <b>Rule 2 (Time in Calculations):</b> Minutes are not decimals! 45 minutes is 45/60 = 0.75 hours, NOT 0.45 hours.<br>
&bull; <b>Rule 3 (Units &amp; Precision):</b> Money answers must always have 2 decimal places (£14.50, never £14.5). State units on area (m²) and volume (m³).<br>
&bull; <b>Rule 4 (Circle Area vs Circumference):</b> Area = 3.142 × Radius² (squares the radius first). Circumference = 3.142 × Diameter. Never mix them up.<br>
&bull; <b>Rule 5 (Grouped Mean):</b> Always multiply interval midpoints by frequency before summing. Divide by the total frequency, never by the number of intervals.<br>
&bull; <b>Rule 6 (Fact vs Opinion):</b> A fact can be proved objectively with data or dates. An opinion contains value words ('best', 'should', 'terrible').<br>
&bull; <b>Rule 7 (Apostrophes of Possession):</b> Singular noun takes <code>'s</code> (the manager's car). Plural noun ending in 's' takes trailing apostrophe (the workers' canteen).<br>
&bull; <b>Rule 8 (Formal Tone &amp; Contractions):</b> In formal letters and reports, never use contractions (write <i>'do not'</i>, never <i>'don't'</i>).</p>
</div>"""

BKSB_GLOSSARY = [
    ("Algorithmic Marking", "Automated computer grading that marks an answer entirely incorrect if syntax, units, or decimal formatting deviate from the expected string."),
    ("Class Midpoint", "The central numerical value of a grouped class interval: (Lower bound + Upper bound) / 2."),
    ("Compound Fraction", "A numerical expression combining whole numbers and fractions (3 1/4), requiring conversion to improper fractions for multiplication."),
    ("Quick Starting Check", "An initial online baseline test determining a learner's current working level and identifying specific skill gaps."),
    ("Independent Event", "A probability scenario where the outcome of the first trial has zero influence on the outcome of the second trial."),
    ("Inverse Operation", "The opposite mathematical operation used to verify a calculation (e.g. division verifies multiplication)."),
    ("Process Error", "An error where an incorrect formula or strategy was selected, resulting in loss of method marks."),
    ("Rounding Prematurity", "Online assessment failure triggered when intermediate decimals are truncated early before the final calculation step."),
    ("Subject-Verb Concord Trap", "Online screening trap where prepositional phrases between a singular noun and its verb mislead candidates into picking a plural verb.")
]

BKSB_INDEX = [
    ("A", [("Algorithmic marking traps", "5, 6"), ("Apostrophe placement (omission/possession)", "42, 43"), ("Area & perimeter of L-shapes", "26, 27")]),
    ("B", [("BKSB diagnostic interface navigation", "5, 56–59"), ("BIDMAS / order of operations", "12, 13")]),
    ("C", [("Circle geometry (area vs circumference)", "28, 29"), ("Class midpoints in grouped mean", "36, 37"), ("Comma splices & run-ons", "40, 41")]),
    ("D", [("Decimal multiplication & division", "16, 17"), ("Density, mass & volume formulas", "34, 35")]),
    ("E", [("Estimated mean from grouped tables", "36, 37"), ("Error classification taxonomy", "6")]),
    ("F", [("Formal letter salutations & conventions", "48, 49"), ("Fractions of quantities & mixed numbers", "14, 15")]),
    ("G", [("Glossary & Golden Rules directory", "84")]),
    ("H", [("Homophones (their/there/they're)", "44, 45"), ("Hours & minutes decimal conversion", "32, 33")]),
    ("I", [("Independent events & combined probability", "38, 39"), ("Its vs it's traps", "42, 43")]),
    ("M", [("Modes M01–M16 (Maths failure modes)", "8–39"), ("Modes E17–E24 (English failure modes)", "40–55")]),
    ("N", [("Negative numbers, overdrafts & temperatures", "10, 11")]),
    ("P", [("Percentages: reverse & percentage change", "18–21"), ("Persuasive techniques & rhetoric", "50, 51"), ("Place value & significant figures", "8, 9"), ("Proofreading protocols & spelling", "52, 53")]),
    ("R", [("Ratio sharing & scale drawings", "22–25"), ("Gap-fixing tracking log", "7, 86"), ("Retry Drills (72 authentic questions)", "9–55")]),
    ("S", [("Sectional diagnostic papers (DP1–DP4)", "64–79"), ("Solutions for Modes 1–24 & DP1–DP4", "80–84"), ("Speed, distance & decimal time", "32, 33"), ("Subject-verb agreement", "46, 47"), ("Synthesising direct & indirect evidence", "48, 49")]),
    ("V", [("Volume & capacity of prisms & cylinders", "30, 31")])
]

# Solutions for all 24 BKSB Failure Modes (72 drills in total, strictly aligned to M01-M16 & E17-E24)
BKSB_STAGE2_SOLUTIONS = {
    1: [
        ("Mode 1 Solutions (M01): Place Value, Ordering Decimals &amp; Significant Figures",
         "<b>Drill 1.1:</b> Pad to 3 decimal places to compare: 0.082, 0.400, 0.190, 0.090, 0.305. Smallest to largest: <b>0.082, 0.09, 0.19, 0.305, 0.4</b>.<br>"
         "<b>Drill 1.2:</b> 4,728 to 1 s.f. (1st sig fig is 4; deciding digit 7 rounds up) = <b>5,000</b>. 0.00562 to 2 s.f. (1st sig fig is 5, 2nd is 6; deciding digit 2 keeps 6) = <b>0.0056</b>.<br>"
         "<b>Drill 1.3:</b> 0.0485 mm to 2 s.f. (1st sig fig is 4, 2nd is 8; deciding digit 5 rounds up) = <b>0.049 mm</b>.")
    ],
    2: [
        ("Mode 2 Solutions (M02): Negative Numbers, Overdrafts &amp; Temperature Drops",
         "<b>Drill 2.1:</b> Temperature rises by 11&deg;C from &minus;4&deg;C: &minus;4 + 11 = <b>7&deg;C (or +7&deg;C)</b>.<br>"
         "<b>Drill 2.2:</b> Starting balance &minus;&pound;420 + &pound;650 = +&pound;230. Less &pound;180 direct debit = <b>+&pound;50.00</b> (in credit by &pound;50.00).<br>"
         "<b>Drill 2.3:</b> Difference between +21&deg;C and &minus;22&deg;C: 21 &minus; (&minus;22) = 21 + 22 = <b>43&deg;C</b>.")
    ],
    3: [
        ("Mode 3 Solutions (M03): Order of Operations (BIDMAS / BODMAS)",
         "<b>Drill 3.1:</b> a) 15 + (5 &times; 4) = 15 + 20 = <b>35</b>; b) (18 &minus; 6) &divide; 3 = 12 &divide; 3 = <b>4</b>; c) 40 &minus; (2 &times; 3&sup2;) = 40 &minus; (2 &times; 9) = 40 &minus; 18 = <b>22</b>.<br>"
         "<b>Drill 3.2:</b> Multiply before adding: &pound;35 + (&pound;22 &times; 6) = &pound;35 + &pound;132 = <b>&pound;167.00</b>.<br>"
         "<b>Drill 3.3:</b> Brackets &amp; Indices first: 5 &times; (4 + 9) &minus; (10 &divide; 2) = (5 &times; 13) &minus; 5 = 65 &minus; 5 = <b>60</b>.")
    ],
    4: [
        ("Mode 4 Solutions (M04): Fractions of Quantities &amp; Mixed Number Arithmetic",
         "<b>Drill 4.1:</b> Dispatched = (720 &divide; 8) &times; 5 = 90 &times; 5 = 450 boxes. Remaining = 720 &minus; 450 = <b>270 boxes</b> (or 3/8 of 720 = 270).<br>"
         "<b>Drill 4.2:</b> 2 1/3 + 1 1/4 = 7/3 + 5/4 = (28 + 15)/12 = 43/12 = <b>3 7/12</b>.<br>"
         "<b>Drill 4.3:</b> 2 1/2 &minus; 3/4 = 5/2 &minus; 3/4 = 10/4 &minus; 3/4 = 7/4 = <b>1 3/4 m (or 1.75 m)</b>.")
    ],
    5: [
        ("Mode 5 Solutions (M05): Decimal Multiplication &amp; Dividing by Decimals",
         "<b>Drill 5.1:</b> a) 8 &times; 7 = 56, 3 decimal places &rarr; <b>0.056</b>; b) 15 &times; 4 = 60, 3 decimal places &rarr; <b>0.06</b>; c) Shift both by &times;100: 360 &divide; 9 = <b>40</b>.<br>"
         "<b>Drill 5.2:</b> Clear the decimal divisor (&times;10): 45 &divide; 1.5 = 450 &divide; 15 = <b>30 pieces</b>.<br>"
         "<b>Drill 5.3:</b> 1.45 &times; 30.5 = 44.225. Rounded to 2 decimal places = <b>&pound;44.23</b>.")
    ],
    6: [
        ("Mode 6 Solutions (M06): Reverse Percentages (Original Value)",
         "<b>Drill 6.1:</b> Multiplier = 1.00 &minus; 0.15 = 0.85. Original = 510 &divide; 0.85 = <b>&pound;600.00</b>. Check: 15% of &pound;600 = &pound;90; &pound;600 &minus; &pound;90 = &pound;510.<br>"
         "<b>Drill 6.2:</b> Multiplier = 1.20. Cost before VAT = 744 &divide; 1.20 = <b>&pound;620.00</b>.<br>"
         "<b>Drill 6.3:</b> Multiplier = 1.08. Original monthly fee = 43.20 &divide; 1.08 = <b>&pound;40.00</b>.")
    ],
    7: [
        ("Mode 7 Solutions (M07): Percentage Increase, Decrease &amp; Percentage Change",
         "<b>Drill 7.1:</b> Profit = &pound;207,000 &minus; &pound;180,000 = &pound;27,000. % Profit = (27,000 &divide; 180,000) &times; 100 = <b>15%</b>.<br>"
         "<b>Drill 7.2:</b> Decrease = 120 &minus; 102 = 18 miles. % Decrease = (18 &divide; 120) &times; 100 = <b>15%</b>.<br>"
         "<b>Drill 7.3:</b> Single multiplier for +18% is 1.18. &pound;350 &times; 1.18 = <b>&pound;413.00</b>.")
    ],
    8: [
        ("Mode 8 Solutions (M08): Ratio Sharing (Part-to-Part vs Part-to-Whole)",
         "<b>Drill 8.1:</b> Majority partner = 5 parts = &pound;15,000 &rarr; 1 part = 15,000 &divide; 5 = &pound;3,000. Other partner (3 parts) = 3 &times; 3,000 = <b>&pound;9,000.00</b>.<br>"
         "<b>Drill 8.2:</b> Total parts = 4 + 3 + 2 = 9. 1 part = &pound;450 &divide; 9 = &pound;50. Shares: <b>&pound;200, &pound;150, and &pound;100</b>.<br>"
         "<b>Drill 8.3:</b> Blue paint = 3 parts = 12 L &rarr; 1 part = 12 &divide; 3 = 4 L. Yellow paint (7 parts) = 7 &times; 4 = <b>28 litres</b>.")
    ],
    9: [
        ("Mode 9 Solutions (M09): Scale Drawings, Architectural Plans &amp; Map Ratios",
         "<b>Drill 9.1:</b> Real length = 9.2 &times; 50 = 460 cm = 4.6 m. Real width = 6.0 &times; 50 = 300 cm = 3.0 m. Perimeter = 2 &times; (4.6 + 3.0) = <b>15.2 m</b>. Area = 4.6 &times; 3.0 = <b>13.8 m&sup2;</b>.<br>"
         "<b>Drill 9.2:</b> Real distance = 4.8 &times; 25,000 = 120,000 cm = 1,200 m = <b>1.2 km</b>.<br>"
         "<b>Drill 9.3:</b> Convert 18 m to cm: 1,800 cm. Drawing length = 1,800 &divide; 200 = <b>9 cm</b>.")
    ],
    10: [
        ("Mode 10 Solutions (M10): Compound Area &amp; Perimeter of L-Shapes",
         "<b>Drill 10.1:</b> Perimeter (sum all 6 edges) = 12 + 9 + 5 + 4 + 7 + 5 = <b>42 m</b>. Area (split into 9 m &times; 5 m and 7 m &times; 5 m rectangles) = 45 + 35 = <b>80 m&sup2;</b> (or outer 12 &times; 9 = 108 minus cutout 7 &times; 4 = 28 &rarr; 80 m&sup2;).<br>"
         "<b>Drill 10.2:</b> Room area = 6.5 &times; 4.2 = 27.3 m&sup2;. Hearth = 1.5 &times; 0.8 = 1.2 m&sup2;. Carpet area = 27.3 &minus; 1.2 = <b>26.1 m&sup2;</b>.<br>"
         "<b>Drill 10.3:</b> Floor area = (5 &times; 3) + (4 &times; 2) = 15 + 8 = 23 m&sup2;. Cost = 23 &times; &pound;24.00 = <b>&pound;552.00</b>.")
    ],
    11: [
        ("Mode 11 Solutions (M11): Circle Geometry (&pi;r&sup2; vs &pi;d)",
         "<b>Drill 11.1:</b> Radius r = 1.4 m. Area = 3.14 &times; 1.4&sup2; = 3.14 &times; 1.96 = <b>6.15 m&sup2;</b> (6.1544 m&sup2;).<br>"
         "<b>Drill 11.2:</b> Diameter d = 70 cm. Circumference = 3.14 &times; 70 = <b>219.8 cm</b> (219.94 cm with 3.142). 10 turns = 2,198 cm = <b>21.98 m</b> (21.99 m with 3.142).<br>"
         "<b>Drill 11.3:</b> Curved arc = (3.14 &times; 8.0) &divide; 2 = 12.56 m. Add straight edge: 12.56 + 8.0 = <b>20.56 m</b> (20.57 m with 3.142).")
    ],
    12: [
        ("Mode 12 Solutions (M12): Volume &amp; Capacity of Prisms and Cylinders",
         "<b>Drill 12.1:</b> V = 3.14 &times; 0.4&sup2; &times; 1.2 = 3.14 &times; 0.16 &times; 1.2 = 0.60288 m&sup3;. Capacity = 0.60288 &times; 1,000 = <b>602.88 litres</b> (approx. 603 L).<br>"
         "<b>Drill 12.2:</b> Triangle area = 0.5 &times; 6 &times; 4 = 12 cm&sup2;. Volume = 12 &times; 50 = <b>600 cm&sup3;</b>.<br>"
         "<b>Drill 12.3:</b> Volume = 15 &times; 6 &times; 1.6 = 144 m&sup3;. Capacity = 144 &times; 1,000 = <b>144,000 litres</b>.")
    ],
    13: [
        ("Mode 13 Solutions (M13): Speed, Distance &amp; Time (Decimal Hours Trap)",
         "<b>Drill 13.1:</b> Time = 156 &divide; 48 = 3.25 hours. Convert 0.25 hrs: 0.25 &times; 60 = 15 mins &rarr; <b>3 hours 15 minutes</b>.<br>"
         "<b>Drill 13.2:</b> Duration 10:35 to 12:20 = 1 hr 45 mins = 1.75 hours. Speed = 95 &divide; 1.75 = <b>54.3 mph</b> (to 1 d.p.).<br>"
         "<b>Drill 13.3:</b> a) 1 + 45/60 = <b>1.75 hours</b>; b) 3 + 12/60 = <b>3.2 hours</b>; c) 40/60 = <b>0.667 hours (2/3 hr)</b>.")
    ],
    14: [
        ("Mode 14 Solutions (M14): Density, Mass, Volume &amp; Speed-Distance-Time",
         "<b>Drill 14.1:</b> Density = Mass &divide; Volume = 4.2 &divide; 0.0006 = <b>7,000 kg/m&sup3;</b>.<br>"
         "<b>Drill 14.2:</b> Time = 2 hours 45 minutes = 2.75 hours. Distance = Speed &times; Time = 48 &times; 2.75 = <b>132 miles</b>.<br>"
         "<b>Drill 14.3:</b> Volume = 4 &times; 0.2 &times; 0.15 = 0.12 m&sup3;. Mass = Density &times; Volume = 750 &times; 0.12 = <b>90 kg</b>.")
    ],
    15: [
        ("Mode 15 Solutions (M15): Estimated Mean from Grouped Frequency Tables",
         "<b>Drill 15.1:</b> Midpoints: 3 (&times;6=18), 8 (&times;14=112), 13 (&times;12=156), 18 (&times;8=144). Total fx = 430. Total f = 40. Mean = 430 &divide; 40 = <b>10.75</b>.<br>"
         "<b>Drill 15.2:</b> Midpoints: 4.5 (&times;15=67.5), 14.5 (&times;25=362.5), 24.5 (&times;10=245). Total fx = 675. Total f = 50. Mean = 675 &divide; 50 = <b>13.5 minutes</b>.<br>"
         "<b>Drill 15.3:</b> Exact individual data values are unknown inside grouped intervals, so the <b>class midpoint</b> approximates every value in that group.")
    ],
    16: [
        ("Mode 16 Solutions (M16): Combined Probability &amp; Independent Events",
         "<b>Drill 16.1:</b> P(both fail) = (1/50) &times; (1/100) = <b>1/5,000 (or 0.0002)</b>.<br>"
         "<b>Drill 16.2:</b> P(even) = 3/6 = 1/2. P(heads) = 1/2. P(even AND heads) = 1/2 &times; 1/2 = <b>1/4 (or 0.25)</b>.<br>"
         "<b>Drill 16.3:</b> P(Fail) = 1 &minus; P(Pass) = 1 &minus; 0.85 = <b>0.15 (15%)</b>.")
    ],
    17: [
        ("Mode 17 Solutions (E17): Comma Splices &amp; Run-On Sentences",
         "<b>Drill 17.1:</b> Fix 1 (Semicolon): <b>'The equipment arrived late; the project deadline was met.'</b> Fix 2 (Conjunction/Full stop): <b>'The equipment arrived late, but the project deadline was met.'</b> (or full stop before 'The project').<br>"
         "<b>Drill 17.2:</b> Comma splice before 'however': <b>'Staff attended the briefing; however, the new rota was not approved.'</b><br>"
         "<b>Drill 17.3:</b> Example: <b>'The safety audit finished ahead of schedule; every department passed without a single warning.'</b>")
    ],
    18: [
        ("Mode 18 Solutions (E18): Apostrophes of Omission vs Possession &amp; Its/It's",
         "<b>Drill 18.1:</b> Singular possession: <b>'The supervisor's report confirmed that the department's budget was approved.'</b><br>"
         "<b>Drill 18.2:</b> <b>'It's</b> (It is) essential that the vehicle has <b>its</b> (possessive) brakes inspected.'<br>"
         "<b>Drill 18.3:</b> Remove greengrocer's apostrophes from simple plurals: <b>'All drivers must return their keys to the office.'</b>")
    ],
    19: [
        ("Mode 19 Solutions (E19): Commonly Confused Homophones",
         "<b>Drill 19.1:</b> <b>affect</b> (verb meaning to influence).<br>"
         "<b>Drill 19.2:</b> <b>practise</b> (UK spelling for the verb 'to perform regularly').<br>"
         "<b>Drill 19.3:</b> <b>'They're</b> (They are) waiting in the reception for <b>their</b> (belonging to them) manager.'")
    ],
    20: [
        ("Mode 20 Solutions (E20): Subject-Verb Agreement with Collective Nouns",
         "<b>Drill 20.1:</b> <b>was</b> (with neither/nor, verb agrees with closest singular subject 'the supervisor').<br>"
         "<b>Drill 20.2:</b> <b>has</b> (true head noun subject is singular 'A delivery', not '50 parcels').<br>"
         "<b>Drill 20.3:</b> <b>'The list of candidate names is posted on the noticeboard.'</b> (Singular head noun 'list' takes 'is'.)")
    ],
    21: [
        ("Mode 21 Solutions (E21): Synthesising Direct &amp; Indirect Evidence Smoothly",
         "<b>Drill 21.1:</b> Embedded model: <b>Researchers warn that 'remote staff experience chronic professional isolation' when daily check-ins are neglected.</b><br>"
         "<b>Drill 21.2:</b> Paraphrase model: <b>Nearly three-quarters of surveyed businesses currently operate mixed home-and-office working arrangements.</b><br>"
         "<b>Drill 21.3:</b> Direct quoting reproduces exact words inside quotation marks; paraphrasing restates the idea in your own words and structure while crediting the source.")
    ],
    22: [
        ("Mode 22 Solutions (E22): Formal Letter Formatting &amp; Salutation Conventions",
         "<b>Drill 22.1:</b> Sender address &amp; date (top right); recipient name/address (left below); Subject line; salutation; body paragraphs; complimentary close; signature &amp; printed name.<br>"
         "<b>Drill 22.2:</b> a) 'Dear Councillor Sterling,' &rarr; <b>Yours sincerely</b> (named recipient). b) 'Dear Recruitment Manager,' &rarr; <b>Yours faithfully</b> (unnamed role).<br>"
         "<b>Drill 22.3:</b> Model subject line: <b>'Subject: Formal Complaint Regarding Persistent Route 42 Bus Delays'</b>.")
    ],
    23: [
        ("Mode 23 Solutions (E23): Persuasive Techniques, Rule of Three &amp; Emotive Tone",
         "<b>Drill 23.1:</b> Model: <b>'Flexible working hours boost staff morale, reduce commuting stress, and improve long-term retention.'</b><br>"
         "<b>Drill 23.2:</b> Model: <b>'How can the council claim to champion public health while shutting down the leisure centres families rely upon?'</b><br>"
         "<b>Drill 23.3:</b> Formal rewrite: <b>'The current canteen menu offers poor nutritional value at an unreasonable price for hardworking staff.'</b>")
    ],
    24: [
        ("Mode 24 Solutions (E24): Proofreading Protocols &amp; High-Frequency Spelling Slips",
         "<b>Drill 24.1:</b> 5 corrections: <b>'The government official recommended that every business update their [or its] fire safety plan.'</b> (government, official, recommended, business, their/its).<br>"
         "<b>Drill 24.2:</b> a) <b>accommodation</b>; b) <b>necessary</b>; c) <b>definitely</b>; d) <b>separate</b>.<br>"
         "<b>Drill 24.3:</b> Reading backwards sentence by sentence disrupts story flow so your eye catches surface spelling, punctuation, and grammar slips instead of reading what you intended.")
    ]
}

# Appended Solutions for Mock 7 & 8
MATHS_L2_MOCK_SOLUTIONS[7] = [
    ("Mock 7 &bull; Section A (Non-Calculator &bull; 16 Marks)",
     "<b>Q1. Workshop Overhaul Invoice [3m]:</b> 16 vans &times; (6 &times; &pound;8.40 + &pound;14.50) = 16 &times; &pound;64.90 = <b>&pound;1,038.40</b> [M1, M1, A1].<br>"
     "<b>Q2. Circular Skid Pan [3m]:</b> r = 28 &divide; 2 = 14 m. Area = 3.14 &times; 14&sup2; = 3.14 &times; 196 = <b>615.44 m&sup2;</b> [P1, M1, A1].<br>"
     "<b>Q3. Fractional Arithmetic [3m]:</b> 2<sup>3</sup>/<sub>8</sub> + 1<sup>1</sup>/<sub>4</sub> = <sup>19</sup>/<sub>8</sub> + <sup>10</sup>/<sub>8</sub> = <sup>29</sup>/<sub>8</sub> = <b>3<sup>5</sup>/<sub>8</sub></b> [M1, M1, A1].<br>"
     "<b>Q4. Reverse Fleet Discount [3m]:</b> &pound;102.00 = 85% (0.85). Original = 102 &divide; 0.85 = <b>&pound;120.00</b>. Check: 120 &times; 0.85 = &pound;102.00 [P1, A1, B1].<br>"
     "<b>Q5. Antifreeze Ratio [4m]:</b> Total parts = 2 + 5 = 7. 1 part = 84 &divide; 7 = 12 L. Antifreeze = 2 &times; 12 = <b>24 litres</b> [P1, M1, M1, A1]."),
    ("Mock 7 &bull; Section B (Calculator Permitted &bull; Part 1)",
     "<b>Q6. Diagnostic Mechanics Payroll [5m]:</b> (8 &times; 38.5 &times; &pound;17.20) + (2 &times; 40 &times; &pound;23.50) = &pound;5,297.60 + &pound;1,880.00 = <b>&pound;7,177.60</b> [P1, M1, P1, M1, A1].<br>"
     "<b>Q7. Workshop Floor Painting [5m]:</b> Net area = (24.5 &times; 16.0) &minus; (8.0 &times; 2.5) = 372 m&sup2;. Two coats = 744 m&sup2;. Tins = 744 &divide; 35 = 21.25 &rarr; 22 tins. Cost = 22 &times; &pound;48.50 = <b>&pound;1,067.00</b> [P1, M1, M1, M1, A1].<br>"
     "<b>Q8. MOT Estimated Mean [5m]:</b> Midpoints 32, 37, 42, 47. &Sigma;fx = 384 + 925 + 756 + 235 = 2,300, N = 60. Mean = 2,300 &divide; 60 = <b>38.3 minutes</b> [P1, M1, M1, M1, A1].<br>"
     "<b>Q9. Recovery Truck Fuel [4m]:</b> 340 &divide; 11.5 = 29.565 gal = 134.52 L &times; &pound;1.54 = <b>&pound;207.16</b> [P1, M1, M1, A1].<br>"
     "<b>Q10. Oil Tank Volume [5m]:</b> V = 3.142 &times; 1.1&sup2; &times; 2.4 = 9.124 m&sup3; = <b>9,124.4 litres</b> [P1, M1, M1, M1, A1]."),
    ("Mock 7 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
     "<b>Q11. Parts Margin [5m]:</b> Profit = 48,600 &minus; 31,800 = &pound;16,800. Margin = (&pound;16,800 &divide; &pound;48,600) &times; 100 = <b>34.6%</b> [P1, M1, M1, A1, B1].<br>"
     "<b>Q12. Combined Brake Reliability [5m]:</b> Both pass = 0.98 &times; 0.97 = <b>0.9506 (95.06%)</b> [P1, M1, M1, A1, B1].<br>"
     "<b>Q13. Tow Truck Arrival [4m]:</b> Time = 68 &divide; 48 = 1.417 hrs = 1 hr 25 mins. Arrival = 14:20 + 1h 25m = <b>15:45</b> [P1, M1, A1, B1].<br>"
     "<b>Q14. Wash-Bay Concrete Apron [5m]:</b> Area = &frac12;(9.0 + 6.0) &times; 4.0 = 30.0 m&sup2;. Volume = 30.0 &times; 0.15 = <b>4.5 m&sup3;</b>. Cost = 4.5 &times; &pound;120 = <b>&pound;540.00</b> [P1, M1, M1, M1, A1].<br>"
     "<b>Q15. Tyre Supplier Tender [5m]:</b> Supplier A = 40 &times; 110 &times; 0.88 = &pound;3,872.00. Supplier B = (40 &times; 105 &times; 0.95) + 60 = &pound;4,050.00. <b>Supplier A is cheaper by &pound;178.00</b> [P1, M1, P1, A1, B1].")
]

MATHS_L2_MOCK_SOLUTIONS[8] = [
    ("Mock 8 &bull; Section A (Non-Calculator &bull; 16 Marks)",
     "<b>Q1. Solar Equipment Invoice [3m]:</b> (28 &times; &pound;185) + (4 &times; &pound;420) = &pound;5,180 + &pound;1,680 = <b>&pound;6,860.00</b> [M1, M1, A1].<br>"
     "<b>Q2. Circular Turbine Base [3m]:</b> r = 3.5 m. Area = 3.14 &times; 3.5&sup2; = 3.14 &times; 12.25 = <b>38.47 m&sup2;</b> (38.465 m&sup2;) [P1, M1, A1].<br>"
     "<b>Q3. Mixed Numbers [3m]:</b> 3<sup>1</sup>/<sub>3</sub> + 2<sup>2</sup>/<sub>5</sub> = <sup>10</sup>/<sub>3</sub> + <sup>12</sup>/<sub>5</sub> = <sup>(50 + 36)</sup>/<sub>15</sub> = <sup>86</sup>/<sub>15</sub> = <b>5<sup>11</sup>/<sub>15</sub></b> [M1, M1, A1].<br>"
     "<b>Q4. Reverse Eco-Grant [3m]:</b> Subsidised 35% &rarr; Multiplier = 0.65. Original = &pound;5,525 &divide; 0.65 = <b>&pound;8,500.00</b> [P1, A1, B1].<br>"
     "<b>Q5. Solar Battery Distribution [4m]:</b> Total parts = 3 + 7 = 10. 1 part = 60 &divide; 10 = 6 kWh. EV charging = 7 &times; 6 = <b>42 kWh</b> [P1, M1, M1, A1]."),
    ("Mock 8 &bull; Section B (Calculator Permitted &bull; Part 1)",
     "<b>Q6. Green Installation Payroll [5m]:</b> (6 &times; 42 &times; &pound;22.50) + (2 &times; 45 &times; &pound;28.00) = &pound;5,670 + &pound;2,520 = <b>&pound;8,190.00</b> [P1, M1, P1, M1, A1].<br>"
     "<b>Q7. Roof Solar Panels [5m]:</b> Net area = (32.0 &times; 14.5) &minus; (2 &times; 6.0) = 452 m&sup2;. Panels = 452 &divide; 1.7 = 265.8 &rarr; <b>265 whole panels</b> [P1, M1, M1, M1, A1].<br>"
     "<b>Q8. Solar Generation Mean [5m]:</b> &Sigma;fx &divide; 50 = 1,220 &divide; 50 = <b>24.4 kWh</b> [P1, M1, M1, M1, A1].<br>"
     "<b>Q9. Electric Van Energy Cost [4m]:</b> Energy = 145 &divide; 3.8 = 38.16 kWh. Cost = 38.16 &times; &pound;0.24 = <b>&pound;9.16</b> [P1, M1, M1, A1].<br>"
     "<b>Q10. Buffer Tank Capacity [5m]:</b> V = 3.142 &times; 0.45&sup2; &times; 1.8 = 1.145 m&sup3; = <b>1,145.3 litres</b> [P1, M1, M1, M1, A1]."),
    ("Mock 8 &bull; Section B (Calculator Permitted &bull; Part 2 &bull; 48 Marks Total)",
     "<b>Q11. Efficiency Payback Margin [5m]:</b> Annual return = (&pound;5,400 &divide; &pound;16,800) &times; 100 = <b>32.1%</b> [P1, M1, M1, A1, B1].<br>"
     "<b>Q12. Combined Inverter Reliability [5m]:</b> P(both operational) = 0.97 &times; 0.96 = <b>0.9312 (93.12%)</b> [P1, M1, M1, A1, B1].<br>"
     "<b>Q13. Maintenance Trip Arrival [4m]:</b> Time = 112 &divide; 42 = 2.667 hrs = 2 hrs 40 mins. Arrival = 07:15 + 2h 40m = <b>09:55</b> [P1, M1, A1, B1].<br>"
     "<b>Q14. Wind Mast Concrete Plinth [5m]:</b> Volume = 3.5 &times; 3.5 &times; 0.8 = <b>9.8 m&sup3;</b>. Mass = 9.8 &times; 2,400 = 23,520 kg = <b>23.52 tonnes</b> [P1, M1, M1, M1, A1].<br>"
     "<b>Q15. Heat Pump Tender [5m]:</b> Contractor X = (8,200 &times; 0.92) + 150 = &pound;7,694.00. Contractor Y = 8,500 &times; 0.88 = &pound;7,480.00. <b>Contractor Y is cheaper by &pound;214.00</b> [P1, M1, P1, A1, B1].")
]

BKSB_WORKSHOP_SOLUTIONS = [
    ("Workshop Solutions (WS1&ndash;WS4): Interface &amp; Numeric Input Checks",
     "<b>WS1 (Multi-Field Pay Check):</b> Enter annual gross salary in field 1 and monthly net pay in field 2 with 2 decimal places (e.g. <code>28500.00</code> / <code>1942.50</code>) without repeating the printed &pound; sign.<br>"
     "<b>WS2 (Grid Scale Calibration):</b> 4 squares = 50 litres &rarr; 1 square = 50 &divide; 4 = <b>12.5 litres</b>. 7 squares = 7 &times; 12.5 = <b>87.5 litres</b>.<br>"
     "<b>WS3 (Reverse Check Syntax):</b> Type <code>392 / 14 = 28</code> (or <code>392 / 28 = 14</code>) using slash <code>/</code> for division.<br>"
     "<b>WS4 (Evacuation Sequence):</b> (1) Sound fire alarm &rarr; (2) Escort visitors via nearest exit &rarr; (3) Close fire doors behind you &rarr; (4) Complete roll call at assembly point."),
    ("Workshop Solutions (WS5&ndash;WS6): Maths Rapid Sprint Answers",
     "<b>WS5 (Number &amp; Finance):</b> 1) 15% off &pound;460: 460 &times; 0.85 = <b>&pound;391.00</b> (discount &pound;69.00). 2) Invoice + 20% VAT: 750 &times; 1.20 = <b>&pound;900.00</b>. 3) Share &pound;960 in 3:5: 1 part = &pound;120 &rarr; <b>&pound;360 and &pound;600</b>. 4) 3h 36m = 3 + 36/60 = <b>3.6 hours</b>.<br>"
     "<b>WS6 (Measures &amp; Geometry):</b> 1) r = 4 m &rarr; Area = 3.14 &times; 16 = <b>50.24 m&sup2;</b>. 2) Time = 150 &divide; 50 = <b>3 hours</b>. 3) V = 3.142 &times; 1&sup2; &times; 3 = 9.426 m&sup3; = <b>9,426 litres</b>. 4) Ladder = &radic;(4&sup2; + 3&sup2;) = &radic;25 = <b>5 m</b>."),
    ("Workshop Solutions (WS7&ndash;WS8): English SPaG &amp; Reading Sprint Answers",
     "<b>WS7 (SPaG &amp; Punctuation):</b> 1) <i>'The report was late; however, the data was accurate.'</i> (or use full stop / ', but'). 2) <i>'The trainees&rsquo; tools were inspected.'</i> (or <i>trainee&rsquo;s</i> for one trainee). 3) <i>'They&rsquo;re going to collect their passes.'</i> 4) <i>'We could not verify the records.'</i><br>"
     "<b>WS8 (Reading &amp; Synthesis):</b> 1) Fact = verifiable bus route delay percentage; Opinion = unfair/unacceptable value judgement. 2) 'Kicking the problem into the long grass' means deliberately delaying a difficult decision. 3) Use comparative link: <i>'Whereas Text A highlights cost savings, Text B warns of service cuts.'</i> 4) Bold headings, bullet points, or callout boxes.")
]

# Appended Solutions for BKSB Diagnostic Papers 1 to 4
BKSB_PAPERS_SOLUTIONS = {
    1: [
        ("Diagnostic Paper 1 Model Solutions (Maths Non-Calculator)",
         "<b>Q1. Warehouse Invoice:</b> (18 &times; &pound;14.80) + (5 &times; &pound;46.50) = &pound;266.40 + &pound;232.50 = &pound;498.90. Discount 10% = &pound;49.89. Total payable = &pound;498.90 - &pound;49.89 = <b>&pound;449.01</b>.<br>"
         "<b>Q2. Grain Silo Base Area:</b> Radius r = 2.5 m. Area = 3.14 &times; (2.5)&sup2; = 3.14 &times; 6.25 = <b>19.63 m&sup2;</b> (or 19.625 m&sup2;).<br>"
         "<b>Q3. Mixed Fractions:</b> 2 1/3 + 1 3/5 = 7/3 + 8/5 = (35 + 24)/15 = 59/15 = <b>3 14/15</b>.<br>"
         "<b>Q4. Reverse Discount:</b> &pound;280.00 ÷ 0.80 = <b>&pound;350.00</b>. Check: 350 &times; 0.80 = &pound;280.00.<br>"
         "<b>Q5. Concrete Ratio:</b> Ratio 1:2:4, total 7 parts of 2,100 kg. 1 part = 300 kg. Gravel = 4 &times; 300 = <b>1,200 kg</b>.<br>"
         "<b>Q6. Scale Conversion:</b> 8.4 cm &times; 50 = 420 cm = <b>4.2 metres</b>.<br>"
         "<b>Q7. Carton Division:</b> 1,485 ÷ 36 = 41.25 &rarr; <b>42 master cartons</b> required to hold all kits.")
    ],
    2: [
        ("Diagnostic Paper 2 Model Solutions (Maths Calculator)",
         "<b>Q1. Logistics Payroll:</b> (14 &times; 37.5 &times; &pound;11.44) + (3 &times; 40 &times; &pound;16.80) = &pound;6,006.00 + &pound;2,016.00 = <b>&pound;8,022.00</b>.<br>"
         "<b>Q2. Tarmac Resurfacing:</b> Net area = (28.0 &times; 15.5) - (4.0 &times; 3.0) = 434 - 12 = 422 m&sup2;. Bags = 422 ÷ 1.5 = 281.33 &rarr; 282 bags. Cost = 282 &times; &pound;18.20 = <b>&pound;5,132.40</b>.<br>"
         "<b>Q3. Estimated Mean Delivery Time:</b> Midpoints: 12 (8 &times; 12 = 96), 17 (18 &times; 17 = 306), 22 (16 &times; 22 = 352), 27 (8 &times; 27 = 216). Total fx = 970. N = 50. Mean = 970 ÷ 50 = <b>19.4 minutes</b>.<br>"
         "<b>Q4. Van Route Fuel:</b> 276 ÷ 46 = 6.0 gal &times; 4.55 = 27.3 L &times; &pound;1.52 = <b>&pound;41.50</b>.<br>"
         "<b>Q5. Cylindrical Tank Capacity:</b> 3.142 &times; 1.2&sup2; &times; 3.0 = 13.573 m&sup3; = <b>13,573 litres</b>.<br>"
         "<b>Q6. Operating Profit Margin:</b> Profit = &pound;36,400 - &pound;24,800 = &pound;11,600. Margin % = (&pound;11,600 ÷ &pound;36,400) &times; 100 = <b>31.9%</b>.<br>"
         "<b>Q7. Arrival Time:</b> 154 ÷ 44 = 3.5 hours = 3 hrs 30 mins. Departure = 11:35. Arrival = 11:35 + 3h 30m = <b>15:05</b>.<br>"
         "<b>Q8. Ramp Hypotenuse:</b> √(1.5&sup2; + 5.5&sup2;) = √(2.25 + 30.25) = √32.5 = <b>5.70 metres</b>.")
    ],
    3: [
        ("Diagnostic Paper 3 Model Solutions (English Reading)",
         "<b>Q1. Statistics from Text A:</b> &pound;45,000 average graduate debt and 91% employment completion rate for apprentices.<br>"
         "<b>Q2. Fact and Opinion in Text B:</b> Fact: Apprentices spend twenty percent of working hours in off-the-job training. Opinion: Training burdens on small employers are overwhelming.<br>"
         "<b>Q3. Tone in Text A:</b> Encouraging and authoritative, using data-driven arguments: <i>'superior workplace resilience, immediate technical capability.'</i><br>"
         "<b>Q4. Definition:</b> 'Universal panacea' means a cure-all or miraculous solution that solves every single problem.<br>"
         "<b>Q5. Comparative Impact on Employers:</b> Text A portrays apprentices as loyalty-building and productive assets. Text B presents small employers struggling with production loss and mentor diversion.<br>"
         "<b>Q6. Organisational Features:</b> Bold headline, subheadings, cited authority quotation (Marcus Bennett), and comparative paragraphs.<br>"
         "<b>Q7. Synthesis:</b> Funding mentorship subsidies directly to SMEs while retaining the levy support will safeguard both apprentice welfare and small business profitability.")
    ],
    4: [
        ("Diagnostic Paper 4 Model Solutions (English Writing)",
         "<b>Task 1 Model (Formal Recommendation Report):</b><br>"
         "Layout: To: Operations Director; From: Subi, Apprentice Coordinator; Date: 14 October 2026; Subject: Technical Trainee Mentorship Proposal.<br>"
         "Sections: 1. Purpose &amp; Executive Summary, 2. Productivity Benefits, 3. Workload Mitigation, 4. Strategic Recommendations.<br>"
         "Content highlights: Establishes a 2-hour protected Friday morning mentor slot, pairs trainees with senior mentors, and schedules quarterly progress reviews.<br><br>"
         "<b>Task 2 Model (Persuasive Careers Evening Speech):</b><br>"
         "Opening: 'Good evening students, parents, and teachers.' Captures attention by contrasting &pound;45,000 university debt against earning &pound;22,000 while training.<br>"
         "Rhetorical devices: Tri-colon ('skills for today, qualifications for tomorrow, and careers for life'), rhetorical question ('Why spend three years accumulating debt when you could be accumulating experience?').<br>"
         "Call to action: Directs students to speak with vocational advisors at the exhibition stands.")
    ]
}
