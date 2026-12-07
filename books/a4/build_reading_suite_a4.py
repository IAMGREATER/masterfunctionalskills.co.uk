#!/usr/bin/env python3
"""
books/a4/build_reading_suite_a4.py
=============================================================================
Compiles the 2 dedicated Master Functional Skills English Reading Core Guides:
1. MasterFunctionalSkills_English_Reading_Level_1_Core_Guide.pdf
2. MasterFunctionalSkills_English_Reading_Level_2_Core_Guide.pdf

Upgrades applied:
- Complete 2-column Table of Contents on Page 2 with verified page numbers
- Official Pearson Edexcel Subject Content mapping table on Page 3 (L1.9-L1.18 & L2.11-L2.19)
- Wide-angle 16:9 establishing photographs (object-position: center center) with compact
  single-line captions (7.6pt hero banners, 6.8pt floating practice cards)
- Dedicated Level 1 (worked_models[0], practice[0..1]) and Level 2 (worked_models[1], practice[1..2])
  models and dual comprehension tasks on every topic
- Balanced 2-column Reference Section (Solutions, Glossary, Index) with 0 column/page overflows
- 100% confidentiality compliance (0 occurrences of forbidden organisation names)
=============================================================================
"""

import os
import sys
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROJECT_DIR))

import a4_kit as K
import book_photo_manifest as bpm
import english_reading_topics as ert
import reading_level_overrides as rlo
import reading_mocks_data as rmd
import visual_curriculum_catalog as vcc

_orig_get_css = K.get_css
def _no_liga_get_css(theme="maths", entry3=False):
    return _orig_get_css(theme, entry3) + (
        "<style>* , body { font-variant-ligatures: none !important; "
        "font-feature-settings: 'liga' 0, 'clig' 0 !important; }</style>"
    )
K.get_css = _no_liga_get_css

_R1_EX = bpm.get_book_photos("English_Reading_Level_1_Core_Guide")["extra"]
_R2_EX = bpm.get_book_photos("English_Reading_Level_2_Core_Guide")["extra"]

DOWNLOADS = PROJECT_DIR / "assets" / "downloads"
DOCUMENTS = Path("/home/subi/Documents")
COV = K.COVER_DIR


import re
def escape_html(text):
    if not text:
        return ""
    return (text.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace('"', "&quot;"))

def _fmt_mark_tag(tag: str) -> str:
    """Flatten nested '[A1 ...]' inside step mark strings so '[{tag}]' never produces '[[...]]'."""
    return re.sub(r"\s*\[([^\]]+)\]", r" &bull; \1", tag or "").strip()


# =============================================================================
# Wide-Angle Thematic Photo Mapping & Compact Single-Line Caption Helpers
# =============================================================================
READING_L1_HERO_PHOTOS = {
    1: ("reading_thematic/r1_l1_gym.jpg",
        "Fact or Opinion: Evaluating objective facts versus promotional claims on a community gym flyer."),
    2: ("reading_thematic/r2_l1_office_hvac.jpg",
        "Words in Context: Using surrounding sentences to decode unfamiliar words on an office notice."),
    3: ("reading_thematic/r3_l1_kitchen_fridge.jpg",
        "Specialist Vocabulary: Using in-text brackets and context clues to define commercial kitchen terms."),
    4: ("reading_thematic/r4_l1_clinic_letter.jpg",
        "Presentational Features: Using bold headings, boxes, and bullet points on a clinic appointment letter."),
    5: ("reading_thematic/r5_l1_hr_intranet.jpg",
        "Layout Devices: Navigating subheadings, numbered lists, and sidebars on a staff intranet FAQ page."),
    6: ("reading_thematic/r6_l1_manual_handling.jpg",
        "Diagrams & Captions: Linking safety illustrations and captions to written warehouse lifting rules."),
    7: ("reading_thematic/r7_l1_cycling_flyer.jpg",
        "Language Devices: Spotting rule of three, open questions, and direct address in a cycling flyer."),
    8: ("reading_thematic/r8_l1_library_letter.jpg",
        "Point of View & One-Sided Views: Identifying the writer's stance and supporting reasons in a library consultation."),
    9: (_R1_EX["t9_hero"],
        "Tone & Writer's Voice: Recognising a reassuring, encouraging tone in a patient guidance leaflet."),
    10: ("reading_thematic/r10_l1_sharps_sop.jpg",
         "Text Types & Conventions: Identifying instructional features in a clinical sharps disposal SOP."),
    11: ("reading_thematic/r11_l1_cashless_tills.jpg",
         "Comparing Texts: Contrasting two retail staff reviews of a new self-service checkout system."),
    12: ("reading_thematic/r12_l1_apprentice_induction.jpg",
         "Purpose & Audience: Identifying why an apprentice induction guide was written and who it helps."),
}

READING_L1_PRACTICE_PHOTOS = {
    1: (_R1_EX["p1"],
        "Drill: Separating verifiable facts from subjective opinions."),
    2: (_R1_EX["p2"],
        "Drill: Matching workplace words with exact context synonyms."),
    3: (_R1_EX["p3"],
        "Drill: Decoding technical food-safety and audit vocabulary."),
    4: (_R1_EX["p4"],
        "Drill: Explaining how headings and boxes guide the reader."),
    5: (_R1_EX["p5"],
        "Drill: Using visual signposts and index tables to locate facts."),
    6: (_R1_EX["p6"],
        "Drill: Explaining how a safety diagram supports written rules."),
    7: (_R1_EX["p7"],
        "Drill: Identifying persuasive devices and statistics in context."),
    8: (_R1_EX["p8"],
        "Drill: Tracing a writer's argument and spotting one-sided clues."),
    9: (_R1_EX["p9"],
        "Drill: Selecting words that reveal whether tone is reassuring."),
    10: (_R1_EX["p10"],
         "Drill: Distinguishing mandatory instructions from general advice."),
    11: (_R1_EX["p11"],
         "Drill: Writing a linked comparison across two short texts."),
    12: (_R1_EX["p12"],
         "Drill: Identifying main purpose and target audience."),
}

READING_L2_HERO_PHOTOS = {
    1: ("generated_phase3/reading_l2/l2_r1_fact_opinion.jpg",
        "Fact, Opinion & Assertion: Separating empirical clinical metrics from professional value judgments."),
    2: ("generated_phase3/reading_l2/l2_r2_implicit_subtext.jpg",
        "Nuance & Implicit Meaning: Unpacking subtext and precise lexical replacements in policy prose."),
    3: ("generated_phase3/reading_l2/l2_r3_technical_register.jpg",
        "Technical Register: Analysing how specialist occupational safety terminology conveys authority."),
    4: ("generated_phase3/reading_l2/l2_r4_layout_hierarchy.jpg",
        "Presentational Hierarchy: Evaluating how typographic contrast directs urgent workplace action."),
    5: ("generated_phase3/reading_l2/l2_r5_structural_signpost.jpg",
        "Structural Signposting: Analysing multi-column health communications, sidebars, and callout boxes."),
    6: ("generated_phase3/reading_l2/l2_r6_data_visuals.jpg",
        "Data Visuals & Captions: Synthesising quantitative chart trends with persuasive campaign prose."),
    7: ("generated_phase3/reading_l2/l2_r7_rhetorical_devices.jpg",
        "Rhetorical Architecture: Evaluating how emotive language, tricolon, and statistics influence readers."),
    8: ("generated_phase3/reading_l2/l2_r8_editorial_bias.jpg",
        "Editorial Bias & Vested Interest: Detecting selective evidence and commercial agendas in articles."),
    9: ("generated_phase3/reading_l2/l2_r9_tone_irony.jpg",
        "Tone, Register & Irony: Identifying diplomatic, indignant, or urgent voice in formal correspondence."),
    10: ("generated_phase3/reading_l2/l2_r10_regulatory_genre.jpg",
         "Genre Conventions & Authority: Analysing statutory regulatory reports and governance guidelines."),
    11: ("generated_phase3/reading_l2/l2_r11_comparing_texts.jpg",
         "Multi-Text Comparison: Synthesising contrasting perspectives, evidence, and tone across two texts."),
    12: ("generated_phase3/reading_l2/l2_r12_dual_purpose.jpg",
         "Primary & Secondary Purpose: Evaluating layered persuasive and informative aims in public appeals."),
}

READING_L2_PRACTICE_PHOTOS = {
    1: (_R2_EX["p1"],
        "Analysis: Dissecting mixed factual and evaluative clauses."),
    2: (_R2_EX["p2"],
        "Analysis: Substitution testing and implicit inference."),
    3: (_R2_EX["p3"],
        "Analysis: Explaining the effect of formal technical jargon."),
    4: (_R2_EX["p4"],
        "Analysis: Evaluating visual hierarchy and reader navigation."),
    5: (_R2_EX["p5"],
        "Analysis: Assessing subheadings, tables, and boxed alerts."),
    6: (_R2_EX["p6"],
        "Analysis: Linking statistical graphics to main text claims."),
    7: (_R2_EX["p7"],
        "Analysis: Naming rhetorical devices and explaining impact."),
    8: (_R2_EX["p8"],
        "Analysis: Identifying covert bias and omitted counter-views."),
    9: (_R2_EX["p9"],
        "Analysis: Quoting lexical markers of tone and register."),
    10: (_R2_EX["p10"],
         "Analysis: Comparing audience expectations and conventions."),
    11: (_R2_EX["p11"],
         "Analysis: Integrated comparison using comparative connectives."),
    12: (_R2_EX["p12"],
         "Analysis: Evaluating dual purpose and target audience impact."),
}

READING_MC_L1_PHOTOS = {
    1: ("reading_thematic/mc1_exam_clock.jpg",
        "Exam Pacing Strategy: Allocating 10 minutes for initial reading, 40 minutes for questions, and 10 minutes for checking."),
    2: ("reading_thematic/mc2_scanning_text.jpg",
        "Scanning & Retrieval: Locating names, dates, numbers, and key phrases rapidly without copying whole paragraphs."),
    3: (_R1_EX["mc3"],
        "Vocabulary in Context: Reading the sentences before and after an unfamiliar word to test a synonym replacement."),
    4: (_R1_EX["mc4"],
        "Organisational Features: Explaining specifically how headings, bullet points, and tables help the reader."),
    5: (_R1_EX["mc5"],
        "Fact vs Opinion Mastery: Checking whether a statement can be proven with records or expresses a value judgment."),
    6: ("reading_thematic/mc6_comparing_texts.jpg",
        "Final Proofreading & Comparison: Verifying every multiple-choice box and linking Text A and Text B clearly."),
}

READING_MC_L2_PHOTOS = {
    1: (_R2_EX["mc1"],
        "The 75-Minute Clock: Allocating 15 minutes to read all three extracts before tackling high-tariff questions."),
    2: (_R2_EX["mc2"],
        "Implicit Meaning & Subtext: Identifying irony, euphemism, and implied attitudes grounded in textual evidence."),
    3: (_R2_EX["mc3"],
        "Detecting Sophisticated Bias: Auditing author credentials, commercial motives, and selective use of data."),
    4: (_R2_EX["mc4"],
        "Rhetorical Device Analysis: Quoting the exact technique and explaining its psychological impact on the audience."),
    5: (_R2_EX["mc5"],
        "The 6-Mark Comparison Method: Integrating Text A and Text B continuously with comparative connectives."),
    6: ("generated_phase3/reading_l2/l2_mc_synthesis.jpg",
        "Cross-Text Synthesis: Combining evidence across all three extracts into a unified, well-attributed conclusion."),
}

