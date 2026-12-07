#!/usr/bin/env python3
"""
books/a4/build_spag_suite_a4.py
=============================================================================
Compiles all 3 Master Functional Skills SPaG publications in the A4 design:
1. MasterFunctionalSkills_SPaG_Level_2_Mastery.pdf
2. MasterFunctionalSkills_SPaG_Level_1_Mastery.pdf
3. MasterFunctionalSkills_SPaG_Entry_Level_3_Mastery.pdf

Upgrades applied:
- Complete 2-column Table of Contents on Page 2 listing every single Unit,
  Vocabulary Module, Workout Series, Mock Exam, and Reference Section
- Wide-angle 16:9 establishing photographs (from e3_thematic, writing_thematic,
  and reading_thematic) with compact single-line captions across all Unit Practise
  pages, all 36 Vocabulary in Use visual dictionary tiles, and Mock Writing Exams
- Zero repeats of photos within any book, proper head-safe object-position framing
- Granular per-unit, per-workout, and per-mock Reference Section blocks so
  2-column CSS grid pages have 0 column/page overflows
- 100% confidentiality compliance (Tutor Subi, 0 forbidden organisation names)
=============================================================================
"""

import os
import sys
import shutil
from html import escape as escape_html
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROJECT_DIR / "books" / "spag"))

import a4_kit as K
import spag_data_l2
import spag_data_l1
import spag_l2_84p_units_1_13 as u_l2_p1
import spag_l2_84p_units_14_26 as u_l2_p2
import spag_l2_84p_diag_vocab as dv_l2
import spag_l2_84p_mocks_keys as mk_l2

import spag_l1_84p_units as u_l1
import spag_l1_84p_data as d_l1

import spag_data_e3_84p as d_e3
import generate_e3_data as u_e3
import spag_data_e3_extras as x_e3
import spag_data_e3_answers as a_e3
import spag_extra_workouts as sx
import book_photo_manifest as bpm

DOWNLOADS = PROJECT_DIR / "assets" / "downloads"
DOCUMENTS = Path("/home/subi/Documents")
COV = K.COVER_DIR

SPAG_L2_PHOTOS = bpm.get_book_photos("SPAG_L2")
SPAG_L1_PHOTOS = bpm.get_book_photos("SPAG_L1")
SPAG_E3_PHOTOS = bpm.get_book_photos("SPAG_E3")

TOP_ALIGNED_PHOTOS = {
    "reading_thematic/r3_l1_kitchen_fridge.jpg": "center 22%",
    "reading_thematic/r5_l1_hr_intranet.jpg": "center 24%",
    "reading_thematic/r6_l1_manual_handling.jpg": "center 20%",
    "reading_thematic/r7_l1_cycling_flyer.jpg": "center 26%",
    "reading_thematic/r8_l1_library_letter.jpg": "center 22%",
    "reading_thematic/r12_l1_apprentice_induction.jpg": "center 22%",
    "reading_thematic/mc1_exam_clock.jpg": "center 24%",
}


def resolve_spag_photo(rel_path):
    p = K.PHOTO_DIR / rel_path
    if p.exists():
        return p.resolve().as_uri()
    fallback = K.PHOTO_DIR / "writing_thematic/spag1_clauses.jpg"
    return fallback.resolve().as_uri()


def clean_mod_title(t):
    import re
    return re.sub(r"^Module\s+\d+\s*:\s*", "", str(t).strip(), flags=re.IGNORECASE)


def spag_practice_banner(rel_path, caption="", height_mm=58):
    """Proportional split SPaG banner with larger photo and full unwrapped caption panel."""
    uri = resolve_spag_photo(rel_path)
    obj_pos = TOP_ALIGNED_PHOTOS.get(rel_path, "center 10%")
    return K.split_hero_card(
        uri,
        caption=caption,
        height_mm=max(float(height_mm or 58), 58.0),
        pos="center 10%" if obj_pos.startswith("center 2") else obj_pos,
        kicker="SPaG IN CONTEXT",
        margin="0 0 1.6mm 0",
    )


def spag_float_practice_card(rel_path, caption="", width_mm=60):
    """Enlarged full-width editorial split card (~92x56mm photo) replacing undersized left box."""
    uri = resolve_spag_photo(rel_path)
    obj_pos = TOP_ALIGNED_PHOTOS.get(rel_path, "center 10%")
    return K.split_hero_card(
        uri,
        caption=caption,
        height_mm=56.0,
        pos="center 10%" if obj_pos.startswith("center 2") else obj_pos,
        kicker="SPaG WORKPLACE CONTEXT",
        margin="0 0 1.2mm 0",
    )


def spag_vocab_grid(tiles_data):
    """Renders 6 Vocabulary in Use visual dictionary tiles (3x2 grid) with elevated cards."""
    cards = []
    for rel_path, word_html, ex_sent in tiles_data:
        uri = resolve_spag_photo(rel_path)
        obj_pos = "center 10%"
        cards.append(
            f"<div style='border:1.5px solid var(--primary);border-radius:6px;overflow:hidden;"
            f"background:#fff;display:flex;flex-direction:column;box-shadow:0 1.5px 4px rgba(0,0,0,0.08);'>"
            f"<div style='width:100%;aspect-ratio:16/10;overflow:hidden;background:#0f172a;'>"
            f"<img src='{uri}' alt='' style='width:100%;height:100%;object-fit:cover;"
            f"object-position:{obj_pos};display:block;'/>"
            f"</div>"
            f"<div style='padding:2mm 2.4mm;flex:1;display:flex;flex-direction:column;justify-content:space-between;'>"
            f"<div style='font-size:9.2pt;font-weight:800;color:var(--primary);line-height:1.22;margin-bottom:1mm;'>{word_html}</div>"
            f"<div style='font-size:7.8pt;line-height:1.28;color:#334155;font-style:italic;'>{ex_sent}</div>"
            f"</div>"
            f"</div>"
        )
    return (
        f"<div style='display:grid;grid-template-columns:repeat(3,minmax(0,1fr));"
        f"gap:3mm;margin-top:1.5mm;'>"
        f"{''.join(cards)}"
        f"</div>"
    )


def spag_toc_page(level_label, subtitle, sections_left, sections_right, footer_book):
    """Standard uncluttered 2-column Table of Contents on Page 2."""
    return K.standard_toc_page(
        book_title=level_label,
        level_kicker="Master Functional Skills &bull; Reformed English SPaG",
        subtitle=subtitle,
        sections=sections_left,
        footer_book=footer_book,
        page_no=2,
        cols=2,
        right_sections=sections_right,
    )


