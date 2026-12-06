# -*- coding: utf-8 -*-
"""
books/a4/maths_l2_enriched_learn.py
=============================================================================
Enriched plain-English explanations, step-by-step methods, and second worked
examples for all 28 topics of MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf.
=============================================================================
"""

MATHS_L2_LEARN_ENRICHMENT = {
    1: {
        "concept": (
            "Large whole numbers up to 1,000,000 (one million) are built from place-value "
            "columns: Units, Tens, Hundreds, Thousands, Ten Thousands, and Hundred Thousands. "
            "Each column to the left is ten times larger than the column beside it. Breaking digits "
            "into groups of three from the right with commas or spaces makes long totals easy to read and compare accurately."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> To compare or order large numbers, count the digits first "
            "(more digits means a larger positive number). If two numbers have the same number of digits, "
            "compare them column by column from the leftmost column until you find a difference."
        ),
        "ex1_title": "Worked Example 1: Comparing &amp; Subtracting Large Totals",
        "ex2_title": "Worked Example 2: Reading Words into Figures &amp; Ordering",
        "ex2_q": "Write 'seven hundred and four thousand, and ninety-two' in figures, then order smallest first: 642,900; 649,200; 642,090.",
        "ex2_steps": [
            "Split into thousands (704) and units (092, keeping the leading zero for hundreds): <b>704,092</b>.",
            "Compare the hundreds-of-thousands and ten-thousands digits (all start with 64).",
            "Compare thousands (2 &lt; 9) then hundreds (090 &lt; 900): <b>642,090; 642,900; 649,200</b>.",
        ],
    },
    2: {
        "concept": (
            "Negative numbers measure values below zero, such as freezer temperatures, depths below "
            "ground level, or business bank overdrafts. On a number line, numbers get smaller as you "
            "move further left and larger as you move right—so -18 is colder and smaller than -4. "
            "Always pay close attention to minus signs before adding payments or subtracting debits."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Sketch a vertical thermometer or horizontal number line marked at 0. "
            "To cross zero, jump from your start number to 0 first, then use the remaining distance to step into positive or negative territory."
        ),
        "ex1_title": "Worked Example 1: Bank Overdraft &amp; Multiple Debits",
        "ex2_title": "Worked Example 2: Temperature Drop Across Zero",
        "ex2_q": "A cold-store unit is at +4.5&deg;C. A cooling cycle lowers the temperature by 19&deg;C. What is the new temperature, and how far is it from -20&deg;C?",
        "ex2_steps": [
            "Drop to zero first: 4.5&deg;C uses 4.5&deg;C of the 19&deg;C drop.",
            "Remaining drop below zero: 19 - 4.5 = 14.5&deg;C, giving a new temperature of <b>-14.5&deg;C</b>.",
            "Difference from -20&deg;C: 20 - 14.5 = <b>5.5&deg;C warmer</b> than -20&deg;C.",
        ],
    },
    3: {
        "concept": (
            "A fraction compares equal parts of a whole, where the denominator (bottom number) gives "
            "the size of each piece and the numerator (top number) counts how many pieces you have. "
            "You can only add or subtract fractions when they share the exact same denominator. "
            "Mixed numbers should be turned into top-heavy (improper) fractions before multiplying or dividing."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Multiply/divide: convert mixed numbers to improper fractions; for division, "
            "keep the first fraction, flip the second, and multiply. Add/subtract: find a common multiple for both denominators."
        ),
        "ex1_title": "Worked Example 1: Adding Mixed Numbers",
        "ex2_title": "Worked Example 2: Dividing Mixed Weights into Portions",
        "ex2_q": "A baker has 3 3/4 kg of icing and needs 3/8 kg for each celebration cake. How many whole cakes can be iced?",
        "ex2_steps": [
            "Convert 3 3/4 to an improper fraction: (3 &times; 4 + 3)/4 = 15/4 kg.",
            "Divide by 3/8 by flipping the second fraction and multiplying: 15/4 &times; 8/3 = 120/12.",
            "Simplify 120 &divide; 12 = <b>10 whole cakes</b>.",
        ],
    },
    4: {
        "concept": (
            "Percentage means 'out of 100', so 100% is the complete original amount (multiplier 1.00). "
            "Using a decimal multiplier turns two-step percentage increases and decreases into a single clean calculation. "
            "You should also be comfortable working out simple percentages like 10%, 5%, 1%, and 25% mentally for Section A."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Divide the percentage by 100 to turn it into a decimal. "
            "For an increase, add it to 1 (e.g. +15% &rarr; 1.15). For a discount or decrease, subtract it from 1 (e.g. -20% &rarr; 0.80)."
        ),
        "ex1_title": "Worked Example 1: Salary Percentage Increase",
        "ex2_title": "Worked Example 2: Percentage Change Between Two Values",
        "ex2_q": "Weekly orders at a depot grew from 320 parcels to 400 parcels. Calculate the percentage increase in weekly orders.",
        "ex2_steps": [
            "Find the actual increase: 400 - 320 = 80 extra parcels.",
            "Divide the change by the <b>original</b> amount: 80 &divide; 320 = 0.25.",
            "Multiply by 100 to convert to a percentage: 0.25 &times; 100 = <b>25% increase</b>.",
        ],
    },
    5: {
        "concept": (
            "In reverse percentage questions, the final price after a discount or VAT has ALREADY been applied, "
            "and you need to recover the original 100% value. A very common mistake is finding the percentage "
            "of the new price and adding or subtracting it—this fails because the new figure is not 100%."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Decide what percentage of the original price you are holding "
            "(after a 15% discount you have 85% = 0.85; with 20% VAT you have 120% = 1.20), then divide the given value by that multiplier."
        ),
        "ex1_title": "Worked Example 1: Original Price After Discount",
        "ex2_title": "Worked Example 2: Removing 20% VAT (Price Before Tax)",
        "ex2_q": "A tradesperson buys an extractor fan for &pound;198.00 including 20% VAT. What was the net cost before VAT?",
        "ex2_steps": [
            "Price with 20% VAT represents 100% + 20% = 120% of original cost (multiplier 1.20).",
            "Work backwards by dividing (never subtract 20% of &pound;198!): &pound;198.00 &divide; 1.20.",
            "Original pre-VAT price = <b>&pound;165.00</b> (Check: &pound;165 &times; 1.20 = &pound;198.00).",
        ],
    },
    6: {
        "concept": (
            "Simple interest pays the same fixed amount every year based only on the starting sum. "
            "Compound interest calculates each new year's percentage on the updated total, so growth speeds up over time. "
            "Depreciation works in the same repeated way, except the multiplier is less than 1 because the item loses value each year."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> For compound growth, multiply by (1 + rate)^years. For compound depreciation, "
            "multiply by (1 - rate)^years. Subtract the starting amount if the question asks only for total interest earned."
        ),
        "ex1_title": "Worked Example 1: Compound Savings Growth",
        "ex2_title": "Worked Example 2: Compound Asset Depreciation",
        "ex2_q": "A courier van costs &pound;24,000 new and depreciates by 15% each year. Calculate its resale value after 2 years.",
        "ex2_steps": [
            "Multiplier for 15% loss each year: 1 - 0.15 = 0.85.",
            "Apply over 2 years: &pound;24,000 &times; 0.85&sup2; = &pound;24,000 &times; 0.7225.",
            "Value after 2 years = <b>&pound;17,340.00</b>.",
        ],
    },
    7: {
        "concept": (
            "A ratio compares quantities part-for-part (written like 2 : 3 : 5) rather than out of a whole. "
            "Sometimes an exam gives you the combined total to split; other times it gives only one person's "
            "share, or the difference between two shares, and asks you to work out the rest."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> When given the whole total, add all ratio parts and divide to find 1 part. "
            "When given one person's share or the difference, divide that known number by its matching ratio part(s) to find 1 part."
        ),
        "ex1_title": "Worked Example 1: Splitting a Whole Total",
        "ex2_title": "Worked Example 2: Finding Amounts From One Share / Difference",
        "ex2_q": "Two partners split profits in the ratio 5 : 2. The larger share is &pound;1,800 MORE than the smaller share. Find total profit.",
        "ex2_steps": [
            "Find the difference in ratio parts: 5 - 2 = 3 parts represent &pound;1,800.",
            "Value of 1 part: &pound;1,800 &divide; 3 = &pound;600 per part.",
            "Total parts = 5 + 2 = 7 parts &rarr; 7 &times; &pound;600 = <b>&pound;4,200 total profit</b>.",
        ],
    },
    8: {
        "concept": (
            "Proportion tells us how two quantities change together. In direct proportion (like recipe weights "
            "or bulk pack prices), both values scale up or down by the same factor. In inverse proportion "
            "(like workers sharing a fixed job or speed and journey time), increasing one quantity decreases the other."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> For direct proportion and 'best buy' questions, find the cost or amount for 1 unit first. "
            "For inverse proportion, multiply the two linked numbers to find the constant total job, then divide by the new quantity."
        ),
        "ex1_title": "Worked Example 1: Inverse Proportion (Workers &amp; Days)",
        "ex2_title": "Worked Example 2: Direct Proportion &amp; Best Value",
        "ex2_q": "Paint is sold in 2.5-litre tins for &pound;18.50 or 4-litre tins for &pound;28.80. Which tin is better value per litre?",
        "ex2_steps": [
            "Cost per litre (2.5 L tin): &pound;18.50 &divide; 2.5 = <b>&pound;7.40 per litre</b>.",
            "Cost per litre (4 L tin): &pound;28.80 &divide; 4 = <b>&pound;7.20 per litre</b>.",
            "Conclusion: <b>The 4-litre tin is better value</b> (cheaper by 20p per litre).",
        ],
    },
    9: {
        "concept": (
            "Decimal place values extend to the right of the decimal point: tenths, hundredths, and thousandths. "
            "In real workplace tasks like checking invoices, payroll, and quotes, decimals must be lined up cleanly by the decimal point "
            "for addition or subtraction, and money answers should always show two decimal places at the very end."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Add or subtract vertically with decimal points aligned. When multiplying decimals without a calculator, "
            "ignore the points to multiply as whole numbers, then count the total decimal places in both starting numbers."
        ),
        "ex1_title": "Worked Example 1: Cabling Invoice + 20% VAT",
        "ex2_title": "Worked Example 2: Non-Calculator Decimal Multiplication &amp; Change",
        "ex2_q": "Calculate 3.4 &times; 1.8 without a calculator, then subtract the result from 10.00.",
        "ex2_steps": [
            "Multiply as whole numbers: 34 &times; 18 = (34 &times; 10) + (34 &times; 8) = 340 + 272 = 612.",
            "Count decimal digits in starting numbers (1 + 1 = 2 decimal places): <b>6.12</b>.",
            "Subtract from 10.00 with points lined up: 10.00 - 6.12 = <b>3.88</b>.",
        ],
    },
    10: {
        "concept": (
            "Maths expressions must be worked out in an agreed priority order so everyone reaches the same answer: "
            "Brackets first, then Indices (squares, cubes, and roots), then Division and Multiplication (left to right), "
            "and finally Addition and Subtraction (left to right). This also applies whenever you substitute values into workplace formulas."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Circle any Brackets and Indices first and evaluate them before doing any multiplying or adding. "
            "When substituting a negative or decimal into a formula like a&sup2; + b, put brackets around it first."
        ),
        "ex1_title": "Worked Example 1: Nested Formula Expression",
        "ex2_title": "Worked Example 2: Substituting into a Workplace Formula",
        "ex2_q": "Heating bill C (in &pound;) uses C = 25 + 0.18u + s&sup2;. Find C when u = 200 units and s = 4 hours.",
        "ex2_steps": [
            "Indices first: s&sup2; = 4&sup2; = 4 &times; 4 = 16.",
            "Multiply before adding: 0.18 &times; 200 = 36.",
            "Add terms left to right: 25 + 36 + 16 = <b>&pound;77.00</b>.",
        ],
    },
    11: {
        "concept": (
            "Estimation checks whether a calculator result is sensible before you trust it. "
            "Rounding every input number to 1 significant figure (one non-zero digit followed by zeros) gives a quick "
            "mental calculation you can run in seconds. You can also use rounding bounds to test whether a measurement still fits safely."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Keep only the first non-zero digit of each number and decide whether to round up (if the next digit is 5 or more) "
            "or leave unchanged (4 or less), turning all later digits into placeholder zeros before multiplying or dividing."
        ),
        "ex1_title": "Worked Example 1: 1 Significant Figure Cost Estimate",
        "ex2_title": "Worked Example 2: Division Estimate &amp; Plausibility Check",
        "ex2_q": "A manager calculates 784 &divide; 19.6 as 400. Use 1 significant figure estimation to check whether 400 is sensible.",
        "ex2_steps": [
            "Round numerator and denominator to 1 sig fig: 784 &rarr; 800, 19.6 &rarr; 20.",
            "Divide the rounded estimates: 800 &divide; 20 = <b>40</b>.",
            "Conclusion: <b>400 is not sensible</b> (wrong place value—the exact answer is ~40).",
        ],
    },
    12: {
        "concept": (
            "Level 2 maths tests conversions within the metric system (mm, cm, m, km; g, kg, tonnes; ml, litres) "
            "and between metric and imperial measures using given conversion factors. Remember that converting to a smaller unit "
            "gives a bigger number (multiply), while converting to a larger unit gives a smaller number (divide)."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Metric: 1 km = 1,000 m, 1 m = 100 cm = 1,000 mm; 1 tonne = 1,000 kg = 1,000,000 g; "
            "1 litre = 1,000 ml. Imperial rates (e.g. 5 miles &asymp; 8 km, 1 kg &asymp; 2.2 lbs, 1 foot &asymp; 30 cm) are used as ratio bridges."
        ),
        "ex1_title": "Worked Example 1: Imperial Stone &amp; Pounds to Kilograms",
        "ex2_title": "Worked Example 2: Miles to Kilometres &amp; Metric Multi-Step",
        "ex2_q": "A courier route is 65 miles long. Using 5 miles = 8 km, convert 65 miles into kilometres and metres.",
        "ex2_steps": [
            "Find how many 5-mile groups fit in 65 miles: 65 &divide; 5 = 13 groups.",
            "Multiply by 8 km per group: 13 &times; 8 = <b>104 km</b>.",
            "Convert kilometres to metres (&times; 1,000): 104 &times; 1,000 = <b>104,000 m</b>.",
        ],
    },
    13: {
        "concept": (
            "Compound measures combine two different measurements into a rate: Speed links Distance and Time, "
            "Density links Mass and Volume, and Pressure links Force and Area. The crucial trap with Speed is time "
            "formatting—45 minutes is 0.75 of an hour (three quarters), NOT 0.45 hours."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Write Speed = Distance &divide; Time and Density = Mass &divide; Volume. "
            "Convert minutes to decimal hours by dividing by 60 before dividing distance, or multiply hours &times; 60 to work in minutes."
        ),
        "ex1_title": "Worked Example 1: Average Speed With Minutes to Hours",
        "ex2_title": "Worked Example 2: Calculating Mass From Density &amp; Volume",
        "ex2_q": "A solid steel beam has volume 4,500 cm&sup3; and steel density 7.85 g/cm&sup3;. Find its mass in kilograms.",
        "ex2_steps": [
            "Rearrange Density = Mass &divide; Volume &rarr; Mass = Density &times; Volume.",
            "Multiply in grams: 7.85 &times; 4,500 = 35,325 g.",
            "Convert grams to kilograms (&divide; 1,000): 35,325 &divide; 1,000 = <b>35.325 kg</b> (35.3 kg to 1 d.p.).",
        ],
    },
    14: {
        "concept": (
            "Perimeter is the total boundary distance walked around the outside edge of a flat 2D shape. "
            "In L-shapes and T-shapes, two outer edges are often left unlabelled, so you must deduce them by comparing "
            "opposite parallel sides. Always check whether a gate opening or doorway must be subtracted from fencing or skirting."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Label every missing outer side by subtracting the shorter parallel side from the overall length or width. "
            "Never add an internal split line to a perimeter, and subtract any un-fenced gaps at the end."
        ),
        "ex1_title": "Worked Example 1: L-Shaped Yard With Two Missing Sides",
        "ex2_title": "Worked Example 2: Perimeter With Gap Subtraction &amp; Cost",
        "ex2_q": "A rectangular paddock is 32 m by 19 m with a 3.5 m wide access gate. Fencing rolls are 10 m long at &pound;28 per roll. Find the cost.",
        "ex2_steps": [
            "Full rectangle perimeter: 2 &times; (32 + 19) = 102 m.",
            "Subtract the 3.5 m gate opening: 102 - 3.5 = 98.5 m of fencing needed.",
            "Rolls needed: 98.5 &divide; 10 = 9.85 &rarr; round UP to 10 whole rolls &times; &pound;28 = <b>&pound;280.00</b>.",
        ],
    },
    15: {
        "concept": (
            "Circumference is simply the perimeter of a circle—the distance around its curved outer rim. "
            "It always equals pi (&pi; &asymp; 3.142) multiplied by the full width (diameter). "
            "When an exam gives you the radius (centre to edge) instead, remember to double it first, or add the straight closing edge on a semicircle."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Full circle perimeter: C = 3.142 &times; diameter (where d = 2 &times; r). "
            "Semicircle perimeter: half the curved edge (3.142 &times; d &divide; 2) PLUS the straight diameter edge (d)."
        ),
        "ex1_title": "Worked Example 1: Full Circular Roundabout",
        "ex2_title": "Worked Example 2: Semicircle Garden Border Perimeter",
        "ex2_q": "A semicircular patio has diameter 6 m. Calculate the total border length around both its curved arc and straight edge. (&pi; = 3.142)",
        "ex2_steps": [
            "Curved semicircular arc: (3.142 &times; 6) &divide; 2 = 18.852 &divide; 2 = 9.426 m.",
            "Do not forget the straight flat edge across the bottom: + 6 m.",
            "Total perimeter = 9.426 + 6 = <b>15.43 m</b> (to 2 d.p.).",
        ],
    },
    16: {
        "concept": (
            "Area measures the flat 2D space covered inside a boundary, in square units such as cm&sup2; or m&sup2;. "
            "Notice how a triangle is always half of a matching rectangle or parallelogram—which is why triangle area "
            "divides by 2 while rectangles and parallelograms do not. Never mix cm and m in the same multiplication."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Convert lengths to identical units first. Rectangle = l &times; w; Parallelogram = base &times; upright height; "
            "Triangle = (base &times; upright height) &divide; 2. Always check you use the 90&deg; height, never a sloping side."
        ),
        "ex1_title": "Worked Example 1: Triangular Roof Gable Area",
        "ex2_title": "Worked Example 2: Rectangle Area With Box Coverage",
        "ex2_q": "A rectangular hallway is 9 m long and 2.5 m wide. Carpet tiles come in boxes covering 3 m&sup2; each at &pound;24 per box. Find the cost.",
        "ex2_steps": [
            "Hallway area = 9 m &times; 2.5 m = 22.5 m&sup2;.",
            "Boxes required: 22.5 &divide; 3 = 7.5 &rarr; round UP to <b>8 whole boxes</b> (cannot buy half a box).",
            "Total cost: 8 &times; &pound;24 = <b>&pound;192.00</b>.",
        ],
    },
    17: {
        "concept": (
            "Real-world floorplans are rarely simple rectangles—they form L-shapes, trapeziums, or rooms with "
            "cutout pillars and staircases. By splitting a compound shape cleanly with a dashed line into separate "
            "rectangles and triangles, or applying the trapezium rule for one pair of parallel sides, every plan becomes straightforward."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Trapezium: add the two parallel edges, divide by 2 to average them, then multiply by the upright gap height. "
            "L-shapes: split into Shape A + Shape B, OR find the large outer rectangle and subtract the missing corner cutout."
        ),
        "ex1_title": "Worked Example 1: Trapezium Car Park Space",
        "ex2_title": "Worked Example 2: Composite L-Shape Using Cutout Method",
        "ex2_q": "An exhibition floor is 12 m by 10 m overall, with one rectangular corner cutout measuring 5 m by 4 m. Find the floor area.",
        "ex2_steps": [
            "Area of the full outer rectangle: 12 &times; 10 = 120 m&sup2;.",
            "Area of the missing corner cutout: 5 &times; 4 = 20 m&sup2;.",
            "Net floor area = 120 - 20 = <b>100 m&sup2;</b>.",
        ],
    },
    18: {
        "concept": (
            "Circle area depends on the radius (centre to edge), NOT the full diameter, and the radius is squared "
            "(radius &times; radius, never radius &times; 2!). If a problem cuts a circle out of a rectangular lawn or floor, "
            "work out both areas separately and subtract the circle from the outer shape."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> If given diameter, halve it first (r = d &divide; 2). Square r (r &times; r), multiply by 3.142. "
            "For a semicircle, divide the full circle area by 2."
        ),
        "ex1_title": "Worked Example 1: Full Circular Patio Area",
        "ex2_title": "Worked Example 2: Shaded Ring / Semicircle Area",
        "ex2_q": "A semicircular bay floor has diameter 8 m. Calculate the area of the semicircle in m&sup2; (&pi; = 3.142).",
        "ex2_steps": [
            "Halve diameter to find radius: r = 8 &divide; 2 = 4 m.",
            "Full circle area: 3.142 &times; 4&sup2; = 3.142 &times; 16 = 50.272 m&sup2;.",
            "Halve for semicircle: 50.272 &divide; 2 = <b>25.14 m&sup2;</b> (to 2 d.p.).",
        ],
    },
    19: {
        "concept": (
            "Total surface area is the combined outside skin area of every face on a 3D object—imagine how much "
            "wrapping paper or paint covers the whole solid. Drawing a flat net helps make sure no face is missed. "
            "Always read whether a container or bin is closed on top or open-topped."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Cuboid: double the sum of Front+Side+Top areas [2(lw + lh + wh)]. "
            "Cylinder: 2 circular ends (2 &times; &pi;r&sup2;) + curved rectangle (&pi; &times; d &times; h). Omit top circle if open."
        ),
        "ex1_title": "Worked Example 1: Closed Cylindrical Tank",
        "ex2_title": "Worked Example 2: Open-Topped Cuboid Crate",
        "ex2_q": "An open-topped wooden storage box is 1.2 m long, 0.8 m wide, and 0.5 m high. Find the exterior surface area to varnish.",
        "ex2_steps": [
            "Base only (no top lid): 1.2 &times; 0.8 = 0.96 m&sup2;.",
            "Two long sides: 2 &times; (1.2 &times; 0.5) = 1.20 m&sup2;. Two short ends: 2 &times; (0.8 &times; 0.5) = 0.80 m&sup2;.",
            "Total surface area = 0.96 + 1.20 + 0.80 = <b>2.96 m&sup2;</b>.",
        ],
    },
    20: {
        "concept": (
            "Volume measures the 3D capacity inside an object in cubic units (cm&sup3;, m&sup3;) or liquid litres. "
            "Every prism—whether rectangular, triangular, or circular (a cylinder)—follows one single master rule: "
            "find the area of its constant front cross-section, then multiply by its 3D depth or height."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Cross-Sectional Area &times; Length. Remember liquid capacity rules: "
            "1 cm&sup3; = 1 ml, 1,000 cm&sup3; = 1 litre, and 1 m&sup3; = 1,000 litres."
        ),
        "ex1_title": "Worked Example 1: Cuboid Swimming Pool Capacity",
        "ex2_title": "Worked Example 2: Cylindrical Tank Volume in Litres",
        "ex2_q": "A cylindrical oil drum has radius 0.4 m and height 1.25 m. Find its capacity in litres (&pi; = 3.142).",
        "ex2_steps": [
            "Circular cross-section area: 3.142 &times; 0.4&sup2; = 3.142 &times; 0.16 = 0.50272 m&sup2;.",
            "Multiply by cylinder height: 0.50272 &times; 1.25 = 0.6284 m&sup3;.",
            "Convert m&sup3; to litres (&times; 1,000): 0.6284 &times; 1,000 = <b>628.4 litres</b>.",
        ],
    },
    21: {
        "concept": (
            "Scale drawings shrink or enlarge real rooms, gardens, and maps using a fixed ratio like 1 : 50 or 1 : 25,000. "
            "Bearings give an exact compass direction as a three-figure angle measured clockwise from North. "
            "Whenever you convert a rectangle's dimensions using a map scale, convert both sides to real life BEFORE finding area."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Scale: Real = Plan &times; Scale Factor; Plan = Real &divide; Scale Factor. "
            "Bearings: always 3 digits from North clockwise; back bearing = add 180&deg; if under 180&deg;, or subtract 180&deg; if 180&deg; or more."
        ),
        "ex1_title": "Worked Example 1: Map Scale Ratio to Kilometres",
        "ex2_title": "Worked Example 2: Room Plan Scaling &amp; Back Bearing",
        "ex2_q": "A boat sails on bearing 065&deg;. What 3-figure bearing must it steer to sail straight back? Also convert 1.8 m to cm on a 1 : 50 plan.",
        "ex2_steps": [
            "Since 065&deg; &lt; 180&deg;, add 180&deg; for the reverse direction: 065&deg; + 180&deg; = <b>245&deg; back bearing</b>.",
            "Real length in cm: 1.8 m = 180 cm.",
            "Divide by scale factor 50: 180 &divide; 50 = <b>3.6 cm on the plan</b>.",
        ],
    },
    22: {
        "concept": (
            "Three averages describe typical values differently: the Mean shares the total equally across all items, "
            "the Median is the middle value once ordered, and the Mode is the most common value. Range is NOT an average—"
            "it measures spread and consistency (smaller range means more consistent results)."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Always write numbers in order smallest-to-largest first for Median and Range. "
            "When comparing two datasets in an exam, write one clear statement comparing the average (higher/lower) and one comparing the range (consistency)."
        ),
        "ex1_title": "Worked Example 1: Mean, Median, Mode &amp; Range",
        "ex2_title": "Worked Example 2: Combined Mean / Comparing Two Groups",
        "ex2_q": "Machine A has mean 52.0 mm, range 1.2 mm. Machine B has mean 52.2 mm, range 4.8 mm. Target is 52.0 mm. Which is better?",
        "ex2_steps": [
            "Average comparison: Machine A has mean 52.0 mm, matching the target exactly (closer than B's 52.2 mm).",
            "Consistency comparison: Machine A has a smaller range (1.2 mm vs 4.8 mm), so its output is more consistent.",
            "Conclusion: <b>Machine A is better</b> (both closer to target and more consistent).",
        ],
    },
    23: {
        "concept": (
            "When continuous measurements like waiting times or weights are grouped into class intervals (such as 0–10 or 10–20), "
            "we no longer see the individual raw numbers. Using the halfway midpoint of each group lets us estimate "
            "the total and divide by total frequency to calculate the estimated mean."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> 1. Find each group's Midpoint = (lower + upper) &divide; 2. 2. Multiply Midpoint &times; Frequency for every row. "
            "3. Divide the sum of (Midpoint &times; Frequency) by the TOTAL frequency (never divide by the number of table rows!)."
        ),
        "ex1_title": "Worked Example 1: Clinic Wait-Time Estimated Mean",
        "ex2_title": "Worked Example 2: Modal Class &amp; Median Group Check",
        "ex2_q": "Parcel weights: 0–2 kg (12), 2–4 kg (20), 4–6 kg (8). Find the estimated mean weight and identify the modal class.",
        "ex2_steps": [
            "Midpoints: 1, 3, 5. Products (f &times; mid): (12 &times; 1) + (20 &times; 3) + (8 &times; 5) = 12 + 60 + 40 = 112 kg.",
            "Total frequency = 12 + 20 + 8 = 40 parcels &rarr; Estimated mean = 112 &divide; 40 = <b>2.8 kg</b>.",
            "Highest frequency is 20, so the modal class interval is <b>2–4 kg</b>.",
        ],
    },
    24: {
        "concept": (
            "Scatter graphs plot two linked variables as points to check whether changing one affects the other. "
            "Points rising left-to-right show positive correlation; points falling left-to-right show negative correlation; "
            "random scatter means no correlation. Ignore isolated extreme points (outliers) when drawing a line of best fit."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Draw a single straight ruler line through the central trend of the points (leaving rough symmetry above and below). "
            "Move horizontally or vertically from the given axis to the line, then across to read the predicted value."
        ),
        "ex1_title": "Worked Example 1: Negative Correlation &amp; Line of Best Fit",
        "ex2_title": "Worked Example 2: Identifying Outliers &amp; Reading Predictions",
        "ex2_q": "On a scatter graph of revision hours vs test score, points follow a rising trend through (5, 52) and (15, 76), with one point at (14, 28). Interpret this.",
        "ex2_steps": [
            "Overall trend slopes upward left-to-right: <b>Positive correlation</b> (more hours generally means higher scores).",
            "Point (14, 28) sits far outside the main trend: it is an <b>outlier</b> and must be ignored when drawing the line of best fit.",
            "Halfway between 5 hrs (52) and 15 hrs (76), 10 hours predicts approximately <b>64 marks / %</b>.",
        ],
    },
    25: {
        "concept": (
            "Two-way tables organise frequencies across two categories at the same time—such as Age Group vs Test Result, "
            "or Shift Type vs Attendance. Every row adds horizontally to a right-hand total and every column adds vertically to a bottom total, "
            "meaning you can deduce missing boxes step by step like a number grid."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Start with any row or column that has only ONE missing number and subtract from its total. "
            "For conditional probability from a table ('given they passed...'), use ONLY that row or column total as the denominator."
        ),
        "ex1_title": "Worked Example 1: Completing Missing Two-Way Totals",
        "ex2_title": "Worked Example 2: Reading Conditional Probability From a Table",
        "ex2_q": "From 80 staff surveyed, 48 drive (30 full-time, 18 part-time) and 32 take the bus (10 full-time, 22 part-time). Find P(part-time | drives).",
        "ex2_steps": [
            "Identify the restricted denominator: question focuses only on staff who drive = 48 staff.",
            "Identify matching group inside drivers: part-time drivers = 18 staff.",
            "Write and simplify fraction: 18/48 = <b>3/8</b> (or <b>0.375 / 37.5%</b>).",
        ],
    },
    26: {
        "concept": (
            "A pie chart splits a full 360&deg; circle into sectors whose angles match each category's share of the total. "
            "Two-way exam questions go both directions: multiplying frequencies by the 'degrees per item' multiplier to draw sectors, "
            "or dividing a measured sector angle by 360&deg; to recover how many items it represents."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> To draw: Angle per item = 360&deg; &divide; Total frequency; Category angle = Frequency &times; Angle per item. "
            "To read back: Category count = (Sector angle &divide; 360&deg;) &times; Total frequency."
        ),
        "ex1_title": "Worked Example 1: Drawing Pie Chart Angles",
        "ex2_title": "Worked Example 2: Finding Real Frequency From a Sector Angle",
        "ex2_q": "In a pie chart of 240 customer reviews, the 'Very Satisfied' sector measures 150&deg;. How many customers chose 'Very Satisfied'?",
        "ex2_steps": [
            "Express the sector as a fraction of the full circle: 150&deg; / 360&deg; = 5/12.",
            "Multiply by total frequency: (5 &divide; 12) &times; 240 = 5 &times; 20.",
            "Customer count = <b>100 customers</b> (150 &divide; 1.5&deg; per review = 100).",
        ],
    },
    27: {
        "concept": (
            "Probability measures chance on a fixed scale from 0 (impossible) to 1 (certain), written as a fraction, "
            "decimal, or percentage—never as a ratio. When outcomes are based on past trials or inspections, the fraction "
            "is called relative frequency and can be multiplied by a future batch size to predict expected defects."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> P(event) = Favourable outcomes &divide; Total outcomes. All complementary events total 1, so P(not event) = 1 - P(event). "
            "Expected count = Probability &times; Number of future trials."
        ),
        "ex1_title": "Worked Example 1: Complementary Probability",
        "ex2_title": "Worked Example 2: Expected Frequency From Experimental Data",
        "ex2_q": "In 200 quality checks, 14 items are faulty. Estimate the probability of a faulty item and predict faults in a batch of 1,500 items.",
        "ex2_steps": [
            "Relative frequency (probability of fault): 14 &divide; 200 = 7/100 = <b>0.07 (7%)</b>.",
            "Multiply probability by future batch size: 0.07 &times; 1,500.",
            "Expected faulty items = <b>105 items</b>.",
        ],
    },
    28: {
        "concept": (
            "Probability tree diagrams map out two or more events happening one after another, showing every possible pathway. "
            "Each pair of connected branches from one node must add up to 1.0. You multiply probabilities as you travel ALONG "
            "a single path (AND rule), and add separate winning outcomes together at the end (OR rule)."
        ),
        "method": (
            "<b>Step-by-Step Method:</b> Step 1: Fill missing branch values using (1 - given probability). Step 2: Multiply along the path for combined probability. "
            "Step 3: For 'at least one', either add the 3 qualifying paths OR calculate 1 - P(neither occurs)."
        ),
        "ex1_title": "Worked Example 1: Both Independent Events Occurring",
        "ex2_title": "Worked Example 2: Probability of 'At Least One' Success",
        "ex2_q": "Two backup generators start with independent probabilities 0.90 (Gen A) and 0.80 (Gen B). Find the probability that AT LEAST ONE starts.",
        "ex2_steps": [
            "Find probability each fails: P(A fails) = 1 - 0.90 = 0.10; P(B fails) = 1 - 0.80 = 0.20.",
            "Multiply along the single failure branch (both fail): 0.10 &times; 0.20 = 0.02.",
            "Subtract from 1 for 'at least one succeeds': 1 - 0.02 = <b>0.98 (or 98%)</b>.",
        ],
    },
}