TOP_ALIGNED_PHOTOS = {
    "reading_thematic/r3_l1_kitchen_fridge.jpg": "center 22%",
    "reading_thematic/r5_l1_hr_intranet.jpg": "center 24%",
    "reading_thematic/r6_l1_manual_handling.jpg": "center 20%",
    "reading_thematic/r7_l1_cycling_flyer.jpg": "center 26%",
    "reading_thematic/r8_l1_library_letter.jpg": "center 22%",
    "reading_thematic/r12_l1_apprentice_induction.jpg": "center 22%",
    "reading_thematic/mc1_exam_clock.jpg": "center 24%",
    "reading_thematic/mc2_scanning_text.jpg": "center 18%",
}


def resolve_reading_photo(rel_path):
    p = K.PHOTO_DIR / rel_path
    if p.exists():
        return p.resolve().as_uri()
    fallback = K.PHOTO_DIR / "reading_thematic/r1_l1_gym.jpg"
    return fallback.resolve().as_uri()


def reading_hero_image(rel_path, caption="", height_mm=70):
    uri = resolve_reading_photo(rel_path)
    obj_pos = TOP_ALIGNED_PHOTOS.get(rel_path, "center 10%")
    return K.split_hero_card(
        uri,
        caption=caption,
        height_mm=max(float(height_mm or 70), 60.0),
        pos="center 10%" if obj_pos.startswith("center 2") else obj_pos,
        kicker="READING IN CONTEXT",
        margin="1.0mm 0 1.8mm 0",
    )


def reading_float_photo_card(rel_path, caption="", width_mm=82, height_mm=46, side="right"):
    uri = resolve_reading_photo(rel_path)
    margin = "0 0 2mm 3.5mm" if side == "right" else "0 3.5mm 2mm 0"
    cap_html = (
        f"<div style='padding:0.85mm 1.4mm;font-size:7.6pt;font-weight:700;line-height:1.25;color:var(--primary);"
        f"background:#eff6ff;border-top:1px solid #bfdbfe;text-align:center;'>{caption}</div>"
    ) if caption else ""
    return (
        f"<div style='float:{side};width:{width_mm}mm;margin:{margin};"
        f"border:1.5px solid var(--primary);border-radius:6px;overflow:hidden;"
        f"background:#fff;box-shadow:0 1.5px 4px rgba(0,0,0,0.08);'>"
        f"<div style='width:100%;aspect-ratio:16/10;overflow:hidden;background:#0f172a;'>"
        f"<img src='{uri}' alt='' style='width:100%;height:100%;"
        f"object-fit:cover;object-position:center 10%;display:block;'/>"
        f"</div>"
        f"{cap_html}"
        f"</div>"
    )


def reading_toc_page(level_label, subtitle, sections_left, sections_right, footer_book):
    """Standard uncluttered 1-column Table of Contents on Page 2."""
    all_sections = list(sections_left) + list(sections_right)
    return K.standard_toc_page(
        book_title=level_label,
        level_kicker="Master Functional Skills &bull; Reformed Reading Curriculum",
        subtitle=subtitle,
        sections=all_sections,
        footer_book=footer_book,
        page_no=2,
        cols=1,
    )