# =============================================================================
# 1. SPaG Level 2 Mastery
# =============================================================================
def build_spag_l2():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_SPaG_Level_2_Mastery.pdf")
    print("="*70)

    BOOK = "Spelling, Punctuation & Grammar Guide (Level 2)"
    front_cov = COV / "spag_l2_mastery_cover-01.png"
    back_cov = COV / "spag_l2_mastery_cover-02.png"

    all_units = u_l2_p1.UNITS_1_TO_13 + u_l2_p2.UNITS_14_TO_26
    pages = []
    _l2_photo_it = iter(SPAG_L2_PHOTOS)

    def next_wide_photo():
        rel = next(_l2_photo_it)
        return rel

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # p2: Placeholder for 2-Column Table of Contents
    pages.append(None)

    # p3-6: Diagnostic Assessment (4 pages, 10 authentic questions total)
    diag_qs = spag_data_l2.L2_DIAGNOSTIC["questions"]
    scoring_rows = spag_data_l2.L2_DIAGNOSTIC["scoring"]

    def make_ex_items(qs):
        items = []
        for q in qs:
            clean_opts = [o[3:] if len(o) > 3 and o[1] == ")" else o for o in q["options"]]
            pr = q.get("prompt", "")
            top = q.get("topic", "")
            items.append({
                "q": f"<b>{pr}</b> <span style='font-size:10pt;color:var(--muted);font-weight:400;'>({top})</span>",
                "options": clean_opts,
                "marks": 1
            })
        return items

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 1 of 4",
                     kicker="Skills Check &bull; Questions 1&ndash;3",
                     lead="Answer each question. Circle your chosen answer. Do not use a dictionary.")
        + K.exercise_list(make_ex_items(diag_qs[0:3]), start=1),
        header=(BOOK, "Diagnostic 1/4"), footer=BOOK, page_no=3
    ))

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 2 of 4",
                     kicker="Skills Check &bull; Questions 4&ndash;6",
                     lead="Identify the correct sentence structure, punctuation, and capitalisation.")
        + K.exercise_list(make_ex_items(diag_qs[3:6]), start=4),
        header=(BOOK, "Diagnostic 2/4"), footer=BOOK, page_no=4
    ))

    score_table = """<div class="box" style="padding:2.5mm 3.5mm;background:#fff;border:1.5px solid var(--soft);margin-top:2mm;">
      <div style="font-weight:700;color:var(--primary);font-size:11pt;margin-bottom:1.5mm;">Your Starting Score Guide &amp; Recommended Study Pathway</div>
      <table style="width:100%;border-collapse:collapse;font-size:9.6pt;">
        <thead>
          <tr style="background:var(--light);color:var(--primary);text-align:left;">
            <th style="padding:1.5mm;border:1px solid var(--soft);">Score Range</th>
            <th style="padding:1.5mm;border:1px solid var(--soft);">Readiness Level</th>
            <th style="padding:1.5mm;border:1px solid var(--soft);">Recommended Curriculum Route</th>
          </tr>
        </thead>
        <tbody>"""
    for row in scoring_rows:
        score_table += f"""
          <tr>
            <td style="padding:1.5mm;border:1px solid var(--soft);font-weight:700;">{row['range']}</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);color:var(--accent);font-weight:600;">{row['status']}</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);">{row['advice']}</td>
          </tr>"""
    score_table += """</tbody></table></div>"""

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 3 of 4",
                     kicker="Skills Check &bull; Questions 7&ndash;8",
                     lead="Grammar and syntax accuracy questions, followed by the diagnostic benchmark marking guide.")
        + K.exercise_list(make_ex_items(diag_qs[6:8]), start=7)
        + score_table,
        header=(BOOK, "Diagnostic 3/4"), footer=BOOK, page_no=5
    ))

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 4 of 4",
                     kicker="Skills Check &bull; Questions 9&ndash;10 &amp; Study Plan",
                     lead="Final vocational diagnostic questions and your personalised revision action plan.")
        + K.exercise_list(make_ex_items(diag_qs[8:10]), start=9)
        + K.tip_pair("Check your diagnostic score against the answer keys in the Reference Section.",
                     "Prioritise the specific units flagged in questions you found challenging.",
                     golden_title="Tutor Golden Rule", watch_title="Revision Target")
        + K.fill_lines("Candidate Action Plan &amp; Priority Units to Master", min_mm=30, gap_mm=9.5),
        header=(BOOK, "Diagnostic 4/4"), footer=BOOK, page_no=6
    ))

    # p7-58: 26 Units (52 pages)
    characters = [
        ("Subi", "subi tutor man", "#0c4a6e"),
        ("Marcus", "marcus apprentice", "#0d9488"),
        ("Sarah", "sarah care nurse", "#be123c"),
        ("Sam", "sam learner thinking", "#475569"),
        ("Nadia", "nadia office coordinator", "#7c3aed"),
    ]

    p_curr = 7
    unit_start_pages = {}
    for u_idx, u in enumerate(all_units):
        u_num = u["unit"]
        unit_start_pages[u_num] = p_curr
        char_name, char_kw, char_col = characters[u_idx % len(characters)]

        # --- Left Page: Learn ---
        anchor_title = u.get("format_link", u.get("anchor_title", "Workplace Scenario"))
        if len(anchor_title) > 90:
            anchor_title = anchor_title[:87] + "..."
        rule_title = u.get("rule_title", "Sentence Rules &amp; Core Structural Rules")
        rule_text = K.clean_legacy(u.get("rule_text", ""))
        bad_text = u.get("worked_bad", "Example with error.")
        good_text = u.get("worked_good", "Corrected example.")
        why_text = u.get("worked_why", "Grammatical explanation.")

        font_sz = "9.5pt" if len(rule_text) > 1100 else ("10pt" if len(rule_text) > 900 else "10.5pt")
        lh = "1.2" if len(rule_text) > 1100 else ("1.25" if len(rule_text) > 900 else "1.28")
        bubble_h = 44 if len(rule_text) > 1100 else 48

        left_body = (
            K.page_title(u["title"], kicker=f"Unit {u_num} &bull; {u['strand']}", badge=u_num)
            + K.tutor_tip(
                "Subi &bull; Lead Tutor",
                f"<b style='color:var(--accent)'>A &nbsp;The Concept in Practice:</b> {anchor_title}",
                kicker=f"UNIT {u_num} CONTEXT"
            )
            + f"""<div class="box rule" style="padding:2mm 3.5mm;font-size:{font_sz};line-height:{lh};">
                <div class="bt" style="margin-bottom:1mm;"><span class="ico">&#9733;</span>B &nbsp;{rule_title}</div>
                <div style="font-size:{font_sz};">{rule_text}</div>
              </div>"""
            + K.compare(
                f"<div style='font-size:10pt;line-height:1.22;'>{bad_text}</div>",
                f"<div style='font-size:10pt;line-height:1.22;'>{good_text}</div><div style='font-size:9pt;color:var(--muted);margin-top:1mm;'><b>Rule:</b> {why_text}</div>",
                stacked=False, bad_label="&#10007; Common Error", good_label="&#10003; Model Solution"
            )
            + K.fill_lines(
                f"Spot &amp; Fix Quick Check: Write one corrected or original example using the Unit {u_num} rule.",
                min_mm=(10 if len(rule_text) > 950 else 16), gap_mm=7.5
            )
        )
        pages.append(K.page(left_body, header=(BOOK, f"Unit {u_num} &bull; Learn"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # --- Right Page: Practise (with wide-angle thematic photo banner & 1-line caption) ---
        ex_a_items = []
        for q_tuple in u.get("exercise_a", [])[:2]:
            q_text, opts = q_tuple[0], q_tuple[1]
            clean_opts = [o[3:] if len(o) > 3 and o[1] == ")" else o for o in opts]
            ex_a_items.append({"q": q_text, "options": clean_opts})

        ex_b_items = []
        for b_idx, b_tuple in enumerate(u.get("exercise_b", [])[:2]):
            prompt_type, original = b_tuple[0], b_tuple[1]
            n_lines = 1 if u_num in (1, 2, 4, 5, 6, 7, 8, 19, 20) else 2
            ex_b_items.append((f"<b>[{prompt_type}]:</b> <i>{original}</i>", n_lines))

        u_photo = next_wide_photo()
        u_cap = f"Unit {u_num} Workplace Context ({u.get('anchor_title', u['title'])}): Applying {u['title']}."
        right_body = (
            K.section("A", "Tick the correct sentence")
            + spag_float_practice_card(u_photo, u_cap, width_mm=60)
            + K.exercise_list(ex_a_items)
            + K.section("B", "Rewrite each sentence correctly")
            + K.exercise_list(ex_b_items, start=3)
            + K.fill_lines(f"<span style='color:var(--accent)'>C &nbsp;Applied Task:</span> Write two sentences using the rules from Unit {u_num}.", min_mm=6, gap_mm=7.0)
            + (
                K.box_html(
                    "<div style='font-size:9.3pt;line-height:1.35;display:grid;grid-template-columns:1fr 1fr;gap:8px;'>"
                    "<div><b>&lsquo;i before e except after c&rsquo;</b> (when sound is <i>ee</i>): <i>ach<b>ie</b>ve, bel<b>ie</b>ve, rec<b>ei</b>ve, dec<b>ei</b>ve</i>. Exceptions: <i>s<b>ei</b>ze, prot<b>ei</b>n</i> (and words like <i>anc<b>ie</b>nt, sc<b>ie</b>nce</i>).</div>"
                    "<div><b>Comparatives &amp; Superlatives:</b> Short words add <b>-er / -est</b> (<i>fast &rarr; faster &rarr; fastest</i>; double final consonant after short vowel: <i>hot &rarr; hotter</i>; drop y &rarr; <i>busier</i>). Long words use <b>more / most</b> (<i>more reliable, most efficient</i>).</div>"
                    "</div>",
                    title="Spelling Quick-Reference: &lsquo;i before e&rsquo; &amp; Comparatives / Superlatives"
                ) if u_num == 25 else ""
            )
        )
        pages.append(K.page(right_body, header=(BOOK, f"Unit {u_num} &bull; Practise"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p59-70: 6 Vocab in Use Modules (12 pages: 2 pages each)
    vocab_start_pages = {}
    vocab_mods = dv_l2.VOCABULARY_MODULES
    for v_idx, vm in enumerate(vocab_mods):
        vocab_start_pages[v_idx + 1] = p_curr
        v_title = clean_mod_title(vm["title"])
        tiles = []
        for row in vm.get("table_rows", [])[:6]:
            pre, meaning, ex_sent = row[0], row[1], row[2]
            clean_pre = str(pre).strip()
            tiles.append((
                next_wide_photo(),
                f"{clean_pre} <span style='font-size:8pt;color:var(--muted);font-weight:500;'>({meaning})</span>",
                ex_sent
            ))
        v_body_1 = (
            K.page_title(f"Vocabulary Module {v_idx+1}: {v_title}",
                         kicker="Vocabulary in Use &bull; Visual Dictionary",
                         lead="High-utility vocabulary and structural patterns for Functional Skills Level 2 writing.")
            + spag_vocab_grid(tiles)
        )
        pages.append(K.page(v_body_1, header=(BOOK, f"Vocab Module {v_idx+1} &bull; Dictionary"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        import re as _re_mod
        theory_html = _re_mod.sub(r"\s*/\s*-ize\b", "", str(vm.get("theory_text", "")))
        ex_pairs = vm.get("exercises", [])[:6]
        drill_items = [
            (ex_q, 1)
            for ex_q, _ex_a in ex_pairs
        ] or [
            (f"Write a workplace sentence demonstrating precise usage of <b>{vm['table_rows'][0][0]}</b>.", 2),
        ]
        v_body_2 = (
            K.page_title(f"Module {v_idx+1}: {v_title} &bull; Practice Drills",
                         kicker=f"Vocabulary in Use &bull; Module {v_idx+1} Applied Drills",
                         lead=vm.get("subtitle", "Apply newly acquired vocabulary to authentic vocational contexts."))
            + (K.box_html(f"<div style='font-size:8.8pt;line-height:1.28;'>{theory_html}</div>",
                          title=vm.get("theory_title", f"Module {v_idx+1} Linguistic Framework"))
               if theory_html.strip() else "")
            + K.exercise_list(drill_items)
            + (K.fill_notes(f"Module {v_idx+1} Workplace Application Sentences ({v_title})", min_mm=14)
               if len(ex_pairs) < 5 else "")
        )
        pages.append(K.page(v_body_2, header=(BOOK, f"Vocab Module {v_idx+1} &bull; Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p71-82: 12 Forensic Proofreading Workouts (12 pages)
    workouts_start_page = p_curr
    workouts = list(dv_l2.MIXED_WORKOUTS[:6]) + list(sx.L2_WORKOUTS_7_TO_12)
    for w_idx, w in enumerate(workouts):
        w_title = w["title"]
        memo_text = K.clean_legacy(w.get("doc_text", ""))
        doc_heading = w.get("doc_title", "Workplace Document for Audit & Correction")
        focus = w.get("coverage", "Workplace Proofreading")
        body = (
            K.page_title(f"Workout {w_idx+1}: {w_title}",
                         kicker=f"Careful Proofreading &bull; {focus}",
                         badge=w_idx+1)
            + K.box_html(memo_text, doc_heading)
            + K.table(["", "Error Identified in Text", "Professional Correction &amp; Rule"],
                      [[f"<b>{i}</b>", "<div style='height:8mm'></div>", ""] for i in range(1, 6)],
                      ["10mm", "45%", "45%"])
            + K.fill_notes("Key Examiner Learning Point &amp; Self-Check Reflection", 24)
        )
        pages.append(K.page(body, header=(BOOK, f"Proofreading Workout {w_idx+1}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p83-88: 3 Workplace Writing Mock Exams (6 pages: 2 pages each)
    mocks_start_page = p_curr
    mocks = mk_l2.EXAM_MOCKS
    for m_idx, m in enumerate(mocks[:3]):
        m_title = m["title"]
        m_scenario = K.clean_legacy(m.get("scenario", ""))
        m_proof_title = K.clean_legacy(m.get("proofreading_title", "PART 1: PROOFREADING AUDIT (5 ERRORS)"))
        m_proof_text = K.clean_legacy(m.get("proofreading_text", ""))
        m_prompt = K.clean_legacy(m.get("writing_task_prompt", ""))
        m_marks = 15

        m_photo = next_wide_photo()
        m_body_1 = (
            K.page_title(f"Official Mock Writing Exam {m_idx+1}", kicker=f"Exam Practice &bull; {m_marks} Marks", badge=f"M{m_idx+1}")
            + spag_practice_banner(m_photo, f"Mock Writing Exam {m_idx+1}: {m_title}", height_mm=24)
            + K.box_html(
                f"<p style='margin:0 0 1.2mm 0;'>{m_scenario}</p>"
                + (f"<div style='background:#fffbeb;border:1px solid #fcd34d;border-radius:4px;padding:1.8mm 2.5mm;margin:1.2mm 0;font-size:9.2pt;line-height:1.3;'>"
                   f"<div style='font-weight:800;color:#92400e;font-size:8.6pt;margin-bottom:0.8mm;'>PART 1 &bull; {m_proof_title} (Find &amp; Correct 5 Errors):</div>"
                   f"<div>{m_proof_text}</div></div>" if m_proof_text else "")
                + f"<div style='margin-top:1.2mm;font-weight:700;'>Part 2 &bull; Writing Task Prompt:</div><p style='margin:0.5mm 0 0 0;'>{m_prompt}</p>",
                f"Exam Scenario: {m_title}"
            )
            + K.tip_pair("Plan your structure (Opening, 3 Core Paragraphs, Professional Close) before writing.",
                         "Check every comma splice, homophone, and apostrophe before concluding.",
                         golden_title="Band 4 Writing Checklist", watch_title="Examiner Audit Trap")
            + K.fill_lines("Part 1 Error Corrections &amp; Part 2 Planning Notes", min_mm=22, gap_mm=8.5)
        )
        pages.append(K.page(m_body_1, header=(BOOK, f"Mock Exam {m_idx+1} &bull; Briefing"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        m_body_2 = (
            K.page_title(f"Mock Exam {m_idx+1} &bull; Candidate Response Booklet", kicker="Official Ruled Response Page")
            + K.fill_lines("Write your response below:", min_mm=210, gap_mm=9.5)
        )
        pages.append(K.page(m_body_2, header=(BOOK, f"Mock Exam {m_idx+1} &bull; Response"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Reference Back Matter via K.ref_pages (Granular blocks so 0 column overflows)
    ref_start_page = p_curr
    ref_blocks = []

    def _esc(s):
        return escape_html(str(s).replace("&rarr;", "→").replace("&mdash;", "—").replace("&ndash;", "–"))

    # 1. Diagnostic Assessment Solutions (exact 10 questions)
    p77 = mk_l2.ANSWER_KEYS_DATA.get('page_77', {})
    if 'diagnostic_answers' in p77:
        d_ans = p77['diagnostic_answers']
        chunk_sz = 10 if len(d_ans) > 10 else 5
        for c_start in range(0, len(d_ans), chunk_sz):
            c_slice = d_ans[c_start:c_start + chunk_sz]
            qa_html = "".join(f"<div class='qa'><span class='q-num'>Q{q}</span><span class='q-ans'><b>{ans}</b>: {_esc(exp)}</span></div>" for q, ans, exp in c_slice)
            ref_blocks.append(K.ref_block(f"Diagnostic Solutions (Questions {c_start+1}–{c_start+len(c_slice)})", qa_html))

    # 2. Units 1 to 26 Worked Solutions (each unit is its own compact ref_block)
    for k in sorted(mk_l2.ANSWER_KEYS_DATA.keys()):
        data = mk_l2.ANSWER_KEYS_DATA[k]
        if 'units' in data:
            for unum, uinfo in sorted(data['units'].items()):
                ex_a = _esc(uinfo.get('ex_a', ''))
                ex_b = _esc(uinfo.get('ex_b', ''))
                u_html = f"<div style='margin-bottom:1.2mm;'><b>Section A (Tick Q1–2):</b> {ex_a}</div><div><b>Section B (Rewrite Q3–4):</b> {ex_b}</div>"
                ref_blocks.append(K.ref_block(f"Unit {unum} Worked Solutions", u_html))

    # 3. Vocab Modules (split into Modules 1-3 and Modules 4-6)
    p82 = mk_l2.ANSWER_KEYS_DATA.get('page_82', {})
    if 'vocab_modules' in p82:
        vm_items = sorted(p82['vocab_modules'].items())
        v1 = "".join(f"<div style='margin-bottom:1mm;'><b>Module {m}:</b> {_esc(ans)}</div>" for m, ans in vm_items[:3])
        v2 = "".join(f"<div style='margin-bottom:1mm;'><b>Module {m}:</b> {_esc(ans)}</div>" for m, ans in vm_items[3:])
        ref_blocks.append(K.ref_block("Vocabulary in Use Keys (Modules 1–3)", v1))
        ref_blocks.append(K.ref_block("Vocabulary in Use Keys (Modules 4–6)", v2))

    # 4. Forensic Proofreading Workouts (Workouts 1-6 from p82 + Workouts 7-12 from spag_extra_workouts)
    if 'workouts' in p82:
        for w, ans in sorted(p82['workouts'].items()):
            ref_blocks.append(K.ref_block(f"Careful Proofreading Workout {w} Key", f"<div>{_esc(ans)}</div>"))
    for w_ext in sx.L2_WORKOUTS_7_TO_12:
        ref_blocks.append(K.ref_block(f"Careful Proofreading Workout {w_ext['workout']} Key", f"<div>{_esc(w_ext['ans'])}</div>"))

    # 5. Exam Mocks Proofreading (only Mocks 1-3 printed in the book)
    if 'exam_mocks_proof_summary' in p82:
        for m, ans in sorted(p82['exam_mocks_proof_summary'].items())[:3]:
            ref_blocks.append(K.ref_block(f"Workplace Writing Mock {m} Mark Scheme", f"<div>{_esc(ans)}</div>"))

    # 6. SPaG Glossary (split into 2 balanced blocks)
    glossary_l2 = [
        ("Active Voice", "Sentence structure where the subject performs the action (e.g. 'The manager approved the report')."),
        ("Passive Voice", "Sentence structure where the subject receives the action (e.g. 'The report was approved by the manager')."),
        ("Clause (Main / Independent)", "A group of words with a subject and finite verb that can stand alone as a complete sentence."),
        ("Clause (Subordinate / Dependent)", "A clause that provides extra context but cannot stand alone without an independent clause."),
        ("Comma Splice", "The error of joining two independent clauses with only a comma instead of a conjunction or semicolon."),
        ("Fragment", "An incomplete sentence lacking either a main verb or a subject."),
        ("Modal Verb", "An auxiliary verb indicating necessity, ability, or probability (e.g. must, should, would, could)."),
        ("Relative Pronoun", "A pronoun (who, which, that, whom, whose) introducing a relative clause."),
        ("Semicolon", "Punctuation mark (;) used to link closely related independent clauses or separate items in a complex list."),
        ("Subject-Verb Agreement", "The grammatical rule requiring singular subjects to take singular verbs and plural subjects to take plural verbs.")
    ]
    ref_blocks.append(K.ref_block(
        "Essential SPaG Glossary (A–F)",
        "".join(f"<dl><dt>{escape_html(t)}</dt><dd>{escape_html(d)}</dd></dl>" for t, d in glossary_l2[:6])
    ))
    ref_blocks.append(K.ref_block(
        "Essential SPaG Glossary (M–S)",
        "".join(f"<dl><dt>{escape_html(t)}</dt><dd>{escape_html(d)}</dd></dl>" for t, d in glossary_l2[6:])
    ))

    # 7. Index
    # 6. Dynamic Sorted Subject & Mechanics Index
    _p = lambda u: str(unit_start_pages.get(u, ""))
    index_l2_raw = [
        ("Active and passive voice", _p(16)),
        ("Apostrophes for omission", _p(10)),
        ("Apostrophes for possession", _p(11)),
        ("Colons in lists & explanations", _p(7)),
        ("Comma splices", _p(2)),
        ("Comparatives & superlatives", str(vocab_start_pages.get(6, ""))),
        ("Complex sentences", _p(19)),
        ("Dashes and brackets", _p(8)),
        ("Dependent clauses", _p(19)),
        ("FANBOYS conjunctions", _p(3)),
        ("Fragments", _p(1)),
        ("Homophones & confusables", f"{_p(23)}, {_p(24)}"),
        ("I before e spelling rule", str(vocab_start_pages.get(6, ""))),
        ("Modal verbs and diplomacy", _p(15)),
        ("Morphology (prefixes/suffixes)", f"{vocab_start_pages.get(5, '')}, {vocab_start_pages.get(6, '')}"),
        ("Parallel structure in lists", _p(21)),
        ("Parenthetical commas", _p(5)),
        ("Register transformation", _p(22)),
        ("Relative clauses", _p(20)),
        ("Semicolons", _p(6)),
        ("Subject-verb agreement", f"{_p(17)}, {_p(18)}"),
        ("Tenses (past simple vs perfect)", f"{_p(13)}, {_p(14)}"),
    ]
    from collections import defaultdict
    _by_l2 = defaultdict(list)
    for _t, _pg in sorted(index_l2_raw, key=lambda x: x[0].lower()):
        _by_l2[_t[0].upper()].append((_t, _pg))
    index_l2 = sorted(_by_l2.items())
    ix_html = ""
    for letter, entries in index_l2:
        items = "".join(f"<div class='ix'><span>{escape_html(t)}</span><span>p.{escape_html(p)}</span></div>" for t, p in entries)
        ix_html += f"<div class='ix-letter'>{letter}</div>{items}"
    ref_blocks.append(K.ref_block("Subject, Grammar &amp; Mechanics Index", ix_html))

    cover_theme = K.theme_from_cover(front_cov)
    ref_page_list = K.ref_pages("SPaG Level 2 Reference: Complete Solutions &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Worked Solutions, Glossary &amp; Index",
                                cols=2, theme=cover_theme, notes_title="Candidate SPaG Revision Log")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Candidate Self-Audit Matrix
    audit_page_no = p_curr
    p_audit_body = (
        K.page_title("Candidate SPaG Self-Assessment &amp; Skill Check", kicker="Final Independent Evaluation", badge="AUDIT")
        + K.box_html(
            "<p>Grade your SPaG accuracy against formal Pearson Edexcel Level 2 standards (Band 3 SPaG = 13–15 / 15 marks):</p>"
            + K.bullets([
                "<b>Punctuation Variety:</b> Full stops, commas in complex sentences, semicolons, colons, and apostrophes fully secure.",
                "<b>Grammar &amp; Syntax:</b> Zero comma splices or fragments; accurate subject-verb agreement across collective nouns.",
                "<b>Spelling:</b> Confident command of complex workplace vocabulary and confusable homophone pairs."
            ]),
            title="Pearson Edexcel Level 2 SPaG Benchmark Marking Guide"
        )
        + K.fill_notes("Personal Skill Progression &amp; Weakness Remediation Commitments", min_mm=45)
    )
    pages.append(K.page(p_audit_body, header=(BOOK, "My Confidence Check"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("Candidate SPaG Commitment &amp; Tutor Endorsement", kicker="Mastery Sign-Off &bull; Professional Development", badge="SIGN")
            + K.box_html(
                "<p>Confirm your ongoing commitment to professional standards of spelling, punctuation, and grammar:</p>"
                + K.bullets([
                    "<b>Daily Accuracy:</b> Apply the Golden Rules across all workplace emails, incident logs, and technical reports.",
                    "<b>Active Demarcation:</b> Maintain zero tolerance for comma splices, sentence fragments, and apostrophe slips.",
                    "<b>Lifelong Lexicon:</b> Continuously expand vocational vocabulary and cross-reference authoritative dictionaries."
                ]),
                title="Professional Literacy Declaration"
            )
            + K.tip_pair("Keep this mastery guide at your workstation as a permanent syntax and punctuation quick-reference.",
                         "Consistent accuracy in workplace correspondence builds professional credibility and authority.",
                         golden_title="Career Impact", watch_title="Best Practice")
            + K.fill_notes("Tutor Endorsement &amp; Candidate Next Steps", min_mm=30)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Tutor Endorsement"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p2: 2-Column Table of Contents
    toc_left = [
        ("DIAG", "Skills Check &amp; Routing", [
            ("D1–D4", "Quick Starting Check (Q1–Q10)", "3"),
        ]),
        ("U1–U18", "Grammar in Use Units (Part 1)", [
            (f"U{u['unit']}", u["title"], str(unit_start_pages[u["unit"]]))
            for u in all_units[:18]
        ]),
    ]
    toc_right = [
        ("U19–U26", "Grammar in Use Units (Part 2)", [
            (f"U{u['unit']}", u["title"], str(unit_start_pages[u["unit"]]))
            for u in all_units[18:]
        ]),
        ("VOCAB", "Visual Vocabulary in Use Modules (V1–V6)", [
            (f"V{i+1}", clean_mod_title(vocab_mods[i]["title"]), str(vocab_start_pages[i+1]))
            for i in range(len(vocab_mods))
        ]),
        ("DRILLS", "Proofreading Workouts &amp; Mock Exams", [
            ("W1–W12", "12 Careful Proofreading Workouts", str(workouts_start_page)),
            ("M1–M3", "3 Workplace Writing Mock Examinations", str(mocks_start_page)),
        ]),
        ("REF", "Solutions, Glossary, Index &amp; Audit", [
            ("SOL", "Diagnostic, Unit 1–26 &amp; Workout Keys", str(ref_start_page)),
            ("AUDIT", "Candidate SPaG Self-Assessment", str(audit_page_no)),
        ]),
    ]
    pages[1] = spag_toc_page(
        "Spelling, Punctuation & Grammar Guide (Level 2)",
        "The Complete 2-Page Spread Grammar, Punctuation &amp; Vocabulary Workbook",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_SPaG_Level_2_Mastery.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - Spelling, Punctuation & Grammar Guide (Level 2)")
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


# =============================================================================
# 2. SPaG Level 1 Mastery
# =============================================================================
def build_spag_l1():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_SPaG_Level_1_Mastery.pdf")
    print("="*70)

    BOOK = "Spelling, Punctuation & Grammar Guide (Level 1)"
    front_cov = COV / "spag_l1_mastery_cover-01.png"
    back_cov = COV / "spag_l1_mastery_cover-02.png"

    all_units = u_l1.L1_UNITS_26
    pages = []
    _l1_photo_it = iter(SPAG_L1_PHOTOS)

    def next_wide_photo():
        rel = next(_l1_photo_it)
        return rel

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # p2: Placeholder for 2-Column Table of Contents
    pages.append(None)

    # p3-6: Diagnostic Assessment (4 pages, 10 authentic questions total)
    diag_qs = spag_data_l1.L1_DIAGNOSTIC["questions"]
    scoring_rows = spag_data_l1.L1_DIAGNOSTIC["scoring"]

    def make_ex_items(qs):
        items = []
        for q in qs:
            clean_opts = [o[3:] if len(o) > 3 and o[1] == ")" else o for o in q["options"]]
            pr = q.get("prompt", "")
            top = q.get("topic", "")
            items.append({
                "q": f"<b>{pr}</b> <span style='font-size:10pt;color:var(--muted);font-weight:400;'>({top})</span>",
                "options": clean_opts,
                "marks": 1
            })
        return items

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 1 of 4",
                     kicker="Skills Check &bull; Questions 1&ndash;3",
                     lead="Answer each question carefully. Circle your chosen answer. Do not use a dictionary.")
        + K.exercise_list(make_ex_items(diag_qs[0:3]), start=1)
        + K.fill_notes("Examiner Checkpoint &bull; Questions 1 to 3 Notes", min_mm=30),
        header=(BOOK, "Diagnostic 1/4"), footer=BOOK, page_no=3
    ))

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 2 of 4",
                     kicker="Skills Check &bull; Questions 4&ndash;6",
                     lead="Identify correct capitalisation, punctuation, and sentence construction.")
        + K.exercise_list(make_ex_items(diag_qs[3:6]), start=4)
        + K.fill_notes("Examiner Checkpoint &bull; Questions 4 to 6 Notes", min_mm=30),
        header=(BOOK, "Diagnostic 2/4"), footer=BOOK, page_no=4
    ))

    score_table = """<div class="box" style="padding:2.5mm 3.5mm;background:#fff;border:1.5px solid var(--soft);margin-top:2mm;">
      <div style="font-weight:700;color:var(--primary);font-size:11pt;margin-bottom:1.5mm;">Your Starting Score Guide &amp; Recommended Study Pathway</div>
      <table style="width:100%;border-collapse:collapse;font-size:9.6pt;">
        <thead>
          <tr style="background:var(--light);color:var(--primary);text-align:left;">
            <th style="padding:1.5mm;border:1px solid var(--soft);">Score Range</th>
            <th style="padding:1.5mm;border:1px solid var(--soft);">Readiness Level</th>
            <th style="padding:1.5mm;border:1px solid var(--soft);">Recommended Curriculum Route</th>
          </tr>
        </thead>
        <tbody>"""
    for row in scoring_rows:
        score_table += f"""
          <tr>
            <td style="padding:1.5mm;border:1px solid var(--soft);font-weight:700;">{row['range']}</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);color:var(--accent);font-weight:600;">{row['status']}</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);">{row['advice']}</td>
          </tr>"""
    score_table += """</tbody></table></div>"""

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 3 of 4",
                     kicker="Skills Check &bull; Questions 7&ndash;8",
                     lead="Grammar and syntax accuracy questions, followed by the diagnostic benchmark marking guide.")
        + K.exercise_list(make_ex_items(diag_qs[6:8]), start=7)
        + score_table
        + K.fill_notes("Personal Learning Target &amp; Study Priority", min_mm=24),
        header=(BOOK, "Diagnostic 3/4"), footer=BOOK, page_no=5
    ))

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 4 of 4",
                     kicker="Skills Check &bull; Questions 9&ndash;10 &amp; Study Plan",
                     lead="Final practical diagnostic questions and your personalised revision action plan.")
        + K.exercise_list(make_ex_items(diag_qs[8:10]), start=9)
        + K.tip_pair("Check your diagnostic score against the answer keys in the Reference Section.",
                     "Prioritise the specific units flagged in questions you found challenging.",
                     golden_title="Tutor Golden Rule", watch_title="Revision Target")
        + K.fill_lines("Candidate Action Plan &amp; Priority Units to Master", min_mm=30, gap_mm=9.5),
        header=(BOOK, "Diagnostic 4/4"), footer=BOOK, page_no=6
    ))

    # p7-58: 26 Units (52 pages)
    characters = [
        ("Subi", "subi tutor man", "#0c4a6e"),
        ("Nadia", "nadia office coordinator", "#7c3aed"),
        ("Marcus", "marcus apprentice", "#0d9488"),
        ("Sarah", "sarah care nurse", "#be123c"),
        ("Sam", "sam learner thinking", "#475569"),
    ]

    p_curr = 7
    unit_start_pages = {}
    for u_idx, u in enumerate(all_units):
        u_num = u["unit"]
        unit_start_pages[u_num] = p_curr
        char_name, char_kw, char_col = characters[u_idx % len(characters)]

        # --- Left Page: Learn ---
        anchor_title = u.get("anchor_title", "Everyday Communication")
        if len(anchor_title) > 90:
            anchor_title = anchor_title[:87] + "..."
        rule_title = u.get("rule_formula_title", "Core Grammar Rule &amp; Sentence Pattern")
        rule_text = K.clean_legacy(u.get("rule_formula_html", ""))
        bad_text = u.get("worked_bad", "Example with error.")
        good_text = u.get("worked_good", "Corrected example.")
        why_text = u.get("worked_why", "Grammar rule explanation.")

        is_long = (u_num in (6, 11, 23, 25)) or (len(rule_text) > 950)
        font_sz = "8.8pt" if is_long else ("9.4pt" if len(rule_text) > 750 else "9.8pt")
        lh = "1.14" if is_long else ("1.18" if len(rule_text) > 750 else "1.22")
        bubble_h = 44 if is_long else 48
        cmp_sz = "8.8pt" if is_long else "9.4pt"
        pad_v = "1.0mm" if is_long else "1.5mm"

        left_body = (
            K.page_title(u["title"], kicker=f"Unit {u_num} &bull; Core Foundations", badge=u_num)
            + K.tutor_tip(
                "Subi &bull; Lead Tutor",
                f"<b style='color:var(--accent)'>A &nbsp;The Concept in Everyday Use:</b> {anchor_title}",
                kicker=f"UNIT {u_num} CONTEXT"
            )
            + f"""<div class="box rule" style="padding:{pad_v} 3.5mm;font-size:{font_sz};line-height:{lh};">
                <div class="bt" style="margin-bottom:1mm;"><span class="ico">&#9733;</span>B &nbsp;{rule_title}</div>
                <div style="font-size:{font_sz};">{rule_text}</div>
              </div>"""
            + K.compare(
                f"<div style='font-size:{cmp_sz};line-height:1.2;'>{bad_text}</div>",
                f"<div style='font-size:{cmp_sz};line-height:1.2;'>{good_text}</div><div style='font-size:9pt;color:var(--muted);margin-top:1mm;'><b>Why:</b> {why_text}</div>",
                stacked=False, bad_label="&#10007; Common Mistake", good_label="&#10003; Correct Sentence"
            )
            + K.fill_lines(
                f"Spot &amp; Fix Quick Check: Write one corrected or original example using the Unit {u_num} rule.",
                min_mm=(10 if is_long else 16), gap_mm=7.5
            )
        )
        pages.append(K.page(left_body, header=(BOOK, f"Unit {u_num} &bull; Learn"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # --- Right Page: Practise (with wide-angle thematic photo banner & 1-line caption) ---
        ex_a_items = []
        for q_tuple in u.get("exercise_a", [])[:2]:
            q_text, opts = q_tuple[0], q_tuple[1]
            clean_opts = [o[3:] if len(o) > 3 and o[1] == ")" else o for o in opts]
            ex_a_items.append({"q": q_text, "options": clean_opts})

        ex_b_items = []
        for b_tuple in u.get("exercise_b", [])[:2]:
            prompt_type, original = b_tuple[0], b_tuple[1]
            ex_b_items.append((f"<b>[{prompt_type}]:</b> <i>{original}</i>", 2))

        u_photo = next_wide_photo()
        u_cap = f"Unit {u_num} Practical Scenario ({u.get('anchor_title', u['title'])}): Practising {u['title']}."
        right_body = (
            K.section("A", "Tick the correct sentence")
            + spag_float_practice_card(u_photo, u_cap, width_mm=60)
            + K.exercise_list(ex_a_items)
            + K.section("B", "Rewrite each sentence correctly")
            + K.exercise_list(ex_b_items, start=3)
            + K.fill_lines(f"<span style='color:var(--accent)'>C &nbsp;Applied Practice:</span> Write two sentences of your own using the rules from Unit {u_num}.", min_mm=14, gap_mm=8.0)
            + (
                K.box_html(
                    "<div style='font-size:9.3pt;line-height:1.35;display:grid;grid-template-columns:1fr 1fr;gap:8px;'>"
                    "<div><b>&lsquo;i before e except after c&rsquo;</b> (for long <i>ee</i> sounds): <i>bel<b>ie</b>ve, f<b>ie</b>ld, ch<b>ie</b>f</i> vs <i>rec<b>ei</b>ve, c<b>ei</b>ling</i>. Common exceptions: <i>w<b>ei</b>rd, s<b>ei</b>ze</i>.</div>"
                    "<div><b>Comparatives &amp; Superlatives:</b> Short words add <b>-er / -est</b> (<i>tall &rarr; taller &rarr; tallest</i>; y &rarr; i: <i>happy &rarr; happiest</i>). Longer words use <b>more / most</b> (<i>more helpful, most careful</i>).</div>"
                    "</div>",
                    title="Spelling Quick-Reference: &lsquo;i before e&rsquo; &amp; Comparatives / Superlatives"
                ) if u_num == 26 else ""
            )
        )
        pages.append(K.page(right_body, header=(BOOK, f"Unit {u_num} &bull; Practise"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p59-60: Unit 27 Mini-Unit: Level 1 Proofreading & Sentence Check Workshop (DfE Level 1)
    unit27_page_no = p_curr
    unit27_learn = (
        K.page_title("Proofreading &amp; Sentence Check Workshop", kicker="Unit 27 &bull; Level 1 Exam Consolidation", badge=27)
        + K.tutor_tip(
            "Subi &bull; Lead Tutor",
            "<b style='color:var(--accent)'>A &nbsp;Checking Before You Send:</b> Every Level 1 email, letter, and report loses easy marks when small sentence boundaries, apostrophes, and homophones slip past.",
            kicker="UNIT 27 CONTEXT"
        )
        + K.rule_box(
            "B &nbsp;The Four-Pass Level 1 Proofreading Check",
            "<div style='font-size:10pt;line-height:1.38;'>"
            "<p style='margin:0 0 1.5mm 0;'><b>1. Sentence Boundaries:</b> Check every capital letter, full stop, question mark, and list comma. Fix run-on sentences cleanly.</p>"
            "<p style='margin:0 0 1.5mm 0;'><b>2. Apostrophes:</b> Use them only for missing letters (<i>don&rsquo;t, we&rsquo;ll</i>) or belonging (<i>customer&rsquo;s parcel</i>) &mdash; never for ordinary plurals.</p>"
            "<p style='margin:0 0 1.5mm 0;'><b>3. Verbs &amp; Tenses:</b> Match singular/plural subjects carefully (<i>the team was</i>, <i>both vans were</i>) and keep past tense steady.</p>"
            "<p style='margin:0;'><b>4. Homophones &amp; Spelling:</b> Pause on common traps (<i>their / there / they&rsquo;re</i>, <i>your / you&rsquo;re</i>, <i>definitely</i>, <i>necessary</i>).</p>"
            "</div>"
        )
        + K.compare(
            "<div style='font-size:9.5pt;line-height:1.28;'>All technician&rsquo;s must park there vans by Gate B before 8am, please sign in at reception?</div>",
            "<div style='font-size:9.5pt;line-height:1.28;'>All technicians must park their vans by Gate B before 8am. Please sign in at reception.</div><div style='font-size:9pt;color:var(--muted);margin-top:1mm;'><b>Why:</b> Removed stray plural apostrophe, fixed homophone (<i>their</i>), split comma splice, and swapped <i>?</i> for <i>.</i>.</div>",
            stacked=False, bad_label="&#10007; Common Mistake", good_label="&#10003; Proofread Sentence"
        )
        + K.fill_lines("Spot &amp; Fix Quick Check: Write two things you always check last before submitting Level 1 work.", min_mm=16, gap_mm=7.5)
    )
    pages.append(K.page(unit27_learn, header=(BOOK, "Unit 27 &bull; Learn"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    unit27_ex_a = [
        {"q": "Which sentence has zero spelling, apostrophe, or boundary mistakes?", "options": [
            'Please leave your two boxes over there beside the reception desk.',
            'Please leave you&rsquo;re two box&rsquo;s over their beside the reception desk.',
            'Please leave your two boxes over there, please put them beside the desk.',
            'Please leave your two box&rsquo;s over there beside the reception desk.'
        ]},
        {"q": "Which sentence uses subject-verb agreement and punctuation accurately?", "options": [
            'We was late arriving at Leeds depot because traffic were heavy.',
            'We were late arriving at Leeds Depot because traffic was heavy.',
            'We were late arriving at Leeds depot, traffic was heavy.',
            'we were late arriving at Leeds Depot because traffic was heavy.'
        ]},
    ]
    unit27_ex_b = [
        ("<b>[Fix Apostrophe &amp; Homophone]:</b> <i>The two lorry driver&rsquo;s left there keys on the hook.</i>", 2),
        ("<b>[Fix Comma Splice &amp; Tense]:</b> <i>Last friday we was checking the stock, three boxes was missing.</i>", 2),
        ("<b>[Fix List Commas &amp; Spelling]:</b> <i>It is nessecary to wear boots gloves helmets and hi-vis jackets.</i>", 3),
    ]
    unit27_prac = (
        K.section("A", "Tick the error-free Level 1 sentence")
        + K.exercise_list(unit27_ex_a)
        + K.section("B", "Proofread and rewrite each sentence accurately")
        + K.exercise_list(unit27_ex_b, start=3)
        + K.fill_lines("<span style='color:var(--accent)'>C &nbsp;Applied Workplace Proofreading:</span> Write a short three-sentence staff note reminding colleagues about fire exits, break times, and visitor badges.", min_mm=22, gap_mm=8.0)
    )
    pages.append(K.page(unit27_prac, header=(BOOK, "Unit 27 &bull; Practise"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # p61-72: 6 Vocab in Use Modules (12 pages: 2 pages each)
    vocab_start_pages = {}
    vocab_mods = d_l1.VOCAB_MODULES
    for v_idx, vm in enumerate(vocab_mods):
        vocab_start_pages[v_idx + 1] = p_curr
        v_title = clean_mod_title(vm["title"])
        table_rows = vm["tables"][0]["rows"]
        tiles = []
        for row in table_rows[:6]:
            pre, meaning, ex_sent = row[0], row[1], row[2]
            clean_pre = str(pre).strip()
            tiles.append((
                next_wide_photo(),
                f"<b>{clean_pre}</b> &rarr; <span style='color:var(--accent);'>{meaning}</span>",
                ex_sent
            ))
        v_body_1 = (
            K.page_title(f"Vocabulary Module {v_idx+1}: {v_title}",
                         kicker="Vocabulary in Use &bull; Visual Dictionary",
                         lead=vm.get("intro", "Essential words and spelling patterns for Functional Skills Level 1 English."))
            + spag_vocab_grid(tiles)
        )
        pages.append(K.page(v_body_1, header=(BOOK, f"Vocab Module {v_idx+1} &bull; Dictionary"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        drill_data = vm.get("drill", {})
        if v_idx == 0:
            q2_prompt = f"Write a workplace sentence demonstrating correct usage of <b>{table_rows[0][1]}</b>."
        elif v_idx == 1:
            q2_prompt = "Write a workplace sentence using the key safety term <b>hazard</b> (or <b>risk</b>)."
        elif v_idx == 2:
            q2_prompt = f"Write a workplace sentence using the common phrase <b>{table_rows[0][0]}</b>."
        elif v_idx == 3:
            q2_prompt = "Write a polite customer-care reply using positive phrasing from Module 4."
        elif v_idx == 4:
            q2_prompt = "Write a workplace sentence using two words that follow the <b>CVC Consonant Doubling</b> rule (for example, <i>slipped</i>, <i>planned</i>, or <i>running</i>)."
        else:
            q2_prompt = "Write a workplace sentence using two words from the <b>Office Administration</b> word bank (for example, <i>business</i> and <i>necessary</i>)."
        drill_items = [
            (f"<b>Vocabulary Drill:</b> {drill_data.get('prompt', 'Transform into professional English:')}<br><i>'{drill_data.get('bad', '')}'</i>", 3),
            (q2_prompt, 3),
            (f"Write a message to a colleague using at least two formal words from Module {v_idx+1}.", 3),
        ]
        v_body_2 = (
            K.page_title(f"Module {v_idx+1} &bull; Applied Vocational Drills",
                         kicker="Vocabulary in Use &bull; Practice Drills",
                         lead="Practise using these key words in everyday and work situations.")
            + K.exercise_list(drill_items)
            + K.fill_notes(f"Word Study &amp; Spelling Memory Box for Module {v_idx+1}", min_mm=26)
        )
        pages.append(K.page(v_body_2, header=(BOOK, f"Vocab Module {v_idx+1} &bull; Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p71-82: 12 Mixed Proofreading Workouts (12 pages)
    workouts_start_page = p_curr
    workouts = list(d_l1.MIXED_WORKOUTS[:6]) + list(sx.L1_WORKOUTS_7_TO_12)
    for w_idx, w in enumerate(workouts):
        w_title = w["title"]
        if "doc_text" in w and w.get("doc_text"):
            memo_text = K.clean_legacy(w["doc_text"])
            doc_heading = w.get("doc_title", "Everyday Document for Proofreading")
        else:
            part_c = (w.get("drills") or [{}])[-1]
            scen = K.clean_legacy(part_c.get("scenario", ""))
            raw_txt = K.clean_legacy(part_c.get("text", ""))
            memo_text = (f"<p style='font-size:9.5pt;color:var(--muted);margin-bottom:2mm;'>{scen}</p>" if scen else "") + f"<p style='line-height:1.55;'>{raw_txt}</p>"
            doc_heading = f"Proofreading Text &bull; {part_c.get('section', 'Audit Extract')}"
        focus = w.get("coverage", "Practical Proofreading")
        body = (
            K.page_title(f"Workout {w_idx+1}: {w_title}",
                         kicker=f"Proofreading Practice &bull; {focus}",
                         badge=w_idx+1)
            + K.box_html(memo_text, doc_heading)
            + K.table(["", "Error Found in Text", "Correction &amp; Rule"],
                      [[f"<b>{i}</b>", "<div style='height:8mm'></div>", ""] for i in range(1, 6)],
                      ["10mm", "45%", "45%"])
            + K.fill_notes("Key Learning Rule to Remember", 24)
        )
        pages.append(K.page(body, header=(BOOK, f"Proofreading Workout {w_idx+1}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p83-88: 3 Mock Writing Exam Papers (6 pages: 2 pages each)
    mocks_start_page = p_curr
    mocks = d_l1.EXAM_MOCKS
    for m_idx, m in enumerate(mocks[:3]):
        m_title = m["title"]
        ps = m.get("proof_scenario", {})
        wt = m.get("writing_task", {})
        m_scenario = K.clean_legacy(ps.get("context", m.get("scenario", "")))
        m_proof_title = K.clean_legacy(ps.get("title", "PART 1: PROOFREADING AUDIT (6 MARKS)"))
        m_proof_text = K.clean_legacy(ps.get("text", ""))
        m_prompt = K.clean_legacy(wt.get("prompt", m.get("writing_task_prompt", "")))
        m_marks = 18

        m_photo = next_wide_photo()
        m_body_1 = (
            K.page_title(f"Official Mock Writing Exam {m_idx+1}", kicker=f"Exam Practice &bull; {m_marks} Marks", badge=f"M{m_idx+1}")
            + spag_practice_banner(m_photo, f"Mock Writing Exam {m_idx+1}: {m_title}", height_mm=24)
            + K.box_html(
                f"<p style='margin:0 0 1.2mm 0;'>{m_scenario}</p>"
                + (f"<div style='background:#fffbeb;border:1px solid #fcd34d;border-radius:4px;padding:1.8mm 2.5mm;margin:1.2mm 0;font-size:9.2pt;line-height:1.3;'>"
                   f"<div style='font-weight:800;color:#92400e;font-size:8.6pt;margin-bottom:0.8mm;'>{m_proof_title}:</div>"
                   f"<div>{m_proof_text}</div></div>" if m_proof_text else "")
                + f"<div style='margin-top:1.2mm;font-weight:700;'>Part 2 &bull; Your Writing Task (12 Marks):</div><p style='margin:0.5mm 0 0 0;'>{m_prompt}</p>",
                f"Task: {m_title}"
            )
            + K.tip_pair("Plan your ideas in 2–3 short paragraphs before starting.",
                         "Check capital letters for 'I', names, and days of the week.",
                         golden_title="Level 1 Success Checklist", watch_title="Common Slip")
            + K.fill_lines("Part 1 Error Corrections &amp; Part 2 Planning Notes", min_mm=22, gap_mm=8.5)
        )
        pages.append(K.page(m_body_1, header=(BOOK, f"Mock Exam {m_idx+1} &bull; Briefing"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        m_body_2 = (
            K.page_title(f"Mock Exam {m_idx+1} &bull; Candidate Response Booklet", kicker="Official Ruled Response Page")
            + K.fill_lines("Write your response below:", min_mm=210, gap_mm=9.5)
        )
        pages.append(K.page(m_body_2, header=(BOOK, f"Mock Exam {m_idx+1} &bull; Response"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Reference Back Matter via K.ref_pages (Granular blocks so 0 overflows)
    ref_start_page = p_curr
    ref_blocks = []

    def _esc1(s):
        return escape_html(str(s).replace("&rarr;", "→").replace("&mdash;", "—").replace("&ndash;", "–"))

    # 1. Diagnostic Assessment Solutions (exact 10 questions, clean Q1..Q10)
    p77 = d_l1.ANSWER_KEYS_6P.get('page_77', {})
    if 'diagnostic_answers' in p77:
        d_ans = p77['diagnostic_answers']
        chunk_sz = 10 if len(d_ans) > 10 else 5
        for c_start in range(0, len(d_ans), chunk_sz):
            c_slice = d_ans[c_start:c_start + chunk_sz]
            qa_rows = []
            for i, item in enumerate(c_slice):
                if isinstance(item, tuple):
                    q_num, ans_let, exp = item
                    qa_rows.append(f"<div class='qa'><span class='q-num'>Q{q_num}</span><span class='q-ans'><b>{ans_let}</b>: {_esc1(exp)}</span></div>")
                else:
                    qa_rows.append(f"<div class='qa'><span class='q-num'>Q{c_start+i+1}</span><span class='q-ans'>{_esc1(item)}</span></div>")
            ref_blocks.append(K.ref_block(f"Diagnostic Solutions (Questions {c_start+1}–{c_start+len(c_slice)})", "".join(qa_rows)))

    # 2. Units 1 to 27 Worked Solutions (each unit is its own ref_block)
    for k in sorted(d_l1.ANSWER_KEYS_6P.keys()):
        data = d_l1.ANSWER_KEYS_6P[k]
        if 'units' in data:
            for unum, uinfo in sorted(data['units'].items()):
                ex_a = _esc1(uinfo.get('ex_a', ''))
                ex_b = _esc1(uinfo.get('ex_b', ''))
                u_html = f"<div style='margin-bottom:1.2mm;'><b>Section A (Tick Q1–2):</b> {ex_a}</div><div><b>Section B (Rewrite Q3–4):</b> {ex_b}</div>"
                ref_blocks.append(K.ref_block(f"Unit {unum} Worked Solutions", u_html))
    ref_blocks.append(K.ref_block(
        "Unit 27 Worked Solutions",
        "<div style='margin-bottom:1.2mm;'><b>Section A (Tick Q1–2):</b> 1: A (your / boxes / there), 2: B (We were / Depot / was)</div>"
        "<div><b>Section B (Rewrite Q3–5):</b> 3. The two lorry drivers left their keys on the hook. 4. Last Friday we were checking the stock, and three boxes were missing. 5. It is necessary to wear boots, gloves, helmets, and hi-vis jackets.</div>"
    ))

    # 3. Vocab Modules (split into Modules 1-3 and Modules 4-6)
    p81 = d_l1.ANSWER_KEYS_6P.get('page_81', {})
    if 'vocab_modules' in p81:
        vm_items = sorted(p81['vocab_modules'].items())
        v1 = "".join(f"<div style='margin-bottom:1mm;'><b>Module {m}:</b> {_esc1(ans)}</div>" for m, ans in vm_items[:3])
        v2 = "".join(f"<div style='margin-bottom:1mm;'><b>Module {m}:</b> {_esc1(ans)}</div>" for m, ans in vm_items[3:])
        ref_blocks.append(K.ref_block("Vocabulary in Use Keys (Modules 1–3)", v1))
        ref_blocks.append(K.ref_block("Vocabulary in Use Keys (Modules 4–6)", v2))

    # 4. Mixed Proofreading Workouts (W1-W6 print only Part C proofreading text; W7-W12 from spag_extra_workouts)
    p82 = d_l1.ANSWER_KEYS_6P.get('page_82', {})
    if 'mixed_workouts' in p82:
        for w, ans in sorted(p82['mixed_workouts'].items()):
            if isinstance(ans, dict):
                txt = ans.get('part_c', '')
                ref_blocks.append(K.ref_block(f"Mixed Proofreading Workout {w} Key", f"<div>{_esc1(txt)}</div>"))
            else:
                ref_blocks.append(K.ref_block(f"Mixed Proofreading Workout {w} Key", f"<div>{_esc1(ans)}</div>"))
    for w_ext in sx.L1_WORKOUTS_7_TO_12:
        ref_blocks.append(K.ref_block(f"Mixed Proofreading Workout {w_ext['workout_num']} Key", f"<div>{_esc1(w_ext['ans'])}</div>"))

    # 5. Exam Mocks Proofreading (each mock is its own ref_block)
    if 'exam_mocks' in p82:
        for m, ans in sorted(p82['exam_mocks'].items()):
            if isinstance(ans, dict):
                p_ans = "<br>".join(_esc1(p) for p in ans.get('proof_answers', []))
                rub = f"<div style='margin-top:1mm;'><em>Marking Guide:</em> {_esc1(ans.get('writing_rubric', ''))}</div>" if 'writing_rubric' in ans else ""
                ref_blocks.append(K.ref_block(f"Mock Writing Exam {m} Mark Scheme", f"<div>{p_ans}</div>{rub}"))
            else:
                ref_blocks.append(K.ref_block(f"Mock Writing Exam {m} Mark Scheme", f"<div>{_esc1(ans)}</div>"))

    # 6. SPaG Glossary (split into 2 balanced blocks)
    glossary_l1 = [
        ("Capital Letter", "Used at the start of every sentence, for the word 'I', people's names, places, days, and months."),
        ("Full Stop", "Punctuation mark (.) used to mark the end of a complete statement."),
        ("Question Mark", "Punctuation mark (?) used at the end of a direct question."),
        ("Exclamation Mark", "Punctuation mark (!) used to show strong feeling, surprise, or urgency."),
        ("Comma in Lists", "Used to separate items in a list (e.g. 'paper, pens, and pencils')."),
        ("Conjunction", "A linking word used to join two clauses (e.g. and, but, so, because, although)."),
        ("Past Tense", "Verb forms used to describe things that happened yesterday or in the past (e.g. walked, saw)."),
        ("Present Tense", "Verb forms used for things happening now or regularly (e.g. walks, sees)."),
        ("Subject-Verb Agreement", "Matching singular subjects with singular verbs (e.g. 'He works' vs 'They work')."),
        ("Homophone", "Words that sound the same but have different spellings and meanings (e.g. there, their, they're).")
    ]
    ref_blocks.append(K.ref_block(
        "Functional Skills SPaG Glossary (Part 1)",
        "".join(f"<dl><dt>{escape_html(t)}</dt><dd>{escape_html(d)}</dd></dl>" for t, d in glossary_l1[:5])
    ))
    ref_blocks.append(K.ref_block(
        "Functional Skills SPaG Glossary (Part 2)",
        "".join(f"<dl><dt>{escape_html(t)}</dt><dd>{escape_html(d)}</dd></dl>" for t, d in glossary_l1[5:])
    ))

    # 7. Dynamic Sorted Index
    _p1 = lambda u: str(unit_start_pages.get(u, ""))
    index_l1_raw = [
        ("Apostrophes for contractions", _p1(8)),
        ("Apostrophes for possession", f"{_p1(9)}, {_p1(12)}"),
        ("Capital letters (MINTS)", f"{_p1(1)}, {_p1(3)}"),
        ("Commas in lists", _p1(6)),
        ("Comparatives & superlatives", str(vocab_start_pages.get(5, ""))),
        ("Conjunctions", f"{_p1(4)}, {_p1(5)}"),
        ("Ending sentences (. ! ?)", f"{_p1(1)}, {_p1(2)}"),
        ("Exclamation marks", _p1(2)),
        ("Future intentions (will/going to)", _p1(17)),
        ("Homophones (there/their/to/two)", f"{_p1(22)}, {_p1(23)}, {_p1(24)}"),
        ("I before e spelling rule", str(vocab_start_pages.get(5, ""))),
        ("Past tense regular & irregular", f"{_p1(15)}, {_p1(16)}"),
        ("Plural nouns", f"{_p1(10)}, {_p1(11)}"),
        ("Prefixes", _p1(25)),
        ("Proofreading & sentence check", str(unit27_page_no)),
        ("Question marks", _p1(2)),
        ("Subject-verb agreement", f"{_p1(18)}, {_p1(19)}"),
        ("Suffixes (-ful, -less, -ly)", _p1(26)),
        ("Tenses (present simple/continuous)", f"{_p1(13)}, {_p1(14)}"),
    ]
    from collections import defaultdict as _dd1
    _by_l1 = _dd1(list)
    for _t, _pg in sorted(index_l1_raw, key=lambda x: x[0].lower()):
        _by_l1[_t[0].upper()].append((_t, _pg))
    index_l1 = sorted(_by_l1.items())
    ix_html = ""
    for letter, entries in index_l1:
        items = "".join(f"<div class='ix'><span>{escape_html(t)}</span><span>p.{escape_html(p)}</span></div>" for t, p in entries)
        ix_html += f"<div class='ix-letter'>{letter}</div>{items}"
    ref_blocks.append(K.ref_block("Subject &amp; Mechanics Index", ix_html))

    cover_theme = K.theme_from_cover(front_cov)
    ref_page_list = K.ref_pages("SPaG Level 1 Reference: Solutions &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Worked Solutions, Glossary &amp; Index",
                                cols=2, theme=cover_theme, notes_title="Candidate SPaG Revision Log")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Candidate Self-Audit Matrix
    audit_page_no = p_curr
    p_audit_body = (
        K.page_title("Candidate SPaG Self-Assessment &amp; Progress Chart", kicker="Level 1 SPaG Standards", badge="AUDIT")
        + K.box_html(
            "<p>Check off your skills against Pearson Edexcel Level 1 standards:</p>"
            + K.bullets([
                "Write clearly in full sentences with capital letters and full stops.",
                "Use commas accurately in lists and conjunctions to join ideas.",
                "Spell everyday workplace words correctly using standard phonics and spelling patterns."
            ]),
            title="Pearson Edexcel Level 1 SPaG Marking Guide"
        )
        + K.fill_notes("Personal Progress &amp; Weakness Remediation Log", min_mm=45)
    )
    pages.append(K.page(p_audit_body, header=(BOOK, "My Confidence Check"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("Candidate SPaG Commitment &amp; Tutor Endorsement", kicker="Level 1 SPaG Sign-Off", badge="SIGN")
            + K.box_html(
                "<p>Confirm your ongoing commitment to professional standards of spelling, punctuation, and grammar:</p>"
                + K.bullets([
                    "<b>Accurate Demarcation:</b> Always start every sentence with a capital letter and end with a full stop.",
                    "<b>Comma Precision:</b> Use commas accurately in lists and after introductory connective phrases.",
                    "<b>Everyday Spelling:</b> Confidently spell core vocational vocabulary without phonics slips."
                ]),
                title="Level 1 Professional Literacy Declaration"
            )
            + K.tip_pair("Re-read all completed written work before submitting to catch missing punctuation.",
                         "Accurate spelling and clear sentences ensure your workplace messages are understood first time.",
                         golden_title="Audit Habit", watch_title="Workplace Value")
            + K.fill_notes("Tutor Endorsement &amp; Candidate Next Steps", min_mm=30)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Tutor Endorsement"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p2: 2-Column Table of Contents
    toc_left = [
        ("DIAG", "Skills Check &amp; Routing", [
            ("D1–D4", "Quick Starting Check (Q1–Q10)", "3"),
        ]),
        ("U1–U18", "Grammar in Use Units (Part 1)", [
            (f"U{u['unit']}", u["title"], str(unit_start_pages[u["unit"]]))
            for u in all_units[:18]
        ]),
    ]
    toc_right = [
        ("U19–U27", "Grammar &amp; Punctuation Units (Part 2)", [
            (f"U{u['unit']}", u["title"], str(unit_start_pages[u["unit"]]))
            for u in all_units[18:]
        ] + [("U27", "Proofreading &amp; Sentence Check Workshop", str(unit27_page_no))]),
        ("VOCAB", "Visual Vocabulary in Use Modules (V1–V6)", [
            (f"V{i+1}", clean_mod_title(vocab_mods[i]["title"]), str(vocab_start_pages[i+1]))
            for i in range(len(vocab_mods))
        ]),
        ("DRILLS", "Proofreading Workouts &amp; Mock Exams", [
            ("W1–W12", "12 Practical Proofreading Workouts", str(workouts_start_page)),
            ("M1–M3", "3 Workplace Writing Mock Examinations", str(mocks_start_page)),
        ]),
        ("REF", "Solutions, Glossary, Index &amp; Audit", [
            ("SOL", "Diagnostic, Unit 1–27 &amp; Workout Keys", str(ref_start_page)),
            ("AUDIT", "Candidate SPaG Self-Assessment", str(audit_page_no)),
        ]),
    ]
    pages[1] = spag_toc_page(
        "Spelling, Punctuation & Grammar Guide (Level 1)",
        "Core Principles, Everyday Work Scenarios &amp; Applied Practice Workbook",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_SPaG_Level_1_Mastery.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=False, title="Master Functional Skills - Spelling, Punctuation & Grammar Guide (Level 1)")
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


# =============================================================================
# 3. SPaG Entry Level 3 Mastery
# =============================================================================
def build_spag_e3():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_SPaG_Entry_Level_3_Mastery.pdf")
    print("="*70)

    BOOK = "Spelling, Punctuation & Grammar Guide (Entry 3)"
    front_cov = COV / "spag_e3_mastery_cover-01.png"
    back_cov = COV / "spag_e3_mastery_cover-02.png"

    all_units = u_e3.units_data
    pages = []
    _e3_photo_it = iter(SPAG_E3_PHOTOS)

    def next_wide_photo():
        rel = next(_e3_photo_it)
        return rel

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # p2: Placeholder for 2-Column Table of Contents
    pages.append(None)

    # p3-6: Diagnostic Assessment (4 pages, 10 authentic questions total)
    diag_qs = d_e3.DIAGNOSTIC_QUESTIONS

    def make_ex_items(qs):
        items = []
        for q in qs:
            clean_opts = [o[3:] if len(o) > 3 and o[1] == ')' else o for o in q["options"]]
            q_text = q.get("question") or q.get("prompt", "")
            items.append({
                "q": f"<b>{q_text}</b>",
                "options": clean_opts,
                "marks": 1
            })
        return items

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 1 of 4",
                     kicker="Entry 3 &bull; Questions 1&ndash;3",
                     lead="Tick the best answer for each question. Circle your chosen answer. Do not use a dictionary.")
        + K.exercise_list(make_ex_items(diag_qs[0:3]), start=1)
        + K.fill_notes("Tutor Diagnostic Notes &bull; Questions 1 to 3", min_mm=30),
        header=(BOOK, "Diagnostic 1/4"), footer=BOOK, page_no=3
    ))

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 2 of 4",
                     kicker="Entry 3 &bull; Questions 4&ndash;6",
                     lead="Identify correct capitalisation, punctuation, and sentence construction.")
        + K.exercise_list(make_ex_items(diag_qs[3:6]), start=4)
        + K.fill_notes("Tutor Diagnostic Notes &bull; Questions 4 to 6", min_mm=30),
        header=(BOOK, "Diagnostic 2/4"), footer=BOOK, page_no=4
    ))

    score_table = """<div class="box" style="padding:2.5mm 3.5mm;background:#fff;border:1.5px solid var(--soft);margin-top:2mm;">
      <div style="font-weight:700;color:var(--primary);font-size:11pt;margin-bottom:1.5mm;">Your Starting Score Guide &amp; Study Pathway</div>
      <table style="width:100%;border-collapse:collapse;font-size:9.6pt;">
        <thead>
          <tr style="background:var(--light);color:var(--primary);text-align:left;">
            <th style="padding:1.5mm;border:1px solid var(--soft);">Score</th>
            <th style="padding:1.5mm;border:1px solid var(--soft);">Readiness Level</th>
            <th style="padding:1.5mm;border:1px solid var(--soft);">Recommended Curriculum Route</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding:1.5mm;border:1px solid var(--soft);font-weight:700;">8&ndash;10</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);color:var(--accent);font-weight:600;">Entry 3 Confident</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);">Consolidate compound sentences and prepare for Level 1 progression.</td>
          </tr>
          <tr>
            <td style="padding:1.5mm;border:1px solid var(--soft);font-weight:700;">5&ndash;7</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);color:var(--accent);font-weight:600;">Developing Skill</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);">Work systematically through Units 1 to 24 with tutor check-ins.</td>
          </tr>
          <tr>
            <td style="padding:1.5mm;border:1px solid var(--soft);font-weight:700;">0&ndash;4</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);color:var(--accent);font-weight:600;">Foundational Support</td>
            <td style="padding:1.5mm;border:1px solid var(--soft);">Focus on high-frequency word banks and capital letters first.</td>
          </tr>
        </tbody></table></div>"""

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 3 of 4",
                     kicker="Entry 3 &bull; Questions 7&ndash;8",
                     lead="Grammar and punctuation check, followed by your diagnostic pathway matrix.")
        + K.exercise_list(make_ex_items(diag_qs[6:8]), start=7)
        + score_table
        + K.fill_notes("Personal Learning Target &amp; Study Priority", min_mm=24),
        header=(BOOK, "Diagnostic 3/4"), footer=BOOK, page_no=5
    ))

    pages.append(K.page(
        K.page_title("Quick Starting Check &bull; Part 4 of 4",
                     kicker="Entry 3 &bull; Questions 9&ndash;10 &amp; Study Plan",
                     lead="Final diagnostic questions and your personalised study action plan.")
        + K.exercise_list(make_ex_items(diag_qs[8:10]), start=9)
        + K.tip_pair("Check your diagnostic answers with your tutor or in the Reference Section.",
                     "Mark the units you need to practise first on your progress chart.",
                     golden_title="Tutor Golden Rule", watch_title="Next Steps")
        + K.fill_lines("Candidate Action Plan &amp; Priority Units to Master", min_mm=30, gap_mm=9.5),
        header=(BOOK, "Diagnostic 4/4"), footer=BOOK, page_no=6
    ))

    # p7-54: 24 Units (48 pages)
    characters = [
        ("Subi", "subi tutor man", "#0c4a6e"),
        ("Sarah", "sarah care nurse", "#be123c"),
        ("Marcus", "marcus apprentice", "#0d9488"),
        ("Nadia", "nadia learner", "#7c3aed"),
        ("Sam", "sam learner thinking", "#475569"),
    ]

    p_curr = 7
    unit_start_pages = {}
    for u_idx, u in enumerate(all_units):
        u_num = u["unit"]
        unit_start_pages[u_num] = p_curr
        char_name, char_kw, char_col = characters[u_idx % len(characters)]

        # --- Left Page: Learn ---
        anchor_title = u.get("anchor_title", "Everyday Situation")
        if len(anchor_title) > 90:
            anchor_title = anchor_title[:87] + "..."
        formula_title = u.get("formula_title", "How to Use This Rule")
        formula_html = K.clean_legacy(u.get("formula_html", ""))
        pitfall_text = u.get("pitfall_text", "Common error.")
        model_text = u.get("model_text", "Correct model.")
        why_text = u.get("why_text", "Explanation of rule.")

        is_long = len(formula_html) > 850
        font_sz = "8.8pt" if is_long else "9.2pt"
        lh = "1.14" if is_long else "1.18"
        bubble_h = 44 if is_long else 48
        cmp_sz = "8.8pt" if is_long else "9.2pt"
        pad_v = "1.0mm" if is_long else "1.4mm"

        left_body = (
            K.page_title(u["title"], kicker=f"Unit {u_num} &bull; Entry 3 Basics", badge=u_num)
            + K.tutor_tip(
                "Subi &bull; Lead Tutor",
                f"<b style='color:var(--accent)'>A &nbsp;Look &amp; Learn:</b> {anchor_title}",
                kicker=f"UNIT {u_num} CONTEXT"
            )
            + f"""<div class="box rule" style="padding:{pad_v} 3.5mm;font-size:{font_sz};line-height:{lh};">
                <div class="bt" style="margin-bottom:1mm;"><span class="ico">&#9733;</span>B &nbsp;{formula_title}</div>
                <div>{formula_html}</div>
              </div>"""
            + K.compare(
                f"<div style='font-size:{cmp_sz};line-height:1.2;'>{pitfall_text}</div>",
                f"<div style='font-size:{cmp_sz};line-height:1.2;'>{model_text}</div><div style='font-size:9pt;color:var(--muted);margin-top:1mm;'><b>Tip:</b> {why_text}</div>",
                stacked=False, bad_label="&#10007; Not Quite Right", good_label="&#10003; Good Sentence"
            )
            + K.fill_lines(
                f"Spot &amp; Fix Quick Check: Write one corrected or original sentence using the Unit {u_num} rule.",
                min_mm=(10 if is_long else 16), gap_mm=7.5
            )
        )
        pages.append(K.page(left_body, header=(BOOK, f"Unit {u_num} &bull; Learn"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # --- Right Page: Practise (with wide-angle thematic photo banner & 1-line caption) ---
        ex_a_items = []
        for q_tuple in u.get("exercise_a", [])[:2]:
            q_text, opts = q_tuple[0], q_tuple[1]
            clean_opts = [o[3:] if len(o) > 3 and o[1] == ")" else o for o in opts]
            ex_a_items.append({"q": q_text, "options": clean_opts})

        ex_b_items = []
        for b_tuple in u.get("exercise_b", [])[:2]:
            prompt_type, original = b_tuple[0], b_tuple[1]
            ex_b_items.append((f"<b>[{prompt_type}]:</b> <i>{original}</i>", 2))

        u_photo = next_wide_photo()
        u_cap = f"Unit {u_num} Everyday Context ({u.get('anchor_title', u['title'])}): Practising {u['title']}."
        right_body = (
            K.section("A", "Tick the correct answer")
            + spag_float_practice_card(u_photo, u_cap, width_mm=60)
            + K.exercise_list(ex_a_items)
            + K.section("B", "Write the sentence correctly")
            + K.exercise_list(ex_b_items, start=3)
            + K.fill_lines(f"<span style='color:var(--accent)'>C &nbsp;Your Turn:</span> Write one sentence of your own using the rule from Unit {u_num}.", min_mm=14, gap_mm=8.0)
        )
        pages.append(K.page(right_body, header=(BOOK, f"Unit {u_num} &bull; Practise"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p55-66: 6 Phonics & High-Frequency Word Banks (12 pages: 2 pages each)
    wb_start_pages = {}
    word_banks = [
        ("High-Frequency Days, Months & Seasons", [("Monday", "First day of work week"), ("Friday", "End of the working week"), ("September", "Autumn college term starts"), ("Winter", "Cold season requiring warm clothing"), ("August", "Summer holiday month"), ("Wednesday", "Middle of the week")]),
        ("Everyday Workplace Signs & Safety Words", [("danger", "Keep clear of hazard"), ("caution", "Wet floor warning"), ("exit", "Emergency fire escape"), ("notice", "Staff information board"), ("private", "Staff only access"), ("entrance", "Main public doorway")]),
        ("Spelling Pattern: Double Consonants", [("letter", "Written message in envelope"), ("dinner", "Evening meal"), ("hammer", "Tool for driving nails"), ("traffic", "Vehicles on the road"), ("lesson", "Classroom study session"), ("happen", "Take place or occur")]),
        ("Spelling Pattern: Silent Letters", [("knife", "Kitchen cutting utensil"), ("wrist", "Joint above hand"), ("doubt", "Uncertain feeling"), ("thumb", "Short digit on hand"), ("sign", "Public notice board"), ("comb", "Hair grooming tool")]),
        ("Common Irregular Plurals", [("child / children", "Young people at school"), ("man / men", "Adult male workers"), ("woman / women", "Adult female colleagues"), ("foot / feet", "Measurement of length"), ("tooth / teeth", "Dentist appointment"), ("person / people", "Community members")]),
        ("Homophones: Words That Sound Alike", [("hear / here", "Listen / This place"), ("see / sea", "Look / Ocean water"), ("one / won", "Number 1 / First place"), ("buy / by", "Purchase / Near to"), ("right / write", "Correct / Put pen to paper"), ("sun / son", "Bright star / Male child")])
    ]

    wb_alpha_keys = []
    for wb_idx, (wb_title, words) in enumerate(word_banks):
        wb_start_pages[wb_idx + 1] = p_curr
        tiles = []
        for word, desc in words:
            tiles.append((
                next_wide_photo(),
                f"<b>{word}</b>",
                desc
            ))
        wb_body_1 = (
            K.page_title(f"Word Bank {wb_idx+1}: {wb_title}",
                         kicker="Entry 3 &bull; Phonics &amp; Word Banks",
                         lead="Essential words to recognise, read, and spell correctly every time.")
            + spag_vocab_grid(tiles)
        )
        pages.append(K.page(wb_body_1, header=(BOOK, f"Word Bank {wb_idx+1}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        alpha_pool = [w[0].split(" / ")[0].strip() for w in words[:4]]
        alpha_sorted = ", ".join(sorted(alpha_pool, key=lambda s: s.lower()))
        wb_alpha_keys.append((wb_idx + 1, alpha_sorted))
        lscwc_rows = [
            [f"<b>{escape_html(w[0])}</b>", "", "", "", ""]
            for w in words[:4]
        ]
        wb_body_2 = (
            K.page_title(f"Word Bank {wb_idx+1} &bull; Practice, Spelling &amp; ABC Order",
                         kicker="Spelling Practice &bull; Look, Say, Cover, Write, Check")
            + K.table(
                ["Target Word", "Look &amp; Say", "Cover &amp; Write 1", "Cover &amp; Write 2", "Check"],
                lscwc_rows,
                ["24%", "19%", "23%", "23%", "11%"]
            )
            + K.exercise_list([
                (f"Copy the word <b>{escape_html(words[0][0])}</b> twice neatly on the lines below:", 1),
                (f"Put these four words in alphabetical order: <b>{escape_html(', '.join(alpha_pool))}</b>", 1),
                (f"Write a short sentence using <b>{escape_html(words[1][0])}</b> and another using <b>{escape_html(words[2][0])}</b>:", 2)
            ])
            + K.fill_notes(f"My Spelling Practice Box for Word Bank {wb_idx+1}", min_mm=20)
        )
        pages.append(K.page(wb_body_2, header=(BOOK, f"Word Bank {wb_idx+1} &bull; Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p67-78: 12 Mixed Sentence Building Workouts (12 pages)
    workouts_start_page = p_curr
    for w_idx, w in enumerate(sx.E3_WORKOUTS_12):
        w_title = f"Sentence Building Workout {w['num']}: {w['title']}"
        body = (
            K.page_title(w_title, kicker=f"Practical Skills &bull; {w['context']}", badge=w['num'])
            + K.box_html(
                f"<p>{escape_html(w['instruction'])}</p>"
                + K.bullets([escape_html(s) for s in w["sentences"]]),
                title="Sentences to Correct"
            )
            + K.exercise_list([(p_txt, 2) for p_txt in w["prompts"]], start=1)
            + K.fill_notes("Handwriting Practice &amp; Tutor Comments", 22)
        )
        pages.append(K.page(body, header=(BOOK, f"Workout {w['num']}"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # p79-84: 3 Practical Workplace Form-Filling Mocks (6 pages: 2 pages each)
    mocks_start_page = p_curr
    mock_tasks = [
        ("College Enrolment &amp; Registration Form", "Fill in your personal details, preferred course, and emergency contact."),
        ("Workplace Holiday Request Form", "State the dates you wish to book, your team, and supervisor approval."),
        ("Doctor's Appointment Slip &amp; Medical Note", "Record your symptom, requested appointment time, and contact phone number.")
    ]

    for m_idx, (m_title, m_desc) in enumerate(mock_tasks):
        m_photo = next_wide_photo()
        m_body_1 = (
            K.page_title(f"Mock Writing Task {m_idx+1}", kicker="Practical Writing &bull; 10 Marks", badge=f"M{m_idx+1}")
            + spag_practice_banner(m_photo, f"Practical Writing Mock {m_idx+1}: {m_title.replace('&amp;', '&')}", height_mm=30)
            + K.box_html(
                f"<p>{m_desc}</p>"
                f"<div style='border:2px solid var(--soft); border-radius:6px; padding:2.5mm; background:#fff; margin-top:1.5mm;'>"
                f"<div style='margin-bottom:1.8mm;'><b>First Name:</b> ____________________ &nbsp;&nbsp;&nbsp; <b>Surname:</b> ____________________</div>"
                f"<div style='margin-bottom:1.8mm;'><b>Date of Birth:</b> ____ / ____ / ______ &nbsp;&nbsp;&nbsp; <b>Postcode:</b> ____________</div>"
                f"<div style='margin-bottom:1.8mm;'><b>Reason for Application / Request:</b></div>"
                f"<div style='height:10mm; border-bottom:1.5px solid var(--line);'></div>"
                f"</div>",
                title=f"Official Form Template: {m_title}"
            )
            + K.tip_pair("Use neat block capital letters where asked.", "Always check your phone number and postcode digits.",
                         golden_title="Form Tip", watch_title="Check Carefully")
            + K.fill_lines("Practice Notes for Form Details", min_mm=24, gap_mm=9.5)
        )
        pages.append(K.page(m_body_1, header=(BOOK, f"Mock Form {m_idx+1} &bull; Template"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        m_body_2 = (
            K.page_title(f"Mock Task {m_idx+1} &bull; Lined Writing Booklet", kicker="Writing Response Page")
            + K.fill_lines("Write your extended response or notes below:", min_mm=180, gap_mm=10.5)
        )
        pages.append(K.page(m_body_2, header=(BOOK, f"Mock Form {m_idx+1} &bull; Writing"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Reference Back Matter via K.ref_pages (Granular blocks so 0 overflows)
    ref_start_page = p_curr
    ref_blocks = []

    # 1. Diagnostic Answers (split evenly into chunks)
    p75 = a_e3.ANSWER_KEY_DATA.get('page_75', {})
    if 'diagnostic_answers' in p75:
        d_ans = p75['diagnostic_answers']
        chunk_sz = 10 if len(d_ans) > 10 else 5
        for c_start in range(0, len(d_ans), chunk_sz):
            c_slice = d_ans[c_start:c_start + chunk_sz]
            qa_html = "".join(f"<div class='qa'><span class='q-num'>{q}</span><span class='q-ans'><b>{ans}</b>: {escape_html(exp)}</span></div>" for q, ans, exp in c_slice)
            ref_blocks.append(K.ref_block(f"Diagnostic Solutions (Questions {c_start+1}–{c_start+len(c_slice)})", qa_html))

    # 2. Units 1 to 24 Worked Solutions (each unit is its own ref_block)
    for k in sorted(a_e3.ANSWER_KEY_DATA.keys()):
        data = a_e3.ANSWER_KEY_DATA[k]
        if 'units' in data:
            for unum, uinfo in sorted(data['units'].items()):
                ex1 = "<br>".join(escape_html(s) for s in uinfo.get('ex1', []))
                ex2 = "<br>".join(escape_html(s) for s in uinfo.get('ex2', []))
                u_html = f"<div style='margin-bottom:1.2mm;'><b>Section A (Tick Q1–2):</b><br>{ex1}</div><div><b>Section B (Write Q3–4):</b><br>{ex2}</div>"
                ref_blocks.append(K.ref_block(f"Unit {unum} Worked Solutions", u_html))

    # 3. Workouts (All 12 Sentence Building Workouts from spag_extra_workouts)
    for w in sx.E3_WORKOUTS_12:
        ref_blocks.append(K.ref_block(
            f"Sentence Building Workout {w['num']} Key ({w['title']})",
            f"<div>{escape_html(w['key'])}</div>"
        ))

    # 4. Form-Filling Exemplars (each form is its own ref_block)
    p80 = a_e3.ANSWER_KEY_DATA.get('page_80', {})
    if 'writing_exemplars' in p80:
        for f, ans in sorted(p80['writing_exemplars'].items()):
            clean_ans = ans.replace("&bull;", "•")
            ref_blocks.append(K.ref_block(f"Workplace Form-Filling Example Answer {f}", f"<div style='white-space:pre-line;'>{escape_html(clean_ans)}</div>"))

    # 5. Phonics & High Frequency Rules
    phonics_rules = [
        ("Prefix 'Un-'", "Changes meaning to not or opposite: unwell, unhappy, unlock, unfair."),
        ("Prefix 'Re-'", "Means do again: rebuild, rewrite, restart, refill."),
        ("Suffix '-ful'", "Means full of (helpful, careful, painful). Only one 'l'."),
        ("Suffix '-less'", "Means without (careless, helpless, painless)."),
        ("Silent Letters", "Silent 'k' in knife, knee, knock; silent 'w' in write, wrong, wrist; silent 'g' in sign, high.")
    ]
    ph_html = "".join(f"<dl><dt>{escape_html(t)}</dt><dd>{escape_html(d)}</dd></dl>" for t, d in phonics_rules)
    ref_blocks.append(K.ref_block("Entry 3 Phonics &amp; Spelling Rules", ph_html))
    wb_alpha_html = "".join(
        f"<div style='margin-bottom:0.8mm;'><b>Word Bank {idx} ABC Order:</b> {escape_html(ans)}</div>"
        for idx, ans in wb_alpha_keys
    )
    ref_blocks.append(K.ref_block("Word Bank Alphabetical Order Keys", wb_alpha_html))

    # 5b. Accessible Entry 3 SPaG Glossary (split cleanly into 2 balanced blocks)
    glossary_e3 = [
        ("Adjective", "A describing word that tells us more about a noun (e.g. a clean room, a busy café)."),
        ("Capital Letter", "A large letter (A, B, C) used at the start of every sentence, for 'I', names, days, and places."),
        ("Comma", "Punctuation mark (,) used to separate items in a shopping or task list (e.g. pens, pads, and rulers)."),
        ("Conjunction", "A joining word such as and, but, because, or so that links two ideas together."),
        ("Exclamation Mark", "Punctuation mark (!) placed at the end of a strong feeling or warning (e.g. Stop!)."),
        ("Full Stop", "A dot (.) placed at the very end of a telling sentence to show it is finished."),
        ("Homophone", "Words that sound alike when spoken but have different spellings (e.g. to, two, too; hear, here)."),
        ("Noun", "A naming word for a person, place, or everyday thing (e.g. nurse, Leeds, desk)."),
        ("Past Tense", "Verb words used for actions already finished yesterday or earlier (e.g. walked, checked, wrote)."),
        ("Plural", "More than one person or thing, usually formed by adding -s, -es, or -ies (e.g. boxes, berries)."),
        ("Prefix", "Letters added to the front of a word to change its meaning (e.g. un + happy = unhappy)."),
        ("Question Mark", "Punctuation mark (?) placed at the end of a sentence asking for an answer (e.g. Are you ready?)."),
        ("Suffix", "Letters added to the end of a word (e.g. help + ful = helpful; walk + ed = walked)."),
        ("Verb", "A doing, action, or being word (e.g. read, pack, clean, am, is, are).")
    ]
    ref_blocks.append(K.ref_block(
        "Entry 3 Easy SPaG Glossary (A–H)",
        "".join(f"<dl><dt>{escape_html(t)}</dt><dd>{escape_html(d)}</dd></dl>" for t, d in glossary_e3[:7])
    ))
    ref_blocks.append(K.ref_block(
        "Entry 3 Easy SPaG Glossary (N–V)",
        "".join(f"<dl><dt>{escape_html(t)}</dt><dd>{escape_html(d)}</dd></dl>" for t, d in glossary_e3[7:])
    ))

    # 6. Dynamic Sorted Entry 3 Index
    _pe3 = lambda u: str(unit_start_pages.get(u, ""))
    index_e3_raw = [
        ("Capital letters ('I', names, places)", f"{_pe3(1)}, {_pe3(2)}, {_pe3(3)}"),
        ("Commas in lists", _pe3(12)),
        ("Double consonants", str(wb_start_pages.get(3, ""))),
        ("Entry 3 spelling word banks", f"{wb_start_pages.get(1, '')}–{wb_start_pages.get(6, '')}"),
        ("Exclamation marks", _pe3(6)),
        ("Form-filling & personal details", f"{_pe3(24)}, {mocks_start_page}"),
        ("Full stops", _pe3(4)),
        ("Glossary of SPaG words", f"{ref_start_page + 4}"),
        ("Homophones (to/two/too, hear/here)", f"{_pe3(23)}, {wb_start_pages.get(6, '')}"),
        ("Irregular plurals", f"{_pe3(22)}, {wb_start_pages.get(5, '')}"),
        ("Joining sentences (and, but, because, so)", f"{_pe3(8)}, {_pe3(9)}, {_pe3(10)}, {_pe3(11)}"),
        ("Past tense regular & irregular", f"{_pe3(15)}, {_pe3(16)}, {_pe3(17)}, {_pe3(18)}"),
        ("Plurals (-s, -es, -ies)", f"{_pe3(21)}, {_pe3(22)}"),
        ("Present tense routines", f"{_pe3(13)}, {_pe3(14)}"),
        ("Question marks", _pe3(5)),
        ("Silent letters (k, w, b, g)", str(wb_start_pages.get(4, ""))),
        ("Simple sentences", _pe3(7)),
        ("Subject-verb agreement", f"{_pe3(19)}, {_pe3(20)}"),
        ("Workplace form-filling mocks", str(mocks_start_page)),
    ]
    from collections import defaultdict as _dde3
    _by_e3 = _dde3(list)
    for _t, _pg in sorted(index_e3_raw, key=lambda x: x[0].lower()):
        _by_e3[_t[0].upper()].append((_t, _pg))
    index_e3 = sorted(_by_e3.items())
    ix_html = ""
    for letter, entries in index_e3:
        items = "".join(f"<div class='ix'><span>{escape_html(t)}</span><span>p.{escape_html(p)}</span></div>" for t, p in entries)
        ix_html += f"<div class='ix-letter'>{letter}</div>{items}"
    ref_blocks.append(K.ref_block("Entry 3 Subject &amp; Grammar Index", ix_html))

    cover_theme = K.theme_from_cover(front_cov)
    ref_page_list = K.ref_pages("SPaG Entry 3 Reference: Solutions &amp; Index", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Worked Solutions &amp; Phonics Guide",
                                cols=2, theme=cover_theme, notes_title="Candidate SPaG Revision Log")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Candidate Progress Tracker
    audit_page_no = p_curr
    p_audit_body = (
        K.page_title("Candidate SPaG Progress Tracker &amp; Sticker Chart", kicker="Entry 3 Achievement", badge="SUCCESS")
        + K.box_html(
            "<p>Check off your skills as you complete each SPaG unit:</p>"
            + K.bullets([
                "Every sentence begins with a capital letter and ends with a full stop.",
                "Questions always end with a question mark.",
                "Can spell everyday Entry 3 words correctly using phonics and word-bank rules."
            ]),
            title="Entry 3 SPaG Success Targets"
        )
        + K.fill_notes("Personal Success Notes &amp; Tutor Endorsements", min_mm=38)
    )
    pages.append(K.page(p_audit_body, header=(BOOK, "Progress Tracker"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("Candidate SPaG Certificate &amp; Tutor Endorsement", kicker="Entry 3 Achievement", badge="STAR")
            + K.box_html(
                "<p>Well done on completing all 24 SPaG units! Remember these three golden rules every time you write:</p>"
                + K.bullets([
                    "<b>Start with a Capital Letter:</b> Every sentence begins with a big capital letter.",
                    "<b>End with a Full Stop:</b> Stop your sentence with a clean dot (.) or question mark (?).",
                    "<b>Sound It Out:</b> Break long words into small syllables when checking spelling."
                ]),
                title="Entry 3 Star Writer Declaration"
            )
            + K.tip_pair("Keep practising your spelling word banks every day.",
                         "Always read your sentence out loud to check it makes sense.",
                         golden_title="Reading Check", watch_title="Golden Habit")
            + K.fill_notes("Tutor Endorsement &amp; Candidate Next Steps", min_mm=26)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Tutor Endorsement"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate p2: 2-Column Table of Contents
    toc_left = [
        ("DIAG", "Skills Check &amp; Routing", [
            ("D1–D4", "Quick Starting Check (Q1–Q10)", "3"),
        ]),
        ("U1–U16", "Entry 3 Grammar Units (Part 1)", [
            (f"U{u['unit']}", u["title"], str(unit_start_pages[u["unit"]]))
            for u in all_units[:16]
        ]),
    ]
    toc_right = [
        ("U17–U24", "Entry 3 Grammar Units (Part 2)", [
            (f"U{u['unit']}", u["title"], str(unit_start_pages[u["unit"]]))
            for u in all_units[16:]
        ]),
        ("WORDS", "Phonics &amp; High-Frequency Word Banks", [
            (f"WB{i+1}", word_banks[i][0], str(wb_start_pages[i+1]))
            for i in range(len(word_banks))
        ]),
        ("DRILLS", "Sentence Workouts &amp; Form-Filling Mocks", [
            ("W1–W12", "12 Practical Sentence Building Workouts", str(workouts_start_page)),
            ("M1–M3", "3 Practical Workplace Form-Filling Mocks", str(mocks_start_page)),
        ]),
        ("REF", "Solutions, Glossary, Phonics &amp; Tracker", [
            ("SOL", "Diagnostic, Unit 1–24, Glossary &amp; Keys", str(ref_start_page)),
            ("TRACK", "Candidate SPaG Progress Tracker", str(audit_page_no)),
        ]),
    ]
    pages[1] = spag_toc_page(
        "Spelling, Punctuation & Grammar Guide (Entry 3)",
        "Visual Rules, Clear Pictures &amp; Step-by-Step Handwriting Drills",
        toc_left, toc_right, BOOK
    )

    # Back Cover
    pages.append(K.back_cover(back_cov))

    print(f"Total Pages Assembled: {len(pages)}")
    out_pdf = DOWNLOADS / "MasterFunctionalSkills_SPaG_Entry_Level_3_Mastery.pdf"
    res = K.render_pdf(pages, out_pdf, theme=cover_theme, entry3=True, title="Master Functional Skills - Spelling, Punctuation & Grammar Guide (Entry 3)")
    shutil.copyfile(out_pdf, DOCUMENTS / out_pdf.name)
    print(f"Rendered: {res['pdf']} | Overflows: {res.get('overflow', [])}")
    return res


if __name__ == "__main__":
    r_l2 = build_spag_l2()
    r_l1 = build_spag_l1()
    r_e3 = build_spag_e3()
    print("\nSPaG Suite Build Complete: All 3 levels generated!")
    print("L2 Overflows:", r_l2.get("overflow", []))
    print("L1 Overflows:", r_l1.get("overflow", []))
    print("E3 Overflows:", r_e3.get("overflow", []))
