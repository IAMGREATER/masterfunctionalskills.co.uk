#!/usr/bin/env python3
"""
build_all_shop_books.py
Generates official publication-grade Front Covers, Back Covers, and 3D Book Mockups
for ALL books in the Master Functional Skills shop.

Strictly adheres to the Level-Based & Subject Color Scheme:
• Entry Level 3: Rich Crimson & Cherry Red (#991b1b / #881337)
• Level 1 English: Deep Forest Teal Green (#0c4e45)
• Level 1 Maths: Distinct Vibrant Emerald / Jade Green (#047857)
• Level 2 English: Classic Oxford Royal Blue (#003366)
• Level 2 Maths: Distinct Deep Midnight Sapphire Navy (#002046 / #002855) with Sky Blue (#38bdf8)
• Digital Skills (EDSQ): High-Tech Cyber Midnight (#090d16) with Electric Neon Cyan (#00e5ff)
• SPaG Specialist: Imperial Royal Violet (#581c87) with Warm Gold
• BKSB Remediation: Electric Cobalt (#1d4ed8) & Safety Amber (#f59e0b)
• Mock Exam Packs: Official Exam Slate (#18181b)
"""

import os
import subprocess
from PIL import Image, ImageFilter, ImageDraw

PROJECT_DIR = "/home/subi/Nextcloud/Projects/masterfunctionalskills.co.uk"
BOOKS_IMG_DIR = os.path.join(PROJECT_DIR, "assets", "img", "books")
os.makedirs(BOOKS_IMG_DIR, exist_ok=True)

TEXTURE_WRITING = "/home/subi/Nextcloud/NVMe469GB/Work/Pearson Writing Guide/Cover Mockups/cover_writing_hands.jpg"
TEXTURE_E3_READING = TEXTURE_WRITING
TEXTURE_READING = os.path.join(PROJECT_DIR, "assets", "img", "book_photos", "classroom_studying_adults", "library_books.jpg")
TEXTURE_MATHS_E3 = os.path.join(BOOKS_IMG_DIR, "cover_maths_e3_calculations.png")
TEXTURE_MATHS_L1 = os.path.join(BOOKS_IMG_DIR, "cover_maths_l1_calculations.png")
TEXTURE_MATHS_L2 = os.path.join(BOOKS_IMG_DIR, "cover_maths_l2_calculations.png")
TEXTURE_DIGITAL = os.path.join(BOOKS_IMG_DIR, "cover_digital_tech_clean.png")
TEXTURE_BKSB = os.path.join(BOOKS_IMG_DIR, "cover_bksb_clean.png")
TEXTURE_SLC = os.path.join(BOOKS_IMG_DIR, "cover_slc_speaking_pan.jpg")

def get_book_texture(book):
    book_id = book.get("id", "").lower()
    if "maths_e3" in book_id:
        return TEXTURE_MATHS_E3
    elif "maths_l1" in book_id:
        return TEXTURE_MATHS_L1
    elif "maths" in book_id or "math" in book_id or "numeracy" in book_id:
        return TEXTURE_MATHS_L2
    elif "english_e3" in book_id:
        return TEXTURE_E3_READING
    elif "reading" in book_id:
        return TEXTURE_READING
    elif "slc" in book_id:
        return TEXTURE_SLC
    elif "digital" in book_id or "ict" in book_id:
        return TEXTURE_DIGITAL
    elif "bksb" in book_id or "skills_gap" in book_id:
        return TEXTURE_BKSB
    else:
        return TEXTURE_WRITING