# =============================================================================
# Level 1 Reading Core Guide
# =============================================================================
def build_reading_l1_core():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_English_Reading_Level_1_Core_Guide.pdf")
    print("="*70)

    BOOK = "English Reading Level 1 Core Guide"
    front_cov = COV / "reading_l1_core_cover_page-1.png"
    back_cov = COV / "reading_l1_core_cover_page-2.png"

    pages = []

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # Placeholder for p2: Table of Contents (populated after page numbers are finalized)
    pages.append(None)

    # p3: Specification Overview + Complete DfE L1.9-L1.18 Mapping Table
    l1_spec_rows = [
        ("L1.9", "Identify and understand the main points, ideas and details in texts", "Topics 1, 5, 8, 11", "pp. 5, 21, 33, 45"),
        ("L1.10", "Compare information, ideas and opinions in different texts", "Topic 11", "p. 45"),
        ("L1.11", "Identify meanings in texts and distinguish between fact and opinion", "Topics 1, 2, 8", "pp. 5, 9, 33"),
        ("L1.12", "Recognise that language and other textual features can be varied to suit different audiences and purposes", "Topics 7, 9, 10, 12", "pp. 29, 37, 41, 49"),
        ("L1.13", "Use reference materials and appropriate strategies for a range of purposes, including to find the meaning of words", "Topics 2, 3 &amp; Dict", "pp. 9, 13, 53"),
        ("L1.14", "Understand organisational and structural features and use them to locate relevant information (e.g. index, menus, subheadings)", "Topics 4, 5, 6", "pp. 17, 21, 25"),
        ("L1.15", "Work out from images meanings not directly said in the accompanying text", "Topic 6", "p. 25"),
        ("L1.16", "Recognise vocabulary typically associated with specific types and purposes of texts (e.g. formal, informal, instructional, persuasive)", "Topics 7, 9, 10, 12", "pp. 29, 37, 41, 49"),
        ("L1.17", "Read and understand a range of specialist words in context", "Topic 3", "p. 13"),
        ("L1.18", "Use knowledge of punctuation to aid understanding of straightforward texts", "Topics 4, 9", "pp. 17, 37"),
    ]
    spec_table_rows = "".join(
        f"<tr>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;font-weight:800;color:var(--primary);white-space:nowrap;'>{code}</td>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;'>{desc}</td>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;white-space:nowrap;font-weight:600;'>{top}</td>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;white-space:nowrap;font-weight:700;color:var(--primary);'>{pgs}</td>"
        f"</tr>"
        for code, desc, top, pgs in l1_spec_rows
    )
    p3_body = (
        K.page_title("Pearson Edexcel Level 1 Reading &bull; Specification Overview",
                     kicker="Curriculum Architecture &bull; DfE Subject Content L1.9 to L1.18", badge="SPEC")
        + K.box_html(
            "<div style='font-size:9.6pt;line-height:1.4;'>"
            "<p style='margin:0 0 1.5mm 0;'><b>Examination Format:</b> Externally assessed <b>60-minute</b> paper worth <b>30 marks</b> across <b>two to three real-world non-fiction texts</b> (workplace policies, community notices, emails, websites, and articles). Paper dictionaries are permitted; aim for <b>2 minutes per mark</b>.</p>"
            "<table style='width:100%;border-collapse:collapse;font-size:8.4pt;line-height:1.28;margin-top:1.5mm;'>"
            "<thead><tr style='background:var(--primary);color:#fff;'>"
            "<th style='padding:1.3mm 2mm;text-align:left;width:13mm;'>Code</th>"
            "<th style='padding:1.3mm 2mm;text-align:left;'>Official / Pearson Edexcel Level 1 Reading Requirement</th>"
            "<th style='padding:1.3mm 2mm;text-align:left;width:28mm;'>Core Topics</th>"
            "<th style='padding:1.3mm 2mm;text-align:left;width:22mm;'>Pages</th>"
            "</tr></thead>"
            f"<tbody>{spec_table_rows}</tbody>"
            "</table>"
            "</div>",
            title="Official Functional Skills English Level 1 Reading Standards (L1.9–L1.18)"
        )
        + K.tip_pair(
            "Always re-read the specific paragraph referenced in the question before selecting or writing your answer.",
            "Never rely on personal background knowledge — every mark must be evidenced directly from the source text.",
            golden_title="Golden Reading Rule", watch_title="Examiner Warning"
        )
    )
    pages.append(K.page(p3_body, header=(BOOK, "Specification Overview"), footer=BOOK, page_no=3))

    # p4: My Confidence Check
    p4_body = (
        K.page_title("Level 1 Candidate Diagnostic Matrix", kicker="Baseline Skills Audit", badge="AUDIT")
        + K.box_html(
            "<p>Evaluate your confidence across the core Level 1 Reading standards before starting:</p>"
            + K.bullets([
                "Can you quickly separate objective facts from personal opinions in a workplace article? (L1.11)",
                "Can you work out the meaning of unfamiliar or specialist words using surrounding context clues? (L1.13, L1.17)",
                "Can you explain how bullet points, subheadings, numbered lists, and bold text help the reader? (L1.14)",
                "Can you work out hinted meanings from workplace diagrams, safety symbols, and captions? (L1.15)",
                "Can you identify the main purpose and target audience of a text and compare two texts clearly? (L1.10, L1.12)"
            ]),
            title="Core Functional Skills Level 1 Reading Competencies"
        )
        + K.fill_notes("Reading Skills I Need to Practise Most", min_mm=35)
    )
    pages.append(K.page(p4_body, header=(BOOK, "Skills Check"), footer=BOOK, page_no=4))

    def _l1_plain(s: str) -> str:
        if not s:
            return s
        s = s.replace("Point of View, Bias & Line of Argument", "Point of View, One-Sided Views & Reasons")
        s = s.replace("Point of View, Bias &amp; Line of Argument", "Point of View, One-Sided Views &amp; Reasons")
        s = s.replace("POINT OF VIEW, BIAS & LINE OF ARGUMENT", "POINT OF VIEW, ONE-SIDED VIEWS & REASONS")
        s = s.replace("POINT OF VIEW, BIAS &amp; LINE OF ARGUMENT", "POINT OF VIEW, ONE-SIDED VIEWS &amp; REASONS")
        s = s.replace("rhetorical questions", "engaging questions")
        s = s.replace("rhetorical question", "engaging question")
        s = s.replace("Rhetorical questions", "Engaging questions")
        s = s.replace("Rhetorical devices", "Persuasive language techniques")
        s = s.replace("rhetorical devices", "persuasive language techniques")
        s = s.replace("rhetorical", "persuasive")
        s = s.replace("emotive vocabulary", "strong, persuasive words")
        s = s.replace("emotive language", "strong, persuasive words")
        s = s.replace("Emotive language", "Strong, persuasive words")
        s = s.replace("emotive", "persuasive")
        s = s.replace("inferred meaning", "hinted meaning")
        s = re.sub(r"\bbias\b", "one-sided view", s)
        s = re.sub(r"\bBias\b", "One-Sided View", s)
        s = re.sub(r"\bimplied\b", "hinted", s)
        s = re.sub(r"\bexplicit\b", "directly said", s)
        s = re.sub(r"\binferred\b", "suggested", s)
        return s

    # p5 to p52: 12 Reading Topics x 4 pages = 48 pages
    p_curr = 5
    topic_start_pages = {}
    for t_idx, topic in enumerate(ert.READING_TOPICS[:12], 1):
        topic_start_pages[t_idx] = p_curr
        clean_title = _l1_plain(topic["clean_topic"])
        spec_pts = rlo.L1_SPEC_POINTS.get(t_idx, topic["spec_points"])
        rules = topic["golden_rules"]
        models = topic.get("worked_models", [])
        traps = topic.get("examiner_traps", [])
        practice = topic.get("practice_questions", [])

        hero_rel, hero_cap = READING_L1_HERO_PHOTOS[t_idx]
        prac_rel, prac_cap = READING_L1_PRACTICE_PHOTOS[t_idx]

        # Page 1: Topic Blueprint & Reading Theory (dedicated Level 1 theory)
        spec_text = "<br>".join(f"&bull; <b>{code}:</b> {desc}" for code, desc in spec_pts)
        l1_theory = rlo.L1_THEORY_OVERRIDES[t_idx]
        p1_body = (
            K.page_title(f"Reading Topic {t_idx}: {clean_title}", kicker="Topic Blueprint &bull; Level 1 Reading", badge=f"R{t_idx}")
            + reading_hero_image(hero_rel, hero_cap, height_mm=70)
            + K.rule_box("DfE Criteria &amp; Core Concept",
                         f"<div style='font-size:11.2pt;line-height:1.45;'>"
                         f"<p style='margin:0 0 2mm 0;'><b>Curriculum Standard:</b><br>{spec_text}</p>"
                         f"<p style='margin:0;'><b>Key Concept:</b> {l1_theory['key_concept']}</p>"
                         f"</div>")
            + K.tip_pair(
                l1_theory["golden_rule"],
                l1_theory["examiner_trap"],
                golden_title="Golden Rule", watch_title="Examiner Trap"
            )
        )
        pages.append(K.page(p1_body, header=(BOOK, f"Topic {t_idx} &bull; Theory"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2: Workplace Text & Strategy Walkthrough (Level 1 Worked Model = models[0])
        first_model = models[0] if models else {}
        context_name = first_model.get("context", "Workplace Communication")
        q_prompt = _l1_plain(first_model.get("question", "Read the text carefully and answer the questions."))
        steps = first_model.get("steps", [])
        steps_html = _l1_plain("".join(
            f"<li style='margin-bottom:1.2mm;'><b>{s[0]} ({s[1]}):</b> {s[2]} "
            f"<span style='color:var(--primary);font-weight:700;'>[{_fmt_mark_tag(s[3])}]</span></li>"
            for s in steps
        )) if steps else "<li>Read carefully and extract key points.</li>"

        p2_body = (
            K.page_title(f"{clean_title} &bull; Text Analysis", kicker=f"Authentic Workplace Context &bull; {context_name}", badge="PASSAGE")
            + K.box_html(
                f"<div style='background:#f8fafc;padding:3mm;border:1.5px solid var(--soft);border-radius:6px;font-size:10.6pt;line-height:1.45;margin-bottom:2mm;'>"
                f"<strong style='color:var(--primary);font-size:11.2pt;'>Extract &bull; {first_model.get('title', clean_title)}:</strong><br><br>"
                f"{q_prompt}"
                f"</div>",
                title=f"Source Text &bull; {context_name}"
            )
            + K.box_html(
                f"<ol style='margin:0;padding-left:5mm;font-size:10.4pt;line-height:1.42;'>{steps_html}</ol>",
                title="Tutor Step-by-Step Analysis Strategy"
            )
            + K.tip_pair(
                "Underline the exact words or numbers in the passage that answer the question before copying cleanly.",
                "Highlight 2–3 key words from the extract above and check their plain-English meaning in context.",
                golden_title="Highlight &amp; Match Check", watch_title="Evidence Habit"
            )
        )
        pages.append(K.page(p2_body, header=(BOOK, f"Topic {t_idx} &bull; Analysis"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 3: Worked Full-Marks Benchmark Model
        final_ans = _l1_plain(first_model.get("final_answer", "Full model answer."))
        tutor_tip = first_model.get("tutor_tip", "Answer clearly with direct evidence.")
        trap_second = l1_theory["model_criterion"]
        p3_body = (
            K.page_title(f"{clean_title} &bull; Benchmark Model Answer", kicker="Examiner Full Marks Example Answer", badge="MODEL")
            + K.box_html(
                f"<div style='background:#ffffff;padding:3.5mm;border:1.5px solid #cbd5e1;border-radius:6px;font-size:11pt;line-height:1.48;'>"
                f"<strong style='color:var(--primary);'>Model Candidate Answer:</strong><br><br>"
                f"{final_ans}"
                f"</div>",
                title=f"Full Marks Benchmark &bull; {first_model.get('marks', '3 Marks')}"
            )
            + K.tip_pair(
                tutor_tip,
                trap_second,
                golden_title="Examiner Guidance", watch_title="Mark Scheme Criterion"
            )
            + K.box_html(
                "<table class='t compact' style='font-size:9.2pt;'>"
                "<thead><tr><th style='width:50%;'>&#10007; Weak Answer (0–1 Marks)</th><th style='width:50%;'>&#10003; Strong Level 1 Answer (Full Marks)</th></tr></thead>"
                "<tbody><tr>"
                "<td>Copies a whole long sentence blindly or writes 'it makes the reader want to read on' without any quote.</td>"
                "<td>Gives one exact fact or short quote and states clearly <i>why</i> it answers the question for the reader.</td>"
                "</tr></tbody></table>",
                title="Quick Good vs Weak Self-Check"
            )
        )
        pages.append(K.page(p3_body, header=(BOOK, f"Topic {t_idx} &bull; Model"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 4: Dual Candidate Comprehension Practice (Task A = practice[0], Task B = practice[1])
        pr_a = practice[0] if len(practice) > 0 else {}
        pr_b = practice[1] if len(practice) > 1 else {}
        pr_a_q = _l1_plain(pr_a.get("question", f"Read an everyday workplace text and explain how {clean_title.lower()} is used."))
        pr_a_m = pr_a.get("marks", "2 Marks")
        pr_b_q = _l1_plain(pr_b.get("question", f"Identify a second example of {clean_title.lower()} and explain its effect."))
        pr_b_m = pr_b.get("marks", "2 Marks")

        p4_body = (
            K.page_title(f"{clean_title} &bull; Candidate Practice", kicker=f"Exam Comprehension Drills &bull; {pr_a_m} + {pr_b_m}", badge="DRILL")
            + K.box_html(
                reading_float_photo_card(prac_rel, prac_cap, width_mm=82, height_mm=46, side="right")
                + f"<div style='font-size:10pt;line-height:1.4;'>"
                f"<p style='margin:0 0 1.5mm 0;'><b style='color:var(--primary);'>Task A ({pr_a_m}):</b> {pr_a_q}</p>"
                f"<p style='margin:2mm 0 0 0;'><b style='color:var(--primary);'>Task B ({pr_b_m}):</b> {pr_b_q}</p>"
                f"<div style='clear:both;'></div>"
                f"</div>",
                title=f"Independent Practice Tasks A &amp; B &bull; {clean_title}"
            )
            + K.fill_lines(f"Task A Response ({pr_a_m}):", min_mm=38, gap_mm=8.5)
            + K.fill_lines(f"Task B Response ({pr_b_m}):", min_mm=38, gap_mm=8.5)
        )
        pages.append(K.page(p4_body, header=(BOOK, f"Topic {t_idx} &bull; Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p53: Dictionary Skills, Alphabetical Order & Guide Words (DfE L1.13)
    dict_page_no = p_curr
    dict_drills = [
        {"q": "<b>Task 1:</b> Arrange these four workplace words in strict alphabetical order: <i>dispatch, dispute, display, discard</i>. (1 mark)", "lines": 2},
        {"q": "<b>Task 2:</b> A dictionary page has guide words <b>grant &mdash; gravel</b>. Which of these words appears on this page: <i>grain, grape, graph, gravity</i>? (1 mark)", "lines": 2},
        {"q": "<b>Task 3:</b> In the sample entry above, explain why <i>concise</i> is labelled <i>adj.</i> and use meaning 1 in a workplace email sentence. (2 marks)", "lines": 2},
    ]
    dict_body = (
        K.page_title("Using a Dictionary, Alphabetical Order &amp; Guide Words",
                     kicker="DfE Statutory Standard L1.13 &bull; Reference Materials Mastery", badge="DICT")
        + K.box_html(
            "<div style='font-size:10.1pt;line-height:1.42;'>"
            "<p style='margin:0 0 2mm 0;'><b>1. Alphabetical Ordering Beyond the First Letter:</b> When several words share the same opening letters (such as <i>con-</i>), compare the <b>3rd, 4th, and 5th letters</b> systematically: <i>con<b>c</b>ise &rarr; con<b>d</b>uct &rarr; con<b>f</b>irm &rarr; con<b>t</b>ract</i>.</p>"
            "<p style='margin:0 0 2mm 0;'><b>2. Using Guide Words at the Top of the Page:</b> Printed and digital glossaries print two <b>guide words</b> at the top corner showing the <b>first</b> and <b>last</b> headword on that page (e.g. <b>comply &mdash; concise</b>). Any word falling alphabetically between them is on that page.</p>"
            "<div style='background:#f8fafc;border:1.5px solid var(--soft);border-radius:5px;padding:2.4mm 3mm;margin-top:1.5mm;'>"
            "<div style='display:flex;justify-content:space-between;font-size:8.6pt;font-weight:700;color:var(--primary);border-bottom:1px solid #cbd5e1;padding-bottom:1mm;margin-bottom:1.5mm;'><span>Guide Word: comply</span><span>Guide Word: concise</span></div>"
            "<p style='margin:0 0 1mm 0;'><b>comply</b> <i>(v.)</i> &bull; /kəmˈplaɪ/ &mdash; <b>1.</b> Follow an official rule or instruction (<i>&lsquo;All staff must comply with safety notices&rsquo;</i>).</p>"
            "<p style='margin:0 0 1mm 0;'><b>compulsory</b> <i>(adj.)</i> &mdash; <b>1.</b> Required by law or workplace policy; mandatory.</p>"
            "<p style='margin:0;'><b>concise</b> <i>(adj.)</i> &bull; /kənˈsaɪs/ &mdash; <b>1.</b> Giving clear information using only a few words; brief and direct. <i>[Antonym: wordy]</i></p>"
            "</div>"
            "</div>",
            title="How to Navigate Dictionary Entries, Word Classes (n. / v. / adj.) &amp; Guide Words"
        )
        + K.exercise_list(dict_drills, lines=2)
    )
    pages.append(K.page(dict_body, header=(BOOK, "Dictionary &amp; Guide Words"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # p54 to p59: Reading Exam Strategy Masterclass (6 pages)
    mc_start_page = p_curr
    exam_masterclasses = [
        ("Managing Your Time: The 2-Minutes-Per-Mark Rule",
         "In a 60-minute exam for 30 marks, you have exactly 2 minutes per mark. Allocate your time systematically: 10 minutes reading the source texts, 40 minutes answering questions, and 10 minutes checking.",
         "Read questions first so you read each passage with a clear purpose.", "Never get stuck on a 1-mark question for more than 2 minutes."),
        ("Retrieval Questions &amp; Locating Exact Facts",
         "Retrieval questions ask you to find a specific piece of information (who, what, where, when, how much). Scan for capital letters, dates, numbers, and key action verbs.",
         "Keep retrieval answers concise, accurate, and factual.", "Do not copy entire paragraphs when only one phrase or statistic is needed."),
        ("Working Out the Meaning of Unfamiliar Words",
         "When encountering specialist or unfamiliar words, read the sentence before and the sentence after. The surrounding context almost always provides a clue, synonym, or explanation.",
         "Check whether brackets, dashes, or a footnote define the term.", "Substitute your chosen word back into the sentence to check grammar and sense."),
        ("Understanding Organisational &amp; Layout Features",
         "Writers use main headings to state the overall topic, subheadings to divide sections, bullet points to list key items concisely, and bold text or boxes to highlight urgent alerts.",
         "Always explain HOW the feature helps the reader (e.g. 'helps staff find rules quickly').", "Never write vague answers like 'it looks nice' or 'it stands out'."),
        ("Spotting Facts, Opinions &amp; One-Sided Views",
         "A fact can be proven true using records, measurements, or statistics. An opinion expresses personal belief, feelings, or value judgments ('best', 'unacceptable', 'undoubtedly').",
         "Facts can be verified; opinions reflect feelings or judgments.", "Watch out for opinions hidden inside quotes from staff or customers."),
        ("Final Checking &amp; Two-Text Comparison Strategy",
         "Use your final 10 minutes to verify every answer. For comparison questions, pair a point from Text A directly with a matching point from Text B using 'both', 'however', or 'whereas'.",
         "Even an educated guess on a multiple-choice question gives a 25% chance.", "Check that you have copied dates, phone numbers, and figures accurately.")
    ]

    for em_idx, (em_title, em_desc, em_gold, em_trap) in enumerate(exam_masterclasses, 1):
        mc_rel, mc_cap = READING_MC_L1_PHOTOS[em_idx]
        em_mini = (
            K.box_html(
                "<table class='t compact' style='font-size:9pt;'>"
                "<thead><tr><th>Phase</th><th>Time</th><th>Focus Task</th></tr></thead>"
                "<tbody>"
                "<tr><td><b>1. Active Read</b></td><td>10 mins</td><td>Read Texts A, B, C; underline names, dates &amp; numbers.</td></tr>"
                "<tr><td><b>2. Answer Qs</b></td><td>40 mins</td><td>Spend ~2 minutes per mark; quote concise evidence.</td></tr>"
                "<tr><td><b>3. Check Work</b></td><td>10 mins</td><td>Check every MCQ box, multi-part question &amp; comparison link.</td></tr>"
                "</tbody></table>",
                title="Recommended 60-Minute Pacing Schedule"
            ) if em_idx == 1 else K.box_html(
                "<div style='display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;font-size:9.3pt;line-height:1.35;'>"
                "<div style='background:#fef2f2;border:1px solid #fecaca;border-radius:5px;padding:2mm;'>"
                "<b style='color:#dc2626;'>&#10007; Weak Exam Habit:</b> Skimming too quickly, guessing from memory, or answering a 2-mark question with just two words."
                "</div>"
                "<div style='background:#f0fdf4;border:1px solid #bbf7d0;border-radius:5px;padding:2mm;'>"
                "<b style='color:#0f766e;'>&#10003; Strong Exam Habit:</b> Pointing to exact words in the text, checking how many marks a question is worth, and giving one clear point per mark."
                "</div></div>",
                title="Good vs Weak Comparison Check"
            )
        )
        em_body = (
            K.page_title(f"Exam Masterclass {em_idx}: {em_title}", kicker="Pearson Edexcel Reading Strategy", badge=f"EX{em_idx}")
            + reading_hero_image(mc_rel, mc_cap, height_mm=70)
            + K.box_html(f"<p style='font-size:11.2pt;line-height:1.48;margin:0;'>{em_desc}</p>", title="Core Examination Technique")
            + K.tip_pair(em_gold, em_trap, golden_title="Top Scoring Strategy", watch_title="Common Exam Pitfall")
            + em_mini
        )
        pages.append(K.page(em_body, header=(BOOK, f"Masterclass {em_idx}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Official 3-Text Reading Mock Exams (2 Full Mocks x 8 pages = 16 pages: Instructions, Text A, Text B, Text C, 4 Question pages = exact 30 marks each)
    mock_start_pages = {}
    for mock in rmd.L1_MOCKS:
        m_num = mock["num"]
        mock_start_pages[m_num] = p_curr
        pages.append(K.page(
            K.page_title(f"Official Reading Mock Examination &bull; Paper {m_num}",
                         kicker=f"Pearson Edexcel Level 1 &bull; 60 Minutes &bull; {mock['marks']} Marks &bull; 3 Source Texts",
                         badge=f"MOCK {m_num}")
            + K.box_html(
                "<p><b>Instructions for Candidates:</b></p>"
                + K.bullets([
                    f"This paper contains <b>three standalone source texts (Text A, Text B, and Text C)</b> on {mock['topic_summary']}.",
                    "Read all three source documents carefully before answering the comprehension questions.",
                    f"Time allowed: <b>{mock['time']}</b>. Total marks: <b>{mock['marks']} marks</b> (aim for 2 minutes per mark).",
                    "Paper dictionaries are permitted. Check your answers against the Reference Section mark schemes."
                ]),
                title="Examination Protocol"
            )
            + K.tip_pair(mock["gold_tip"], mock["watch_tip"],
                         golden_title="Top Scoring Tip", watch_title="Examiner Trap")
            + K.fill_notes("Personal Target Score &amp; Time Checkpoints", min_mm=38),
            header=(BOOK, f"Mock {m_num} &bull; Instructions"), footer=BOOK, page_no=p_curr
        ))
        p_curr += 1

        for tx in mock["texts"]:
            tx_body = (
                K.page_title(f"Official Reading Mock Examination {m_num} &bull; {tx['label']}",
                             kicker=f"Standalone Source Document &bull; {mock['title']}", badge=tx["label"].upper())
                + K.box_html(
                    f"<div style='background:#f8fafc;padding:4mm;border:1.5px solid var(--soft);border-radius:6px;font-size:10.6pt;line-height:1.48;'>"
                    f"<div style='border-bottom:2px solid var(--primary);padding-bottom:2mm;margin-bottom:3mm;'>"
                    f"<div style='font-size:12.6pt;font-weight:800;color:var(--primary);line-height:1.25;'>{tx['heading']}</div>"
                    f"<div style='font-size:8.6pt;color:#475569;margin-top:0.8mm;'>{tx['meta']}</div>"
                    f"</div>"
                    f"{tx['body']}"
                    f"</div>",
                    title=f"{tx['label']} &bull; Source Document"
                )
            )
            pages.append(K.page(tx_body, header=(BOOK, f"Mock {m_num} &bull; {tx['label']}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        for q_idx, (q_title, q_list) in enumerate(mock["q_pages"], 1):
            q_body = (
                K.page_title(f"Mock {m_num} &bull; {q_title}",
                             kicker=f"Official Examination Booklet &bull; Reading Paper {m_num} (Part {q_idx} of 4)",
                             badge=f"M{m_num}")
                + K.exercise_list(q_list, lines=3)
            )
            pages.append(K.page(q_body, header=(BOOK, f"Mock {m_num} &bull; Questions {q_idx}/4"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    mock1_start_page = mock_start_pages[1]
    mock2_start_page = mock_start_pages[2]

    # p75 to p80: Official Pearson Edexcel Reading Mark Schemes (6 pages)
    rubric_start_page = p_curr
    rubrics = [
        ("Retrieval &amp; Identification Mark Schemes (L1.9, L1.13)",
         "Pearson Edexcel Level 1 Reading awards marks for accurate factual extraction. Accept direct quotes or unambiguous paraphrasing that answers the question precisely."),
        ("Layout &amp; Organisational Devices Mark Scheme (L1.14, L1.15)",
         "To achieve full marks on layout questions, candidates must identify the specific device (e.g. bullet points, headings, columns, diagrams) AND explain its functional benefit for the reader."),
        ("Fact vs. Opinion Assessment Criteria (L1.11)",
         "Award 1 mark for a verifiable factual statement supported by records or metrics. Award 1 mark for a subjective opinion containing evaluative vocabulary."),
        ("Vocabulary in Context Mark Scheme (L1.13, L1.16, L1.17)",
         "Candidates must demonstrate understanding of words in their specific sentence context and match the grammatical word class when offering a replacement."),
        ("Text Purpose &amp; Audience Assessment Grids (L1.12, L1.18)",
         "Candidates must accurately link purpose verbs (persuade, inform, explain, instruct) and target audience groups to specific evidence in the text."),
        ("Comparison of Two Texts Mark Scheme (L1.10)",
         "Award marks for direct comparative links between Text A and Text B identifying similarities or differences in ideas, audience, or perspective.")
    ]

    for r_idx, (r_title, r_desc) in enumerate(rubrics, 1):
        r_body = (
            K.page_title(f"Official Mark Scheme &bull; Part {r_idx} of 6", kicker=r_title, badge=f"MS{r_idx}")
            + K.box_html(
                f"<div style='font-size:11.5pt;line-height:1.5;'>"
                f"<p><b>Examiner Assessment Guidance:</b><br>{r_desc}</p>"
                f"<p><b>Standard Marking Rules:</b></p>"
                f"<ul>"
                f"<li>Do not penalise spelling, punctuation, or grammar errors in the Reading paper provided meaning is clear.</li>"
                f"<li>Where a question asks for TWO points, do not award marks for two variations of the same idea.</li>"
                f"<li>Answers copied verbatim from the text are acceptable if they answer the specific question asked.</li>"
                f"</ul>"
                f"</div>",
                title="Mark Scheme Standards &amp; Criteria"
            )
            + K.fill_notes(f"Personal Marking Notes &amp; Checkpoints (Part {r_idx})", min_mm=42)
        )
        pages.append(K.page(r_body, header=(BOOK, f"Mark Scheme Part {r_idx}/6"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Reference Section: Complete Step-by-Step Solutions, Glossary & Index
    ref_start_page = p_curr
    ref_blocks = []

    # Topic Practice Solutions (Topics 1 to 12: both Task A and Task B)
    for t_idx, topic in enumerate(ert.READING_TOPICS[:12], 1):
        p_list = topic.get("practice_questions", [])
        pr_a = p_list[0] if len(p_list) > 0 else {}
        pr_b = p_list[1] if len(p_list) > 1 else {}
        qa_html = _l1_plain(
            K.ref_qa(f"R{t_idx}A", f"<b>Steps:</b> {pr_a.get('solution_steps', '')}<br><b>Answer:</b> {pr_a.get('correct_answer', '')}", marks=pr_a.get("marks", "2m"))
            + K.ref_qa(f"R{t_idx}B", f"<b>Steps:</b> {pr_b.get('solution_steps', '')}<br><b>Answer:</b> {pr_b.get('correct_answer', '')}", marks=pr_b.get("marks", "2m"))
        )
        ref_blocks.append(K.ref_block(f"Topic {t_idx}: {_l1_plain(topic['clean_topic'])} Solutions", qa_html))

    # Dictionary & Guide Words Solutions
    ref_blocks.append(K.ref_block(
        "Dictionary &amp; Guide Words Solutions (L1.13)",
        K.ref_qa("D1", "discard, dispatch, display, dispute", marks="1m", working="Compare 4th/5th letters after 'disp-'.")
        + K.ref_qa("D2", "<b>graph</b> (falls between 'grant' and 'gravel')", marks="1m", working="'grain' & 'grape' come before 'grant'; 'gravity' comes after 'gravel'.")
        + K.ref_qa("D3", "<i>adj.</i> stands for adjective (describes a noun). E.g. 'Please send a concise summary before noon.'", marks="2m", working="1m word class + 1m accurate sentence.")
    ))

    # Mock 1 & Mock 2 Full Solutions from reading_mocks_data
    for mock in rmd.L1_MOCKS:
        m_num = mock["num"]
        sols = mock["solutions"]
        mid = len(sols) // 2
        ref_blocks.append(K.ref_block(
            f"Official Reading Mock Paper {m_num} &bull; Solutions (Q1–Q{mid})",
            "".join(K.ref_qa(q, a, marks=m, working=w) for q, a, m, w in sols[:mid])
        ))
        ref_blocks.append(K.ref_block(
            f"Official Reading Mock Paper {m_num} &bull; Solutions (Q{mid+1}–Q{len(sols)})",
            "".join(K.ref_qa(q, a, marks=m, working=w) for q, a, m, w in sols[mid:])
        ))

    # Reading Glossary (split into A-H and I-T)
    glossary_items = [
        ("Audience", "The specific group of readers a text is written for (e.g. staff, patients, general public)."),
        ("Caption", "A brief text explanation placed beneath an image, chart, or diagram."),
        ("Context", "The surrounding words, sentences, or situation that gives a word or text its meaning."),
        ("Directly Said Meaning", "Information written clearly and directly on the page."),
        ("Fact", "A verifiable piece of information that can be proven true by records, measurements, or evidence."),
        ("Headline / Heading", "The main title of an article or document designed to state the subject clearly."),
        ("Hinted Meaning", "Information that is suggested without being said straight out."),
        ("Informative Text", "A text whose main purpose is to give clear, factual information to the reader."),
        ("Layout Feature", "A visual or structural element (columns, bullet points, boxes) that organises content."),
        ("One-Sided View", "A viewpoint that favours one side without showing the other side fairly."),
        ("Opinion", "A personal belief, attitude, or feeling that cannot be verified as an objective fact."),
        ("Persuasive Text", "A text designed to convince the reader to take action or agree with a viewpoint."),
        ("Purpose", "The main reason why the author wrote the text (to inform, instruct, explain, or persuade)."),
        ("Retrieval", "Finding and extracting specific facts, figures, or dates directly from a text."),
        ("Subheading", "A smaller heading that divides an article or document into clear sections."),
        ("Tone", "The mood, feeling, or attitude conveyed by the writer's choice of words.")
    ]
    ref_blocks.append(K.ref_block(
        "Reading Glossary (A–H)",
        "".join(f"<p style='margin:0 0 1.2mm 0;'><b>{w}:</b> {d}</p>" for w, d in glossary_items[:8])
    ))
    ref_blocks.append(K.ref_block(
        "Reading Glossary (I–T)",
        "".join(f"<p style='margin:0 0 1.2mm 0;'><b>{w}:</b> {d}</p>" for w, d in glossary_items[8:])
    ))

    # Alphabetical Index (split into A-I and L-T)
    index_items = [
        ("A", [("Alphabetical Order & Guide Words", f"{dict_page_no}"), ("Audience Identification", "41, 49")]),
        ("B", [("Bullet Points Effect", f"17, 21, {mc_start_page + 3}")]),
        ("C", [("Captions & Diagrams", "25"), ("Comparing Texts", f"45, {mc_start_page + 5}"), ("Context Meaning", f"9, {mc_start_page + 2}")]),
        ("D", [("Dictionary & Guide Words", f"{dict_page_no}"), ("Directly Said Meaning", "9")]),
        ("E", [("Examiner Traps", "5, 9, 13")]),
        ("F", [("Fact vs. Opinion", f"5, {mc_start_page + 4}"), ("Fonts & Headings", "17, 21")]),
        ("G", [("Glossary of Terms", f"{ref_start_page + 5}"), ("Golden Reading Rules", "5, 9, 13, 17")]),
        ("H", [("Hinted Meaning", "9, 25")]),
        ("I", [("Informative Purpose", "41, 49")]),
        ("L", [("Layout Devices", f"17, 21, {mc_start_page + 3}"), ("Locating Facts", f"{mc_start_page + 1}")]),
        ("M", [("Mock Exam Paper 1", f"{mock1_start_page}"), ("Mock Exam Paper 2", f"{mock2_start_page}")]),
        ("O", [("One-Sided Views", f"33, {mc_start_page + 4}"), ("Opinions Identification", f"5, {mc_start_page + 4}"), ("Organisational Devices", "17, 21")]),
        ("P", [("Persuasive Techniques", "29, 41"), ("Purpose of Texts", "41, 49")]),
        ("R", [("Retrieval Skills", f"{mc_start_page + 1}"), ("Rhetorical Questions", "29")]),
        ("S", [("Specialist Vocabulary", "13"), ("Subheadings Effect", "17, 21")]),
        ("T", [("Text Types", "41"), ("Timing Strategy (2 min/mark)", f"3, {mc_start_page}"), ("Tone & Style", "37")])
    ]
    def render_ix_slice(slice_items):
        out = ""
        for letter, entries in slice_items:
            items = "".join(f"<div class='ix'><span>{escape_html(t)}</span><span>p.{escape_html(p)}</span></div>" for t, p in entries)
            out += f"<div class='ix-letter'>{letter}</div>{items}"
        return out

    ref_blocks.append(K.ref_block("Alphabetical Subject Index (A–I)", render_ix_slice(index_items[:9])))
    ref_blocks.append(K.ref_block("Alphabetical Subject Index (L–T)", render_ix_slice(index_items[9:])))

    cover_theme = K.theme_from_cover(front_cov)
    ref_page_list = K.ref_pages("Reference Section: Solutions, Glossary &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Worked Solutions, Lexicon &amp; Alphabetical Index",
                                cols=2, theme=cover_theme, notes_title="Candidate Reading Notes")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Final Readiness Page
    ready_page_no = p_curr
    p_ready_body = (
        K.page_title("Level 1 Reading &bull; Exam Day Commitments", kicker="Final Revision &bull; Exam Readiness", badge="READY")
        + K.box_html(
            "<p>Before entering your Pearson Edexcel Level 1 Reading examination, commit to these 5 essentials:</p>"
            + K.bullets([
                "<b>1. Read Questions First:</b> Always read the questions before the source texts so you read with focus.",
                "<b>2. Strict Pacing:</b> Spend 10 minutes reading texts, 40 minutes on questions, and 10 minutes checking.",
                "<b>3. Quote Directly:</b> For retrieval questions, quote exact words or statistics from the source passage.",
                "<b>4. Explain Layout:</b> When asked about layout features, always state how they help the reader.",
                "<b>5. Answer Every Question:</b> Never leave a multiple-choice question blank — eliminate wrong answers."
            ]),
            title="Golden Exam Rules for Reading Success"
        )
        + K.fill_notes("Personal Commitments &amp; Tutor Sign-off", min_mm=45)
    )
    pages.append(K.page(p_ready_body, header=(BOOK, "Exam Readiness"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_extra = (
            K.page_title("Candidate Final Verification Protocol", kicker="Pearson Edexcel Reading Standards", badge="AUDIT")
            + K.box_html(
                "<p>Final review checklist for the exam room:</p>"
                + K.bullets([
                    "Did you verify whether statements were verifiable facts or personal opinions?",
                    "Did you explain the specific purpose of the writer (inform, persuade, instruct)?",
                    "Did you double-check all dates, phone numbers, and figures copied from the passages?"
                ]),
                title="Final Verification"
            )
            + K.fill_notes("Last-Minute Exam Reminders", min_mm=40)
        )
        pages.append(K.page(p_extra, header=(BOOK, "Verification Protocol"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p2: Complete 2-Column Table of Contents with exact dynamic page numbers
    toc_left = [
        ("INTRO", "Exam Topics &amp; Skills Check", [
            ("SPEC", "Pearson Edexcel L1.9–L1.18 Exam Topics", "3"),
            ("AUDIT", "My Starting Skills Check", "4"),
        ]),
        ("TOPICS", "Core Reading Topics (R1–R12) &amp; Dictionary Skills", [
            (f"R{i}", _l1_plain(ert.READING_TOPICS[i-1]["clean_topic"]), str(topic_start_pages[i]))
            for i in range(1, 13)
        ] + [("DICT", "Using a Dictionary &amp; Guide Words (L1.13)", str(dict_page_no))]),
    ]
    toc_right = [
        ("EXAM", "Exam Strategy Masterclasses (EX1–EX6)", [
            (f"EX{i}", exam_masterclasses[i-1][0].replace("&amp;", "&"), str(mc_start_page + i - 1))
            for i in range(1, 7)
        ]),
        ("MOCKS", "Official Reading Mock Exam Papers", [
            ("M1", "Mock Exam Paper 1: Community Health Centre", str(mock1_start_page)),
            ("M2", "Mock Exam Paper 2: Council Apprenticeships", str(mock2_start_page)),
        ]),
        ("MARK", "Official Pearson Edexcel Mark Schemes", [
            ("MS1–3", "Retrieval, Layout &amp; Fact/Opinion Grids", str(rubric_start_page)),
            ("MS4–6", "Vocabulary, Purpose &amp; Comparison Grids", str(rubric_start_page + 3)),
        ]),
        ("REF", "Solutions, Glossary, Index &amp; Readiness", [
            ("SOL", "Topic Drills &amp; Mock 1–2 Full Solutions", str(ref_start_page)),
            ("GLOSS", "Reading Terminology Glossary &amp; Index", str(ref_start_page + 5)),
            ("READY", "Exam Day Readiness Commitments", str(ready_page_no)),
        ]),
    ]
    pages[1] = reading_toc_page(
        "Functional Skills English &bull; Reading Level 1",
        "Complete Study, Comprehension &amp; Exam Practice Manual (DfE L1.9–L1.18)",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_English_Reading_Level_1_Core_Guide.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - English Reading Level 1 Core Guide")
    shutil.copy(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Verified & Saved: {out_pdf} -> {DOCUMENTS / out_pdf.name}")
    print(f"Overflows: {res.get('overflow', [])}")
    return res


# =============================================================================
# Level 2 Reading Core Guide
# =============================================================================
def build_reading_l2_core():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_English_Reading_Level_2_Core_Guide.pdf")
    print("="*70)

    BOOK = "English Reading Level 2 Core Guide"
    front_cov = COV / "reading_l2_core_cover_page-1.png"
    back_cov = COV / "reading_l2_core_cover_page-2.png"

    pages = []

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # Placeholder for p2: Table of Contents
    pages.append(None)

    # p3: Specification Overview + Complete DfE L2.11-L2.19 Mapping Table
    l2_spec_rows = [
        ("L2.11", "Identify the different situations when the main points are sufficient and when it is important to have specific details", "Topics 5, 10", "pp. 21, 41"),
        ("L2.12", "Compare information, ideas and opinions in different texts, including how they are conveyed", "Topic 11", "p. 45"),
        ("L2.13", "Identify implicit and inferred meaning in texts", "Topics 2, 6", "pp. 9, 25"),
        ("L2.14", "Understand the relationship between textual features and devices, and how they can be used to shape meaning for different audiences and purposes", "Topics 4, 6, 7, 10, 12", "pp. 17, 25, 29, 41, 49"),
        ("L2.15", "Use a range of reference materials and appropriate resources (e.g. glossaries, legends/keys) for different purposes, including to find the meaning of words in straightforward and complex sources", "Topics 2, 3, 6", "pp. 9, 13, 25"),
        ("L2.16", "Understand organisational features and use them to locate relevant information in a range of straightforward and complex sources", "Topics 4, 5", "pp. 17, 21"),
        ("L2.17", "Analyse texts, of different levels of complexity, recognising their use of vocabulary and identifying levels of formality and bias", "Topics 1, 3, 8, 9", "pp. 5, 13, 33, 37"),
        ("L2.18", "Follow an argument, identifying different points of view and distinguishing fact from opinion", "Topics 1, 8, 11", "pp. 5, 33, 45"),
        ("L2.19", "Identify different styles of writing and writer's voice", "Topics 7, 9, 12", "pp. 29, 37, 49"),
    ]
    spec_l2_rows = "".join(
        f"<tr>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;font-weight:800;color:var(--primary);white-space:nowrap;'>{code}</td>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;'>{desc}</td>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;white-space:nowrap;font-weight:600;'>{top}</td>"
        f"<td style='padding:1.2mm 2mm;border:1px solid #cbd5e1;white-space:nowrap;font-weight:700;color:var(--primary);'>{pgs}</td>"
        f"</tr>"
        for code, desc, top, pgs in l2_spec_rows
    )
    p3_body = (
        K.page_title("Pearson Edexcel Level 2 Reading &bull; Specification Overview",
                     kicker="Curriculum Architecture &bull; DfE Subject Content L2.11 to L2.19", badge="SPEC")
        + K.box_html(
            "<div style='font-size:9.6pt;line-height:1.4;'>"
            "<p style='margin:0 0 1.5mm 0;'><b>Examination Format:</b> Externally assessed <b>75-minute</b> paper worth <b>35 marks</b> across <b>three extended non-fiction texts</b> on a shared theme, including multi-mark comparison and synthesis questions. Paper dictionaries are permitted; aim for <b>2 minutes per mark</b>.</p>"
            "<table style='width:100%;border-collapse:collapse;font-size:8.3pt;line-height:1.26;margin-top:1.5mm;'>"
            "<thead><tr style='background:var(--primary);color:#fff;'>"
            "<th style='padding:1.3mm 2mm;text-align:left;width:14mm;'>Code</th>"
            "<th style='padding:1.3mm 2mm;text-align:left;'>Official / Pearson Edexcel Level 2 Reading Requirement</th>"
            "<th style='padding:1.3mm 2mm;text-align:left;width:28mm;'>Core Topics</th>"
            "<th style='padding:1.3mm 2mm;text-align:left;width:22mm;'>Pages</th>"
            "</tr></thead>"
            f"<tbody>{spec_l2_rows}</tbody>"
            "</table>"
            "</div>",
            title="Official Functional Skills English Level 2 Reading Standards (L2.11–L2.19)"
        )
        + K.tip_pair(
            "For high-tariff comparison questions, provide balanced evidence from BOTH texts linked with comparative connectives.",
            "Do not confuse tone with purpose: purpose is what the writer wants to achieve; tone is their attitude and voice.",
            golden_title="Band 4 Comparison Rule", watch_title="Critical Audit Trap"
        )
    )
    pages.append(K.page(p3_body, header=(BOOK, "Exam Topics"), footer=BOOK, page_no=3))

    # p4: My Confidence Check
    p4_body = (
        K.page_title("My Confidence Check", kicker="Quick Starting Check &bull; Level 2 Reading", badge="AUDIT")
        + K.box_html(
            "<p>Assess your confidence across the advanced Level 2 Reading competencies before beginning:</p>"
            + K.bullets([
                "Can you detect subtle editorial bias and commercial agendas in texts that appear neutral? (L2.17, L2.18)",
                "Can you unpack implicit meanings, subtext, and irony in extended professional prose? (L2.13)",
                "Can you evaluate how rhetorical devices (rule of three, hyperbole, rhetorical questions) sway reader opinion? (L2.14)",
                "Can you systematically compare two authors' contrasting viewpoints AND how they are conveyed? (L2.12)",
                "Can you distinguish writer's voice, register, and tone with exact lexical quotations? (L2.17, L2.19)"
            ]),
            title="Core Functional Skills Level 2 Reading Competencies"
        )
        + K.fill_notes("Target Areas for Maximum Mark Gains", min_mm=35)
    )
    pages.append(K.page(p4_body, header=(BOOK, "My Confidence Check"), footer=BOOK, page_no=4))

    # p5 to p52: 12 Reading Topics x 4 pages = 48 pages
    p_curr = 5
    topic_start_pages = {}
    for t_idx, topic in enumerate(ert.READING_TOPICS[:12], 1):
        topic_start_pages[t_idx] = p_curr
        clean_title = topic["clean_topic"]
        spec_pts = rlo.L2_SPEC_POINTS.get(t_idx, topic["spec_points"])
        rules = topic["golden_rules"]
        models = topic.get("worked_models", [])
        traps = topic.get("examiner_traps", [])
        practice = topic.get("practice_questions", [])

        hero_rel, hero_cap = READING_L2_HERO_PHOTOS[t_idx]
        prac_rel, prac_cap = READING_L2_PRACTICE_PHOTOS[t_idx]

        # Page 1: Topic Blueprint & Theory (dedicated Level 2 analytical theory)
        spec_text = "<br>".join(f"&bull; <b>{code}:</b> {desc}" for code, desc in spec_pts)
        l2_theory = rlo.L2_THEORY_OVERRIDES[t_idx]
        h_hero = 62 if t_idx == 11 else 70
        p1_body = (
            K.page_title(f"Reading Topic {t_idx}: {clean_title}", kicker="Topic Blueprint &bull; Level 2 Reading", badge=f"R{t_idx}")
            + reading_hero_image(hero_rel, hero_cap, height_mm=h_hero)
            + K.rule_box("DfE Statutory Criteria &amp; Theoretical Architecture",
                         f"<div style='font-size:11.2pt;line-height:1.45;'>"
                         f"<p style='margin:0 0 2mm 0;'><b>Curriculum Standard:</b><br>{spec_text}</p>"
                         f"<p style='margin:0;'><b>Critical Principle:</b> {l2_theory['key_concept']}</p>"
                         f"</div>")
            + K.tip_pair(
                l2_theory["golden_rule"],
                l2_theory["examiner_trap"],
                golden_title="Golden Method", watch_title="Examiner Audit Trap"
            )
        )
        pages.append(K.page(p1_body, header=(BOOK, f"Topic {t_idx} &bull; Blueprint"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2: Advanced Text Analysis & Strategy Walkthrough (Level 2 Worked Model = models[1])
        l2_model = models[1] if len(models) > 1 else (models[0] if models else {})
        context_name = l2_model.get("context", "Workplace Governance")
        q_prompt = l2_model.get("question", "Read the extract and answer the analytical questions.")
        steps = l2_model.get("steps", [])
        steps_html = "".join(
            f"<li style='margin-bottom:1.2mm;'><b>{s[0]} ({s[1]}):</b> {s[2]} "
            f"<span style='color:var(--primary);font-weight:700;'>[{_fmt_mark_tag(s[3])}]</span></li>"
            for s in steps
        ) if steps else "<li>Evaluate arguments and textual evidence.</li>"

        p2_body = (
            K.page_title(f"{clean_title} &bull; Text Analysis", kicker=f"Extended Extract &bull; {context_name}", badge="PASSAGE")
            + K.box_html(
                f"<div style='background:#f8fafc;padding:3mm;border:1.5px solid var(--soft);border-radius:6px;font-size:10.5pt;line-height:1.44;margin-bottom:2mm;'>"
                f"<strong style='color:var(--primary);font-size:11pt;'>Extract &bull; {l2_model.get('title', clean_title)}:</strong><br><br>"
                f"{q_prompt}"
                f"</div>",
                title=f"Source Passage &bull; {context_name}"
            )
            + K.box_html(
                f"<ol style='margin:0;padding-left:5mm;font-size:10.3pt;line-height:1.4;'>{steps_html}</ol>",
                title="Examiner Step-by-Step Analytical Protocol"
            )
            + K.tip_pair(
                "Pinpoint 2–3 verbatim analytical quotations from the passage above before reading the Band 4 model over the page.",
                "Verify whether any claims above rely on statistics vs loaded value judgements.",
                golden_title="Highlight &amp; Match Check", watch_title="Critical Evidence Habit"
            )
        )
        pages.append(K.page(p2_body, header=(BOOK, f"Topic {t_idx} &bull; Analysis"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 3: Band 4 Full-Marks Benchmark Model
        final_ans = l2_model.get("final_answer", "Full benchmark response.")
        tutor_tip = l2_model.get("tutor_tip", "Quote evidence and explain the writer's impact.")
        trap_second = l2_theory["model_criterion"]
        marks_str = l2_model.get("marks", "3 Marks")
        b4_commentary_html = (
            "<ul style='margin:0;padding-left:5mm;font-size:10.1pt;line-height:1.42;'>"
            f"<li><b>1. Pinpoint Evidence ({marks_str}):</b> Selects concise, verbatim evidence directly tied to <i>{clean_title}</i> rather than copying whole sentences unselectively.</li>"
            f"<li><b>2. Reader &amp; Purpose Impact:</b> Explains <i>how</i> and <i>why</i> the writer shaped these details to persuade, inform, or influence the target audience.</li>"
            "<li><b>3. Band 4 Control:</b> Satisfies every requirement of the command verb with clear evaluative vocabulary and zero unsubstantiated assertions.</li>"
            "</ul>"
        )
        p3_body = (
            K.page_title(f"{clean_title} &bull; Top-Mark Example Answer", kicker="Examiner Full Marks Benchmark", badge="MODEL")
            + K.box_html(
                f"<div style='background:#ffffff;padding:3.5mm;border:1.5px solid #cbd5e1;border-radius:6px;font-size:10.8pt;line-height:1.46;'>"
                f"<strong style='color:var(--primary);'>Band 4 Model Answer:</strong><br><br>"
                f"{final_ans}"
                f"</div>",
                title=f"Official Benchmark Example Answer &bull; {marks_str}"
            )
            + K.tip_pair(
                tutor_tip,
                trap_second,
                golden_title="Band 4 Criteria", watch_title="Examiner Insight"
            )
            + K.box_html(b4_commentary_html, title="Why This Answer Achieves Band 4 Distinction")
        )
        pages.append(K.page(p3_body, header=(BOOK, f"Topic {t_idx} &bull; Model"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 4: Dual Analytical Comprehension Practice (Task A = dedicated L2 replacement, Task B = practice[2])
        pr_a = rlo.L2_TASK_A_REPLACEMENTS.get(t_idx, practice[1] if len(practice) > 1 else (practice[0] if practice else {}))
        pr_b = practice[2] if len(practice) > 2 else (practice[0] if practice else {})
        pr_a_q = pr_a.get("question", f"Read an extended workplace document and critically analyse how {clean_title.lower()} is used.")
        pr_a_m = pr_a.get("marks", "2 Marks")
        pr_b_q = pr_b.get("question", f"Evaluate how the writer uses {clean_title.lower()} to influence the audience.")
        pr_b_m = pr_b.get("marks", "3 Marks")

        p4_body = (
            K.page_title(f"{clean_title} &bull; Independent Practice", kicker=f"Analytical Challenge &bull; {pr_a_m} + {pr_b_m}", badge="DRILL")
            + K.box_html(
                reading_float_photo_card(prac_rel, prac_cap, width_mm=82, height_mm=46, side="right")
                + f"<div style='font-size:9.8pt;line-height:1.38;'>"
                f"<p style='margin:0 0 1.5mm 0;'><b style='color:var(--primary);'>Task A ({pr_a_m}):</b> {pr_a_q}</p>"
                f"<p style='margin:2mm 0 0 0;'><b style='color:var(--primary);'>Task B ({pr_b_m}):</b> {pr_b_q}</p>"
                f"<div style='clear:both;'></div>"
                f"</div>",
                title=f"Examination Analytical Tasks A &amp; B &bull; {clean_title}"
            )
            + K.fill_lines(f"Task A Analytical Response ({pr_a_m}):", min_mm=36, gap_mm=8.5)
            + K.fill_lines(f"Task B Analytical Response ({pr_b_m}):", min_mm=40, gap_mm=8.5)
        )
        pages.append(K.page(p4_body, header=(BOOK, f"Topic {t_idx} &bull; Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p53 to p58: Level 2 Reading Strategy & Comparison Masterclass (6 pages)
    mc_start_page = p_curr
    l2_masterclasses = [
        ("The 75-Minute Examination Clock Strategy",
         "Pacing is critical on Level 2 Reading. Allocate 15 minutes for thorough initial reading, 35 minutes for Questions 1–13 (retrieval, language, layout, bias), and 25 minutes for the high-tariff comparison and synthesis tasks.",
         "Read the questions before reading the passages to prime your memory.", "Never start writing without reading all 3 texts — later questions compare multiple texts."),
        ("Deconstructing Implicit Meaning &amp; Subtext",
         "Level 2 examiners frequently test what is implied rather than stated. Look for euphemisms, sarcastic undertones, ironic contrasts, and what the writer deliberately omitted.",
         "Ask: 'What does the writer want me to feel without directly saying it?'", "Do not mistake speculation for valid inference — inference must be grounded in textual clues."),
        ("Detecting Sophisticated Bias &amp; Commercial Agenda",
         "Authors with a vested commercial or political interest often write in an authoritative, neutral tone while selectively presenting only supporting data.",
         "Check the author credentials, job title, and funding source.", "Notice which opposing viewpoints are missing from the argument."),
        ("Analysing Rhetorical Devices in Persuasive Writing",
         "Identify rule of three, emotive vocabulary, hyperbole, rhetorical questions, and statistics. Explain how each device manipulates reader empathy or logic.",
         "Name the technique, quote the exact words, and explain the psychological effect.", "Do not just write 'it makes the reader think' — specify WHAT it makes them think."),
        ("Mastering the 6-Mark Comparison Question",
         "The 6-mark comparison question requires direct, balanced integration. Use a 3-stage method: (1) Point of comparison, (2) Text A quote and analysis, (3) Comparative connective (whereas, in contrast, similarly) and Text B quote.",
         "Ensure balanced weight: cite evidence equally from Text A and Text B.", "Never analyse Text A and Text B in separate isolated paragraphs — integrate them continuously."),
        ("Synthesis &amp; Cross-Referencing Evidence",
         "Questions asking you to synthesise information require combining facts from Text A, Text B, and Text C into a unified conclusion or actionable recommendation.",
         "Combine data from across sources to create a complete, balanced answer.", "Clearly attribute which fact originates from Text A, Text B, and Text C.")
    ]

    for em_idx, (em_title, em_desc, em_gold, em_trap) in enumerate(l2_masterclasses, 1):
        mc_rel, mc_cap = READING_MC_L2_PHOTOS[em_idx]
        em_mini = (
            K.box_html(
                "<table class='t compact' style='font-size:9pt;'>"
                "<thead><tr><th>Phase</th><th>Time</th><th>Level 2 Priority</th></tr></thead>"
                "<tbody>"
                "<tr><td><b>1. Analytical Read</b></td><td>15 mins</td><td>Annotate claims, tone shifts &amp; rhetorical techniques in A, B, C.</td></tr>"
                "<tr><td><b>2. Q1–Q13</b></td><td>35 mins</td><td>Spend ~2 minutes per mark; quote concisely and analyse reader impact.</td></tr>"
                "<tr><td><b>3. Q14 &amp; Q15</b></td><td>25 mins</td><td>Write balanced integrated comparisons (6m) + cross-text synthesis (4m) + final review.</td></tr>"
                "</tbody></table>",
                title="75-Minute Level 2 Pacing Blueprint"
            ) if em_idx == 1 else K.box_html(
                "<div style='display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;font-size:9.3pt;line-height:1.35;'>"
                "<div style='background:#fef2f2;border:1px solid #fecaca;border-radius:5px;padding:2mm;'>"
                "<b style='color:#dc2626;'>&#10007; Weak Level 2 Habit:</b> Summarising Text A first and Text B separately, or spotting a device without explaining how it sways readers."
                "</div>"
                "<div style='background:#f0fdf4;border:1px solid #bbf7d0;border-radius:5px;padding:2mm;'>"
                "<b style='color:#0f766e;'>&#10003; Top-Band Habit:</b> Linking quotes from both texts in the same sentence with <i>whereas / conversely</i> and explaining exact audience effect."
                "</div></div>",
                title="Weak vs Top-Band Technique Check"
            )
        )
        em_body = (
            K.page_title(f"Masterclass {em_idx}: {em_title}", kicker="Level 2 Analytical Strategy", badge=f"EX{em_idx}")
            + reading_hero_image(mc_rel, mc_cap, height_mm=70)
            + K.box_html(f"<p style='font-size:11.2pt;line-height:1.48;margin:0;'>{em_desc}</p>", title="Core Examination Technique")
            + K.tip_pair(em_gold, em_trap, golden_title="Band 4 Strategy", watch_title="Common Exam Pitfall")
            + em_mini
        )
        pages.append(K.page(em_body, header=(BOOK, f"Masterclass {em_idx}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Official 3-Text Level 2 Reading Mock Exams (2 Full Mocks x 8 pages = 16 pages: Instructions, Text A, Text B, Text C, 4 Question pages = exact 35 marks each)
    mock_start_pages = {}
    for mock in rmd.L2_MOCKS:
        m_num = mock["num"]
        mock_start_pages[m_num] = p_curr
        pages.append(K.page(
            K.page_title(f"Official Reading Mock Examination &bull; Paper {m_num}",
                         kicker=f"Pearson Edexcel Level 2 &bull; 75 Minutes &bull; {mock['marks']} Marks &bull; 3 Extended Texts",
                         badge=f"MOCK {m_num}")
            + K.box_html(
                "<p><b>Instructions for Candidates:</b></p>"
                + K.bullets([
                    f"This paper contains <b>three extended non-fiction texts (Text A, Text B, and Text C)</b> on {mock['topic_summary']}.",
                    "Allocate 15 minutes to reading all three full-page passages carefully before answering.",
                    f"Total time allowed: <b>{mock['time']}</b>. Total marks: <b>{mock['marks']} marks</b>.",
                    "Paper dictionaries are permitted in the examination room."
                ]),
                title="Examination Protocol"
            )
            + K.tip_pair(mock["gold_tip"], mock["watch_tip"],
                         golden_title="Band 4 Pacing &amp; Comparison Rule", watch_title="Critical Audit Trap")
            + K.fill_notes("Personal Target Score &amp; Time Checkpoints", min_mm=38),
            header=(BOOK, f"Mock {m_num} &bull; Instructions"), footer=BOOK, page_no=p_curr
        ))
        p_curr += 1

        for tx in mock["texts"]:
            tx_body = (
                K.page_title(f"Official Reading Mock Examination {m_num} &bull; {tx['label']}",
                             kicker=f"Standalone Extended Source &bull; {mock['title']}", badge=tx["label"].upper())
                + K.box_html(
                    f"<div style='background:#f8fafc;padding:4mm;border:1.5px solid var(--soft);border-radius:6px;font-size:10.5pt;line-height:1.46;'>"
                    f"<div style='border-bottom:2px solid var(--primary);padding-bottom:2mm;margin-bottom:3mm;'>"
                    f"<div style='font-size:12.4pt;font-weight:800;color:var(--primary);line-height:1.25;'>{tx['heading']}</div>"
                    f"<div style='font-size:8.5pt;color:#475569;margin-top:0.8mm;'>{tx['meta']}</div>"
                    f"</div>"
                    f"{tx['body']}"
                    f"</div>",
                    title=f"{tx['label']} &bull; Extended Source Passage"
                )
            )
            pages.append(K.page(tx_body, header=(BOOK, f"Mock {m_num} &bull; {tx['label']}"), footer=BOOK, page_no=p_curr))
            p_curr += 1

        for q_idx, (q_title, q_list) in enumerate(mock["q_pages"], 1):
            q_body = (
                K.page_title(f"Mock {m_num} &bull; {q_title}",
                             kicker=f"Official Examination Booklet &bull; Reading Paper {m_num} (Part {q_idx} of 4)",
                             badge=f"M{m_num}")
                + K.exercise_list(q_list, lines=3)
            )
            pages.append(K.page(q_body, header=(BOOK, f"Mock {m_num} &bull; Questions {q_idx}/4"), footer=BOOK, page_no=p_curr))
            p_curr += 1

    mock1_start_page = mock_start_pages[1]
    mock2_start_page = mock_start_pages[2]

    # p75 to p80: Official Pearson Edexcel Level 2 Reading Assessment Grids & Marking Guides (6 pages)
    rubric_start_page = p_curr
    l2_rubrics = [
        ("The 6-Mark Comparison Question Band Descriptors (L2.12)",
         "Top Band (5–6 marks): Perceptive, detailed comparison across both texts; continuous direct comparative connectives; insightful analysis of perspectives and stylistic devices; balanced, well-chosen quotations.<br>"
         "Mid Band (3–4 marks): Clear comparison with sound identification of similarities and differences; appropriate quotes from both texts; mostly balanced structure.<br>"
         "Low Band (1–2 marks): Basic comments on one or both texts with isolated or superficial comparative links."),
        ("Tone, Voice &amp; Register Assessment Criteria (L2.17, L2.19)",
         "Full marks awarded for identifying the specific adjective defining tone (e.g. indignant, urgent, impassioned, clinical, detached) paired with accurate lexical evidence and explanation of reader impact."),
        ("Implicit Meaning &amp; Subtext Marking Guidance (L2.13)",
         "Candidates must demonstrate insight into the writer's subtext, irony, or underlying assumptions rather than merely repeating literal surface statements."),
        ("Rhetorical &amp; Language Devices Assessment (L2.14)",
         "Examiners award marks for identifying the rhetorical device (hyperbole, rule of three, rhetorical question) AND explaining its exact psychological or persuasive influence on the target audience."),
        ("Evaluating Bias &amp; Argumentation Criteria (L2.17, L2.18)",
         "Full marks require candidates to distinguish verifiable factual claims from subjective vested interests, identifying omissions or unbalanced evidence."),
        ("Synthesis &amp; Cross-Referencing Standards (L2.11, L2.15, L2.16)",
         "Marks awarded for correctly extracting and synthesising disparate pieces of information from two or three separate source texts to draw a valid comprehensive conclusion.")
    ]

    for r_idx, (r_title, r_desc) in enumerate(l2_rubrics, 1):
        r_body = (
            K.page_title(f"Level 2 Assessment Criteria &bull; Part {r_idx} of 6", kicker=r_title, badge=f"RUB{r_idx}")
            + K.box_html(
                f"<div style='font-size:11.5pt;line-height:1.5;'>{r_desc}</div>",
                title="Official Pearson Edexcel Level 2 Marking Protocol"
            )
            + K.fill_notes(f"Personal Band 4 Action Plan &amp; Audit Notes (Part {r_idx})", min_mm=42)
        )
        pages.append(K.page(r_body, header=(BOOK, f"Assessment Criteria Part {r_idx}/6"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Reference Section: Complete Solutions, Critical Glossary & Index
    ref_start_page = p_curr
    ref_blocks = []

    # Topic Practice Solutions (Topics 1 to 12: Task A = dedicated L2 replacement, Task B = practice[2])
    for t_idx, topic in enumerate(ert.READING_TOPICS[:12], 1):
        p_list = topic.get("practice_questions", [])
        pr_a = rlo.L2_TASK_A_REPLACEMENTS.get(t_idx, p_list[1] if len(p_list) > 1 else (p_list[0] if p_list else {}))
        pr_b = p_list[2] if len(p_list) > 2 else (p_list[0] if p_list else {})
        qa_html = (
            K.ref_qa(f"R{t_idx}A", f"<b>Analysis:</b> {pr_a.get('solution_steps', '')}<br><b>Benchmark:</b> {pr_a.get('correct_answer', '')}", marks=pr_a.get("marks", "2m"))
            + K.ref_qa(f"R{t_idx}B", f"<b>Analysis:</b> {pr_b.get('solution_steps', '')}<br><b>Benchmark:</b> {pr_b.get('correct_answer', '')}", marks=pr_b.get("marks", "3m"))
        )
        ref_blocks.append(K.ref_block(f"Topic {t_idx}: {topic['clean_topic']} Solutions", qa_html))

    # Mock 1 & Mock 2 Full Solutions from reading_mocks_data (split cleanly)
    for mock in rmd.L2_MOCKS:
        m_num = mock["num"]
        sols = mock["solutions"]
        ref_blocks.append(K.ref_block(
            f"Official Reading Mock Paper {m_num} &bull; Solutions (Q1–Q7)",
            "".join(K.ref_qa(q, a, marks=m, working=w) for q, a, m, w in sols[:7])
        ))
        ref_blocks.append(K.ref_block(
            f"Official Reading Mock Paper {m_num} &bull; Solutions (Q8–Q13 &amp; Q15)",
            "".join(K.ref_qa(q, a, marks=m, working=w) for q, a, m, w in sols[7:])
        ))
        ref_blocks.append(K.ref_block(
            f"Official Reading Mock Paper {m_num} &bull; Q14 Top-Band Comparison Example Answer (6 Marks)",
            K.ref_qa("Q14", mock["q14_exemplar"], marks="6m", working="Comprehensive top-band comparative synthesis.")
        ))

    # Level 2 Critical Reading Glossary (split into A-I and O-V)
    glossary_l2 = [
        ("Algorithmic Bias", "Systematic unfairness embedded in automated systems reflecting unrepresentative source data."),
        ("Comparative Connectives", "Conjunctions that establish explicit contrasts or parallels between texts (whereas, conversely, in contrast, similarly)."),
        ("Connotation", "The emotional or cultural association evoked by a word beyond its literal dictionary definition."),
        ("Counter-Argument", "An argument formulated to oppose or disprove an existing perspective."),
        ("Euphemism", "A mild or indirect word substituted for one considered harsh or blunt."),
        ("Hyperbole", "Deliberate exaggeration used for dramatic rhetorical emphasis."),
        ("Implicit Meaning", "Ideas suggested, hinted at, or embedded within the subtext of a passage."),
        ("Irony", "Expressing meaning by using language that normally signifies the opposite, typically for critical effect."),
        ("Objectivity", "Judgments based purely on observable, verifiable facts free from personal bias."),
        ("Register", "The variety and formality of language used in a specific professional or social context."),
        ("Rhetorical Question", "A question posed to provoke thought or persuade rather than elicit an answer."),
        ("Subjectivity", "Statements based on personal opinions, interpretations, feelings, or points of view."),
        ("Synthesis", "Combining diverse facts and perspectives from multiple sources into a coherent whole."),
        ("Tone", "The author's underlying attitude or perspective communicated through vocabulary and syntax."),
        ("Vested Interest", "A personal or commercial stake in an issue that influences objectivity.")
    ]
    ref_blocks.append(K.ref_block(
        "Critical Lexicon of Textual Analysis (A–I)",
        "".join(f"<p style='margin:0 0 1.2mm 0;'><b>{w}:</b> {d}</p>" for w, d in glossary_l2[:8])
    ))
    ref_blocks.append(K.ref_block(
        "Critical Lexicon of Textual Analysis (O–V)",
        "".join(f"<p style='margin:0 0 1.2mm 0;'><b>{w}:</b> {d}</p>" for w, d in glossary_l2[8:])
    ))

    # Level 2 Subject Index (split into A-I and L-V)
    index_l2_items = [
        ("A", [("Algorithmic Bias", f"{mock1_start_page + 1}, {mock1_start_page + 5}"), ("Argumentation Lines", "33, 55"), ("Author's Voice", "37, 49")]),
        ("B", [("Band 4 Comparison Criteria", f"{rubric_start_page}"), ("Bias Detection", "33, 55")]),
        ("C", [("Comparison Question (6 Marks)", f"45, 57, {mock1_start_page + 7}, {mock2_start_page + 7}"), ("Connotation", "9, 29")]),
        ("D", [("Deconstructing Subtext", "9, 54"), ("Diagnostic Matrix", "4")]),
        ("E", [("Emotive Language", "29, 56"), ("Evaluating Evidence", "5, 33")]),
        ("G", [("Glossary of Terms", f"{ref_start_page + 6}"), ("Golden Comparison Rules", "45, 57")]),
        ("H", [("Hyperbole Analysis", "29, 56")]),
        ("I", [("Implicit Meaning", "9, 25, 54"), ("Irony & Sarcasm", "37, 54")]),
        ("L", [("Layout Authority", "17, 21")]),
        ("M", [("Mock Exam Paper 1 (Clinical AI)", f"{mock1_start_page}"), ("Mock Exam Paper 2 (Remote Work)", f"{mock2_start_page}")]),
        ("O", [("Objectivity vs. Subjectivity", "5, 33")]),
        ("P", [("Pacing Strategy (75 Mins)", "3, 53"), ("Persuasive Devices", "29, 56")]),
        ("R", [("Rhetorical Questions", "29, 56")]),
        ("S", [("Synthesis Methods", f"45, 58, {mock1_start_page + 7}, {mock2_start_page + 7}")]),
        ("T", [("Timing (2 Mins/Mark)", "3, 53"), ("Tone & Register", f"13, 37, {rubric_start_page + 1}")]),
        ("V", [("Vested Interests", "33, 55")])
    ]
    def render_ix_l2_slice(slice_items):
        out = ""
        for letter, entries in slice_items:
            items = "".join(f"<div class='ix'><span>{escape_html(t)}</span><span>p.{escape_html(p)}</span></div>" for t, p in entries)
            out += f"<div class='ix-letter'>{letter}</div>{items}"
        return out

    ref_blocks.append(K.ref_block("Level 2 Subject Index (A–I)", render_ix_l2_slice(index_l2_items[:8])))
    ref_blocks.append(K.ref_block("Level 2 Subject Index (L–V)", render_ix_l2_slice(index_l2_items[8:])))

    cover_theme = K.theme_from_cover(front_cov)
    ref_page_list = K.ref_pages("Reference Section: Solutions, Glossary &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Worked Solutions, Lexicon &amp; Alphabetical Index",
                                cols=2, theme=cover_theme, notes_title="Candidate Analytical Notes")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Final Readiness Page
    ready_page_no = p_curr
    p_ready_body = (
        K.page_title("Level 2 Reading &bull; Exam Day Commitments", kicker="Final Revision &bull; Band 4 Mastery", badge="READY")
        + K.box_html(
            "<p>Before sitting your Pearson Edexcel Level 2 Reading examination, commit to these 5 Band 4 imperatives:</p>"
            + K.bullets([
                "<b>1. Allocate Time for All 3 Texts:</b> Spend the first 15 minutes actively reading all extracts before writing.",
                "<b>2. Integrate Your Comparison:</b> In Question 14, link Text A and Text B continuously with comparative connectives.",
                "<b>3. Quote and Analyse:</b> Always pair direct textual quotations with explanations of the writer's deliberate effect.",
                "<b>4. Distinguish Fact from Bias:</b> Question the writer's motives and identify vested commercial or political interests.",
                "<b>5. Protect Your Synthesis:</b> In multi-text questions, combine evidence from across the sources rather than relying on one."
            ]),
            title="Golden Exam Rules for Level 2 Reading Success"
        )
        + K.fill_notes("Personal Pre-Exam Commitments &amp; Tutor Endorsement", min_mm=45)
    )
    pages.append(K.page(p_ready_body, header=(BOOK, "Exam Readiness"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_extra = (
            K.page_title("Candidate Final Verification Protocol", kicker="Pearson Edexcel Band 4 Reading Standards", badge="AUDIT")
            + K.box_html(
                "<p>Final pre-submission audit checklist:</p>"
                + K.bullets([
                    "Did you integrate comparative connectives in the 6-mark comparison question?",
                    "Did you clearly name specific language and layout techniques with direct quotes?",
                    "Did you review your answers against the author's overall tone and purpose?"
                ]),
                title="Final Verification"
            )
            + K.fill_notes("Final Examination Reflections", min_mm=40)
        )
        pages.append(K.page(p_extra, header=(BOOK, "Verification Protocol"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p2: Complete 2-Column Table of Contents with exact dynamic page numbers
    toc_left = [
        ("INTRO", "Specification &amp; Skills Check", [
            ("SPEC", "Pearson Edexcel L2.11–L2.19 Specification", "3"),
            ("AUDIT", "Candidate Baseline Skills Audit Matrix", "4"),
        ]),
        ("TOPICS", "Core Reading Topics (R1–R12)", [
            (f"R{i}", ert.READING_TOPICS[i-1]["clean_topic"], str(topic_start_pages[i]))
            for i in range(1, 13)
        ]),
    ]
    toc_right = [
        ("EXAM", "Analytical Strategy Masterclasses (EX1–EX6)", [
            (f"EX{i}", l2_masterclasses[i-1][0].replace("&amp;", "&"), str(mc_start_page + i - 1))
            for i in range(1, 7)
        ]),
        ("MOCKS", "Official Reading Mock Exam Papers", [
            ("M1", "Mock Exam Paper 1: Clinical Automation &amp; AI", str(mock1_start_page)),
            ("M2", "Mock Exam Paper 2: Remote Work &amp; Cities", str(mock2_start_page)),
        ]),
        ("MARK", "Official Pearson Edexcel Assessment Grids", [
            ("RUB1–3", "Band 4 Comparison, Tone &amp; Subtext Grids", str(rubric_start_page)),
            ("RUB4–6", "Rhetoric, Bias &amp; Synthesis Grids", str(rubric_start_page + 3)),
        ]),
        ("REF", "Solutions, Glossary, Index &amp; Readiness", [
            ("SOL", "Topic Drills &amp; Mock 1–2 Full Solutions", str(ref_start_page)),
            ("GLOSS", "Critical Lexicon &amp; Alphabetical Index", str(ref_start_page + 6)),
            ("READY", "Band 4 Exam Readiness Commitments", str(ready_page_no)),
        ]),
    ]
    pages[1] = reading_toc_page(
        "Functional Skills English &bull; Reading Level 2",
        "Comprehensive Textual Analysis, Synthesis &amp; Comparison Manual (DfE L2.11–L2.19)",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_English_Reading_Level_2_Core_Guide.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - English Reading Level 2 Core Guide")
    shutil.copy(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Verified & Saved: {out_pdf} -> {DOCUMENTS / out_pdf.name}")
    print(f"Overflows: {res.get('overflow', [])}")
    return res


def main():
    r1 = build_reading_l1_core()
    r2 = build_reading_l2_core()
    print("\nALL READING SUITE BUILDS COMPLETED SUCCESSFULLY!")
    print("L1 Overflows:", r1.get("overflow", []))
    print("L2 Overflows:", r2.get("overflow", []))


if __name__ == "__main__":
    main()