BOOK_SPECS = [
    # =========================================================================
    # ENTRY LEVEL 3: RED / CRIMSON THEME (#991b1b / #881337)
    # =========================================================================
    {
        "id": "maths_e3_core",
        "level_num": "E3",
        "level_label": "ENTRY 3",
        "is_white": False,
        "bg_color": "#991b1b",          # Rich Crimson Red for Entry 3
        "accent_color": "#fbbf24",      # Warm Honey Gold
        "gold_accent": "#fde047",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS MATHEMATICS",
        "knockout_word": "FOUNDATIONS",
        "main_title_1": "MATHEMATICS",
        "main_title_2": "ENTRY 3",
        "subtitle": "Step-by-step visual numeracy foundations for Entry 3 candidates",
        "edition_badge": "ENTRY 3 CORE STUDY GUIDE • VISUAL STEPS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • ENTRY 3",
        "badge_pills": ["Entry 3 Curriculum", "Step-by-Step", "Number & Money", "Visual Models"],
        "back_heading": "Build solid number confidence and pass Entry 3 Maths",
        "back_desc": "Written for adult learners, apprentices, and students building everyday maths skills. Takes you step-by-step through whole numbers up to 1,000, adding, subtracting, multiplying, dividing with remainders, money, time, measures, shapes, and charts.",
        "key_features": [
            ("Dyslexia-Friendly Layout", "High-contrast visual models, chunked explanations, and generous font spacing."),
            ("Whole Numbers & Place Value", "Clear place value charts (Hundreds, Tens, Units) and number line jumps."),
            ("Everyday Practical Arithmetic", "Real-life calculations: shopping change, bus times, and measuring recipes."),
            ("Illustrated Step-by-Step Models", "Clear worked examples showing every calculation step simply."),
            ("8 Real-Life Workshops & 2 Practice Papers", "Hands-on everyday tasks and full practice papers with answers in the back.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Progress to Functional Skills Level 1:",
        "companion_note_text": "Once Entry 3 feels comfortable, move straight on to the <em>Maths Level 1 Core Study Guide</em> for Level 1."
    },
    {
        "id": "english_e3_core",
        "level_num": "E3",
        "level_label": "ENTRY 3",
        "is_white": False,
        "bg_color": "#881337",
        "accent_color": "#fde047",
        "gold_accent": "#fbbf24",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "LITERACY",
        "main_title_1": "ENGLISH SKILLS",
        "main_title_2": "ENTRY 3",
        "subtitle": "Clear sentence building, workplace reading, and everyday writing guide",
        "edition_badge": "ENTRY 3 CORE STUDY GUIDE • STEP-BY-STEP",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • ENTRY 3",
        "badge_pills": ["Entry 3 Topics", "Sentence Building", "Workplace Notes", "Spelling Rules"],
        "back_heading": "Build clear reading and writing skills with confidence",
        "back_desc": "A warm, plain-English guide for Entry 3 English learners. Covers joining sentences with linking words (and, but, because), everyday punctuation, common spelling words, and practical workplace emails, notes, and forms.",
        "key_features": [
            ("Step-by-Step Sentence Building", "Clear guides to writing complete, accurate sentences in plain English."),
            ("Practical Everyday Formats", "Short emails, workplace notes, messages, and filling out everyday forms."),
            ("Essential Punctuation", "Capital letters, full stops, question marks, and list commas made simple."),
            ("Common Test Spellings", "Memory tips and practice for the everyday words tested at Entry 3."),
            ("Workplace Reading & 2 Practice Papers", "Finding key facts in notices, timetables, and leaflets with answers in the back.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Ready for Level 1 English:",
        "companion_note_text": "Builds the everyday reading and writing confidence you need before moving on to the <em>English Level 1 Core Guides</em>."
    },

    # =========================================================================
    # LEVEL 1: GREEN THEME (Deep Teal Green for English, Emerald Jade for Maths)
    # =========================================================================
    {
        "id": "maths_l1_core",
        "level_num": "1",
        "level_label": "LEVEL 1",
        "is_white": False,
        "bg_color": "#047857",          # Distinct Vibrant Emerald / Jade Green for Maths L1
        "accent_color": "#facc15",      # Warm Golden Yellow
        "gold_accent": "#fde047",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS MATHEMATICS",
        "knockout_word": "MATHEMATICS",
        "main_title_1": "MATHEMATICS",
        "main_title_2": "CORE STUDY GUIDE",
        "subtitle": "A step-by-step visual guide to building confidence and passing Level 1 Maths",
        "edition_badge": "LEVEL 1 CORE STUDY GUIDE • VISUAL METHODS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 1",
        "badge_pills": ["Level 1 Topics", "37 Lessons", "Non-Calc & Calc", "Real-Life Scenarios"],
        "back_heading": "Build solid maths confidence and pass Level 1 Maths",
        "back_desc": "Written specifically for Level 1 learners. Breaks down tricky arithmetic into friendly, visual steps: place value, decimals, fractions of amounts, percentages, metric conversions, perimeter, area, volume, charts, and probability.",
        "key_features": [
            ("Visual, Dyslexia-Friendly Layout", "Clear diagrams, colour-coded arithmetic steps, and short plain-English explanations."),
            ("Section A Non-Calculator Skills", "Multiplication methods, division remainders, and fraction steps for Section A."),
            ("Everyday Practical Contexts", "Real-life problems: wages, train timetables, shopping discounts, tiling, and fencing."),
            ("Clear Step-by-Step Worked Examples", "Illustrated model answers showing how to set out your working clearly."),
            ("Key Formulas & Conversions", "Quick recall charts for length (mm/cm/m/km), weight (g/kg), capacity (ml/L), and time.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Pair with the Level 1 Companion Workbook:",
        "companion_note_text": "Strengthen your skills by pairing this Core Study Guide with the <em>Maths Level 1 Companion Workbook</em> for extra guided drills and practice papers."
    },
    {
        "id": "maths_l1_companion",
        "level_num": "1",
        "level_label": "LEVEL 1",
        "is_white": True,
        "bg_color": "#ffffff",
        "accent_color": "#047857",      # Matching Emerald Green accent
        "comp_accent": "#059669",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS MATHEMATICS",
        "knockout_word": "WORKBOOK",
        "main_title_1": "COMPANION",
        "main_title_2": "WORKBOOK",
        "subtitle": "Guided working boxes & real-life workplace maths practice",
        "edition_badge": "LEVEL 1 COMPANION WORKBOOK • STEPPED DRILLS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 1",
        "badge_pills": ["Guided Working Grids", "Real Scenarios", "Step-by-Step", "Answers Included"],
        "back_heading": "The supportive practice workbook for Level 1 Maths",
        "back_desc": "Designed to build learner confidence through step-by-step calculations. Removes maths stress with guided working grids, unit checkpoints, real-life tasks, and practice papers.",
        "key_features": [
            ("Guided Working Boxes", "Clear squared boxes that help you set out every step without feeling lost."),
            ("Real-Life Workplace Tasks", "Practical scenarios: hours and pay, stock-taking, decorating sizes, and household bills."),
            ("Essential Number Workouts", "Targeted drills for adding, subtracting, multiplying, dividing, and non-calculator fractions."),
            ("Clear Visual Charts & Tables", "Hands-on practice reading timetables, tally charts, pictograms, bar charts, and line graphs."),
            ("Worked Answers & Progress Check", "Step-by-step answers and a self-check progress grid included in the back.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT PRACTICE WORKBOOK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Use Alongside the Level 1 Core Study Guide:",
        "companion_note_text": "Learn the methods in the <em>Maths Level 1 Core Study Guide</em> first, then practice on your own in this Companion Workbook."
    },
    {
        "id": "level1_core",
        "level_num": "1",
        "level_label": "LEVEL 1",
        "is_white": False,
        "bg_color": "#0c4e45",
        "accent_color": "#ffe500",
        "gold_accent": "#facc15",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "WRITING",
        "main_title_1": "WRITING",
        "main_title_2": "SKILLS",
        "subtitle": "Clear layout guides, full model answers & 2 practice papers for Level 1",
        "edition_badge": "CORE STUDY GUIDE • 11 FORMATS & MODEL ANSWERS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 1",
        "badge_pills": ["11 Formats", "Model Answers", "SPaG Rules", "36 Marks Guide"],
        "back_heading": "Everything you need to pass Functional Skills English Level 1 Writing",
        "back_desc": "Written in plain English for learners preparing for Level 1 Writing. Takes you step-by-step through 11 everyday exam formats with 22 practice tasks, full annotated model answers, SPaG rules, and 2 practice papers.",
        "key_features": [
            ("11 Essential Writing Formats", "Articles, emails, formal letters, reports, incident logs, leaflets, reviews, feedback forms, forums, newsletters, and diary accounts."),
            ("11 Full Annotated Model Answers", "Step-by-step model responses inside official Level 1 word-count ranges (150–250 words)."),
            ("Targeted SPaG & Vocabulary Lists", "Clear Level 1 spelling tips, sentence punctuation rules, and workplace word banks."),
            ("Real Mark Breakdown (36 Marks)", "Clear guides to Composition (21 marks across 2 tasks) and SPaG (15 marks).")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Pair with the Level 1 Writing Companion Workbook:",
        "companion_note_text": "Practise independently with the <em>Level 1 Writing Companion Workbook</em> containing 22 unseen exam tasks, proofreading drills, and 4 practice papers."
    },
    {
        "id": "level1_companion",
        "level_num": "1",
        "level_label": "LEVEL 1",
        "is_white": True,
        "bg_color": "#ffffff",
        "accent_color": "#0c4e45",
        "comp_accent": "#0c4e45",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "PRACTICE",
        "main_title_1": "COMPANION",
        "main_title_2": "WORKBOOK",
        "subtitle": "22 unseen exam writing tasks, planning frames & 4 practice papers",
        "edition_badge": "LEVEL 1 COMPANION WORKBOOK • GUIDED PRACTICE",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 1",
        "badge_pills": ["22 Tasks", "4 Practice Papers", "Planning Frames", "Answer Key"],
        "back_heading": "Hands-on independent writing practice for Level 1 English",
        "back_desc": "Designed to go alongside the Level 1 Core Writing Guide. Offers 22 unseen exam-style writing tasks across 11 formats, 8 proofreading drills, and 4 timed practice papers with model answers in the back.",
        "key_features": [
            ("22 Unseen Writing Tasks (11 Formats)", "Two fresh workplace and everyday writing prompts for every Level 1 format."),
            ("4 Full Timed Practice Papers", "Realistic 60-minute exam papers (Task 1: 200–250 words; Task 2: 150–200 words) with model answers at the back."),
            ("Real 36-Mark Self-Check Grids", "Clear marking checklists for Composition (21 marks) and SPaG (15 marks)."),
            ("Planning Frames & Ruled Booklets", "Step-by-step planning grids and full A4 lined pages so you write comfortably.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT PRACTICE WORKBOOK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Use Alongside the Level 1 Core Writing Guide:",
        "companion_note_text": "Learn each format and study the annotated examples in the Core Guide first, then test yourself independently with these 22 tasks and 4 practice papers."
    },

    # =========================================================================
    # LEVEL 2: BLUE THEME (Classic Oxford Royal Blue for English, Deep Midnight Sapphire for Maths)
    # =========================================================================
    {
        "id": "maths_l2_core",
        "level_num": "2",
        "level_label": "LEVEL 2",
        "is_white": False,
        "bg_color": "#002046",          # Distinct Deep Midnight Sapphire Navy for Maths L2
        "accent_color": "#38bdf8",      # Electric Sky Blue
        "gold_accent": "#f59e0b",       # Warm Amber Gold
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS MATHEMATICS",
        "knockout_word": "MATHEMATICS",
        "main_title_1": "MATHEMATICS",
        "main_title_2": "CORE STUDY GUIDE",
        "subtitle": "All 28 Level 2 topics across 32 lessons with worked solutions and 2 practice exams",
        "edition_badge": "LEVEL 2 CORE STUDY GUIDE • WORKED SOLUTIONS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 2",
        "badge_pills": ["32 Lessons", "Sec A Non-Calc", "Sec B Calculator", "Worked Solutions"],
        "back_heading": "Everything you need to pass Functional Skills Maths Level 2",
        "back_desc": "A complete study guide for learners preparing for Functional Skills Maths Level 2. Build confidence with non-calculator arithmetic, multi-step problems, fractions, decimals, percentages, perimeter, area, volume, scatter graphs, and probability.",
        "key_features": [
            ("All 28 Level 2 Topics Across 32 Lessons", "Full coverage of Number, Measures & Shapes, and Handling Data aligned with the DfE Level 2 curriculum."),
            ("Section A Non-Calculator Methods", "Clear step-by-step arithmetic, column multiplication, long division, and fraction methods."),
            ("Section B Multi-Step Problems", "Guided breakdowns of multi-step real-life scenarios showing every calculation clearly."),
            ("Key Tips & Watch-Out Alerts", "Helpful alerts pointing out common mistakes, missing units, and rounding errors."),
            ("Worked Solutions & 2 Practice Papers", "Clear worked answers for every lesson, checkpoint, and full practice exam.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Pair with the Level 2 Companion Workbook:",
        "companion_note_text": "For extra hands-on practice, pair this Core Study Guide with the <em>Maths Level 2 Companion Workbook</em> containing stepped drills and working boxes."
    },
    {
        "id": "maths_l2_companion",
        "level_num": "2",
        "level_label": "LEVEL 2",
        "is_white": True,
        "bg_color": "#ffffff",
        "accent_color": "#002046",      # Sapphire Navy border
        "comp_accent": "#0284c7",      # Sky Blue accent
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS MATHEMATICS",
        "knockout_word": "WORKBOOK",
        "main_title_1": "COMPANION",
        "main_title_2": "WORKBOOK",
        "subtitle": "Stepped practice drills, diagrams & full working spaces",
        "edition_badge": "LEVEL 2 COMPANION WORKBOOK • STEPPED DRILLS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 2",
        "badge_pills": ["38 Worksheets", "Working Boxes", "Non-Calc & Calc", "Worked Solutions"],
        "back_heading": "The essential calculation practice workbook for Maths Level 2",
        "back_desc": "Designed to go alongside the Level 2 Core Study Guide. Gives you targeted drills, visual diagrams, and clear working boxes for every topic so you show every step clearly on exam day.",
        "key_features": [
            ("38 Topic Worksheets & Drills", "Real-life and workplace maths questions pitched at Level 2 exam standard."),
            ("Dedicated Working Boxes", "Clear squared workspaces helping you lay out every intermediate step neatly."),
            ("Targeted Practice Sections", "Focused practice for percentages, ratio, compound interest, volume, density, and charts."),
            ("Step-by-Step Worked Solutions", "Clear worked answers in the back showing how every answer and mark is reached."),
            ("Self-Check Progress Tracker", "Progress checklist to track your confidence across all topics before exam day.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT PRACTICE WORKBOOK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Use Alongside the Level 2 Core Study Guide:",
        "companion_note_text": "This Companion Workbook is designed to be used alongside the <em>Maths Level 2 Core Study Guide</em>. Learn the methods first, then practice them step by step here."
    },
    {
        "id": "level2_core",
        "level_num": "2",
        "level_label": "LEVEL 2",
        "is_white": False,
        "bg_color": "#003366",
        "accent_color": "#fbbf24",
        "gold_accent": "#f59e0b",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "WRITING",
        "main_title_1": "WRITING",
        "main_title_2": "SKILLS",
        "subtitle": "Clear layout guides, full model answers & 2 practice papers for Level 2",
        "edition_badge": "CORE STUDY GUIDE • 11 FORMATS & MODEL ANSWERS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 2",
        "badge_pills": ["11 Formats", "Model Answers", "Tone & SPaG", "36 Marks Guide"],
        "back_heading": "Everything you need to pass Functional Skills English Level 2 Writing",
        "back_desc": "A clear, practical guide for learners aiming for a solid pass at Level 2 (GCSE grade 4/C equivalent). Learn how to organise paragraphs, choose the right formal or friendly tone, and sharpen your SPaG across 11 key formats.",
        "key_features": [
            ("11 Key Level 2 Formats", "Articles, Emails, Formal Letters, Reports, Incident Reports, Leaflets, Reviews, Feedback Forms, Forums/Blogs, Newsletters & Diaries."),
            ("22 Exam-Style Practice Tasks", "Realistic UK workplace and everyday scenarios inside 200–300 word bands."),
            ("11 Full Annotated Model Answers", "Clear model answers showing how to meet official layout, tone, and paragraph goals."),
            ("Full Mark Breakdown (36 Marks)", "Clear guides for Composition & Effect (21 marks) and SPaG (15 marks).")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Pair with the Level 2 Writing Companion Workbook:",
        "companion_note_text": "Put every format into timed exam practice with the <em>Level 2 Writing Companion Workbook</em>."
    },
    {
        "id": "level2_companion",
        "level_num": "2",
        "level_label": "LEVEL 2",
        "is_white": True,
        "bg_color": "#ffffff",
        "accent_color": "#003366",
        "comp_accent": "#003366",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "PRACTICE",
        "main_title_1": "COMPANION",
        "main_title_2": "WORKBOOK",
        "subtitle": "22 unseen exam tasks, planning grids & 4 timed practice papers",
        "edition_badge": "LEVEL 2 COMPANION WORKBOOK • GUIDED PRACTICE",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 2",
        "badge_pills": ["22 Exam Tasks", "4 Practice Papers", "Planning Grids", "Answer Key"],
        "back_heading": "Independent timed writing practice for Level 2 English",
        "back_desc": "Built to pair with the Level 2 Core Writing Guide. Includes 22 fresh exam-style tasks across 11 formats, 8 proofreading upgrade drills, and 4 full 60-minute practice papers with model answers in the back.",
        "key_features": [
            ("22 Unseen Level 2 Tasks (11 Formats)", "Two fresh workplace and civic writing prompts for every format."),
            ("4 Full Timed Practice Papers", "Complete 60-minute test papers (Task 1: 250–300 words; Task 2: 200–250 words) with model answers at the back."),
            ("Clear 36-Mark Self-Check Matrix", "Track Composition (21 marks) and SPaG (15 marks) across every task and mock."),
            ("Audience, Purpose & Paragraph Planners", "Structured planning grids and full A4 lined pages for realistic timed writing.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT PRACTICE WORKBOOK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Use Alongside the Level 2 Core Writing Guide:",
        "companion_note_text": "Study the annotated models first in the Core Guide, then practise independently here."
    },
    {
        "id": "digital_skills",
        "level_num": "DFS",
        "level_label": "DFSQ E3 & L1",
        "is_white": False,
        "bg_color": "#090d16",
        "accent_color": "#00e5ff",
        "gold_accent": "#38bdf8",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "DIGITAL FUNCTIONAL SKILLS (DFSQ)",
        "knockout_word": "DIGITAL",
        "main_title_1": "DIGITAL SKILLS",
        "main_title_2": "PRACTICAL HANDBOOK",
        "subtitle": "Clear step-by-step handbook for Entry 3 & Level 1 Digital Functional Skills",
        "edition_badge": "PRACTICAL HANDBOOK • 5 NATIONAL SKILL AREAS",
        "spec_text": "NATIONAL DIGITAL STANDARDS • ENTRY 3 & LEVEL 1",
        "badge_pills": ["5 Skill Areas", "Real Screenshots", "Online Safety", "Practice Mocks"],
        "back_heading": "Build practical digital skills for work, study, and everyday life",
        "back_desc": "Mapped to the UK National Standards for Digital Functional Skills at Entry 3 and Level 1. Features real app screenshots, plain-English walkthroughs, and clearly badged Entry 3 and Level 1 practice tasks.",
        "key_features": [
            ("All 5 National Digital Skill Areas", "Using Devices & Handling Information, Creating & Editing, Communicating, Transacting, and Being Safe & Responsible Online."),
            ("Genuine Step-by-Step Screenshots", "Visual walkthroughs for files, folders, word processing, spreadsheets, emails, and cloud tools."),
            ("Everyday Online Safety", "Spotting scam emails and texts, strong passwords, 2-step sign-in checks, and UK privacy rules."),
            ("Clear E3 vs L1 Level Badges", "Separate Entry 3 and Level 1 depth markers on every unit and practical lab."),
            ("Practice Exams & Answer Key", "Realistic practical assessment papers aligned with UK awarding bodies.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT PRACTICAL HANDBOOK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Clear Entry 3 & Level 1 Support:",
        "companion_note_text": "Mapped directly to the UK Digital Functional Skills standards for adult learners, apprentices, and college students."
    },
    {
        "id": "spag_mastery",
        "level_num": "1 & 2",
        "level_label": "LEVELS 1 & 2",
        "is_white": False,
        "bg_color": "#581c87",
        "accent_color": "#fbbf24",
        "gold_accent": "#fde047",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "GRAMMAR",
        "main_title_1": "SPaG GUIDE",
        "main_title_2": "& DRILLS",
        "subtitle": "Fix common errors, use punctuation clearly, and write with confidence",
        "edition_badge": "STEP-BY-STEP HANDBOOK • 25 CORE UNITS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVELS 1 & 2",
        "badge_pills": ["25 Core Units", "150+ Drills", "Colons & Commas", "Workplace Words"],
        "back_heading": "Build accurate spelling, punctuation and grammar for exam success",
        "back_desc": "Over 40% of marks in Functional Skills English Writing depend on SPaG accuracy. This plain-English handbook explains every rule simply with clear before-and-after examples and practical drills.",
        "key_features": [
            ("25 Clear SPaG Units", "Fix comma splices, run-on sentences, subject-verb agreement, apostrophes, homophones, and tenses."),
            ("Clear Punctuation Guides", "Simple step-by-step rules for commas, apostrophes, colons, semicolons, and brackets."),
            ("150+ Quick Practice Sentences", "Spot and correct everyday mistakes in realistic workplace writing."),
            ("Helpful Word Lists", "Common exam spellings and clear linking words to improve flow."),
            ("Pre-Exam Proofreading Checklist", "A quick 5-minute checking routine so you keep easy marks.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Built for Level 1 and Level 2 Learners:",
        "companion_note_text": "Designed as a plain-English grammar companion alongside our Level 1 and Level 2 Writing Guides."
    },
    {
        "id": "bksb_remediation",
        "level_num": "L1 & L2",
        "level_label": "SKILLS GAP",
        "is_white": False,
        "bg_color": "#1d4ed8",
        "accent_color": "#f59e0b",
        "gold_accent": "#fbbf24",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "BKSB & ONEADVANCED SUPPORT SERIES",
        "knockout_word": "SKILLS GAP",
        "main_title_1": "BKSB & ONEADVANCED",
        "main_title_2": "SKILLS GAP WORKBOOK",
        "subtitle": "Two-stage practice workbook to close BKSB & OneAdvanced skills gaps",
        "edition_badge": "SKILLS GAP WORKBOOK • TWO-STAGE PRACTICE",
        "spec_text": "BKSB & ONEADVANCED SUPPORT • 2026/2027 EDITION",
        "badge_pills": ["Two-Stage Method", "24 Topic Modes", "Maths & English", "Exit Checks"],
        "back_heading": "Close skills check gaps and get ready for Level 2 success",
        "back_desc": "Written for apprentices and adult learners working through BKSB or OneAdvanced skills checks. Uses a clear Two-Stage Practice System: try Stage 1 questions on your own, then check step-by-step worked answers at the back.",
        "key_features": [
            ("24 High-Priority Gap Topics", "Focuses on the exact Maths and English question types learners miss most often on BKSB and OneAdvanced."),
            ("Stage 1: Independent Retry Sheets", "Fresh practice questions with generous squared and lined working spaces."),
            ("Stage 2: Clear Worked Answers", "Step-by-step tutor explanations, simple golden rules, and online input formatting tips."),
            ("Both Maths & English Included", "Covers numbers, fractions, percentages, shapes, charts, SPaG, and writing formats."),
            ("Readiness Practice Papers", "Final check papers to confirm you are ready for your Functional Skills exam.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT PRACTICE WORKBOOK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Two-Stage Confidence Builder:",
        "companion_note_text": "Used by adult learners, apprentices, and tutors across the UK to turn weak spots into exam strengths."
    },
    {
        "id": "mock_pack_maths_l2",
        "level_num": "2",
        "level_label": "MOCK PACK",
        "is_white": False,
        "bg_color": "#18181b",
        "accent_color": "#38bdf8",
        "gold_accent": "#fbbf24",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "EXAM PRACTICE PAPER SERIES",
        "knockout_word": "MOCK EXAMS",
        "main_title_1": "8 FULL EXAM PAPERS",
        "main_title_2": "MATHS LEVEL 2",
        "subtitle": "8 Section A (Non-Calc) & Section B (Calc) booklets with stepped mark schemes",
        "edition_badge": "PRACTICE EXAM PACK • 8 COMPLETE 64-MARK TESTS",
        "spec_text": "PEARSON EDEXCEL & CITY & GUILDS ALIGNED • LEVEL 2",
        "badge_pills": ["8 Full Papers", "Section A & B", "Visual Diagrams", "Stepped Solutions"],
        "back_heading": "Realistic timed Maths Level 2 practice papers with full worked solutions",
        "back_desc": "Contains 8 full 64-mark Functional Skills Maths Level 2 practice papers, matching real exam structure with Section A (Non-Calculator, 16 marks) and Section B (Calculator, 48 marks), clear diagrams, and full stepped solutions.",
        "key_features": [
            ("8 Complete 64-Mark Papers", "Section A (Non-Calculator, 25 mins, 16 marks) + Section B (Calculator, 1 hr 30 mins, 48 marks)."),
            ("Authentic Diagrams & Tables", "Clear scaled diagrams, 3D solids, grouped tables, and multi-step working boxes."),
            ("Full Stepped Mark Schemes", "Detailed [M], [A], and [P] method and accuracy mark breakdowns for all 8 papers."),
            ("Pass Mark & Check Guides", "Realistic pass-score targets and plain-English checking tips after every test."),
            ("Essential Formulas & Conversions", "Quick reference sheets inside the cover so key rules stay fresh.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT MOCK EXAM PACK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Complete Exam Readiness:",
        "companion_note_text": "Work through these 8 timed 64-mark papers to build speed, accuracy, and exam confidence."
    },
    {
        "id": "mock_pack_english_l2",
        "level_num": "2",
        "level_label": "MOCK PACK",
        "is_white": False,
        "bg_color": "#18181b",
        "accent_color": "#c084fc",
        "gold_accent": "#facc15",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "EXAM PRACTICE PAPER SERIES",
        "knockout_word": "MOCK EXAMS",
        "main_title_1": "6 FULL EXAM PAPERS",
        "main_title_2": "ENGLISH LEVEL 2",
        "subtitle": "6 Reading papers & 6 Writing papers (12 tasks) with full model answers",
        "edition_badge": "PRACTICE EXAM PACK • 6 READING & 6 WRITING TESTS",
        "spec_text": "PEARSON EDEXCEL & CITY & GUILDS ALIGNED • LEVEL 2",
        "badge_pills": ["6 Reading Tests", "6 Writing Tests", "Multi-Text Inserts", "Model Answers"],
        "back_heading": "Complete Level 2 Reading and Writing practice under real exam timing",
        "back_desc": "Contains 6 full Reading papers (3 texts each, 30 marks) and 6 full Writing papers (12 tasks, 36 marks each) with lined exam booklets, mark schemes, and full model answers.",
        "key_features": [
            ("6 Full Reading Papers (30 Marks Each)", "Realistic 3-text source inserts testing retrieval, comparison, tone, bias, and layout features."),
            ("6 Full Writing Papers (12 Tasks)", "Timed 2-task papers covering formal letters, emails, articles, reports, leaflets, and speeches."),
            ("Full Model Answers (Exam Word Counts)", "Complete pass-standard Writing models inside 200–250 and 250–300 word bands."),
            ("Clear 36-Mark & 30-Mark Guides", "Breakdown of Reading marks plus Writing Composition (21 marks) and SPaG (15 marks)."),
            ("Real Exam Timing", "Aligned to 60 minutes for Reading and 60 minutes for Writing.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT MOCK EXAM PACK",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Practise Real Exam Timing:",
        "companion_note_text": "Use these 6 complete Reading and Writing papers to practise pacing, source comparison, and timed writing."
    },
    {
        "id": "reading_l1_core",
        "level_num": "1",
        "level_label": "LEVEL 1",
        "is_white": False,
        "bg_color": "#064e3b",
        "accent_color": "#34d399",
        "gold_accent": "#fbbf24",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "READING",
        "main_title_1": "READING",
        "main_title_2": "SKILLS",
        "subtitle": "Step-by-step retrieval, layout features, fact vs opinion & 2 full mocks",
        "edition_badge": "LEVEL 1 CORE STUDY GUIDE • 2 FULL MOCK PAPERS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 1",
        "badge_pills": ["12 Core Topics", "Fact vs Opinion", "Layout Features", "2 Full Mocks"],
        "back_heading": "Everything you need to pass Functional Skills English Level 1 Reading",
        "back_desc": "Written in plain English for Level 1 learners. Builds step-by-step skills across all 12 Level 1 Reading topics using realistic workplace emails, notices, leaflets, and web articles, plus 2 complete 30-mark mock papers.",
        "key_features": [
            ("12 Level 1 Reading Topics", "Main ideas, finding key details, organisational features, word meanings, fact vs opinion, and comparing short texts."),
            ("Realistic Everyday Extracts", "Workplace emails, staff notices, health & safety sheets, travel boards, and articles."),
            ("2 Complete 30-Mark Mock Papers", "Built to match 60-minute exam timing, including paper dictionary exam guidance."),
            ("Clear Worked Answers", "Step-by-step mark guides showing where to find evidence in the text.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Complete Exam Preparation:",
        "companion_note_text": "Pair with the <em>Level 1 Writing Core Guide</em> and <em>SPaG Guide</em> for complete Level 1 English confidence."
    },
    {
        "id": "reading_l2_core",
        "level_num": "2",
        "level_label": "LEVEL 2",
        "is_white": False,
        "bg_color": "#3b0764",
        "accent_color": "#fde047",
        "gold_accent": "#fbbf24",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH",
        "knockout_word": "READING",
        "main_title_1": "READING",
        "main_title_2": "SKILLS",
        "subtitle": "Implicit meaning, bias, tone, comparing texts & 2 full mock exams",
        "edition_badge": "LEVEL 2 CORE STUDY GUIDE • 2 FULL MOCK PAPERS",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • LEVEL 2",
        "badge_pills": ["12 Core Topics", "Implicit & Bias", "Compare Texts", "2 Full Mocks"],
        "back_heading": "Everything you need to pass Functional Skills English Level 2 Reading",
        "back_desc": "A clear, practical study guide for Level 2 Reading. Covers hidden (implied) meaning, writer bias, tone and style, language features, comparing three source texts, and 2 complete mock papers with worked mark guides.",
        "key_features": [
            ("All 12 Level 2 Reading Skills", "Explicit vs implied meaning, spotting bias, tone, language techniques, layout, and multi-text comparison."),
            ("Comparing Texts Made Simple", "Step-by-step comparison tables to help you contrast Text A, Text B, and Text C clearly."),
            ("2 Complete Mock Exam Papers", "Authentic multi-text reading passages with ruled answer lines and clear timing plans."),
            ("Step-by-Step Mark Guides", "Clear sample answers and mark checklists for every question.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "Complete Exam Preparation:",
        "companion_note_text": "Pair with the <em>Level 2 Writing Core Guide</em> for full Level 2 English readiness."
    },
    {
        "id": "slc_mastery",
        "level_num": "E3–L2",
        "level_label": "E3 • L1 • L2",
        "is_white": False,
        "bg_color": "#083344",
        "accent_color": "#fbbf24",
        "gold_accent": "#fde68a",
        "series_title": "MASTER FUNCTIONAL SKILLS",
        "series_sub": "FUNCTIONAL SKILLS ENGLISH • SLC",
        "knockout_word": "SPEAKING",
        "main_title_1": "SPEAKING, LISTENING",
        "main_title_2": "& COMMUNICATING",
        "subtitle": "Presentations, Q&A, group discussions & printable cue-card toolkit (E3, L1 & L2)",
        "edition_badge": "COMPLETE GUIDE & PRINTABLE TOOLKIT • E3, L1 & L2",
        "spec_text": "FUNCTIONAL SKILLS CURRICULUM • ENTRY 3, LEVEL 1 & LEVEL 2",
        "badge_pills": ["E3–L2 Criteria", "5-Card Cue Kit", "Listening Grids", "Sample Scripts"],
        "back_heading": "Speak clearly, answer questions & pass Speaking, Listening & Communicating",
        "back_desc": "A plain-English practical guide and printable toolkit covering Entry 3, Level 1, and Level 2 SLC. Includes full talk models, group discussion transcripts, Teams/Zoom webcam tips, and tear-out cue cards and listening grids.",
        "key_features": [
            ("Entry 3, Level 1 & Level 2 Covered", "Clear step-by-step checklists for short talks, formal presentations, Q&A, and group discussions."),
            ("Printable 5-Card Cue Kit & Listening Grids", "Worked and blank 5-card presentation cards, 2-column listening grids, and research sheets."),
            ("Real Talk & Discussion Scripts", "Annotated examples showing how to signpost ideas, invite others in, and answer follow-up questions."),
            ("Online Webcam & Mock Exam Packs", "Practical camera/screen-share tips plus worked practice scenarios for Pearson Edexcel and Open Awards.")
        ],
        "omit_barcode": True,
        "footer_edition": "INDEPENDENT STUDY GUIDE",
        "back_badge_right": "MASTER FUNCTIONAL SKILLS EDITION",
        "publisher_sub": "Independent Revision &amp; Practice Guide &bull; United Kingdom",
        "companion_note_title": "All Three English Components:",
        "companion_note_text": "Use alongside our Reading and Writing Core Guides to prepare for every part of your Functional Skills English qualification."
    }
]

def generate_svg_barcode(isbn):
    return f'''
    <svg width="150" height="42" viewBox="0 0 150 42" xmlns="http://www.w3.org/2000/svg">
      <rect width="150" height="42" fill="#ffffff" rx="3"/>
      <rect x="10" y="3" width="2.5" height="27" fill="#1e293b"/>
      <rect x="14" y="3" width="1.5" height="27" fill="#1e293b"/>
      <rect x="18" y="3" width="3" height="27" fill="#1e293b"/>
      <rect x="23" y="3" width="1" height="27" fill="#1e293b"/>
      <rect x="26" y="3" width="4" height="27" fill="#1e293b"/>
      <rect x="32" y="3" width="1.5" height="27" fill="#1e293b"/>
      <rect x="36" y="3" width="2" height="27" fill="#1e293b"/>
      <rect x="41" y="3" width="3" height="27" fill="#1e293b"/>
      <rect x="46" y="3" width="1" height="27" fill="#1e293b"/>
      <rect x="50" y="3" width="3.5" height="27" fill="#1e293b"/>
      <rect x="56" y="3" width="1.5" height="27" fill="#1e293b"/>
      <rect x="60" y="3" width="2" height="27" fill="#1e293b"/>
      <rect x="65" y="3" width="3" height="27" fill="#1e293b"/>
      <rect x="70" y="3" width="1.5" height="27" fill="#1e293b"/>
      <rect x="74" y="3" width="4" height="27" fill="#1e293b"/>
      <rect x="80" y="3" width="1.5" height="27" fill="#1e293b"/>
      <rect x="84" y="3" width="2" height="27" fill="#1e293b"/>
      <rect x="88" y="3" width="3" height="27" fill="#1e293b"/>
      <rect x="94" y="3" width="1.5" height="27" fill="#1e293b"/>
      <rect x="98" y="3" width="4" height="27" fill="#1e293b"/>
      <rect x="104" y="3" width="2" height="27" fill="#1e293b"/>
      <rect x="108" y="3" width="1" height="27" fill="#1e293b"/>
      <rect x="112" y="3" width="3" height="27" fill="#1e293b"/>
      <rect x="117" y="3" width="2" height="27" fill="#1e293b"/>
      <rect x="122" y="3" width="3.5" height="27" fill="#1e293b"/>
      <rect x="128" y="3" width="1.5" height="27" fill="#1e293b"/>
      <rect x="132" y="3" width="2" height="27" fill="#1e293b"/>
      <rect x="136" y="3" width="3" height="27" fill="#1e293b"/>
      <text x="75" y="37" font-family="'Open Sans', Arial, sans-serif" font-size="7" font-weight="600" fill="#334155" text-anchor="middle">{isbn}</text>
    </svg>
    '''

def hex_to_rgba(hex_str, alpha):
    hex_str = hex_str.lstrip('#')
    if len(hex_str) == 3:
        hex_str = "".join([c*2 for c in hex_str])
    r = int(hex_str[0:2], 16)
    g = int(hex_str[2:4], 16)
    b = int(hex_str[4:6], 16)
    return f"rgba({r}, {g}, {b}, {alpha})"

def build_cover_html(book):
    is_white = book["is_white"]
    bg_color = book["bg_color"]
    accent = book["accent_color"]
    comp_accent = book.get("comp_accent", accent)
    
    if not is_white:
        body_text_color = "#ffffff"
        brand_color = accent
        level_badge_bg = accent
        level_badge_text = bg_color if bg_color not in ["#18181b", "#090d16"] else "#070d1e"
        edition_pill_border = accent
        edition_pill_text = accent
        edition_pill_bg = "rgba(0,0,0,0.3)"
        main_title_color = accent
        subtitle_color = "#ffffff"
        badge_pill_bg = "rgba(255, 255, 255, 0.12)"
        badge_pill_border = "rgba(255, 255, 255, 0.25)"
        badge_pill_text = "#ffffff"
        footer_border = "rgba(255, 255, 255, 0.2)"
        footer_text = "rgba(255, 255, 255, 0.8)"
        
        # Back cover
        back_bg = bg_color
        back_badge_color = accent
        back_headline_color = accent
        back_desc_color = "rgba(255, 255, 255, 0.92)"
        features_bg = "rgba(0, 0, 0, 0.22)"
        features_border = "rgba(255, 255, 255, 0.14)"
        features_title_color = accent
        feature_bullet_color = accent
        feature_text_color = "rgba(255, 255, 255, 0.92)"
        callout_bg = "rgba(255, 255, 255, 0.08)"
        callout_border = accent
        callout_title = accent
        callout_text = "rgba(255, 255, 255, 0.85)"
        back_footer_border = "rgba(255, 255, 255, 0.18)"
        publisher_text = "rgba(255, 255, 255, 0.7)"
        barcode_shadow = "0 6px 16px rgba(0, 0, 0, 0.4)"
        barcode_border = "none"
    else:
        body_text_color = "#1e293b"
        brand_color = comp_accent
        level_badge_bg = comp_accent
        level_badge_text = "#ffffff"
        edition_pill_border = comp_accent
        edition_pill_text = comp_accent
        edition_pill_bg = hex_to_rgba(comp_accent, 0.08)
        main_title_color = comp_accent
        subtitle_color = "#334155"
        badge_pill_bg = hex_to_rgba(comp_accent, 0.08)
        badge_pill_border = comp_accent
        badge_pill_text = comp_accent
        footer_border = "#cbd5e1"
        footer_text = "#64748b"
        
        # Back cover
        back_bg = "#ffffff"
        back_badge_color = comp_accent
        back_headline_color = comp_accent
        back_desc_color = "#334155"
        features_bg = "#f8fafc"
        features_border = "#e2e8f0"
        features_title_color = comp_accent
        feature_bullet_color = comp_accent
        feature_text_color = "#334155"
        callout_bg = hex_to_rgba(comp_accent, 0.07)
        callout_border = comp_accent
        callout_title = comp_accent
        callout_text = "#334155"
        back_footer_border = "#cbd5e1"
        publisher_text = "#64748b"
        barcode_shadow = "0 4px 12px rgba(0, 0, 0, 0.1)"
        barcode_border = "1px solid #cbd5e1"

    badge_pills_html = "".join([f'<div class="pill-badge">{p}</div>' for p in book["badge_pills"]])
    
    key_features_html = "".join([
        f'''<div class="feature-item">
          <div class="feature-bullet">&#10004;</div>
          <div class="feature-text"><strong>{title}:</strong> {desc}</div>
        </div>''' for title, desc in book["key_features"]
    ])

    texture_img = get_book_texture(book)
    bid = book["id"].lower()
    if "maths_e3" in bid:
        pat_img = f'<image href="file://{texture_img}" x="0" y="-22" width="1000" height="240" preserveAspectRatio="xMidYMid slice"/>'
    elif "bksb" in bid:
        pat_img = f'<image href="file://{texture_img}" x="0" y="-45" width="1000" height="286" preserveAspectRatio="xMidYMid slice"/>'
    elif "digital" in bid:
        pat_img = f'<image href="file://{texture_img}" x="0" y="-25" width="1000" height="246" preserveAspectRatio="xMidYMid slice"/>'
    elif "slc" in bid:
        pat_img = f'<image href="file://{texture_img}" x="0" y="-12" width="1000" height="220" preserveAspectRatio="xMidYMid slice"/>'
    else:
        pat_img = f'<image href="file://{texture_img}" x="0" y="-60" width="1000" height="316" preserveAspectRatio="xMidYMid slice"/>'

    if is_white:
        knockout_html = f'''
        <div class="knockout-container" style="filter: drop-shadow(0 10px 20px rgba(0, 0, 0, 0.12));">
          <svg class="knockout-svg" viewBox="0 0 1000 196" preserveAspectRatio="none">
            <defs>
              <pattern id="kw_pat_{book['id']}" patternUnits="userSpaceOnUse" width="1000" height="196">
                {pat_img}
              </pattern>
            </defs>
            <text x="0" y="170" font-family="'Oswald', sans-serif" font-weight="700" font-size="192" textLength="1000" lengthAdjust="spacingAndGlyphs" fill="none" stroke="#000000" stroke-width="3" stroke-linejoin="round">{book["knockout_word"]}</text>
            <text x="0" y="170" font-family="'Oswald', sans-serif" font-weight="700" font-size="192" textLength="1000" lengthAdjust="spacingAndGlyphs" fill="url(#kw_pat_{book['id']})">{book["knockout_word"]}</text>
          </svg>
        </div>
        '''
    else:
        stroke_attr = ""
        shadow_css = "filter: drop-shadow(0 14px 28px rgba(0, 0, 0, 0.6));"
        if book["id"] == "digital_skills":
            stroke_attr = ' stroke="#00e5ff" stroke-width="2.6" stroke-linejoin="round"'
            shadow_css = "filter: drop-shadow(0 0 18px rgba(0, 229, 255, 0.55));"
        elif book["id"] == "bksb_remediation":
            stroke_attr = ' stroke="#93c5fd" stroke-width="2.0" stroke-linejoin="round"'
            shadow_css = "filter: drop-shadow(0 10px 24px rgba(0, 0, 0, 0.55));"
        elif book["id"] == "slc_mastery":
            stroke_attr = ' stroke="#fbbf24" stroke-width="2.0" stroke-linejoin="round"'
            shadow_css = "filter: drop-shadow(0 8px 20px rgba(0, 0, 0, 0.55));"
        knockout_html = f'''
        <div class="knockout-container" style="{shadow_css}">
          <svg class="knockout-svg" viewBox="0 0 1000 196" preserveAspectRatio="none">
            <defs>
              <pattern id="kw_pat_{book['id']}" patternUnits="userSpaceOnUse" width="1000" height="196">
                {pat_img}
              </pattern>
            </defs>
            <text x="0" y="170" font-family="'Oswald', sans-serif" font-weight="700" font-size="192" textLength="1000" lengthAdjust="spacingAndGlyphs" fill="url(#kw_pat_{book['id']})"{stroke_attr}>{book["knockout_word"]}</text>
          </svg>
        </div>
        '''

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{book["series_title"]} - {book["main_title_1"]} {book["main_title_2"]}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bebas+Neue&family=Montserrat:wght@400;600;700;800;900&family=Open+Sans:wght@400;500;600;700&family=Oswald:wght@500;600;700&display=swap" rel="stylesheet">
<style>
  @page {{
    size: A4 portrait;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  body {{
    margin: 0;
    padding: 0;
    font-family: 'Open Sans', Arial, sans-serif;
    background: {bg_color};
    color: {body_text_color};
    -webkit-font-smoothing: antialiased;
  }}
  .cover-page {{
    width: 210mm;
    height: 297mm;
    page-break-after: always;
    break-after: page;
    position: relative;
    background-color: {bg_color};
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 18mm 18mm 16mm 18mm;
    overflow: hidden;
  }}
  .cover-page::before {{
    content: "";
    position: absolute;
    top: -120px;
    right: -120px;
    width: 450px;
    height: 450px;
    background: radial-gradient(circle, {hex_to_rgba(accent, 0.15)} 0%, transparent 70%);
    pointer-events: none;
  }}
  .front-header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
  }}
  .brand-block {{
    display: flex;
    flex-direction: column;
    gap: 4px;
  }}
  .series-title {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 900;
    font-size: 15pt;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: {brand_color};
  }}
  .series-sub {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
    font-size: 8.5pt;
    letter-spacing: 1.8px;
    text-transform: uppercase;
    color: {body_text_color};
    opacity: 0.9;
  }}
  .level-badge {{
    background: {level_badge_bg};
    color: {level_badge_text};
    padding: 6px 18px;
    border-radius: 20px;
    font-family: 'Montserrat', sans-serif;
    font-weight: 900;
    font-size: 9.5pt;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    box-shadow: 0 4px 12px rgba(0,0,0,0.18);
  }}
  .front-top {{
    position: relative;
    z-index: 2;
    padding-top: 2mm;
  }}
  .edition-pill {{
    display: inline-block;
    margin: 8px 0 0 0;
    padding: 4px 14px;
    border-radius: 4px;
    border: 1px solid {edition_pill_border};
    background: {edition_pill_bg};
    color: {edition_pill_text};
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 8pt;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    text-align: left;
  }}
  .knockout-container {{
    width: 100%;
    margin: 4mm 0 2mm 0;
    position: relative;
    z-index: 2;
  }}
  .knockout-svg {{
    width: 100%;
    height: 48mm;
    display: block;
    overflow: visible;
  }}
  .front-mid {{
    position: relative;
    z-index: 2;
    margin-bottom: 4mm;
  }}
  .title-group {{
    margin: 0;
    text-align: left;
  }}
  .main-title-1 {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 900;
    font-size: 44pt;
    line-height: 0.95;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: {main_title_color};
    margin: 0;
    text-align: left;
  }}
  .main-title-2 {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 900;
    font-size: 38pt;
    line-height: 1.0;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    color: {body_text_color};
    margin: 4px 0 0 0;
    text-align: left;
  }}
  .subtitle {{
    font-family: 'Open Sans', Arial, sans-serif;
    font-size: 13.5pt;
    font-weight: 600;
    color: {subtitle_color};
    margin: 14px 0 0 0;
    line-height: 1.4;
    max-width: 480px;
    text-align: left;
  }}
  .badge-pills-row {{
    display: flex;
    gap: 8px;
    margin-top: 16px;
    flex-wrap: wrap;
    justify-content: flex-start;
  }}
  .pill-badge {{
    background: {badge_pill_bg};
    border: 1px solid {badge_pill_border};
    color: {badge_pill_text};
    padding: 6px 14px;
    border-radius: 6px;
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
    font-size: 8pt;
    letter-spacing: 0.5px;
  }}
  .front-footer {{
    border-top: 1px solid {footer_border};
    padding-top: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .footer-spec {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
    font-size: 7.5pt;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: {footer_text};
  }}
  .footer-edition {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
    font-size: 7.5pt;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    color: {brand_color};
  }}

  /* BACK COVER STYLES */
  .back-cover {{
    background-color: {back_bg};
    color: {body_text_color};
  }}
  .back-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid {features_border};
    padding-bottom: 12px;
  }}
  .back-badge {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 900;
    font-size: 8.5pt;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: {back_badge_color};
  }}
  .back-headline {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 17pt;
    line-height: 1.25;
    color: {back_headline_color};
    margin: 16px 0 10px 0;
  }}
  .back-desc {{
    font-size: 9.5pt;
    line-height: 1.55;
    color: {back_desc_color};
    margin-bottom: 18px;
  }}
  .features-card {{
    background: {features_bg};
    border: 1px solid {features_border};
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 18px;
  }}
  .features-title {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 10pt;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: {features_title_color};
    margin-bottom: 12px;
  }}
  .feature-item {{
    display: flex;
    gap: 10px;
    margin-bottom: 9px;
    font-size: 8.8pt;
    line-height: 1.45;
    color: {feature_text_color};
  }}
  .feature-item:last-child {{
    margin-bottom: 0;
  }}
  .feature-bullet {{
    color: {feature_bullet_color};
    font-weight: 900;
  }}
  .companion-callout {{
    background: {callout_bg};
    border-left: 3.5px solid {callout_border};
    padding: 12px 14px;
    border-radius: 4px;
    margin-bottom: 16px;
  }}
  .companion-callout-title {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 8.8pt;
    color: {callout_title};
    margin-bottom: 4px;
  }}
  .companion-callout-text {{
    font-size: 8.2pt;
    line-height: 1.45;
    color: {callout_text};
  }}
  .back-footer {{
    border-top: 1px solid {back_footer_border};
    padding-top: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .publisher-block {{
    font-size: 7.8pt;
    color: {publisher_text};
    line-height: 1.4;
  }}
  .barcode-wrapper {{
    box-shadow: {barcode_shadow};
    border: {barcode_border};
    border-radius: 4px;
    overflow: hidden;
  }}
</style>
</head>
<body>

<!-- FRONT COVER -->
<div class="cover-page">
  <div class="front-top">
    <div class="front-header">
      <div class="brand-block">
        <div class="series-title">{book["series_title"]}</div>
        <div class="series-sub">{book["series_sub"]}</div>
      </div>
      <div class="level-badge">{book["level_label"]}</div>
    </div>
    <div class="edition-pill">{book["edition_badge"]}</div>
  </div>

  {knockout_html}

  <div class="front-mid">
    <div class="title-group">
      <h1 class="main-title-1">{book["main_title_1"]}</h1>
      <h2 class="main-title-2">{book["main_title_2"]}</h2>
    </div>
    <p class="subtitle">{book["subtitle"]}</p>
    <div class="badge-pills-row">
      {badge_pills_html}
    </div>
  </div>

  <div class="front-footer">
    <div class="footer-spec">{book["spec_text"]}</div>
    <div class="footer-edition">{book.get("footer_edition", "OFFICIAL STUDY MANUAL")}</div>
  </div>
</div>

<!-- BACK COVER -->
<div class="cover-page back-cover">
  <div class="back-top">
    <div class="back-header">
      <div class="back-badge">{book["series_title"]} &bull; {book["level_label"]}</div>
      <div class="back-badge">{book.get("back_badge_right", "OFFICIAL PUBLICATION")}</div>
    </div>
    <h3 class="back-headline">{book["back_heading"]}</h3>
    <p class="back-desc">{book["back_desc"]}</p>
  </div>

  <div class="features-card">
    <div class="features-title">Inside This Publication</div>
    {key_features_html}
  </div>

  <div class="companion-callout">
    <div class="companion-callout-title">{book["companion_note_title"]}</div>
    <div class="companion-callout-text">{book["companion_note_text"]}</div>
  </div>

  <div class="back-footer">
    <div class="publisher-block">
      <strong>Published by Master Functional Skills</strong><br>
      {book.get("publisher_sub", "Independent Revision &amp; Practice Guide &bull; United Kingdom")}<br>
      masterfunctionalskills.co.uk &bull; United Kingdom
    </div>
    {"" if book.get("omit_barcode") else f'<div class="barcode-wrapper">{generate_svg_barcode(book["isbn"])}</div>'}
  </div>
</div>

</body>
</html>
'''
    return html

def create_3d_mockup(front_cover_png_path, output_3d_png_path, is_white=False):
    """
    Creates a photorealistic 3D angled standing book mockup with spine depth,
    page ridges, cast ambient shadow, and glossy highlight.
    """
    if not os.path.exists(front_cover_png_path):
        print(f"Error: {front_cover_png_path} not found for 3D mockup")
        return

    front = Image.open(front_cover_png_path).convert("RGBA")
    
    canvas_w = 800
    canvas_h = 960
    canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))

    book_w = 520
    book_h = int(book_w * (front.height / front.width))
    front_scaled = front.resize((book_w, book_h), Image.Resampling.LANCZOS)

    spine_w = 42
    
    # 1. Cast Floor & Ambient Shadow
    shadow_layer = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow_layer)
    s_draw.ellipse([80, canvas_h - 130, canvas_w - 60, canvas_h - 40], fill=(7, 13, 30, 160))
    s_draw.polygon([
        (130, canvas_h - 140),
        (canvas_w - 70, canvas_h - 140),
        (canvas_w - 30, canvas_h - 60),
        (170, canvas_h - 60)
    ], fill=(7, 13, 30, 130))
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(24))
    canvas.paste(shadow_layer, (0, 0), shadow_layer)

    # 2. Book Spine Layer
    spine_x = 135
    spine_y = 110
    
    spine_img = Image.new("RGBA", (spine_w, book_h), (0, 0, 0, 0))
    sp_draw = ImageDraw.Draw(spine_img)
    
    edge_sample = front_scaled.crop((0, 0, 10, book_h)).resize((1, 1)).getpixel((0, 0))
    base_r, base_g, base_b = edge_sample[:3]
    
    for x in range(spine_w):
        factor = 0.45 + 0.55 * (x / spine_w)
        r = int(base_r * factor)
        g = int(base_g * factor)
        b = int(base_b * factor)
        sp_draw.line([(x, 0), (x, book_h)], fill=(r, g, b, 255))
    
    sp_draw.line([(spine_w - 1, 0), (spine_w - 1, book_h)], fill=(255, 255, 255, 50))
    sp_draw.line([(0, 0), (0, book_h)], fill=(0, 0, 0, 100))

    canvas.paste(spine_img, (spine_x, spine_y), spine_img)

    # 3. Front Cover Layer with Sheen
    front_x = spine_x + spine_w
    front_y = spine_y
    
    front_with_sheen = front_scaled.copy()
    f_draw = ImageDraw.Draw(front_with_sheen)
    f_draw.line([(0, 0), (0, book_h)], fill=(0, 0, 0, 110), width=2)
    f_draw.line([(3, 0), (3, book_h)], fill=(255, 255, 255, 80), width=1)
    f_draw.line([(8, 0), (8, book_h)], fill=(0, 0, 0, 45), width=2)

    canvas.paste(front_with_sheen, (front_x, front_y), front_with_sheen)

    # 4. Top Page Edge
    top_edge = Image.new("RGBA", (book_w + spine_w, 20), (0, 0, 0, 0))
    t_draw = ImageDraw.Draw(top_edge)
    t_draw.polygon([
        (0, 18),
        (spine_w, 4),
        (spine_w + book_w - 10, 4),
        (spine_w + book_w, 18)
    ], fill=(235, 235, 235, 240), outline=(180, 180, 180, 180))
    canvas.paste(top_edge, (spine_x, spine_y - 14), top_edge)

    # 5. Right Page Trim Ridge
    right_edge = Image.new("RGBA", (14, book_h), (0, 0, 0, 0))
    r_draw = ImageDraw.Draw(right_edge)
    for y in range(0, book_h, 3):
        r_draw.line([(0, y), (12, y)], fill=(220, 220, 220, 200))
    canvas.paste(right_edge, (front_x + book_w - 2, front_y + 4), right_edge)

    canvas.save(output_3d_png_path, "PNG", optimize=True)
    print(f"Generated 3D Mockup -> {output_3d_png_path}")

def create_bundle_mockup(book_mockup_paths, output_path):
    """Creates a stacked 3D multi-book bundle mockup image."""
    valid_paths = [p for p in book_mockup_paths if os.path.exists(p)]
    if not valid_paths:
        return
    canvas_w, canvas_h = 1000, 750
    canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    
    num = len(valid_paths)
    spacing = 160 if num == 3 else 120
    start_x = 80
    
    for i, path in enumerate(valid_paths):
        img = Image.open(path).convert("RGBA")
        target_h = 580
        target_w = int(img.width * (target_h / img.height))
        img_resized = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
        pos_x = start_x + (i * spacing)
        pos_y = 70 + (i * 12)
        canvas.paste(img_resized, (pos_x, pos_y), img_resized)
        
    canvas.save(output_path, "PNG", optimize=True)
    print(f"Generated Bundle Mockup -> {output_path}")

def main():
    print("=== Master Functional Skills Level-Based Color Harmonization ===")
    
    print("Generating new covers & 3D mockups for updated books...")
    temp_dir = os.path.join(PROJECT_DIR, "scratch", "book_build_v2")
    os.makedirs(temp_dir, exist_ok=True)
    
    for book in BOOK_SPECS:
        b_id = book["id"]
        if b_id.startswith("maths_") and b_id != "maths_e3_core":
            continue
        print(f"\nProcessing book: {b_id} ({book['main_title_1']} {book['main_title_2']}) [{book['level_label']}]...")
        
        html_content = build_cover_html(book)
        html_file = os.path.join(temp_dir, f"{b_id}_cover.html")
        pdf_file = os.path.join(temp_dir, f"{b_id}_cover.pdf")
        
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)
            
        cmd_pdf = [
            "/usr/lib/chromium/chromium",
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--user-data-dir=/tmp/chromium_color_gen_{b_id}",
            f"--print-to-pdf={pdf_file}",
            html_file
        ]
        subprocess.run(cmd_pdf, check=True)
        
        png_prefix = os.path.join(BOOKS_IMG_DIR, f"{b_id}_cover_page")
        cmd_png = [
            "/usr/bin/pdftoppm",
            "-png",
            "-r", "150",
            pdf_file,
            png_prefix
        ]
        subprocess.run(cmd_png, check=True)
        
        front_png = f"{png_prefix}-1.png"
        back_png = f"{png_prefix}-2.png"
        print(f"Rendered Front Cover: {front_png}")
        print(f"Rendered Back Cover:  {back_png}")
        
        mockup_3d_png = os.path.join(BOOKS_IMG_DIR, f"3d_{b_id}.png")
        create_3d_mockup(front_png, mockup_3d_png, is_white=book["is_white"])

    # Generate multi-volume bundle mockups
    create_bundle_mockup(
        [
            os.path.join(BOOKS_IMG_DIR, "3d_level2_core.png"),
            os.path.join(BOOKS_IMG_DIR, "3d_level2_companion.png"),
            os.path.join(BOOKS_IMG_DIR, "3d_spag_mastery.png")
        ],
        os.path.join(BOOKS_IMG_DIR, "3d_bundle_writing_l2.png")
    )
    create_bundle_mockup(
        [
            os.path.join(BOOKS_IMG_DIR, "3d_maths_l2_core.png"),
            os.path.join(BOOKS_IMG_DIR, "3d_maths_l2_companion.png"),
            os.path.join(BOOKS_IMG_DIR, "3d_level2_core.png"),
            os.path.join(BOOKS_IMG_DIR, "3d_level2_companion.png")
        ],
        os.path.join(BOOKS_IMG_DIR, "3d_bundle_ultimate_l2.png")
    )

    print("\nALL HARMONIZED BOOKS AND 3D MOCKUPS SUCCESSFULLY COMPILED!")

if __name__ == "__main__":
    main()
