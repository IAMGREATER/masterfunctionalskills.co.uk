#!/usr/bin/env python3
"""
build_specialist_suite_a4.py
============================
Master Functional Skills - Specialist & Mocks Suite (4 Publications)
A4 Portrait (210 x 297 mm), 84-90 Pages Each, Zero Blank Space, Fully Illustrated.

Publications:
  1. MasterFunctionalSkills_Mock_Pack_Maths_L2.pdf (90 Pages)
  2. MasterFunctionalSkills_Mock_Pack_English_L2.pdf (86 Pages)
  3. MasterFunctionalSkills_Digital_Skills_Handbook.pdf (88 Pages)
  4. MasterFunctionalSkills_BKSB_Remediation_Workbook.pdf (88 Pages)
"""

import os
import re
import sys
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import a4_kit as K
import book_photo_manifest as bpm
import specialist_suite_content as ssc
import specialist_suite_reference as ssr
import english_mock_pack_ext as emp

PROJECT_DIR = HERE.parent.parent
DOWNLOADS = PROJECT_DIR / "assets" / "downloads"
DOCUMENTS = Path("/home/subi/Documents")
COV = K.COVER_DIR
BOOK_PHOTOS_BASE = bpm.PHOTO_DIR

MOCK_MATHS_L2_PHOTOS = bpm.get_book_photos("Mock_Pack_Maths_L2")
MOCK_ENGLISH_L2_PHOTOS = bpm.get_book_photos("Mock_Pack_English_L2")
BKSB_PHOTOS = bpm.get_book_photos("BKSB_Remediation_Workbook")


def specialist_hero_image(photo_path, caption="", height_mm=58, obj_pos="center 10%"):
    if not photo_path:
        return ""
    req_h = float(height_mm or 58)
    h = 52.0 if req_h <= 34 else (58.0 if req_h <= 42 else max(req_h, 64.0))
    return K.split_hero_card(
        Path(photo_path).resolve(),
        caption=caption,
        height_mm=h,
        pos=obj_pos or "center 10%",
        kicker="WORKPLACE & EXAM CONTEXT",
        margin="0.8mm 0 1.4mm 0",
    )

K.hero_image = specialist_hero_image


def specialist_toc_page(title, subtitle, level_badge, col1_groups, col2_groups, footer, cols=2):
    """Standard uncluttered Table of Contents (1-col for Maths Mock Pack, 2-col for English Mock Pack)."""
    return K.standard_toc_page(
        book_title=title,
        level_kicker=f"Master Functional Skills &bull; {level_badge}",
        subtitle=subtitle,
        sections=col1_groups if cols == 2 else (list(col1_groups) + list(col2_groups)),
        footer_book=footer,
        page_no=2,
        cols=cols,
        right_sections=col2_groups if cols == 2 else None,
    )


def bksb_toc_p1(title, subtitle, level_badge, groups, footer):
    """Standard uncluttered 1-column Table of Contents (Part 1, page 2)."""
    return K.standard_toc_page(
        book_title=title,
        level_kicker="Master Functional Skills &bull; Skills Gap Practice",
        subtitle=subtitle,
        sections=groups,
        footer_book=footer,
        page_no=2,
        cols=1,
        part_label="Part 1 of 2",
        footer_note="Continued on Page 3 &bull; Lead Tutor: Subi",
    )


def bksb_toc_p2(title, subtitle, level_badge, groups, footer):
    """Standard uncluttered 1-column Table of Contents (Part 2, page 3)."""
    return K.standard_toc_page(
        book_title=title,
        level_kicker="Master Functional Skills &bull; Skills Gap Practice",
        subtitle=subtitle,
        sections=groups,
        footer_book=footer,
        page_no=3,
        cols=1,
        part_label="Part 2 of 2",
        footer_note="Skills Gap Course Begins on Page 4 &bull; Lead Tutor: Subi",
    )


def split_tall_ref_block(title_str, html_str, max_chars=950):
    if len(html_str) <= max_chars or "<br>" not in html_str:
        return [K.ref_block(title_str, html_str)]
    parts = html_str.split("<br>")
    chunks = []
    curr = []
    curr_len = 0
    for p in parts:
        p_clean = p.strip()
        if not p_clean:
            continue
        if curr and (curr_len + len(p_clean) > max_chars):
            chunks.append("<br>".join(curr))
            curr = [p_clean]
            curr_len = len(p_clean)
        else:
            curr.append(p_clean)
            curr_len += len(p_clean)
    if curr:
        chunks.append("<br>".join(curr))
    if len(chunks) == 1:
        return [K.ref_block(title_str, chunks[0])]
    return [
        K.ref_block(f"{title_str} (Part {idx})", chunk)
        for idx, chunk in enumerate(chunks, start=1)
    ]


def append_split_glossary_and_index(ref_blocks, gloss_list, gloss_title, index_list, index_title):
    sub_slices = [s for s in (gloss_list[:6], gloss_list[6:10], gloss_list[10:]) if s]
    num_chunks = len(sub_slices)
    for idx, sub in enumerate(sub_slices):
        g_html = "".join(f"<dl><dt>{t}</dt><dd>{d}</dd></dl>" for t, d in sub)
        lbl = f"{gloss_title} (Part {idx+1})" if num_chunks > 1 else gloss_title
        ref_blocks.append(K.ref_block(lbl, g_html))
    mid = max(1, len(index_list) // 2)
    for p_num, sub_ix in enumerate([index_list[:mid], index_list[mid:]], start=1):
        if not sub_ix:
            continue
        ix_html = ""
        for letter, entries in sub_ix:
            items = "".join(f"<div class='ix'><span>{t}</span><span>{p}</span></div>" for t, p in entries)
            ix_html += f"<div class='ix-letter'>{letter}</div>{items}"
        ref_blocks.append(K.ref_block(f"{index_title} (Part {p_num})", ix_html))


def get_cartoon(keywords, exclude=None):
    ex = exclude if exclude is not None else set()
    c = K.cartoon(keywords, ex)
    if not c:
        c = K.cartoon(keywords, set()) or K.cartoon("explaining tutor", set())
    return c


def cartoon_tip(cartoon_path, name, text):
    clean_name = "Subi" if ("abdul" in str(name).lower() or "priya" in str(name).lower()) else name
    return K.tutor_tip(f"{clean_name} &bull; Lead Tutor", text, kicker="EXAMINER &amp; TUTOR TIP")

K.cartoon_tip = cartoon_tip


def exam_box(text, marks=None):
    badge = f"<span style='float:right; font-weight:bold; color:var(--accent); margin-left:10px;'>[{marks} Marks]</span>" if marks else ""
    return f"<div class='cbox' style='margin-bottom:8px; padding:10px 14px; border-left:4px solid var(--accent); background:#f8fafc;'><div style='font-size:11.5pt; line-height:1.45;'>{badge}{text}</div></div>"

K.exam_box = exam_box


# =============================================================================
# 1. Mock Pack Maths Level 2 (A4 ~90 Pages)
# =============================================================================
def build_mock_maths_l2():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Mock_Pack_Maths_L2.pdf")
    print("="*70)

    BOOK = "Maths L2 8-Mock Exam Pack"
    front_cov = COV / "mock_pack_maths_l2_cover_page-1.png"
    back_cov = COV / "mock_pack_maths_l2_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    _mm2_it = iter(MOCK_MATHS_L2_PHOTOS)

    def P(kw):
        p = K.PHOTO_DIR / next(_mm2_it)
        if not p.exists():
            raise FileNotFoundError(f"Missing Mock Maths L2 photo: {p}")
        return p.resolve()

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # p2: Inside Cover & Examination Blueprint
    pages.append(K.inside_cover(
        "Functional Skills Mathematics &bull; Level 2",
        "Official 8-Mock Examination Pack &bull; Complete Papers, Exam Workshops &amp; Step-by-Step Mark Schemes",
        "Maths Level 2",
        [
            ("1", "Level 2 Essential Formulae: Geometry &amp; 3D Solids", "3"),
            ("2", "Level 2 Essential Formulae: Measures, Conversions &amp; Statistics", "4"),
            ("3", "Pearson Edexcel Exam Technique, Problem Solving &amp; Process Marks", "5"),
            ("4", "Mock Score Tracker &amp; Target Setting", "6"),
            ("M1&ndash;M8", "8 Complete Official-Style Exam Papers (64 pages)", "7"),
            ("WS1&ndash;WS6", "6 Advanced Exam Problem-Solving Workshops (6 pages)", "71"),
            ("MS", "Comprehensive Examiner Mark Schemes &amp; Condensed Solutions", "77"),
            ("CERT", "Grade Boundaries &amp; Official Exam Readiness Certificate", "87"),
        ],
        footer=BOOK
    ))

    # p3: Essential Formulae - Geometry & Shapes
    p3_body = (
        K.page_title("Level 2 Essential Formulae: Geometry &amp; Shapes", kicker="Formula Reference Sheet &bull; Part 1", badge="F1")
        + K.hero_image(P("construction architectural blueprint measuring tape"), "Geometry calculations underpin construction and engineering exams.", 50)
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:11.5pt;'>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Circumference of Circle:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>C = &pi;d = 2&pi;r</code> (use &pi; = 3.14 or 3.142)</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Area of Circle:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>A = &pi;r&sup2;</code> (always square radius, NEVER multiply by 2!)</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Area of Trapezium:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>A = &frac12;(a + b) &times; h</code> (average of parallel sides &times; height)</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Area of Cylinder (Curved):</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>Curved Surface Area = &pi;dh = 2&pi;rh</code></td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Volume of Cylinder:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>V = &pi;r&sup2;h</code> (Area of cross-section &times; height)</td></tr>"
            "<tr><td style='padding:6px;'><b>Volume of Triangular Prism:</b></td><td style='padding:6px;'><code>V = (&frac12; &times; base &times; height) &times; length</code></td></tr>"
            "</table>",
            title="Geometric Formulae (Memorise for Section A &amp; B)"
        )
        + K.tip_pair("For semi-circles, divide circumference or area by 2. Add diameter if calculating perimeter.",
                     "Remember: &pi;r&sup2; is NOT (&pi;r)&sup2;. Square radius first, then multiply by &pi;.",
                     golden_title="Golden Geometry Rule", watch_title="Examiner Trap!")
        + K.fill_notes("Personal Geometry Notes &amp; Formula Memory Triggers", 24)
    )
    pages.append(K.page(p3_body, header=(BOOK, "Formulae &bull; Geometry"), footer=BOOK, page_no=3))

    # p4: Essential Formulae - Measures, Conversions & Statistics
    p4_body = (
        K.page_title("Level 2 Essential Formulae: Measures &amp; Statistics", kicker="Formula Reference Sheet &bull; Part 2", badge="F2")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:11.5pt;'>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Speed, Distance &amp; Time:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>Speed = Distance &divide; Time</code> | <code>Time = Dist &divide; Speed</code></td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Density, Mass &amp; Volume:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>Density = Mass &divide; Volume</code> | <code>Mass = Density &times; Volume</code></td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Percentage Change:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>% Change = (Actual Change &divide; Original Value) &times; 100</code></td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Reverse Percentage:</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>Original Value = New Value &divide; Decimal Multiplier</code></td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><b>Estimated Mean (Grouped):</b></td><td style='padding:6px; border-bottom:1px solid #cbd5e1;'><code>Estimated Mean = &Sigma;(midpoint &times; frequency) &divide; &Sigma;(frequency)</code></td></tr>"
            "<tr><td style='padding:6px;'><b>Combined Probability:</b></td><td style='padding:6px;'><code>P(A and B) = P(A) &times; P(B)</code> (for independent events)</td></tr>"
            "</table>",
            title="Measures, Rates &amp; Statistics Matrix"
        )
        + K.cartoon_tip(get_cartoon("subi tutor explaining"), "Subi",
                        "Time Trap Alert! 2 hours 15 minutes is 2.25 hours, NOT 2.15 hours! Always convert minutes to decimal hours by dividing by 60 before using speed formulas.")
        + K.fill_notes("Key Conversion Facts (e.g. 1 m&sup3; = 1,000 litres, 1 gallon = 4.55 litres)", 28)
    )
    pages.append(K.page(p4_body, header=(BOOK, "Formulae &bull; Measures"), footer=BOOK, page_no=4))

    # p5: Exam Technique & Process Marks
    p5_body = (
        K.page_title("Exam Technique &amp; Securing Process Marks", kicker="Examiner Strategy Guide", badge="EX")
        + K.hero_image(P("adult student calculator exam writing"), "Every intermediate step secures process marks even if your final answer is wrong.", 50)
        + K.box_html(
            "<div style='display:grid; grid-template-columns:1fr 1fr; gap:12px; font-size:11.5pt;'>"
            "<div><b>[P] Process Marks:</b> Awarded for choosing the correct strategy (e.g. recognising a 20% discount means multiplying by 0.80).</div>"
            "<div><b>[M] Method Marks:</b> Awarded for writing out standard formulas with given values substituted correctly.</div>"
            "<div><b>[A] Accuracy Marks:</b> Awarded strictly for the correct numerical calculation.</div>"
            "<div><b>[B] Independent Marks:</b> Awarded for correct units (&pound;, m&sup2;, kg), rounding, or valid written checks.</div>"
            "</div>",
            title="Pearson Mark Classification System"
        )
        + K.rule_box("How to Write a Guaranteed 1-Mark 'Check'",
                     "<p>When asked to <i>'Show a check of your answer'</i>, use one of two methods:<br>"
                     "<b>1. Reverse Operation (Inverse):</b> If <code>45 &times; 12 = 540</code>, write <code>Check: 540 &divide; 12 = 45</code>.<br>"
                     "<b>2. Estimation Check:</b> Round inputs to 1 significant figure: <code>Check: 48.2 &times; 9.8 &asymp; 50 &times; 10 = 500</code>.<br>"
                     "<b>Trap:</b> Simply rewriting <code>12 &times; 45 = 540</code> scores <b>0 marks</b>!</p>")
        + K.fill_notes("My Personal Exam Rules &amp; Timing Checklist", 22)
    )
    pages.append(K.page(p5_body, header=(BOOK, "Exam Technique &bull; Strategy"), footer=BOOK, page_no=5))

    # p6: Diagnostic Performance Tracker
    p6_body = (
        K.page_title("Mock Score Tracker", kicker="Scores &amp; Progress Monitoring", badge="TR")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:11.5pt; text-align:center;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:6px; text-align:left;'>Paper</th><th>Sec A (/16)</th><th>Sec B (/48)</th><th>Total (/64)</th><th>% Score</th><th>Status</th><th>Date</th></tr>"
            + "".join(f"<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0; text-align:left;'><b>Mock Paper {i}</b></td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;/16</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;/48</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'><b>&nbsp;&nbsp;&nbsp;&nbsp;/64</b></td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;%</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ &nbsp; ] Pass</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</td></tr>"
                      for i in range(1, 9))
            + "</table>",
            title="Pearson Edexcel Level 2 Typical Pass Score: 38–42 Marks (approx. 60–65%)"
        )
        + K.fill_notes("Target Topics for Post-Mock Revision &amp; 1-to-1 Tutoring", 24)
    )
    pages.append(K.page(p6_body, header=(BOOK, "Score Tracker"), footer=BOOK, page_no=6))

    # Helper: 33 proportional inline SVGs & clean tables matched strictly to Maths L2 questions
    def _svg_wrap(vw, vh, inner, cap=""):
        cap_h = f"<div style='font-size:8pt;color:#475569;margin-top:0.5mm;'>{cap}</div>" if cap else ""
        return (
            f"<div style='text-align:center;margin:1mm 0 0.5mm 0;'>"
            f"<svg viewBox='0 0 {vw} {vh}' style='height:23mm;width:auto;max-width:100%;background:#fff;border:1px solid #cbd5e1;border-radius:4px;padding:1mm;'>{inner}</svg>"
            f"{cap_h}</div>"
        )

    def _svg_rect(w_lbl, h_lbl, cut_lbl=""):
        inner = (
            f"<rect x='30' y='14' width='150' height='68' fill='#eff6ff' stroke='#1d4ed8' stroke-width='2'/>"
            f"<text x='105' y='95' font-size='11' font-weight='700' fill='#0f172a' text-anchor='middle'>{w_lbl}</text>"
            f"<text x='190' y='52' font-size='11' font-weight='700' fill='#0f172a'>{h_lbl}</text>"
        )
        if cut_lbl:
            inner += (
                f"<rect x='46' y='28' width='48' height='30' fill='#fee2e2' stroke='#dc2626' stroke-width='1.5' stroke-dasharray='3,2'/>"
                f"<text x='70' y='47' font-size='8.5' font-weight='700' fill='#991b1b' text-anchor='middle'>{cut_lbl}</text>"
            )
        return _svg_wrap(245, 102, inner, "Diagram not drawn to scale")

    def _svg_lshape(t_lbl, l_lbl, r_lbl, b_lbl):
        inner = (
            f"<polygon points='45,12 115,12 115,48 195,48 195,86 45,86' fill='#ecfdf5' stroke='#047857' stroke-width='2'/>"
            f"<text x='80' y='10' font-size='9.5' font-weight='700' fill='#0f172a' text-anchor='middle'>{t_lbl}</text>"
            f"<text x='40' y='53' font-size='9.5' font-weight='700' fill='#0f172a' text-anchor='end'>{l_lbl}</text>"
            f"<text x='201' y='71' font-size='9.5' font-weight='700' fill='#0f172a'>{r_lbl}</text>"
            f"<text x='120' y='99' font-size='9.5' font-weight='700' fill='#0f172a' text-anchor='middle'>{b_lbl}</text>"
        )
        return _svg_wrap(245, 104, inner, "Diagram not drawn to scale")

    def _svg_circle(lbl, is_radius=True):
        if is_radius:
            line = "<line x1='105' y1='48' x2='145' y2='48' stroke='#dc2626' stroke-width='2'/><circle cx='105' cy='48' r='2.5' fill='#0f172a'/>"
            txt = f"<text x='125' y='43' font-size='10' font-weight='700' fill='#dc2626' text-anchor='middle'>{lbl}</text>"
        else:
            line = "<line x1='65' y1='48' x2='145' y2='48' stroke='#dc2626' stroke-width='2' stroke-dasharray='4,2'/><circle cx='105' cy='48' r='2.5' fill='#0f172a'/>"
            txt = f"<text x='105' y='42' font-size='10' font-weight='700' fill='#dc2626' text-anchor='middle'>{lbl}</text>"
        return _svg_wrap(210, 96, f"<circle cx='105' cy='48' r='39' fill='#eff6ff' stroke='#1d4ed8' stroke-width='2'/>{line}{txt}", "Diagram not drawn to scale")

    def _svg_semi(d_lbl):
        inner = (
            f"<path d='M 40,74 A 65,58 0 0,1 170,74 Z' fill='#fef3c7' stroke='#b45309' stroke-width='2'/>"
            f"<text x='105' y='89' font-size='10.5' font-weight='700' fill='#0f172a' text-anchor='middle'>{d_lbl}</text>"
        )
        return _svg_wrap(210, 96, inner, "Semicircular plan (not to scale)")

    def _svg_cuboid(l_lbl, w_lbl, h_lbl):
        inner = (
            f"<polygon points='38,34 150,34 150,82 38,82' fill='#dbeafe' stroke='#1e40af' stroke-width='1.8'/>"
            f"<polygon points='38,34 64,16 176,16 150,34' fill='#bfdbfe' stroke='#1e40af' stroke-width='1.8'/>"
            f"<polygon points='150,34 176,16 176,64 150,82' fill='#93c5fd' stroke='#1e40af' stroke-width='1.8'/>"
            f"<text x='94' y='96' font-size='10' font-weight='700' fill='#0f172a' text-anchor='middle'>{l_lbl}</text>"
            f"<text x='182' y='44' font-size='10' font-weight='700' fill='#0f172a'>{h_lbl}</text>"
            f"<text x='169' y='78' font-size='9.5' font-weight='700' fill='#0f172a'>{w_lbl}</text>"
        )
        return _svg_wrap(225, 102, inner, "3D Cuboid (not drawn to scale)")

    def _svg_cyl(r_lbl, h_lbl, horizontal=False):
        if horizontal:
            inner = (
                f"<rect x='46' y='24' width='118' height='50' fill='#e0f2fe' stroke='#0369a1' stroke-width='1.8'/>"
                f"<ellipse cx='46' cy='49' rx='11' ry='25' fill='#bae6fd' stroke='#0369a1' stroke-width='1.8'/>"
                f"<ellipse cx='164' cy='49' rx='11' ry='25' fill='#bae6fd' stroke='#0369a1' stroke-width='1.8'/>"
                f"<text x='105' y='89' font-size='10' font-weight='700' fill='#0f172a' text-anchor='middle'>{h_lbl}</text>"
                f"<text x='180' y='52' font-size='10' font-weight='700' fill='#dc2626'>{r_lbl}</text>"
            )
            return _svg_wrap(235, 96, inner, "Cylinder (not drawn to scale)")
        inner = (
            f"<rect x='68' y='24' width='74' height='56' fill='#e0f2fe' stroke='#0369a1' stroke-width='1.8'/>"
            f"<ellipse cx='105' cy='80' rx='37' ry='9' fill='#bae6fd' stroke='#0369a1' stroke-width='1.8'/>"
            f"<ellipse cx='105' cy='24' rx='37' ry='9' fill='#f0f9ff' stroke='#0369a1' stroke-width='1.8'/>"
            f"<line x1='105' y1='24' x2='142' y2='24' stroke='#dc2626' stroke-width='1.8'/>"
            f"<text x='124' y='13' font-size='9.5' font-weight='700' fill='#dc2626' text-anchor='middle'>{r_lbl}</text>"
            f"<text x='149' y='56' font-size='10' font-weight='700' fill='#0f172a'>{h_lbl}</text>"
        )
        return _svg_wrap(225, 96, inner, "Cylinder (not drawn to scale)")

    def _svg_trap(a_lbl, b_lbl, h_lbl):
        inner = (
            f"<polygon points='62,22 148,22 178,76 32,76' fill='#fef3c7' stroke='#b45309' stroke-width='2'/>"
            f"<line x1='62' y1='22' x2='62' y2='76' stroke='#dc2626' stroke-width='1.5' stroke-dasharray='3,2'/>"
            f"<text x='105' y='16' font-size='10' font-weight='700' fill='#0f172a' text-anchor='middle'>{a_lbl}</text>"
            f"<text x='105' y='92' font-size='10' font-weight='700' fill='#0f172a' text-anchor='middle'>{b_lbl}</text>"
            f"<text x='66' y='54' font-size='9.5' font-weight='700' fill='#dc2626'>{h_lbl}</text>"
        )
        return _svg_wrap(215, 98, inner, "Trapezium (not drawn to scale)")

    def _svg_prism(b_lbl, h_lbl, l_lbl):
        inner = (
            f"<polygon points='35,76 95,76 65,24' fill='#dbeafe' stroke='#1e40af' stroke-width='1.8'/>"
            f"<polygon points='65,24 145,14 175,66 95,76' fill='#bfdbfe' stroke='#1e40af' stroke-width='1.8'/>"
            f"<line x1='65' y1='24' x2='65' y2='76' stroke='#dc2626' stroke-width='1.4' stroke-dasharray='3,2'/>"
            f"<text x='65' y='92' font-size='10' font-weight='700' fill='#0f172a' text-anchor='middle'>{b_lbl}</text>"
            f"<text x='69' y='58' font-size='9.5' font-weight='700' fill='#dc2626'>{h_lbl}</text>"
            f"<text x='145' y='86' font-size='10' font-weight='700' fill='#0f172a'>{l_lbl}</text>"
        )
        return _svg_wrap(225, 98, inner, "Triangular prism (not to scale)")

    def _mini_tbl(headers, rows):
        th = "".join(f"<th style='padding:2px 5px;border:1px solid #cbd5e1;background:#eff6ff;font-size:8.5pt;'>{h}</th>" for h in headers)
        tr = "".join("<tr>" + "".join(f"<td style='padding:2px 5px;border:1px solid #cbd5e1;text-align:center;font-size:8.5pt;'>{c}</td>" for c in r) + "</tr>" for r in rows)
        return f"<table style='width:100%;border-collapse:collapse;margin:1.2mm 0;'><tr>{th}</tr>{tr}</table>"

    MATHS_MOCK_VISUALS = {
        (1, 2): _svg_lshape("10 m", "12 m", "5 m", "18 m (outer)"),
        (1, 6): _svg_semi("d = 7.0 m"),
        (1, 8): _svg_cuboid("3.2 m", "2.4 m", "1.8 m"),
        (1, 14): _svg_trap("a = 5.6 m", "b = 8.4 m", "h = 3.2 m"),
        (2, 2): _svg_rect("22.5 m", "22.5 m"),
        (2, 6): _svg_circle("r = 6.0 m", is_radius=True),
        (2, 8): _svg_cyl("r = 1.2 m", "L = 6.5 m", horizontal=True),
        (2, 14): _svg_cuboid("2.4 m", "1.5 m", "1.2 m"),
        (3, 2): _svg_lshape("14 m", "16 m", "6 m", "24 m"),
        (3, 6): _svg_circle("d = 0.80 m", is_radius=False),
        (3, 8): _svg_cuboid("16.5 m", "8.4 m", "0.45 m"),
        (3, 14): _svg_prism("8.0 m", "h = 2.5 m", "L = 14.0 m"),
        (4, 2): _svg_rect("14.5 m", "8.5 m"),
        (4, 6): _svg_circle("d = 2.4 m", is_radius=False),
        (4, 8): _svg_cyl("r = 0.25 m", "h = 1.6 m"),
        (4, 12): _mini_tbl(["Patient Group", "Positive", "Negative", "Total"], [["Vaccinated", "30", "90", "120"], ["Unvaccinated", "20", "60", "80"], ["Total", "50", "150", "200"]]),
        (4, 14): _svg_semi("d = 12.0 m"),
        (5, 2): _svg_rect("15.0 m", "9.5 m"),
        (5, 6): _svg_circle("d = 1.8 m", is_radius=False),
        (5, 8): _svg_cyl("r = 2.0 m", "h = 0.85 m"),
        (5, 14): _svg_lshape("12.0 m", "5.0 m", "3.5 m", "Terrace Deck"),
        (6, 2): _svg_rect("18.5 m", "6.0 m"),
        (6, 6): _svg_circle("d = 4.0 m", is_radius=False),
        (6, 8): _svg_cyl("r = 0.60 m", "h = 1.75 m"),
        (6, 14): _svg_cyl("d = 1.6 m", "h = 2.5 m"),
        (7, 2): _svg_circle("d = 28 m", is_radius=False),
        (7, 7): _svg_rect("24.5 m", "16.0 m", "Pit 8×2.5m"),
        (7, 10): _svg_cyl("r = 1.1 m", "h = 2.4 m"),
        (7, 14): _svg_trap("a = 6.0 m", "b = 9.0 m", "h = 4.0 m"),
        (8, 2): _svg_circle("r = 3.5 m", is_radius=True),
        (8, 7): _svg_rect("32.0 m", "14.5 m", "Skylight 2×6m"),
        (8, 10): _svg_cyl("d = 0.90 m", "h = 1.8 m"),
        (8, 14): _svg_cuboid("3.5 m", "3.5 m", "0.8 m"),
    }

    def _inject_visuals(q_list, paper_idx, start_q):
        out = []
        for idx, q_item in enumerate(q_list):
            q_copy = dict(q_item)
            vis = MATHS_MOCK_VISUALS.get((paper_idx, start_q + idx))
            if vis:
                q_copy["q"] = f"{q_copy['q']}{vis}"
            out.append(q_copy)
        return out

    SEC_A_CHECKS = {
        1: "Paper 1 Check: (1) Check 5% rebate arithmetic in Q1. (2) Confirm L-shape edges total 60 m in Q2. (3) Show inverse check for 15% discount in Q4.",
        2: "Paper 2 Check: (1) Re-check haulage totals in Q1. (2) Confirm common denominator 8 for weights in Q3. (3) Verify inverse check for 20% VAT in Q4.",
        3: "Paper 3 Check: (1) Verify timber + steel invoice sum in Q1. (2) Check common denominator 12 in Q3. (3) Show inverse check for 25% discount in Q4.",
        4: "Paper 4 Check: (1) Check rectangle perimeter 2(L+W) in Q2. (2) Verify fraction division (invert and multiply) in Q3. (3) Show radius = d &divide; 2 in Q6.",
        5: "Paper 5 Check: (1) Verify decimal alignment in Q1. (2) Convert mixed numbers to improper fractions before multiplying in Q3. (3) Check inverse for 15% discount in Q4.",
        6: "Paper 6 Check: (1) Confirm inverter + kit totals in Q1. (2) Check 5<sup>1</sup>/<sub>2</sub> &divide; 1<sup>3</sup>/<sub>8</sub> inversion in Q3. (3) Verify 15% eco-grant inverse in Q4.",
        7: "Paper 7 Check: (1) Confirm oil + filter cost per van in Q1. (2) Square radius r = 14 m first in Q2. (3) Check common denominator 8 for Q3 fractions.",
        8: "Paper 8 Check: (1) Verify panel + bracket invoice sum in Q1. (2) Check common denominator 15 in Q3. (3) Confirm 0.65 multiplier and inverse check in Q4.",
    }

    # pp7–p70: 8 Complete Official Exam Papers (8 pages per paper = 64 pages)
    p_curr = 7
    for p_idx, mock in enumerate(ssc.MATHS_L2_MOCKS, start=1):
        theme = mock["theme"]
        kw1 = mock["kw1"]
        kw2 = mock["kw2"]
        sec_a = mock["sec_a"]
        sec_b = mock["sec_b"]

        # Page 1 of Paper: Section A (Non-Calc)
        q_num = 1
        p1_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section A (Non-Calculator)", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.A")
            + K.box_html(
                "<p style='margin:0;'><b>Duration: 25 minutes | Marks: 16 Marks | Calculators STRICTLY FORBIDDEN.</b><br>"
                "Show all intermediate calculation steps to secure method and process marks.</p>",
                title="Section A Candidate Instructions"
            )
            + K.practice_stack(_inject_visuals(sec_a[0], p_idx, q_num), start=q_num)
        )
        q_num += len(sec_a[0])
        pages.append(K.page(p1_b, header=(BOOK, f"Paper {p_idx} &bull; Sec A"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2 of Paper: Section A Q3 & Q4
        q_end = q_num + len(sec_a[1]) - 1
        p2_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section A (Questions {q_num} &amp; {q_end})", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.A")
            + K.practice_stack(_inject_visuals(sec_a[1], p_idx, q_num), start=q_num)
        )
        q_num += len(sec_a[1])
        pages.append(K.page(p2_b, header=(BOOK, f"Paper {p_idx} &bull; Sec A"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 3 of Paper: Section A Q5 (& Q6)
        q_end = q_num + len(sec_a[2]) - 1
        sa_lbl = f"Question {q_num}" if len(sec_a[2]) == 1 else f"Questions {q_num} &amp; {q_end}"
        p3_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section A ({sa_lbl} &bull; Synthesis)", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.A")
            + K.practice_stack(_inject_visuals(sec_a[2], p_idx, q_num), start=q_num)
            + K.rule_box(f"Paper {p_idx} Section A Verification Checklist",
                         f"<p>{SEC_A_CHECKS[p_idx]}</p>")
            + K.box_html(
                f"<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:11.5pt;'>"
                f"<span>Section A Score: ______ / 16</span>"
                f"<span>Time Expended: ______ mins</span>"
                f"</div>",
                title="Section A Candidate Sign-Off"
            )
        )
        q_num += len(sec_a[2])
        pages.append(K.page(p3_b, header=(BOOK, f"Paper {p_idx} &bull; Sec A End"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 4 of Paper: Section B (Calculator)
        p4_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section B (Calculator Permitted)", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.B")
            + K.hero_image(P(kw1), f"Workplace Scenario: {theme}", 40)
            + K.box_html(
                "<p style='margin:0;'><b>Duration: 1 hour 30 minutes (90 minutes) | Marks: 48 Marks | Calculators Permitted.</b><br>"
                "Show formula substitutions clearly. Process marks are awarded for valid mathematical strategies.</p>",
                title="Section B Candidate Instructions"
            )
            + K.practice_stack(_inject_visuals(sec_b[0], p_idx, q_num), start=q_num)
        )
        q_num += len(sec_b[0])
        pages.append(K.page(p4_b, header=(BOOK, f"Paper {p_idx} &bull; Sec B"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 5 of Paper: Section B
        q_end = q_num + len(sec_b[1]) - 1
        p5_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section B (Questions {q_num} &amp; {q_end})", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.B")
            + K.practice_stack(_inject_visuals(sec_b[1], p_idx, q_num), start=q_num)
        )
        q_num += len(sec_b[1])
        pages.append(K.page(p5_b, header=(BOOK, f"Paper {p_idx} &bull; Sec B"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 6 of Paper: Section B
        q_end = q_num + len(sec_b[2]) - 1
        p6_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section B (Questions {q_num} &amp; {q_end})", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.B")
            + K.hero_image(P(kw2), f"Commercial &amp; Operational Planning: {theme}", 48)
            + K.practice_stack(_inject_visuals(sec_b[2], p_idx, q_num), start=q_num)
        )
        q_num += len(sec_b[2])
        pages.append(K.page(p6_b, header=(BOOK, f"Paper {p_idx} &bull; Sec B"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 7 of Paper: Section B
        q_end = q_num + len(sec_b[3]) - 1
        p7_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section B (Questions {q_num} &amp; {q_end})", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.B")
            + K.practice_stack(_inject_visuals(sec_b[3], p_idx, q_num), start=q_num)
        )
        q_num += len(sec_b[3])
        pages.append(K.page(p7_b, header=(BOOK, f"Paper {p_idx} &bull; Sec B"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 8 of Paper: Section B (Synthesis)
        q_end = q_num + len(sec_b[4]) - 1
        sb_last_lbl = f"Question {q_num}" if len(sec_b[4]) == 1 else f"Questions {q_num} &amp; {q_end}"
        p8_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Section B ({sb_last_lbl} &bull; Synthesis)", kicker=f"Paper {p_idx}: {theme}", badge=f"P{p_idx}.B")
            + K.practice_stack(_inject_visuals(sec_b[4], p_idx, q_num), start=q_num)
            + K.box_html(
                f"<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:11.5pt;'>"
                f"<span>Paper {p_idx} Total Marks: ______ / 64</span>"
                f"<span>Examiner Sign-Off: ____________________</span>"
                f"<span>Date: ____________</span>"
                f"</div>",
                title="Candidate Paper Summary"
            )
        )
        pages.append(K.page(p8_b, header=(BOOK, f"Paper {p_idx} &bull; Summary"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # pp55–p60: 6 Advanced Process Mark Exam Workshops (6 pages)
    workshops = [
        ("Reverse Percentage &amp; VAT Deconstruction", "ws1",
         "Mastering the single-step multiplier division for pre-tax and pre-discount pricing.",
         "finance currency money calculator accounting",
         "A supplier quotes &pound;864.00 inclusive of 20% VAT. A junior trainee mistakenly calculates 20% of &pound;864 (&pound;172.80) and subtracts it to get &pound;691.20.<br>"
         "<b>Examiner Analysis:</b> This is a costly zero-mark error. The VAT was added to the ORIGINAL price, not the final price.<br>"
         "<b>Correct Method:</b> Multiplier = 1.00 + 0.20 = 1.20. Original net price = &pound;864.00 &divide; 1.20 = <b>&pound;720.00</b>. True VAT = &pound;144.00.",
         "Practice Drill: A commercial vehicle was sold for &pound;14,950 after a 15% promotional markdown. Calculate the original list price before discount.",
         "Show your multi-step working and state the multiplier used."),
        ("Speed, Density &amp; Compound Measures Conversions", "ws2",
         "Eliminating decimal time errors and compound unit traps.",
         "warehouse forklift logistics delivery van",
         "Converting 2 hours 45 minutes into decimal hours.<br>"
         "<b>Trap:</b> Entering 2.45 into your calculator loses accuracy marks.<br>"
         "<b>Method:</b> 45 minutes &divide; 60 = 0.75 hours. Therefore, time = <b>2.75 hours</b>.<br>"
         "For speed: Speed = Distance &divide; Time = 110 miles &divide; 2.75 hours = <b>40 mph</b>.",
         "Practice Drill: A delivery van travels 162 miles at an average speed of 54 mph. The driver leaves depot at 09:40 and takes a 25-minute break. Calculate arrival time.",
         "Your Working Grid &bull; Compound Time Drill"),
        ("Surface Area, Cylinders &amp; Composite Geometry", "ws3",
         "Managing two-dimensional nets and three-dimensional curved boundaries.",
         "construction architectural blueprint measuring tape",
         "Calculating total surface area of a closed industrial storage cylinder of radius r = 1.4 m and height h = 3.5 m.<br>"
         "<b>Formula:</b> Total Surface Area = 2&pi;r&sup2; + 2&pi;rh.<br>"
         "Circular ends = 2 &times; 3.142 &times; (1.4)&sup2; = 2 &times; 3.142 &times; 1.96 = 12.32 m&sup2;.<br>"
         "Curved body = 2 &times; 3.142 &times; 1.4 &times; 3.5 = 30.79 m&sup2;.<br>"
         "Total Area = 12.32 + 30.79 = <b>43.11 m&sup2;</b>.",
         "Practice Drill: A cylindrical water butt is open at the top. The diameter is 0.8 m and height is 1.5 m. Calculate exterior surface area requiring sealant.",
         "Your Working Grid &bull; Cylinder Geometry"),
        ("Grouped Frequency &amp; Estimated Mean Calculations", "ws4",
         "Securing full 4-mark process sequences from data tables.",
         "commercial business finance cash register",
         "To find estimated mean: (1) Find midpoints of each interval. (2) Multiply each midpoint by its frequency (fx). (3) Sum the fx column (&Sigma;fx). (4) Divide by total frequency (&Sigma;f)."
         + _mini_tbl(["Weight (kg)", "0&ndash;4", "5&ndash;9", "10&ndash;14", "15&ndash;19"], [["Frequency (f)", "8", "15", "22", "5"]])
         + "<b>Crucial Trap:</b> Never divide by the number of rows or intervals (dividing by 4 scores zero marks).",
         "Practice Drill: Using the grouped frequency table above (50 packages total), calculate the estimated mean weight in kilograms.",
         "Your Working Grid &bull; Estimated Mean Table"),
        ("Scatter Diagrams, Trend Lines &amp; Correlation Reasoning", "ws5",
         "Accurate interpolation and distinguishing cause from association.",
         "medical laboratory clinical healthcare equipment",
         "Drawing a line of best fit: Must have an approximately equal number of points above and below the line, following the linear trend of the data points.<br>"
         "<b>Examiner Rule:</b> Never join the points dot-to-dot! Extend your line across the full range of plotted values to allow accurate interpolation.",
         "Practice Drill: A scatter graph plots engine size (litres) against fuel consumption (mpg). Identify the correlation type and estimate consumption for a 2.2 L engine.",
         "Your Working Grid &bull; Correlation Analysis"),
        ("Multi-Stage Decision Trees &amp; Independent Probability", "ws6",
         "Synthesising combined chances and commercial risk assessment.",
         "freight transport cargo container",
         "For independent events: P(A and B) = P(A) &times; P(B).<br>"
         "If quality inspection 1 has a 95% pass rate (0.95) and inspection 2 has a 98% pass rate (0.98), the probability that a product passes both audits is 0.95 &times; 0.98 = <b>0.931 (93.1%)</b>.<br>"
         "Probability of failing at least one audit = 1.00 - 0.931 = <b>0.069 (6.9%)</b>.",
         "Practice Drill: A transport firm operates two automated sorting conveyors. Machine X has an outage probability of 0.04. Machine Y has an outage probability of 0.05. Calculate the probability that both operate without failure.",
         "Your Working Grid &bull; Dual Probability Tree")
    ]

    ws_start_page = p_curr
    for ws_title, badge, lead, photo_kw, theory_html, drill_title, grid_label in workshops:
        ws_body = (
            K.page_title(ws_title, kicker="Advanced Process Mark Masterclass", badge=badge.upper())
            + K.hero_image(P(photo_kw), lead, 48)
            + K.box_html(f"<div style='font-size:11pt; line-height:1.45;'>{theory_html}</div>", title="Step-by-Step Worked Method")
            + exam_box(drill_title, marks=4)
            + K.fill_grid(grid_label, min_mm=42)
        )
        pages.append(K.page(ws_body, header=(BOOK, "Exam Workshop"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Back matter reference section (via K.ref_pages)
    ref_start_page = p_curr
    ref_blocks = []
    for m_idx in range(1, 9):
        for title_str, sol_html in ssr.MATHS_L2_MOCK_SOLUTIONS[m_idx]:
            ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=950))

    ref_blocks.extend(split_tall_ref_block("Official Pearson Level 2 Formulae Directory", ssr.MATHS_L2_FORMULAS, max_chars=950))
    append_split_glossary_and_index(
        ref_blocks,
        ssr.MATHS_L2_GLOSSARY, "Mathematical Glossary &amp; Examination Vocabulary",
        ssr.MATHS_L2_INDEX, "Curriculum &amp; Problem Solving Index"
    )

    ref_page_list = K.ref_pages("Mark Schemes &amp; Reference", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Step-by-Step Worked Solutions &amp; Process Mark Guidance",
                                cols=2, theme=cover_theme, notes_title="Candidate Error Analysis &amp; Exam Checklist")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Grade Boundaries & Scaling (1 page)
    gb_start_page = p_curr
    gb_body = (
        K.page_title("Official Grade Boundaries &amp; Scaling", kicker="Pearson Edexcel Standards", badge="GB")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:11.5pt; text-align:center;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:8px; text-align:left;'>Examination Series</th><th>Section A (/16)</th><th>Section B (/48)</th><th>Pass Boundary (/64)</th><th>Pass %</th></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Standard Series 1</td><td>9</td><td>29</td><td><b>38</b></td><td>59.4%</td></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Standard Series 2</td><td>10</td><td>29</td><td><b>39</b></td><td>60.9%</td></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Higher Difficulty Series 3</td><td>9</td><td>28</td><td><b>37</b></td><td>57.8%</td></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Strong Pass Target</td><td>12</td><td>36</td><td><b>48</b></td><td>75.0%</td></tr>"
            "</table>",
            title="Pearson Edexcel Functional Skills Mathematics Level 2 Scaling"
        )
        + K.cartoon_tip(get_cartoon("subi tutor writing notes"), "Subi",
                        "Aim for a minimum score of 42 marks across your practice mocks. This provides a safe 4-mark buffer above the highest official pass threshold!")
        + K.fill_notes("Personal Revision Strategy &amp; Final Mock Target", 22)
    )
    pages.append(K.page(gb_body, header=(BOOK, "Grade Boundaries"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Candidate Formula Quick Reference (1 page)
    mem_start_page = p_curr
    mem_body = (
        K.page_title("Candidate Formula &amp; Conversion Quick-Reference", kicker="Essential Non-Calculator &amp; Calculator Memory Aids", badge="MEM")
        + K.hero_image(P("engineering blueprint calculator drafting ruler desk"), "Precision formula recall and unit conversion factors under timed conditions.", 48)
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:10.5pt; line-height:1.5;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:6px; text-align:left;'>Category</th><th style='padding:6px; text-align:left;'>Standard Conversion / Formula</th><th style='padding:6px; text-align:left;'>Examiner Note</th></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Metric Length &amp; Mass</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>1 km = 1,000 m &bull; 1 m = 100 cm &bull; 1 kg = 1,000 g</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Divide to go smaller to larger units.</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Liquid Volume</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>1 litre = 1,000 ml &bull; 1 m&sup3; = 1,000 litres</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>1 cm&sup3; = 1 ml capacity.</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Imperial Approximations</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>1 inch &asymp; 2.5 cm &bull; 1 kg &asymp; 2.2 lbs &bull; 5 miles &asymp; 8 km &bull; 1 gallon &asymp; 4.5 litres</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Use given conversion factor if provided.</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Financial Calculations</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Gross Pay = Basic + Overtime &bull; Net Pay = Gross &minus; Deductions</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>VAT @ 20%: Multiplier 1.20 (or divide gross by 1.20).</td></tr>"
            "</table>",
            title="Essential Conversion &amp; Numerical Constants"
        )
        + K.rule_box("Exam Day Golden Calculation Checklist",
                     "<p style='margin:0;'>1. Check units match before calculating (e.g. convert cm to m before finding area).<br>"
                     "2. Always write the unit in the answer box (e.g. &pound;, kg, cm&sup2;, m&sup3;).<br>"
                     "3. Perform reverse operation check for Section A 4-mark questions.<br>"
                     "4. Re-read the question text to verify: Did you answer what was asked?</p>")
        + K.fill_notes("Personal Mental Math Anchors &amp; Formula Memory Reminders", 18)
    )
    pages.append(K.page(mem_body, header=(BOOK, "Formula &amp; Conversion Reference"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Candidate Readiness Certificate (1 page)
    cert_start_page = p_curr
    cert_body = (
        K.page_title("Examination Readiness Verification", kicker="Official Milestone Sign-Off", badge="CERT")
        + K.hero_image(P("adult student graduation diploma celebration success"), "Dedication and systematic practice unlock lifelong career progression.", 50)
        + K.box_html(
            "<div style='text-align:center; padding:10px; font-size:11.5pt; line-height:1.5;'>"
            "<p style='margin:0 0 4px 0;'>This certifies that</p>"
            "<p style='font-size:16pt; font-weight:bold; border-bottom:2px solid var(--accent); display:inline-block; min-width:300px; padding-bottom:3px; margin:4px 0;'>&nbsp;</p>"
            "<p style='margin:4px 0;'>has completed all Official-Style Mock Examinations and demonstrated competence across all Pearson Edexcel Functional Skills Mathematics Level 2 standards.</p>"
            "<table style='width:100%; margin-top:12px; font-size:10.5pt; border-collapse:collapse;'>"
            "<tr><td style='text-align:left;'><b>Lead Tutor:</b> Subi</td><td style='text-align:right;'><b>Date Verified:</b> _______________</td></tr>"
            "<tr><td style='text-align:left;'><b>Average Mock Score:</b> ______ / 64</td><td style='text-align:right;'><b>Exam Centre:</b> Master Functional Skills</td></tr>"
            "</table>"
            "</div>",
            title="Master Functional Skills &bull; Certificate of Exam Readiness"
        )
        + K.fill_notes("Final Examination Tips &amp; Formula Memory Reminders", 18)
    )
    pages.append(K.page(cert_body, header=(BOOK, "Readiness Certificate"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("Examination Day Protocol &amp; Equipment Checklist", kicker="Final Revision &bull; Exam Hall Protocol", badge="EXAM")
            + K.box_html(
                "<p>Ensure you are fully equipped and mentally prepared before sitting your Pearson Edexcel Level 2 examination:</p>"
                + K.bullets([
                    "<b>Permitted Equipment:</b> Black ballpoint pens, pencil, eraser, ruler (30 cm), scientific calculator (Section B only), and protractor.",
                    "<b>Section A Non-Calculator (25 mins):</b> Complete all arithmetic using formal column methods and grid multiplication. Perform reverse checks.",
                    "<b>Section B Calculator (1 hr 20 mins):</b> Check display brackets and BIDMAS precedence. Write intermediate method steps for every multi-mark question.",
                    "<b>Units &amp; Rounding:</b> Check whether monetary answers require £ and 2 decimal places (£24.50, not £24.5). State units explicitly.",
                    "<b>Final 5-Minute Audit:</b> Re-read each question stem to verify you have answered what was asked."
                ]),
                title="Pearson Edexcel Functional Skills Mathematics Protocol"
            )
            + K.tip_pair("Keep a running track of your time: spend 1.5 minutes per mark in Section B.",
                         "Never write only the final answer; if you make an arithmetic error, you lose all method marks!",
                         golden_title="Pacing Rule", watch_title="Method Marks")
            + K.fill_notes("Personal Exam Routine &amp; Final Target Notes", 20)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Exam Day Protocol"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate Page 2 with Complete 2-Column Table of Contents
    mock_rows = [
        (f"Mock {i+1}", f"Paper {i+1}: {m['theme']} (Sec A &amp; B)", str(7 + i*8))
        for i, m in enumerate(ssc.MATHS_L2_MOCKS)
    ]
    ws_rows = [
        (badge.upper(), ws_t, str(ws_start_page + i))
        for i, (ws_t, badge, *_) in enumerate(workshops)
    ]
    pages[1] = specialist_toc_page(
        "Functional Skills Mathematics &bull; Level 2",
        "Official Mock Examination Pack &bull; Complete Papers, Workshops, Step-by-Step Mark Schemes &amp; Process Marking Guides",
        "Maths L2",
        [
            ("Front Matter &amp; Formulae Blueprint", [
                ("FM.1", "Level 2 Essential Formulae: Geometry &amp; 3D Solids", "3"),
                ("FM.2", "Level 2 Essential Formulae: Measures, Conversions &amp; Stats", "4"),
                ("FM.3", "Pearson Edexcel Exam Technique &amp; Process Marks", "5"),
                ("FM.4", "Mock Score Tracker", "6"),
            ]),
            ("Complete Official-Style Mock Examinations (8 Pages Each)", mock_rows),
        ],
        [
            ("Advanced Exam Problem-Solving Workshops", ws_rows),
            ("Reference Directory: Mark Schemes, Glossary &amp; Index", [
                ("REF.1", "Step-by-Step Mock Exam Worked Solutions &amp; Marking Guides", str(ref_start_page)),
                ("REF.2", "Official Level 2 Formulae, Glossary &amp; Topic Index", str(ref_start_page + max(1, len(ref_page_list) - 2))),
                ("GB", "Official Grade Boundaries &amp; Pass Scaling", str(gb_start_page)),
                ("MEM", "Candidate Formula &amp; Conversion Quick-Reference", str(mem_start_page)),
                ("CERT", "Examination Readiness Verification Certificate", str(cert_start_page)),
            ]),
        ],
        footer=BOOK,
        cols=1,
    )

    # Keep duplex even page count before back cover
    if (len(pages) + 1) % 2 != 0:
        pages.append(K.page(
            K.page_title("Additional Working &amp; Revision Notes", kicker="Learner Study Space", badge="NT")
            + K.fill_lines("Extra Formulae, Mock Reflection &amp; Tutor Targets", gap_mm=8.5, min_mm=210),
            header=(BOOK, "Notes"), footer=BOOK, page_no=p_curr
        ))
    pages.append(K.back_cover(back_cov))
    pdf_path = DOWNLOADS / "MasterFunctionalSkills_Mock_Pack_Maths_L2.pdf"
    res = K.render_pdf(pages, pdf_path, theme=cover_theme, entry3=False, title="Master Functional Skills - Mock Pack Maths Level 2")
    print(f"Rendered: {res['pdf']} ({len(pages)} pages) | Overflows: {res.get('overflow', [])}")
    return pdf_path

# =============================================================================
# 2. Mock Pack English Level 2 (A4 ~86 Pages)
# =============================================================================
def build_mock_english_l2():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Mock_Pack_English_L2.pdf")
    print("="*70)

    BOOK = "English L2 6-Mock Exam Pack"
    front_cov = COV / "mock_pack_english_l2_cover_page-1.png"
    back_cov = COV / "mock_pack_english_l2_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    _me2_it = iter(MOCK_ENGLISH_L2_PHOTOS)

    def P(kw):
        p = K.PHOTO_DIR / next(_me2_it)
        if not p.exists():
            raise FileNotFoundError(f"Missing Mock English L2 photo: {p}")
        return p.resolve()

    def format_text_source(t, default_label="Contextual Article"):
        if isinstance(t, dict):
            source = t.get("source", default_label)
            headline = t.get("headline", "")
            paras = t.get("paragraphs", [])
            body = ""
            if headline:
                body += f"<p style='margin-bottom:8px; font-weight:bold; color:var(--accent); font-size:11pt;'>{headline}</p>"
            body += "".join(f"<p style='margin-bottom:8px;'>{p}</p>" for p in paras)
            return source, body
        else:
            return default_label, str(t)

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # p2: Inside Cover & Examination Matrix
    pages.append(K.inside_cover(
        "Functional Skills English &bull; Level 2",
        "Official 6-Mock Examination Pack &bull; Authentic Reading Inserts, Lined Writing Booklets &amp; Band 4 Model Responses",
        "English Level 2",
        [
            ("1", "Level 2 Reading Strategies &amp; Text Analysis Masterclass", "3"),
            ("2", "Writing Formats, Structural Architecture &amp; Register Matrix", "4"),
            ("3", "Level 2 SPaG Toolkit: Punctuation, Sentence Structures &amp; Flow", "5"),
            ("4", "Mock Score Tracker &amp; Examination Blueprint", "6"),
            ("M1&ndash;M6", "6 Complete Official-Style Exam Papers (48 pages)", "7"),
            ("WS1&ndash;WS8", "8 Advanced Reading &amp; Writing Masterclasses (8 pages)", "63"),
            ("MS", "Comprehensive Examiner Mark Schemes &amp; Band 4 Example Answers", "71"),
            ("CERT", "Grade Boundaries &amp; Level 2 English Mastery Certificate", "83"),
        ],
        footer=BOOK
    ))

    # p3: Reading Strategies
    p3_body = (
        K.page_title("Level 2 Reading Strategies &amp; Text Analysis", kicker="Paper 1 Masterclass &bull; Section A &amp; B", badge="RD")
        + K.hero_image(P("adult student reading books library research study"), "Critical reading unlocks full marks in both comparison and synthesis questions.", 50)
        + K.box_html(
            "<div style='display:grid; grid-template-columns:1fr 1fr; gap:12px; font-size:11pt;'>"
            "<div><b>Fact vs Opinion:</b> A fact can be proved with empirical data or dates. An opinion contains subjective value judgements ('superior', 'unfortunate', 'must').</div>"
            "<div><b>Implicit Meaning (Subtext):</b> Reading between the lines. Identify connotations, ironies, and subtle undertones in the author's diction.</div>"
            "<div><b>Analysing Writer's Tone:</b> Identify whether the perspective is objective, cynical, impassioned, satirical, authoritative, or empathetic.</div>"
            "<div><b>Comparative Synthesis:</b> Directly connect Text A and Text B using comparative connectives ('Conversely', 'In parallel', 'Whereas').</div>"
            "</div>",
            title="The 4 Core Reading Competencies (Pearson Criteria)"
        )
        + K.tip_pair("Always quote short, exact phrases (2–5 words) rather than copying entire long sentences.",
                     "Do not just summarise what happened. Explain HOW the language choices affect the reader.",
                     golden_title="Evidence Rule", watch_title="Examiner Trap!")
        + K.fill_notes("Personal Reading Analysis Reminders &amp; Checklist", 24)
    )
    pages.append(K.page(p3_body, header=(BOOK, "Reading Masterclass"), footer=BOOK, page_no=3))

    # p4: Writing Formats & Register
    p4_body = (
        K.page_title("Writing Architecture &amp; The 11 Core Formats", kicker="Paper 2 Masterclass &bull; Format Mastery", badge="WR")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:11pt;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:5px; text-align:left;'>Format</th><th style='padding:5px; text-align:left;'>Mandatory Structural Conventions</th><th style='padding:5px;'>Tone</th></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>1. Formal Letter</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Sender address (top right), recipient address (left), date, Dear Sir/Madam &rarr; Yours faithfully, or Dear Name &rarr; Yours sincerely.</td><td style='text-align:center;'>Formal</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>2. Workplace Report</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>To/From/Date/Subject header, numbered sections, bold subheadings, bullet points, recommendations.</td><td style='text-align:center;'>Objective</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>3. Professional Email</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Accurate Subject line, formal salutation, cohesive paragraphs, professional sign-off.</td><td style='text-align:center;'>Professional</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>4. Public Article</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Engaging headline, byline, subheadings, rhetorical hooks, balanced discussion.</td><td style='text-align:center;'>Engaging</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>5. Guidance Leaflet</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Catchy main title, subheadings, bulleted action steps, imperative verbs, contact info.</td><td style='text-align:center;'>Instructive</td></tr>"
            "<tr><td style='padding:5px;'><b>6. Spoken Speech</b></td><td style='padding:5px;'>Direct address ('Ladies and gentlemen', 'colleagues'), rhetorical questions, tri-colon, strong sign-off.</td><td style='text-align:center;'>Rhetorical</td></tr>"
            "</table>",
            title="Pearson Edexcel Format Blueprint Matrix"
        )
        + K.cartoon_tip(get_cartoon("subi tutor explaining"), "Subi",
                        "Salutation Trap! If you start with 'Dear Sir or Madam' or 'Dear Hiring Manager', you MUST sign off with 'Yours faithfully'. If you name the recipient ('Dear Mr Taylor'), you MUST sign off with 'Yours sincerely'!")
        + K.fill_notes("Target Writing Formats &amp; Vocabulary To Practice", 22)
    )
    pages.append(K.page(p4_body, header=(BOOK, "Writing Architecture"), footer=BOOK, page_no=4))

    # p5: SPaG Marking Rubric
    p5_body = (
        K.page_title("SPaG Marking Guide &amp; Band Descriptors", kicker="Spelling, Punctuation &amp; Grammar Standards", badge="SP")
        + K.hero_image(P("writing hand fountain pen signature notes document"), "Accuracy in spelling, punctuation, and syntax secures up to 42% of total writing marks.", 50)
        + K.box_html(
            "<div style='display:grid; grid-template-columns:1fr 1fr; gap:12px; font-size:11pt;'>"
            "<div><b>Band 4 (High Pass / Distinction):</b> Full range of punctuation (. , ; : &mdash; ? !) used with precision. Complex multi-clause sentences punctuated accurately. Rare spelling errors in ambitious vocabulary.</div>"
            "<div><b>Band 3 (Clear Pass):</b> Sentences consistently demarcated with full stops and capital letters. Commas used for clauses. Generally accurate spelling of common workplace terms.</div>"
            "<div><b>Band 2 (Borderline):</b> Occasional comma splices. Basic punctuation mostly correct. Some spelling errors in polysyllabic words.</div>"
            "<div><b>Band 1 (Refer / Fail):</b> Frequent sentence boundary errors (run-on sentences or fragments). Persistent spelling slips obstructing meaning.</div>"
            "</div>",
            title="Official SPaG Mark Bands"
        )
        + K.rule_box("The Three Fatal Punctuation Errors to Eliminate",
                     "<p><b>1. Comma Splices:</b> Never join two complete sentences with just a comma. Use a full stop, semicolon, or coordinating conjunction (and, but, so).<br>"
                     "<b>2. Missing Question Marks:</b> Ensure every rhetorical or direct question concludes with '?'.<br>"
                     "<b>3. Apostrophe of Omission vs Possession:</b> <i>'It's'</i> always means <i>'it is'</i>. The possessive pronoun is <i>'its'</i> (no apostrophe!).</p>")
        + K.fill_notes("Personal SPaG Checklist &amp; Error Avoidance Plan", 22)
    )
    pages.append(K.page(p5_body, header=(BOOK, "SPaG Standards"), footer=BOOK, page_no=5))

    # p6: English L2 Mock Diagnostic & Band Tracker
    p6_body = (
        K.page_title("English Level 2 Mock Diagnostic Tracker", kicker="Reading &amp; Writing Exam Readiness Progress", badge="ET")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:11.5pt; text-align:center;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:6px; text-align:left;'>Examination</th><th>Reading (/30)</th><th>Writing (/36)</th><th>Combined (/66)</th><th>% Score</th><th>Outcome</th><th>Date</th></tr>"
            + "".join(f"<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0; text-align:left;'><b>English Mock {i}</b></td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;/30</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;/36</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'><b>&nbsp;&nbsp;&nbsp;&nbsp;/66</b></td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;%</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ &nbsp; ] Secure</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</td></tr>"
                      for i in range(1, 7))
            + "</table>",
            title="Level 2 Pass Guide: Reading (~18–20/30) &amp; Writing (~22–24/36)"
        )
        + K.fill_notes("SPaG Weakness Fixes &amp; Comparative Reading Goals for Tutor Review", 28)
    )
    pages.append(K.page(p6_body, header=(BOOK, "English Tracker"), footer=BOOK, page_no=6))

    # pp7–p66: 6 Complete Official 3-Text Exam Papers (10 pages per paper = 60 pages)
    p_curr = 7
    eng_paper_start_pages = []
    for p_idx, mock in enumerate(ssc.ENGLISH_L2_MOCKS, start=1):
        eng_paper_start_pages.append(p_curr)
        m_title = mock["title"]
        kw1 = mock["kw1"]
        kw2 = mock["kw2"]
        ext_m = emp.ENGLISH_L2_READING_EXT[p_idx]
        text_a = emp.MOCK6_TEXT_A_EXT if p_idx == 6 else mock["text_a"]
        text_b = emp.MOCK6_TEXT_B_EXT if p_idx == 6 else mock["text_b"]
        text_c = emp.ENGLISH_L2_TEXT_C[p_idx]
        q1_5 = ext_m["p1"] if p_idx == 6 else mock["reading_q1_5"]
        q6_9 = ext_m["p2"]
        q10_11 = ext_m["p3"]
        w_t1 = mock["writing_t1"]
        w_t2 = mock["writing_t2"]

        def _render_rq_cards(q_list, start_num):
            cards = []
            for q_i, q in enumerate(q_list):
                clean_q = re.sub(r'^Q\d+[.:]\s*', '', q['q'])
                clean_q = re.sub(r'\s*\[\d+\s*Marks?\]\s*$', '', clean_q).strip()
                m_val = q['marks']
                m_lbl = f"{m_val} Mark" if m_val == 1 else f"{m_val} Marks"
                n_lines = min(int(q.get("lines", 2) or 2), 10)
                if "lines" in q and q["lines"] > 12 and m_val <= 4:
                    n_lines = 2 if m_val <= 2 else 3
                lines_html = "".join("<div class='aline' style='height:5.5mm; border-bottom:1px solid #cbd5e1; margin-top:1.5mm;'></div>" for _ in range(n_lines))
                cards.append(
                    f"<div style='margin-bottom:2mm; padding:2mm 3.5mm; background:#f8fafc; border-left:3.5mm solid var(--accent); border-radius:4px;'>"
                    f"<div style='font-size:10pt; line-height:1.35;'><b>Q{start_num + q_i}:</b> {clean_q} <span style='float:right; font-weight:bold; color:var(--accent);'>[{m_lbl}]</span></div>"
                    f"{lines_html}"
                    f"</div>"
                )
            return "".join(cards)

        # Page 1 of Mock: Reading Insert Text A
        src_a, body_a = format_text_source(text_a, "Contextual Source Text A")
        p1_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Reading Text A", kicker=f"Paper {p_idx}: {m_title} &bull; 3-Text Insert", badge=f"P{p_idx}.A")
            + K.hero_image(P(kw1), f"Contextual Source Text: {m_title}", 40)
            + K.box_html(
                f"<div style='font-size:10.4pt; line-height:1.48; text-align:left;'>{body_a}</div>",
                title=f"Source Text A &bull; {src_a}"
            )
        )
        pages.append(K.page(p1_b, header=(BOOK, f"Paper {p_idx} &bull; Text A"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2 of Mock: Reading Insert Text B
        src_b, body_b = format_text_source(text_b, "Comparative Source Text B")
        p2_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Reading Text B", kicker=f"Paper {p_idx}: {m_title} &bull; 3-Text Insert", badge=f"P{p_idx}.B")
            + K.hero_image(P(kw2), f"Comparative Source Text: {m_title}", 40)
            + K.box_html(
                f"<div style='font-size:10.4pt; line-height:1.48; text-align:left;'>{body_b}</div>",
                title=f"Source Text B &bull; {src_b}"
            )
        )
        pages.append(K.page(p2_b, header=(BOOK, f"Paper {p_idx} &bull; Text B"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 3 of Mock: Standalone Reading Insert Text C
        src_c, body_c = format_text_source(text_c, "Official Policy Source Text C")
        p3_txt_c = (
            K.page_title(f"Mock Paper {p_idx} &bull; Reading Text C", kicker=f"Paper {p_idx}: {m_title} &bull; Standalone Source Document", badge=f"P{p_idx}.C")
            + K.box_html(
                f"<div style='background:#f8fafc; padding:3.5mm; border:1.5px solid var(--soft); border-radius:6px; font-size:10.6pt; line-height:1.5; text-align:left;'>{body_c}</div>",
                title=f"Source Text C &bull; {src_c}"
            )
            + K.tip_pair(
                "Cross-reference Text C policy rules with claims in Text A and Text B for top marks in Q9 and Q11.",
                "Pay attention to official headers, numbered clauses, and mandatory words such as 'must' or 'prohibited'.",
                golden_title="3-Text Synthesis Strategy", watch_title="Official Register Clue"
            )
        )
        pages.append(K.page(p3_txt_c, header=(BOOK, f"Paper {p_idx} &bull; Text C"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 4 of Mock: Reading Questions (Q1 to Q5 = 10 Marks)
        p4_rq1 = (
            K.page_title(f"Mock Paper {p_idx} &bull; Reading Questions (Q1&ndash;Q5)", kicker=f"Paper {p_idx}: Reading Section A &bull; Retrieval &amp; Language Analysis", badge=f"P{p_idx}.R1")
            + _render_rq_cards(q1_5, 1)
            + K.fill_notes("Your Notes &amp; Text A/B Key Quotes", 16)
        )
        pages.append(K.page(p4_rq1, header=(BOOK, f"Paper {p_idx} &bull; Reading Q1-5"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 5 of Mock: Reading Questions (Q6 to Q9 = 10 Marks)
        p5_rq2 = (
            K.page_title(f"Mock Paper {p_idx} &bull; Reading Questions (Q6&ndash;Q9)", kicker=f"Paper {p_idx}: Reading Section B &bull; Text C &amp; Language Craft", badge=f"P{p_idx}.R2")
            + _render_rq_cards(q6_9, 6)
            + K.fill_notes("Your Notes &amp; Cross-Text Links", 22)
        )
        pages.append(K.page(p5_rq2, header=(BOOK, f"Paper {p_idx} &bull; Reading Q6-9"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 6 of Mock: Reading Questions (Q10 6m Comparison + Q11 4m Synthesis = 10 Marks)
        p6_rq3 = (
            K.page_title(f"Mock Paper {p_idx} &bull; Reading Questions (Q10&ndash;Q11)", kicker=f"Paper {p_idx}: Extended Comparison (6m) &amp; 3-Text Synthesis (4m)", badge=f"P{p_idx}.R3")
            + _render_rq_cards(q10_11, 10)
            + K.box_html(
                f"<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:10.5pt;'>"
                f"<span>Reading Total Marks: ______ / 30</span>"
                f"<span>Recommended Time: 60 mins &bull; Time Used: ______ mins</span>"
                f"</div>",
                title="Reading Paper Candidate Sign-Off"
            )
        )
        pages.append(K.page(p6_rq3, header=(BOOK, f"Paper {p_idx} &bull; Reading Q10-11"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 5 of Mock: Writing Task 1
        p5_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Writing Task 1", kicker=f"Paper 2: Writing &bull; {w_t1['type']}", badge=f"P{p_idx}.W1")
            + K.box_html(
                f"<div style='font-size:11pt; line-height:1.45;'>"
                f"<p style='margin:0 0 6px 0;'><b>Format:</b> {w_t1['type']} &emsp;|&emsp; <b>Target Marks:</b> {w_t1['marks']} Marks &emsp;|&emsp; <b>Paper Time:</b> 60 mins total</p>"
                f"<p style='margin:0 0 6px 0;'><b>Context Brief:</b> {w_t1['scenario']}</p>"
                f"<p style='margin:0;'><b>Task Prompt:</b> {w_t1['task']}</p>"
                f"</div>",
                title=f"Task 1 Assessment Brief &bull; [{w_t1['marks']} Marks]"
            )
            + K.checklist_box(f"Mandatory Format &amp; Content Checklist &bull; {w_t1['type']}",
                             [f"Audience: Match formal register to {w_t1['type']}",
                              "Format: Use correct layout, salutation, subheadings or bullet points",
                              "Content: Address all prompt bullet points with developed detail",
                              "SPaG: Maintain accurate punctuation, complex sentences and spelling"])
            + K.fill_notes(f"Candidate Writing Booklet &bull; Task 1 (Page 1 of 2)", 38)
        )
        pages.append(K.page(p5_b, header=(BOOK, f"Paper {p_idx} &bull; Task 1"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 6 of Mock: Writing Task 1 Continuation
        p6_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Writing Task 1 (Continuation)", kicker=f"Paper 2: Writing &bull; {w_t1['type']}", badge=f"P{p_idx}.W1")
            + K.fill_notes("Candidate Writing Booklet &bull; Task 1 (Page 2 of 2)", 150)
            + K.box_html(
                f"<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:11pt;'>"
                f"<span>Task 1 Marks: Form &amp; Content: ____/12 &emsp; SPaG: ____/9</span>"
                f"<span>Total: ____ / {w_t1['marks']}</span>"
                f"</div>",
                title="Task 1 Examiner Assessment"
            )
        )
        pages.append(K.page(p6_b, header=(BOOK, f"Paper {p_idx} &bull; Task 1 End"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 7 of Mock: Writing Task 2
        p7_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Writing Task 2", kicker=f"Paper 2: Writing &bull; {w_t2['type']}", badge=f"P{p_idx}.W2")
            + K.box_html(
                f"<div style='font-size:11pt; line-height:1.45;'>"
                f"<p style='margin:0 0 6px 0;'><b>Format:</b> {w_t2['type']} &emsp;|&emsp; <b>Target Marks:</b> {w_t2['marks']} Marks &emsp;|&emsp; <b>Length:</b> 200&ndash;250 words</p>"
                f"<p style='margin:0 0 6px 0;'><b>Context Brief:</b> {w_t2['scenario']}</p>"
                f"<p style='margin:0;'><b>Task Prompt:</b> {w_t2['task']}</p>"
                f"</div>",
                title=f"Task 2 Assessment Brief &bull; [{w_t2['marks']} Marks]"
            )
            + K.checklist_box(f"Mandatory Format &amp; Rhetorical Checklist &bull; {w_t2['type']}",
                             [f"Audience: Match register to {w_t2['type']}",
                              "Format: Clear headings, subheadings, bullet points, or rhetorical opening",
                              "Persuasion: Deploy AFOREST devices (facts, emotive words, tri-colon)",
                              "SPaG: Accurate sentence boundaries and zero comma splices"])
            + K.fill_notes(f"Candidate Writing Booklet &bull; Task 2 (Page 1 of 2)", 38)
        )
        pages.append(K.page(p7_b, header=(BOOK, f"Paper {p_idx} &bull; Task 2"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 8 of Mock: Writing Task 2 Continuation & Summary
        p8_b = (
            K.page_title(f"Mock Paper {p_idx} &bull; Writing Task 2 (Continuation)", kicker=f"Paper 2: Writing &bull; {w_t2['type']}", badge=f"P{p_idx}.W2")
            + K.fill_notes("Candidate Writing Booklet &bull; Task 2 (Page 2 of 2)", 140)
            + K.box_html(
                f"<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:11pt;'>"
                f"<span>Task 2 Marks: Form &amp; Content: ____/9 &emsp; SPaG: ____/6</span>"
                f"<span>Total: ____ / {w_t2['marks']}</span>"
                f"<span>Writing Total: ____ / 36</span>"
                f"</div>",
                title="Writing Paper Summary &amp; Examiner Sign-Off"
            )
        )
        pages.append(K.page(p8_b, header=(BOOK, f"Paper {p_idx} &bull; Summary"), footer=BOOK, page_no=p_curr))
        p_curr += 1


    # pp55–p62: Masterclass: The 11 Core Writing Formats & Band 4 Archetypes (8 pages)
    writing_formats_data = [
        ("Writing Layout Template 1 &bull; Formal Letters (Complaint &amp; Application)", "WF1",
         "Mastering formal sender/recipient headers, date, salutation, tone, and complimentary close.",
         "writing document contract legal notes fountain pen",
         "<b>Structural Anatomy:</b> Sender address top right; recipient address top left; date beneath; formal salutation (<code>Dear Sir/Madam</code> paired with <code>Yours faithfully</code>; named recipient <code>Dear Ms Jenkins</code> paired with <code>Yours sincerely</code>).<br><br>"
         "<b>Band 4 Content Strategy:</b> (1) Opening state the precise purpose of writing. (2) Provide factual background chronology. (3) State the impact on the client/applicant. (4) Conclude with a definitive call to action and deadline.",
         "Format 1 Band 4 Checklist &amp; Layout Model",
         "<b>Checklist:</b> [ ] Formal addresses aligned &bull; [ ] Formal salutation &amp; matching sign-off &bull; [ ] Zero informal contractions &bull; [ ] Precise chronology &bull; [ ] Remedial deadline.<br><br>"
         "<b>Model Opening:</b> <i>'I am writing to formally register my dissatisfaction with the emergency heating repairs conducted at our residential facility on 12 October 2026...'</i>"),

        ("Writing Layout Template 2 &bull; Formal Workplace Recommendation Reports", "WF2",
         "Executive document design: structured headers, findings, data tables, and risk mitigations.",
         "corporate business report analysis charts desk",
         "<b>Structural Anatomy:</b> Standard memo/report header (To, From, Date, Subject); numbered sections (1. Executive Summary, 2. Current Operational Bottlenecks, 3. Options Appraisal, 4. Risk Mitigation Matrix, 5. Definitive Recommendations).<br><br>"
         "<b>Band 4 Tone Strategy:</b> Maintain third-person objective register (<i>'The data indicates...'</i> rather than <i>'I think...'</i>). Use passive voice strategically to emphasise findings.",
         "Format 2 Band 4 Checklist &amp; Layout Model",
         "<b>Checklist:</b> [ ] Formal 4-part memo header &bull; [ ] Numbered subheadings &bull; [ ] Bulleted data points &bull; [ ] Balanced risk analysis &bull; [ ] Specific costed recommendations.<br><br>"
         "<b>Model Section:</b> <i>'3.2 Options Appraisal: Transitioning to cloud-hosted telematics incurs a one-off setup cost of &pound;12,400 but eliminates annual server licensing fees of &pound;6,200...'</i>"),

        ("Writing Layout Template 3 &bull; Business Proposals &amp; Funding Bids", "WF3",
         "Persuasive commercial proposals: community need, cost-benefit analysis, and deliverable milestones.",
         "business handshake deal partnership contract desk",
         "<b>Structural Anatomy:</b> Clear project title, organisational background, statement of demonstrated need, project deliverables with timeline milestones, budget breakdown table, and legacy sustainability plan.<br><br>"
         "<b>Band 4 Persuasive Strategy:</b> Weave real community impact with clear budget figures. Highlight legal compliance (e.g. Equality Act, Health &amp; Safety).",
         "Format 3 Band 4 Checklist &amp; Layout Model",
         "<b>Checklist:</b> [ ] Compelling proposal title &bull; [ ] Demonstrated need with census/local data &bull; [ ] Phased delivery milestones &bull; [ ] Itemised budget table &bull; [ ] Volunteer legacy.<br><br>"
         "<b>Model Extract:</b> <i>'This capital grant will directly unlock 350 weekly youth mentoring hours across three high-deprivation wards, yielding a projected 24% reduction in local antisocial incidents...'</i>"),

        ("Writing Layout Template 4 &bull; Public Newspaper &amp; Magazine Articles", "WF4",
         "Engaging journalistic writing: headline, byline, hook, balanced perspectives, and call to action.",
         "newspaper printing press journalism article layout",
         "<b>Structural Anatomy:</b> Snappy, memorable headline (using alliteration, rhyme, or pun); author byline; dramatic narrative hook in paragraph 1; balanced debate presenting opposing viewpoints; concluding synthesis and inspiring forward look.<br><br>"
         "<b>Band 4 Rhetorical Strategy:</b> Use sensory imagery, tri-colon listings, rhetorical questions, and varied sentence lengths to maintain vibrant reader interest.",
         "Format 4 Band 4 Checklist &amp; Layout Model",
         "<b>Checklist:</b> [ ] Creative headline &bull; [ ] Journalistic byline &bull; [ ] Vivid opening hook &bull; [ ] Balanced stakeholder quotes &bull; [ ] Concluding call to action.<br><br>"
         "<b>Model Hook:</b> <i>'Step onto our high street on any rain-soaked Monday, and you will witness a quiet revolution taking place behind the Victorian shopfronts...'</i>"),

        ("Writing Layout Template 5 &bull; Persuasive Public Speeches", "WF5",
         "Oral rhetoric: direct audience address, emphatic repetition, pathos, and powerful call to action.",
         "podium microphone speech conference public speaking",
         "<b>Structural Anatomy:</b> Welcoming audience acknowledgment (<i>'Good evening councillors and fellow residents...'</i>); personal stake/connection; statement of the crisis; triadic arguments; rebuttal of naysayers; soaring final appeal.<br><br>"
         "<b>Band 4 Spoken Register Strategy:</b> Written for the ear, not the eye! Use short punchy sentences for emotional weight, pauses (indicated by dashes), and anaphora (repeated opening phrases).",
         "Format 5 Band 4 Checklist &amp; Layout Model",
         "<b>Checklist:</b> [ ] Explicit audience address &bull; [ ] Anaphora &amp; rhetorical repetition &bull; [ ] Triadic list &bull; [ ] Emotive personal appeal &bull; [ ] Definite rousing call to action.<br><br>"
         "<b>Model Crescendo:</b> <i>'We have spoken. We have petitioned. We have waited. The time for empty council platitudes has ended; the time for decisive funding is NOW.'</i>"),

        ("Writing Layout Template 6 &bull; Informative Guidance Leaflets &amp; Brochures", "WF6",
         "Public information layout: catchy subheadings, bulleted guidance, FAQ boxes, and contact directory.",
         "brochure leaflet graphic design typography print",
         "<b>Structural Anatomy:</b> Title banner with clear purpose; introductory paragraph outlining who the leaflet is for; categorised advice subsections with imperative action verbs; bullet points for rapid scanning; emergency contacts box.<br><br>"
         "<b>Band 4 Clarity Strategy:</b> Direct address using second person (<i>'You should...'</i>); clear conditional rules (<i>'If you experience X, immediately contact Y'</i>); plain English without confusing jargon.",
         "Format 6 Band 4 Checklist &amp; Layout Model",
         "<b>Checklist:</b> [ ] Distinct leaflet banner &bull; [ ] Short scannable paragraphs &bull; [ ] Bulleted action steps &bull; [ ] Highlighted safety warnings &bull; [ ] Helpdesk contact details.<br><br>"
         "<b>Model Advice Box:</b> <i>'What to do in an electrical outage: (1) Unplug sensitive medical equipment. (2) Keep refrigerator doors closed. (3) Report the outage to 105 immediately.'</i>"),

        ("Writing Layout Template 7 &bull; Critical Reviews &amp; Evaluations", "WF7",
         "Evaluative writing: rating criteria, balanced strengths and weaknesses, and target audience verdict.",
         "laptop review stars rating consumer test technology",
         "<b>Structural Anatomy:</b> Item/service title and star rating; context of the review; criteria-by-criteria evaluation (e.g. Value for Money, Reliability, Usability, Customer Service); balanced drawbacks; definitive final verdict.<br><br>"
         "<b>Band 4 Evaluative Strategy:</b> Sophisticated evaluative adjectives (<i>'exemplary', 'cumbersome', 'substandard', 'unrivalled'</i>); balanced comparison against market competitors.",
         "Format 7 Band 4 Checklist &amp; Layout Model",
         "<b>Checklist:</b> [ ] Star rating or score badge &bull; [ ] Multi-criteria evaluation &bull; [ ] Specific comparative evidence &bull; [ ] Balanced pros &amp; cons &bull; [ ] Clear target audience recommendation.<br><br>"
         "<b>Model Verdict:</b> <i>'While the software dashboard suffers from an initial steep learning curve, its automated invoicing tools make it an indispensable investment for expanding SMEs.'</i>"),

        ("Writing Layout Templates 8&ndash;11 &bull; Workplace Emails, Memos, Blogs &amp; Press Releases", "WF8",
         "Agile digital communications: subject syntax, netiquette, SEO web copy, and news release structure.",
         "office computer keyboard typing corporate communication",
         "<b>Formats 8 &amp; 9: Workplace Emails &amp; Internal Memos:</b> Clear prefix tag <code>[ACTION]</code>, professional salutation, 3-tier body (Context &rarr; Detail &rarr; Required Action), polite professional sign-off.<br><br>"
         "<b>Formats 10 &amp; 11: Web Blogs &amp; Press Releases:</b> Blogs require engaging conversational hooks and reader comments prompts. Press Releases mandate <code>FOR IMMEDIATE RELEASE</code>, embargo date, boilerplate 'Notes to Editors', and media contact.",
         "Formats 8-11 Band 4 Checklist &amp; Core Standards",
         "<b>Checklist:</b> [ ] Email: Clear subject with deadline &bull; [ ] Memo: Standard 4 headers &bull; [ ] Blog: Conversational register &bull; [ ] Press Release: <code>FOR IMMEDIATE RELEASE</code> and media contact details.<br><br>"
         "<b>Model Press Header:</b> <i>'FOR IMMEDIATE RELEASE &bull; 14 October 2026 &bull; Regional Skills Hub Launches &pound;2m Green Apprenticeship Initiative. Media Contact: press@skillshub.org.uk'</i>")
    ]

    wf_start_page = p_curr
    for wf_title, badge, lead, photo_kw, theory_html, box_title, box_html in writing_formats_data:
        wf_body = (
            K.page_title(wf_title, kicker="Pearson Edexcel Level 2 Writing Formats Masterclass", badge=badge)
            + K.hero_image(P(photo_kw), lead, 48)
            + K.box_html(f"<div style='font-size:10.5pt; line-height:1.45;'>{theory_html}</div>", title="Format Structural Architecture &amp; Examiner Criteria")
            + K.box_html(f"<div style='font-size:10.5pt; line-height:1.45;'>{box_html}</div>", title=box_title)
            + K.fill_notes("Personal Writing Anchors &amp; Sentence Starters", 22)
        )
        pages.append(K.page(wf_body, header=(BOOK, f"{badge} &bull; Writing Format"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # pp47–p54: 8 Advanced Reading & Writing Masterclasses (8 pages)
    masterclasses = [
        ("Formal Letters &amp; Reports: Governance &amp; Executive Register", "ws1",
         "Mastering formal conventions, professional layout, and executive decision-making tone.",
         "business executive meeting board room presentation",
         "<b>Structural Anatomy:</b> A formal report requires a numbered structure: 1. Executive Summary, 2. Findings, 3. Risk Check, 4. Recommendations.<br>"
         "<b>Register Rule:</b> Write objectively: <i>'An inspection was carried out'</i> rather than <i>'I checked'</i>.<br>"
         "<b>Source Extract to Rewrite:</b> <i>(1) We checked the vans and sorted the leaks out. (2) Lots of drivers think the rota isn't fair. (3) I think we should fix this fast.</i>",
         "Mastery Drill: Rewrite all three informal sentences above into formal report statements using calm passive phrasing."),
        ("Persuasive Articles &amp; Editorials: Rhetorical Architecture", "ws2",
         "Deploying AFOREST rhetorical devices to captivate and convince diverse audiences.",
         "journalism newspaper press writer article",
         "<b>The AFOREST Matrix:</b> Alliteration, Facts/Figures, Opinion, Rhetorical questions, Emotive language, Statistics, Tri-colon (Rule of three).<br>"
         "<b>Structural Hook:</b> Open with an evocative scene or provocative rhetorical question to draw readers immediately into the debate.<br>"
         "<b>Balanced Argumentation:</b> Acknowledge counter-arguments respectfully before dismantling them with verifiable evidence.",
         "Mastery Drill: Draft a 120-word persuasive opening paragraph for a local newspaper arguing for investment in community evening courses."),
        ("Professional Emails &amp; Memos: Clarity &amp; Workplace Etiquette", "ws3",
         "Delivering concise, actionable workplace communications without ambiguity.",
         "office worker typing laptop email desk",
         "<b>Subject Line Precision:</b> Subject lines must state the exact action required and deadline: <code>ACTION REQUIRED: Q3 Staff Rota Approval by Friday 17:00</code>.<br>"
         "<b>The Three-Paragraph Rule:</b> (1) Reason for writing and context. (2) Detailed data, requests, or bulleted requirements. (3) Action timeline and polite sign-off.<br>"
         "<b>Salutations:</b> Always tailor to professional hierarchy.",
         "Mastery Drill: Draft a 100-word formal workplace memo notifying team members of mandatory health and safety software training."),
        ("Guidance Leaflets &amp; Public Information Handouts", "ws4",
         "Designing readable, accessible informational guides with clear visual signposts.",
         "graphic designer brochure layout printing",
         "<b>Design Architecture:</b> Guidance leaflets require high visual scannability: bold headings, succinct bulleted instructions, callout tip boxes, and numbered procedural steps.<br>"
         "<b>Imperative Language:</b> Use direct command verbs to instruct the public: <i>'Wash hands thoroughly'</i>, <i>'Submit registration before October 15'</i>.<br>"
         "<b>Accessibility:</b> Avoid dense walls of text; keep sentences under 20 words.",
         "Mastery Drill: Create a 4-point bulleted guidance section advising workers on safe desk ergonomics and screen break intervals."),
        ("Spoken Speeches &amp; Presentations: Voice, Cadence &amp; Impact", "ws5",
         "Crafting rhythmic spoken texts that resonate with live audiences.",
         "speaker speech podium conference presentation audience",
         "<b>Spoken Register:</b> A speech is written for the ear, not the eye. Use short punchy sentences, rhythmic cadence, and purposeful repetition (anaphora).<br>"
         "<b>Stage Directions:</b> Indicate pauses, vocal emphasis, and audience acknowledgment.<br>"
         "<b>Call to Action:</b> End with an inspiring, memorable pledge that leaves the room motivated to act.",
         "Mastery Drill: Write a 100-word concluding speech address to apprentices celebrating their qualification milestone."),
        ("Critical Reading: Detecting Bias, Tone &amp; Implicit Meaning", "ws6",
         "Uncovering hidden agendas, rhetorical slants, and subtext in source texts.",
         "adult student library books reading magnifying glass",
         "<b>Detecting Bias:</b> Look for what is omitted alongside loaded adjectives and one-sided figures.<br>"
         "<b>Source Extract (Promotional Flyer):</b> <i>&lsquo;Join Apex Fitness today! A massive 95% of sampled weekend members rated us five stars—unlike overpriced rival gyms still trapped in the Dark Ages with broken treadmills!&rsquo;</i><br>"
         "<b>Question Focus:</b> Notice missing sample size and emotional attack on rivals.",
         "Mastery Drill: Identify two specific signs of commercial bias in the Apex Fitness extract above and explain how each tries to sway readers."),
        ("Comparative Synthesis: Seamlessly Integrating Two Source Texts", "ws7",
         "Structuring high-scoring comparative paragraphs across Text A and Text B.",
         "collaborative team working office desk documents",
         "<b>The Comparative Formula:</b> Point &rarr; Quote Text A &rarr; Linker (<i>'In contrast'</i>) &rarr; Quote Text B.<br>"
         "<b>Extract A:</b> <i>&lsquo;Cutting out 90-minute daily commutes saved staff 32% more rest and reduced sick leave.&rsquo;</i><br>"
         "<b>Extract B:</b> <i>&lsquo;64% of permanent home workers report chronic isolation and lost desk-side mentoring.&rsquo;</i>",
         "Mastery Drill: Write a comparative paragraph contrasting Extract A and Extract B using two short integrated quotes and a contrast connective."),
        ("Structural Architecture: Paragraph Cohesion &amp; Discourse Markers", "ws8",
         "Connecting complex ideas smoothly across multi-page written assignments.",
         "architect blueprint drafting pen planning",
         "<b>Discourse Markers:</b> Connect ideas smoothly using transitions (<i>'Furthermore', 'However', 'Consequently', 'In summary'</i>).<br>"
         "<b>Source Notes to Join:</b> <i>(1) Rooftop solar panels cut daytime electricity costs by 40%. (2) Battery storage was omitted from Phase 1. (3) Evening peak tariffs remain expensive during winter.</i><br>"
         "<b>Sentence Variety:</b> Blend crisp topic sentences with balanced linked points.",
         "Mastery Drill: Join all three source notes above into one fluent, cohesive paragraph using at least three clear discourse markers.")
    ]

    mc_start_page = p_curr
    for ws_title, badge, lead, photo_kw, theory_html, drill_title in masterclasses:
        ws_body = (
            K.page_title(ws_title, kicker="Advanced English Level 2 Masterclass", badge=badge.upper())
            + K.hero_image(P(photo_kw), lead, 48)
            + K.box_html(f"<div style='font-size:10.5pt; line-height:1.45;'>{theory_html}</div>", title="Core Technique &amp; Linguistic Architecture")
            + K.box_html(f"<div style='font-size:11pt; font-weight:bold; color:var(--accent);'>{drill_title}</div>", title="Hands-On Masterclass Drill")
            + K.fill_notes("Your Working Lines &bull; Masterclass Response", 55)
        )
        pages.append(K.page(ws_body, header=(BOOK, "Masterclass"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Back matter reference section (via K.ref_pages)
    ref_start_page = p_curr
    ref_blocks = []
    for m_idx in range(1, 7):
        for title_str, sol_html in emp.ENGLISH_L2_READING_EXT[m_idx]["sols"]:
            ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=750))
        for title_str, sol_html in ssr.ENGLISH_L2_MOCK_SOLUTIONS[m_idx][1:]:
            ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=750))

    append_split_glossary_and_index(
        ref_blocks,
        ssr.ENGLISH_L2_GLOSSARY, "Linguistic &amp; Literary Glossary of Terms",
        ssr.ENGLISH_L2_INDEX, "Curriculum &amp; Examination Index"
    )

    ref_page_list = K.ref_pages("Mark Schemes &amp; Example Answers", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Reading Solutions &amp; Full Band 4 Writing Models",
                                cols=2, theme=cover_theme, notes_title="Candidate Error Analysis &amp; SPaG Checklist")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Grade Boundaries & Scaling (1 page)
    gb_start_page = p_curr
    gb_body = (
        K.page_title("Official Grade Boundaries &amp; Scaling", kicker="Pearson Edexcel Standards", badge="GB")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:11.5pt; text-align:center;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:8px; text-align:left;'>Examination Series</th><th>Reading (/30)</th><th>Writing (/36)</th><th>Pass Boundary (/66)</th><th>Pass %</th></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Standard Series 1</td><td>19</td><td>23</td><td><b>42</b></td><td>63.6%</td></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Standard Series 2</td><td>19</td><td>24</td><td><b>43</b></td><td>65.2%</td></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Higher Difficulty Series 3</td><td>18</td><td>22</td><td><b>40</b></td><td>60.6%</td></tr>"
            "<tr><td style='padding:8px; border-bottom:1px solid #e2e8f0; text-align:left;'>Target High Score</td><td>24</td><td>29</td><td><b>53</b></td><td>80.3%</td></tr>"
            "</table>",
            title="Pearson Edexcel Functional Skills English Level 2 Scaling"
        )
        + K.cartoon_tip(get_cartoon("subi tutor writing notes"), "Subi",
                        "Target at least 21/30 in Reading and 24/36 in Writing. This safely clears the pass threshold with a strong margin across both papers!")
        + K.fill_notes("Personal English Revision Strategy &amp; Final Mock Target", 45)
    )
    pages.append(K.page(gb_body, header=(BOOK, "Grade Boundaries"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Candidate Timing & Mark Allocation Blueprint (1 page)
    timing_start_page = p_curr
    timing_body = (
        K.page_title("Level 2 Exam Timing &amp; Mark Allocation Strategy", kicker="Executive Examination Blueprint", badge="TIME")
        + K.hero_image(P("clock wristwatch business meeting time management"), "Strategic time budgeting and mark-to-minute calibration.", 32)
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:10.3pt; line-height:1.45;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:6px; text-align:left;'>Examination Section</th><th style='padding:6px; text-align:left;'>Marks Available</th><th style='padding:6px; text-align:left;'>Recommended Time</th><th style='padding:6px; text-align:left;'>Pacing &amp; Strategy Rule</th></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Reading &bull; 3-Text Active Read</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>&mdash;</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>15 minutes</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Read Text A, Text B, and Text C actively and underline key evidence.</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Reading &bull; Q1&ndash;Q11 Analysis</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>30 marks (60m total)</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>45 minutes</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Spend 25m on Q1&ndash;Q9 (20m) and 20m on Q10 Comparison (6m) + Q11 Synthesis (4m).</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Writing &bull; Task 1 (Formal Report/Letter)</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>21 marks</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>33 minutes</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Spend 5m planning, 23m drafting, 5m proofreading format &amp; SPaG.</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Writing &bull; Task 2 (Public Article/Speech)</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>15 marks (60m total)</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>22 minutes</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Spend 3m planning, 15m drafting, 4m proofreading sentence boundaries.</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'><b>Final Proofreading &amp; Audit</b></td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>&mdash;</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>5 minutes (Wr.)</td><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>Verify punctuation, homophones, apostrophes, and comparative links.</td></tr>"
            "</table>",
            title="Pearson Edexcel Level 2 Time Management Blueprint (60m Reading + 60m Writing = 120 Mins Total)"
        )
        + K.rule_box("Exam Hall Golden Pacing Principles",
                     "<p style='margin:0;'>1. Never leave early! Spend remaining minutes reviewing Task 1 and Task 2 for missing punctuation.<br>2. Aim for 250&ndash;300 words on Task 1 and 200&ndash;250 words on Task 2.<br>3. Always weave direct quotations smoothly into your comparative reading answers.</p>")
    )
    pages.append(K.page(timing_body, header=(BOOK, "Timing Blueprint"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Candidate English Mastery Declaration (1 page)
    cert_start_page = p_curr
    cert_body = (
        K.page_title("Level 2 Literacy &amp; Exam Sign-Off", kicker="Official Literacy Mastery Endorsement", badge="PASS")
        + K.hero_image(P("adult student graduation diploma celebration success"), "Command of reading analysis and executive writing unlocks career advancement.", 50)
        + K.box_html(
            "<div style='text-align:center; padding:10px; font-size:11.5pt; line-height:1.5;'>"
            "<p style='margin:0 0 4px 0;'>Awarded to Candidate</p>"
            "<p style='font-size:16pt; font-weight:bold; border-bottom:2px solid var(--accent); display:inline-block; min-width:300px; padding-bottom:3px; margin:4px 0;'>&nbsp;</p>"
            "<p style='margin:4px 0;'>for completing all six comparative Reading Papers and twelve extended Writing compositions across the Functional Skills English Level 2 assessment portfolio.</p>"
            "<table style='width:100%; margin-top:12px; font-size:10.5pt; border-collapse:collapse;'>"
            "<tr><td style='text-align:left;'><b>English Lead Tutor:</b> Subi</td><td style='text-align:right;'><b>Portfolio Sign-Off Date:</b> _______________</td></tr>"
            "<tr><td style='text-align:left;'><b>Reading Avg /30 &amp; Writing Avg /36:</b> ______ / ______</td><td style='text-align:right;'><b>Approved Centre:</b> Master Functional Skills</td></tr>"
            "</table>"
            "</div>",
            title="Master Functional Skills &bull; English Level 2 Portfolio Endorsement"
        )
        + K.fill_notes("Pre-Exam Reading Synthesis &amp; Proofreading Action Checklist", 18)
    )
    pages.append(K.page(cert_body, header=(BOOK, "Portfolio Sign-Off"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Duplex even-page balance check before back cover
    if (len(pages) + 1) % 2 != 0:
        p_ibc_body = (
            K.page_title("Examination Day Protocol &amp; Proofreading Checklist", kicker="Final Revision &bull; Exam Hall Protocol", badge="EXAM")
            + K.box_html(
                "<p>Ensure you are fully prepared before sitting your Pearson Edexcel Functional Skills English Level 2 examination:</p>"
                + K.bullets([
                    "<b>Paper 1 Reading (60 mins, 30 marks):</b> Skim Text A, Text B, and Text C first, underline key evidence phrases, and weave short quotes into comparative answers (Q10&ndash;Q11).",
                    "<b>Paper 2 Writing (60 mins, 36 marks):</b> Plan audience, purpose, and format conventions (letters, reports, emails, articles, speeches) before drafting.",
                    "<b>Composition &amp; Effect (58%):</b> Address every bullet point in the prompt using paragraph cohesion, discourse markers, and appropriate register.",
                    "<b>SPaG Accuracy (42%):</b> Reserve the final 8&ndash;10 minutes strictly for checking full stops, commas, apostrophes, and homophones.",
                    "<b>Word Count Target:</b> Aim for 250&ndash;300 words on Task 1 and 200&ndash;250 words on Task 2 with clear paragraph breaks."
                ]),
                title="Pearson Edexcel Functional Skills English Level 2 Protocol"
            )
            + K.tip_pair("Always match your letter sign-off to your salutation: Dear Sir/Madam &rarr; Yours faithfully; Dear Name &rarr; Yours sincerely.",
                         "Never leave comma splices unfixed! Join complete sentences with a full stop, semicolon, or connective.",
                         golden_title="Format Rule", watch_title="SPaG Trap")
            + K.fill_notes("Personal Exam Routine &amp; Final Target Notes", 20)
        )
        pages.append(K.page(p_ibc_body, header=(BOOK, "Exam Day Protocol"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # Populate Page 2 with Complete 2-Column Table of Contents
    eng_mock_rows = [
        (f"Mock {i+1}", f"Paper {i+1}: {m['title']} (3-Text Reading &amp; Writing)", str(eng_paper_start_pages[i]))
        for i, m in enumerate(ssc.ENGLISH_L2_MOCKS)
    ]
    wf_rows = [
        (badge, wf_t.split("&bull;")[-1].strip(), str(wf_start_page + i))
        for i, (wf_t, badge, *_) in enumerate(writing_formats_data)
    ]
    mc_rows = [
        (badge.upper(), ws_t.strip(), str(mc_start_page + i))
        for i, (ws_t, badge, *_) in enumerate(masterclasses)
    ]
    pages[1] = specialist_toc_page(
        "Functional Skills English &bull; Level 2",
        "Official Mock Examination Pack &bull; Authentic Reading Inserts, Writing Booklets, Writing Layout Templates &amp; Band 4 Example Answers",
        "English L2",
        [
            ("Front Matter &amp; Examination Blueprint", [
                ("FM.1", "Level 2 Reading Strategies &amp; Text Analysis", "3"),
                ("FM.2", "Writing Architecture &amp; The 11 Core Formats", "4"),
                ("FM.3", "Level 2 SPaG Toolkit: Punctuation &amp; Syntax", "5"),
                ("FM.4", "Mock Score Tracker", "6"),
            ]),
            ("Complete Official-Style Mock Examinations (10 Pages Each)", eng_mock_rows),
            ("Writing Layout Templates Masterclass", wf_rows[:4]),
        ],
        [
            ("Writing Layout Templates (Continued)", wf_rows[4:]),
            ("Advanced Reading &amp; Writing Masterclasses", mc_rows),
            ("Reference Directory: Mark Schemes &amp; Example Answers", [
                ("REF.1", "Reading Mark Schemes &amp; Full Band 4 Writing Models", str(ref_start_page)),
                ("REF.2", "Linguistic Glossary &amp; Examination Index", str(ref_start_page + max(1, len(ref_page_list) - 2))),
                ("GB", "Official Grade Boundaries &amp; Scaling", str(gb_start_page)),
                ("TIME", "Exam Timing &amp; Mark Allocation Strategy", str(timing_start_page)),
                ("CERT", "Examination Readiness Verification Certificate", str(cert_start_page)),
            ]),
        ],
        footer=BOOK,
        cols=2,
    )

    # Keep duplex even page count before back cover
    if (len(pages) + 1) % 2 != 0:
        pages.append(K.page(
            K.page_title("Additional Planning &amp; Revision Notes", kicker="Learner Study Space", badge="NT")
            + K.fill_lines("Extra Essay Plans, Vocabulary &amp; Tutor Targets", gap_mm=8.5, min_mm=210),
            header=(BOOK, "Notes"), footer=BOOK, page_no=p_curr
        ))
    pages.append(K.back_cover(back_cov))
    pdf_path = DOWNLOADS / "MasterFunctionalSkills_Mock_Pack_English_L2.pdf"
    print(f"Total Pages Assembled: {len(pages)}")
    res = K.render_pdf(pages, pdf_path, theme=cover_theme, entry3=False, title="Master Functional Skills - Mock Pack English Level 2")
    print(f"Rendered: {res['pdf']} ({len(pages)} pages) | Overflows: {res.get('overflow', [])}")
    return pdf_path

# =============================================================================
# 3. Digital Skills Handbook (A4 ~88 Pages)
# =============================================================================
def build_digital_skills_handbook():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_Digital_Skills_Handbook.pdf (88 Pages)")
    print("="*70)

    BOOK = "Digital Skills Core Handbook"
    front_cov = COV / "digital_skills_cover_page-1.png"
    back_cov = COV / "digital_skills_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    used_photos = set()

    DIGITAL_PHOTOS_MAP = {
        "hardware_os": ("digital_thematic/d1_hardware_workspace.jpg", "Modern workplace computing: Windows desktop navigation, taskbar, File Explorer, and accessibility tools.", 46, "center center"),
        "blueprint": ("digital_thematic/d2_blueprint_edsq.jpg", "Digital Skills qualifications prepare adult learners for accredited workplace competence.", 55, "center center"),
        # Units 1 to 10 (all 27 verified thematic photos restored; UI screenshots embedded cleanly on Practice/Lab/Ref pages)
        "u1": ("digital_thematic/d3_u1_file_hierarchy.jpg", "Skill Area 1: Structured folder hierarchies, file naming conventions, and cloud storage in File Explorer.", 36, "center center"),
        "u2": ("digital_thematic/d4_u2_search_verification.jpg", "Skill Area 1: Advanced search operators (quotes, site:.gov.uk), source evaluation, and fact-checking.", 36, "center center"),
        "u3": ("digital_thematic/d5_u3_word_processing.jpg", "Skill Area 2: Typographic hierarchy, page setup margins, styles, and professional document formatting.", 36, "center center"),
        "u4": ("digital_thematic/d6_u4_spreadsheet_modeling.jpg", "Skill Area 2: Dynamic formula modelling (=SUM, =AVERAGE), absolute cell references, and grid formatting.", 36, "center center"),
        "u5": ("digital_thematic/d7_u5_presentation_multimedia.jpg", "Skill Area 2: High-contrast slide layouts, visual hierarchy, embedded multimedia, and accessibility.", 36, "center center"),
        "u6": ("digital_thematic/d8_u6_email_etiquette.jpg", "Skill Area 3: Professional subject lines, secure attachments, and data privacy protocols (CC vs BCC).", 36, "center center"),
        "u7": ("digital_thematic/d9_u7_video_conferencing.jpg", "Skill Area 3: Video meeting etiquette, screen sharing, active muting, and digital team collaboration.", 36, "center center"),
        "u8": ("digital_thematic/d10_u8_ecommerce_checkout.jpg", "Skill Area 4: E-commerce verification, SSL encryption certificates, and fraud prevention.", 36, "center center"),
        "u9": ("digital_thematic/d11_u9_public_services.jpg", "Skill Area 4: Navigating government portals (GOV.UK), mandatory form validation, and online submissions.", 36, "center center"),
        "u10": ("digital_thematic/d12_u10_cybersecurity_gdpr.jpg", "Skill Area 5: Multi-factor authentication (MFA), phishing red flags, and UK GDPR data compliance.", 36, "center center"),
        # Mocks 1 to 4
        "mock1": ("digital_thematic/d13_mock1_medical_portal.jpg", "Scenario 1: Healthcare digital administration, confidential patient data management, and booking portals.", 52, "center center"),
        "mock2": ("digital_thematic/d14_mock2_foodbank_logistics.jpg", "Scenario 2: Food bank logistics tracking, stock distribution formulas, and volunteer communication.", 52, "center center"),
        "mock3": ("digital_thematic/d15_mock3_apprentice_training.jpg", "Scenario 3: E-learning platform management, apprentice progress spreadsheets, and qualification records.", 52, "center center"),
        "mock4": ("digital_thematic/d16_mock4_library_archive.jpg", "Scenario 4: Digital asset cataloguing, lending audit calculations, and equipment loan tracking.", 52, "center center"),
        # Labs 1 to 6
        "lab1": ("digital_thematic/d17_lab1_cloud_permissions.jpg", "Software Lab 1: Configuring tiered cloud permissions (View, Comment, Edit) and corporate audit logs.", 40, "center center"),
        "lab2": ("digital_thematic/d18_lab2_data_validation.jpg", "Software Lab 2: Input data validation dropdowns, sorting data ranges, and error handling (=IF).", 40, "center center"),
        "lab3": ("digital_thematic/d19_lab3_business_letters.jpg", "Software Lab 3: Formal business dispute resolution, distribution governance, and calendar meeting invites.", 40, "center center"),
        "lab4": ("digital_thematic/d20_lab4_phishing_triage.jpg", "Software Lab 4: Analysing suspicious email headers, domain spoofing triage, and emergency containment.", 40, "center center"),
        "lab5": ("digital_thematic/d21_lab5_doc_accessibility.jpg", "Software Lab 5: Applying WCAG 2.1 headings, alt-text descriptions, and accessible document layout.", 40, "center center"),
        "lab6": ("digital_thematic/d22_lab6_craap_research.jpg", "Software Lab 6: Applying the CRAAP test, cross-verifying citations, and Creative Commons licensing.", 40, "center center"),
        # IT References 1 to 4
        "it_ref1": ("digital_thematic/d23_ref1_file_formats.jpg", "Technical Reference 1: Corporate file extensions, compression archives, and executable security.", 46, "center center"),
        "it_ref2": ("digital_thematic/d24_ref2_spreadsheet_debug.jpg", "Technical Reference 2: Diagnosing and correcting #VALUE!, #REF!, #DIV/0!, and formula syntax errors.", 46, "center center"),
        "it_ref3": ("digital_thematic/d25_ref3_gdpr_flowchart.jpg", "Technical Reference 3: Official 72-hour ICO data breach reporting and incident containment procedures.", 46, "center center"),
        "it_ref4": ("digital_thematic/d26_ref4_ergonomics_dse.jpg", "Technical Reference 4: 20-20-20 visual rest rule, ergonomic workstation posture, and password security.", 46, "center center"),
        # Certificate
        "cert": ("digital_thematic/d27_cert_achievement.jpg", "Accredited milestone: Mastering national digital standards for lifelong career advancement.", 60, "center center"),
    }

    UNIT_UI_SHOTS = {
        1: ("dfs/l1-file-explorer-hierarchy.png", "Real File Explorer Hierarchy &amp; Folder View"),
        2: ("dfs-basics/browser_search.png", "Real Web Browser Search &amp; URL Check"),
        3: ("dfs-basics/writer_layout.png", "Real Word Processor Layout &amp; Styles"),
        4: ("dfs-basics/calc_sum_formula.png", "Real Spreadsheet Formula (=SUM) View"),
        5: ("dfs-basics/impress_slide3.png", "Real Presentation Slide Design Screen"),
        6: ("dfs-print/email_attach.png", "Real Workplace Email &amp; Attachment View"),
        9: ("dfs-print/online_form.png", "Real Online Service Form Validation"),
    }
    LAB_UI_SHOTS = {
        1: ("dfs-print/files_organised.png", "Organised Shared Folder &amp; File Structure"),
        2: ("dfs-basics/calc_sort_dialog.png", "Spreadsheet Sort &amp; Validation Dialog"),
        5: ("dfs-basics/writer_flyer.png", "Accessible Document &amp; Flyer Layout"),
    }
    IT_UI_SHOTS = {
        1: ("dfs/l1-file-extensions-explorer.png", "File Extensions &amp; Sizes (Bytes to TB) Reference"),
        2: ("dfs-basics/calc_filled.png", "Completed Spreadsheet Formula Sheet"),
        4: ("dfs-basics/basics_universal_shortcuts.png", "Universal Keyboard Shortcuts Quick Map"),
    }

    def ui_shot_box(rel_path, caption, height_mm=66):
        shot = PROJECT_DIR / "assets" / "img" / rel_path
        if not shot.exists():
            return ""
        uri = shot.resolve().as_uri()
        return (
            f"<div style='border:1.5px solid var(--primary); border-radius:6px; overflow:hidden; background:#ffffff; margin:0.6mm 0 1.2mm 0; box-shadow:0 1.5px 4px rgba(0,0,0,0.06);'>"
            f"<div style='width:100%; height:{height_mm}mm; background:#ffffff; display:flex; align-items:center; justify-content:center; padding:1.2mm;'>"
            f"<img src='{uri}' alt='' style='max-width:100%; max-height:100%; width:auto; height:auto; object-fit:contain; display:block;'>"
            f"</div>"
            f"<div style='background:#f1f5f9; border-top:1px solid #cbd5e1; padding:1.1mm 2.6mm; display:flex; justify-content:space-between; align-items:center; gap:3mm;'>"
            f"<span style='font-size:6.8pt; font-weight:800; letter-spacing:0.6px; text-transform:uppercase; color:var(--primary);'>Software Screenshot Example</span>"
            f"<span style='font-size:8.0pt; font-weight:700; color:#0f172a;'>{caption}</span>"
            f"</div>"
            f"</div>"
        )

    DS_UNIT_LEVELS = {
        1: "Entry 3 &amp; Level 1", 2: "Entry 3 &amp; Level 1", 3: "Entry 3 &amp; Level 1",
        4: "Level 1", 5: "Level 1", 6: "Entry 3 &amp; Level 1", 7: "Level 1",
        8: "Entry 3 &amp; Level 1", 9: "Entry 3 &amp; Level 1", 10: "Level 1",
    }
    DS_MOCK_LEVELS = {1: "Entry 3 &amp; Level 1", 2: "Entry 3 &amp; Level 1", 3: "Level 1", 4: "Level 1"}

    def digital_hero_image(photo_key, caption=None, height_mm=None, obj_pos=None):
        if photo_key not in DIGITAL_PHOTOS_MAP:
            return ""
        rel_path, default_cap, default_h, default_pos = DIGITAL_PHOTOS_MAP[photo_key]
        photo_file = PROJECT_DIR / "assets" / "img" / rel_path
        if not photo_file.exists():
            photo_file = BOOK_PHOTOS_BASE / rel_path
        if not photo_file.exists():
            return ""
        cap_text = caption if caption is not None else default_cap
        h = float(height_mm if height_mm is not None else default_h)
        if h <= 42:
            h = 56.0
        elif h <= 50:
            h = 60.0
        else:
            h = max(h, 66.0)
        pos = obj_pos if obj_pos is not None else ("center 10%" if default_pos == "center center" else default_pos)
        is_ui_screenshot = rel_path.lower().endswith(".png")
        if is_ui_screenshot:
            uri = photo_file.resolve().as_uri()
            img_w = min(120.0, round(h * 1.85, 1))
            return (
                f"<div class='split-hero' style='height:{h}mm; margin:0.4mm 0 1.0mm 0; background:#f8fafc;'>"
                f"<div class='sh-img' style='width:{img_w}mm; flex:0 0 {img_w}mm; background:#ffffff; border-right:1px solid #cbd5e1;'>"
                f"<img src='{uri}' alt='' style='width:100%; height:100%; object-fit:contain; object-position:center center; display:block;'>"
                f"</div>"
                f"<div class='sh-cap'><div class='sh-kicker'>GENUINE SOFTWARE SCREENSHOT</div><div class='sh-text'>{cap_text}</div></div>"
                f"</div>"
            )
        return K.split_hero_card(
            photo_file.resolve(),
            caption=cap_text,
            height_mm=h,
            pos=pos,
            kicker="DIGITAL WORKPLACE SCENARIO",
            margin="0.4mm 0 1.0mm 0",
        )

    def gdpr_escalation_flowchart():
        return (
            "<div class='box' style='padding:3mm 3.5mm; margin:0.6mm 0 1.4mm 0; border-left:4px solid var(--primary); background:#ffffff;'>"
            "<div class='bt' style='margin-bottom:2mm;'>UK GDPR Data Breach &amp; Cybersecurity Incident Escalation Flowchart</div>"
            "<svg viewBox='0 0 760 195' width='100%' xmlns='http://www.w3.org/2000/svg' style='display:block; height:auto;'>"
            "<defs>"
            "<marker id='arr' markerWidth='8' markerHeight='8' refX='7' refY='4' orient='auto'>"
            "<path d='M0,1 L7,4 L0,7 Z' fill='#0f766e'/></marker>"
            "<marker id='arrRed' markerWidth='8' markerHeight='8' refX='7' refY='4' orient='auto'>"
            "<path d='M0,1 L7,4 L0,7 Z' fill='#dc2626'/></marker>"
            "</defs>"
            "<!-- Step 1 -->"
            "<rect x='8' y='28' width='156' height='108' rx='8' fill='#eff6ff' stroke='#0284c7' stroke-width='2'/>"
            "<rect x='8' y='28' width='156' height='24' rx='6' fill='#0284c7'/>"
            "<text x='86' y='44' font-family='Lexend,Arial,sans-serif' font-size='10.5' font-weight='800' fill='#ffffff' text-anchor='middle'>1. CONTAIN (0–15 MINS)</text>"
            "<text x='16' y='68' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Disconnect Wi-Fi / LAN</text>"
            "<text x='16' y='85' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Do NOT power off PC</text>"
            "<text x='16' y='102' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Alert Line Manager</text>"
            "<text x='16' y='119' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Notify IT / DPO</text>"
            "<line x1='164' y1='82' x2='196' y2='82' stroke='#0f766e' stroke-width='2.5' marker-end='url(#arr)'/>"
            "<!-- Step 2 -->"
            "<rect x='198' y='28' width='166' height='108' rx='8' fill='#f0fdf4' stroke='#0f766e' stroke-width='2'/>"
            "<rect x='198' y='28' width='166' height='24' rx='6' fill='#0f766e'/>"
            "<text x='281' y='44' font-family='Lexend,Arial,sans-serif' font-size='10.5' font-weight='800' fill='#ffffff' text-anchor='middle'>2. TRIAGE (1–24 HRS)</text>"
            "<text x='206' y='68' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Identify exposed data</text>"
            "<text x='206' y='85' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Audit access logs</text>"
            "<text x='206' y='102' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Revoke leaked logins</text>"
            "<text x='206' y='119' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#0f172a'>• Assess risk to people</text>"
            "<line x1='364' y1='82' x2='396' y2='82' stroke='#0f766e' stroke-width='2.5' marker-end='url(#arr)'/>"
            "<!-- Decision Diamond -->"
            "<polygon points='468,26 538,82 468,138 398,82' fill='#fefce8' stroke='#d97706' stroke-width='2.2'/>"
            "<text x='468' y='74' font-family='Lexend,Arial,sans-serif' font-size='10' font-weight='800' fill='#92400e' text-anchor='middle'>HIGH RISK</text>"
            "<text x='468' y='89' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='700' fill='#92400e' text-anchor='middle'>to individuals?</text>"
            "<!-- YES branch -->"
            "<line x1='538' y1='82' x2='574' y2='54' stroke='#dc2626' stroke-width='2.5' marker-end='url(#arrRed)'/>"
            "<text x='552' y='57' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='800' fill='#dc2626'>YES</text>"
            "<rect x='576' y='12' width='176' height='78' rx='8' fill='#fef2f2' stroke='#dc2626' stroke-width='2'/>"
            "<rect x='576' y='12' width='176' height='22' rx='6' fill='#dc2626'/>"
            "<text x='664' y='27' font-family='Lexend,Arial,sans-serif' font-size='10' font-weight='800' fill='#ffffff' text-anchor='middle'>3. REPORT (&le; 72 HRS)</text>"
            "<text x='584' y='49' font-family='Lexend,Arial,sans-serif' font-size='9.2' font-weight='700' fill='#7f1d1d'>• Report to ICO within 72h</text>"
            "<text x='584' y='65' font-family='Lexend,Arial,sans-serif' font-size='9.2' font-weight='700' fill='#7f1d1d'>• Notify affected subjects</text>"
            "<text x='584' y='81' font-family='Lexend,Arial,sans-serif' font-size='9.2' font-weight='700' fill='#7f1d1d'>• Preserve evidence log</text>"
            "<!-- NO branch -->"
            "<line x1='468' y1='138' x2='468' y2='158' stroke='#0f766e' stroke-width='2.2'/>"
            "<line x1='468' y1='158' x2='574' y2='158' stroke='#0f766e' stroke-width='2.2' marker-end='url(#arr)'/>"
            "<text x='518' y='152' font-family='Lexend,Arial,sans-serif' font-size='9.5' font-weight='800' fill='#0f766e'>NO</text>"
            "<rect x='576' y='112' width='176' height='68' rx='8' fill='#f8fafc' stroke='#475569' stroke-width='1.8'/>"
            "<rect x='576' y='112' width='176' height='22' rx='6' fill='#475569'/>"
            "<text x='664' y='127' font-family='Lexend,Arial,sans-serif' font-size='10' font-weight='800' fill='#ffffff' text-anchor='middle'>INTERNAL RECORD</text>"
            "<text x='584' y='149' font-family='Lexend,Arial,sans-serif' font-size='9.2' font-weight='700' fill='#1e293b'>• Log in DPO breach register</text>"
            "<text x='584' y='166' font-family='Lexend,Arial,sans-serif' font-size='9.2' font-weight='700' fill='#1e293b'>• Patch &amp; retrain staff</text>"
            "</svg>"
            "</div>"
        )

    # -------------------------------------------------------------------------
    # 2-PAGE TABLE OF CONTENTS BUILDERS (Large Font, Chapter-Size Proportions)
    # -------------------------------------------------------------------------
    def digital_skills_toc_p1(title, subtitle, level_badge, groups, footer):
        return K.standard_toc_page(
            book_title=title,
            level_kicker="Master Functional Skills &bull; Digital Skills",
            subtitle=subtitle,
            sections=groups,
            footer_book=footer,
            page_no=2,
            cols=1,
            part_label="Part 1 of 2",
            footer_note="Continued on Page 3 &bull; Lead Tutor: Subi",
        )

    def digital_skills_toc_p2(title, subtitle, level_badge, groups, footer):
        return K.standard_toc_page(
            book_title=title,
            level_kicker="Master Functional Skills &bull; Digital Skills",
            subtitle=subtitle,
            sections=groups,
            footer_book=footer,
            page_no=3,
            cols=1,
            part_label="Part 2 of 2",
            footer_note="Foundation Course Begins on Page 4 &bull; Lead Tutor: Subi",
        )

    # -------------------------------------------------------------------------
    # PAGE 1: FRONT COVER
    # -------------------------------------------------------------------------
    pages.append(K.front_cover(front_cov))

    # Pages 2 and 3 will be populated with the 2-page TOC at the end of compilation
    pages.append("")  # Page 2: TOC Part 1 placeholder
    pages.append("")  # Page 3: TOC Part 2 placeholder

    # -------------------------------------------------------------------------
    # FRONT MATTER (Pages 4 to 7) &bull; Plain English Framework
    # -------------------------------------------------------------------------
    # Page 4: Hardware, OS & Cloud Architecture
    p4_hardware_body = (
        K.page_title("Hardware, OS &amp; Cloud Architecture", kicker="Digital Skills Foundation Knowledge (Entry 3 &amp; Level 1)", badge="HW")
        + digital_hero_image("hardware_os", height_mm=46)
        + K.box_html(
            "<div style='display:grid; grid-template-columns:1fr 1fr; gap:8px; font-size:10pt; line-height:1.4;'>"
            "<div><b>Operating System (OS):</b> The master software running your computer or phone (Windows, macOS, ChromeOS, Android). It manages your hardware, runs applications like Word or browsers, and provides accessibility settings (screen zoom, high contrast).</div>"
            "<div><b>File Hierarchy &amp; Folders:</b> Organising work into nested folders and subfolders (like dividers in a filing cabinet). Standard file extensions (.docx, .xlsx, .pdf, .jpg) tell your device which application opens the file.</div>"
            "<div><b>Cloud Storage &amp; Syncing:</b> Storing files on secure internet servers (OneDrive, Google Drive, iCloud) so files automatically update across all your devices and are safe from theft or hardware failure.</div>"
            "<div><b>Input &amp; Output Hardware:</b> Input devices (keyboard, mouse, webcam, microphone) send information into the computer; output devices (monitors, printers, speakers) present information to you.</div>"
            "<div><b>Network &amp; Wi-Fi Security:</b> Connecting to the internet safely using password-protected private Wi-Fi (WPA2/WPA3). Never do online banking or enter credentials on unencrypted public Wi-Fi.</div>"
            "<div><b>Accessibility Tools:</b> Built-in features like screen magnifiers, text-to-speech readers, speech-to-text dictation, and dyslexia colour filters that make computers usable for everyone.</div>"
            "</div>",
            title="Essential Computing Infrastructure &bull; Plain English Core Guide"
        )
        + K.tip_pair("Always check the file extension before opening email attachments (.exe, .bat, or .scr often signify dangerous malware).",
                     "Remember to lock your workstation screen (Win + L) whenever you step away from your desk to protect confidential data.",
                     golden_title="Security Golden Rule", watch_title="Workplace Trap!")
    )
    pages.append(K.page(p4_hardware_body, header=(BOOK, "Hardware & OS"), footer=BOOK, page_no=4))

    # Page 5: Baseline Assessment & Audit
    p5_audit_body = (
        K.page_title("National Curriculum Baseline Audit", kicker="Self-Assessment &amp; Skills Audit", badge="AU")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:10.2pt; line-height:1.42;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:5px; text-align:left;'>Skill Area</th><th style='padding:5px; text-align:left;'>Core Workplace Competency &bull; Plain English Description</th><th style='padding:5px;'>Rating</th></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>1. Devices &amp; Handling Info</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Turn devices on, create folders, save work to cloud storage, search effectively, and adjust screen settings.</td><td style='text-align:center;'>[ &nbsp; ] / 5</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>2. Creating &amp; Editing</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Write letters in Word using Styles, build spreadsheets with formulas (=SUM, =AVERAGE), and design slides.</td><td style='text-align:center;'>[ &nbsp; ] / 5</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>3. Communicating</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Send polite workplace emails, use To, CC, and BCC correctly for privacy, and join video conference calls.</td><td style='text-align:center;'>[ &nbsp; ] / 5</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>4. Transacting</b></td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Shop online safely, verify HTTPS and SSL padlock security, complete online forms, and access GOV.UK services.</td><td style='text-align:center;'>[ &nbsp; ] / 5</td></tr>"
            "<tr><td style='padding:5px;'><b>5. Being Safe &amp; Responsible</b></td><td style='padding:5px;'>Spot fake phishing emails, create strong passphrases (3 random words), use MFA, and protect personal data.</td><td style='text-align:center;'>[ &nbsp; ] / 5</td></tr>"
            "</table>",
            title="DfE Digital Skills Diagnostic Matrix"
        )
        + K.cartoon_tip(get_cartoon("subi tutor writing notes"), "Subi",
                        "Score yourself honestly from 1 to 5 on each area! Any skill rated 3 or below will receive targeted practice in our units and labs.")
        + K.fill_notes("Priority Digital Skills to Upgrade in this Course", 20)
    )
    pages.append(K.page(p5_audit_body, header=(BOOK, "Baseline Audit"), footer=BOOK, page_no=5))

    # Page 6: National Standards & Examination Blueprint
    p6_blueprint_body = (
        K.page_title("National Standards &amp; Examination Blueprint", kicker="Pearson Edexcel Digital Skills Assessment Structure (Entry 3 &amp; Level 1)", badge="BP")
        + digital_hero_image("blueprint", height_mm=55)
        + K.box_html(
            "<div style='display:grid; grid-template-columns:1fr 1fr; gap:10px; font-size:10.2pt; line-height:1.42;'>"
            "<div><b>Component 1 &bull; Knowledge Test (20%):</b> Online multiple-choice and scenario questions covering cybersecurity, phishing identification, online safety, UK GDPR rules, and basic device settings.</div>"
            "<div><b>Component 2 &bull; Practical Tasks (80%):</b> Hands-on computer-based workplace tasks requiring you to organise folders, build a spreadsheet with formulas, draft an email, or format a document.</div>"
            "<div><b>Pass Mark Guide:</b> Typically 65&ndash;70% across practical scenario tasks at Entry 3 and Level 1 (the two national Digital Skills levels).</div>"
            "<div><b>Supported Software:</b> Standard workplace office software (Microsoft Office 365, LibreOffice, Google Docs/Sheets, or modern web browsers).</div>"
            "</div>",
            title="Digital Skills Qualification Specifications &bull; Plain English Overview"
        )
        + K.rule_box("Crucial Exam Protocol: Saving Your Work",
                     "<p>Examiners cannot grade work that is not saved! Always save your files to the designated exam folder with the correct filename requested (e.g. <code>CandidateName_Task1_Budget.xlsx</code>) every 5 minutes (Ctrl + S).</p>")
        + K.fill_notes("My Practical Exam Software &amp; Shortcut Strategy", 16)
    )
    pages.append(K.page(p6_blueprint_body, header=(BOOK, "Exam Blueprint"), footer=BOOK, page_no=6))

    # Page 7: Progress Tracker
    p7_tracker_body = (
        K.page_title("Digital Skills Progress Tracker", kicker="Unit &amp; Mock Mastery Log", badge="TR")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:9.8pt; line-height:1.32; text-align:center;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:4.5px; text-align:left;'>Unit / Mock Paper</th><th>Domain</th><th>Practical Score</th><th>Knowledge Check</th><th>Date</th></tr>"
            + "".join(f"<tr><td style='padding:3.2px; border-bottom:1px solid #e2e8f0; text-align:left;'><b>Unit {i}: {ssc.DIGITAL_SKILLS_UNITS[i-1]['title'][:30]}...</b></td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>{ssc.DIGITAL_SKILLS_UNITS[i-1]['domain'][:12]}</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;/10</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ &nbsp; ] Pass</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</td></tr>"
                      for i in range(1, 11))
            + "".join(f"<tr><td style='padding:3.2px; border-bottom:1px solid #e2e8f0; text-align:left;'><b>Mock Exam {m}: Scenario Simulation</b></td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>Synoptic</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;/50</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ &nbsp; ] Pass</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</td></tr>"
                      for m in range(1, 5))
            + "</table>",
            title="Learner Competency Milestone Tracker"
        )
        + K.fill_notes("Tutor Coaching Feedback &amp; IT Target Settings", 15)
    )
    pages.append(K.page(p7_tracker_body, header=(BOOK, "Progress Tracker"), footer=BOOK, page_no=7))

    # -------------------------------------------------------------------------
    # 10 PRACTICAL CURRICULUM UNITS (Pages 8 to 47 &bull; 4 Pages per Unit)
    # -------------------------------------------------------------------------
    p_curr = 8
    for u_idx, unit in enumerate(ssc.DIGITAL_SKILLS_UNITS, start=1):
        u_title = unit["title"]
        u_domain = unit["domain"]
        badge = unit["badge"]
        theory = unit["theory"]
        steps = unit["steps"]
        drill = unit["drill"]
        trap = unit["trap"]
        questions = unit.get("questions", [])

        u_lvl = DS_UNIT_LEVELS.get(u_idx, "Entry 3 &amp; Level 1")

        # Page 1 of Unit: Core Theory & Plain English Concepts (zero overflow tuned)
        p1_b = (
            K.page_title(f"Unit {u_idx} &bull; {u_title}", kicker=f"{u_lvl} &bull; {u_domain}", badge=badge)
            + digital_hero_image(f"u{u_idx}", height_mm=56)
            + K.box_html(f"<div style='font-size:9.1pt; line-height:1.27;'>{theory}</div>", title="Core Knowledge &amp; Specialist Terms Explained")
            + K.rule_box("Everyday Workplace Context",
                         f"<p style='margin:0; font-size:9.0pt; line-height:1.26;'>In modern jobs and community life, mastering <b>{u_title}</b> helps you work faster, keep data secure, and avoid costly mistakes.</p>")
        )
        pages.append(K.page(p1_b, header=(BOOK, f"Unit {u_idx} &bull; Theory"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2 of Unit: Step-by-Step Procedure & Workflows
        unit_tip = unit.get("tip", "Save files consistently with clear dates and version numbers.")
        p2_b = (
            K.page_title(f"Unit {u_idx} &bull; Step-by-Step Workflow", kicker=f"{u_lvl} &bull; Procedural Steps", badge=badge)
            + K.box_html(
                "<table style='width:100%; border-collapse:collapse; font-size:10.2pt; line-height:1.38;'>"
                + "".join(f"<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0; width:75px;'><b>Step {s_num}:</b></td>"
                          f"<td style='padding:6px; border-bottom:1px solid #e2e8f0;'>{s_txt}</td></tr>"
                          for s_num, s_txt in enumerate(steps, start=1))
                + "</table>",
                title="Standard Operating Procedure (SOP) &bull; How to Do It Step-by-Step"
            )
            + K.tip_pair(unit_tip,
                         trap,
                         golden_title="Productivity Tip", watch_title="Examiner Pitfall!")
            + K.fill_notes("Candidate Command Triggers &amp; Shortcut Reminders", 22)
        )
        pages.append(K.page(p2_b, header=(BOOK, f"Unit {u_idx} &bull; Workflow"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 3 of Unit: Workplace Hands-On Practice Drill
        u_shot = ui_shot_box(*UNIT_UI_SHOTS[u_idx], height_mm=68) if u_idx in UNIT_UI_SHOTS else ""
        p3_b = (
            K.page_title(f"Unit {u_idx} &bull; Applied Workplace Drill", kicker=f"{u_lvl} &bull; Real-World Workplace Scenario Task", badge=badge)
            + u_shot
            + K.box_html(
                f"<div style='font-size:10.2pt; line-height:1.42;'>{drill}</div>",
                title=f"Workplace Simulation Task &bull; Unit {u_idx}"
            )
            + K.fill_notes("Candidate Action Log &amp; Step-by-Step Solution Notes", min_mm=(34 if u_shot else 55))
            + K.box_html(
                "<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:10pt;'>"
                "<span>Drill Completed: [ &nbsp; ] Yes &emsp; [ &nbsp; ] In Progress</span>"
                "<span>Tutor Verification: ____________________</span>"
                "</div>",
                title="Practical Drill Sign-Off"
            )
        )
        pages.append(K.page(p3_b, header=(BOOK, f"Unit {u_idx} &bull; Drill"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 4 of Unit: Pitfalls & Unit-Specific Knowledge Check
        q_html = ""
        for q_num, q_tuple in enumerate(questions, start=1):
            q_text = q_tuple[0]
            opts = q_tuple[1:5]
            q_html += (
                f"<p style='margin:3px 0 2px 0;'><b>{q_num}.</b> {q_text}<br>"
                + " &emsp; ".join(f"[ &nbsp; ] {opt}" for opt in opts)
                + "</p>"
            )

        p4_b = (
            K.page_title(f"Unit {u_idx} &bull; Pitfall Audit &amp; Knowledge Check", kicker=f"{u_lvl} &bull; Multiple-Choice Check", badge=badge)
            + K.rule_box("Critical Traps to Avoid &amp; How to Prevent Them",
                         f"<p><b>Trap:</b> {trap}<br>"
                         f"<b>Prevention:</b> Double-check inputs, lock passwords with two-factor authentication, and verify recipient email addresses before sending.</p>")
            + K.box_html(
                f"<div style='font-size:9.8pt; line-height:1.38;'>"
                f"<p style='margin-top:0;'><b>Unit {u_idx} Knowledge Check Questions:</b></p>"
                f"{q_html}"
                f"</div>",
                title="National Standards Knowledge Check"
            )
            + K.fill_notes("Your Notes &amp; Unit Summary Reflection", 24)
        )
        pages.append(K.page(p4_b, header=(BOOK, f"Unit {u_idx} &bull; Check"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # -------------------------------------------------------------------------
    # 4 FULL WORKPLACE SCENARIO MOCKS (Pages 48 to 63 &bull; 4 Pages per Mock)
    # -------------------------------------------------------------------------
    p_curr = 48
    for m_idx, mock in enumerate(ssc.DIGITAL_SKILLS_MOCKS, start=1):
        m_title = mock["title"]
        m_scen = mock["scenario"]
        m_tasks = mock["tasks"]
        m_lvl = DS_MOCK_LEVELS.get(m_idx, "Entry 3 &amp; Level 1")

        # Page 1 of Mock: Scenario Overview & Task 1
        p1_b = (
            K.page_title(f"Mock Exam {m_idx} &bull; Scenario Overview", kicker=f"{m_lvl} &bull; Practical Exam {m_idx}: {m_title}", badge=f"ME{m_idx}.1")
            + digital_hero_image(f"mock{m_idx}", height_mm=52)
            + K.box_html(f"<div style='font-size:10.2pt; line-height:1.42;'><p style='margin:0;'><b>Scenario Context:</b> {m_scen}</p></div>", title=f"Candidate Briefing &bull; {m_lvl} &bull; 50 Marks &bull; 1 hr 45 mins")
            + exam_box(f"Task 1 (File Hierarchy &amp; Storage Architecture): {m_tasks[0]}", marks=12)
            + K.fill_notes("Candidate Folder Architecture &amp; File Paths", min_mm=36)
        )
        pages.append(K.page(p1_b, header=(BOOK, f"Mock {m_idx} &bull; Task 1"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2 of Mock: Task 2 (Spreadsheet Formulas & Data Analysis)
        m_shot = ui_shot_box("dfs-basics/calc_chart_sheet.png", "Spreadsheet Column Chart &amp; Formula Example (4-Week Sales Totals)", height_mm=66) if m_idx == 2 else ""
        p2_b = (
            K.page_title(f"Mock Exam {m_idx} &bull; Task 2 (Spreadsheet Modelling)", kicker=f"{m_lvl} &bull; Practical Exam {m_idx}: {m_title}", badge=f"ME{m_idx}.2")
            + m_shot
            + exam_box(f"Task 2 (Spreadsheet Calculations &amp; Formatting): {m_tasks[1]}", marks=15)
            + K.fill_notes("Candidate Formula Syntax (=SUM, =AVERAGE, =IF)", min_mm=(34 if m_shot else 55))
            + K.rule_box("Formula Verification Checklist",
                         "<p>Verify: (1) Absolute cell references ($B$1) are locked where appropriate. (2) Currency formatting applied (&pound;0.00). (3) Gridlines visible for printing.</p>")
        )
        pages.append(K.page(p2_b, header=(BOOK, f"Mock {m_idx} &bull; Task 2"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 3 of Mock: Task 3 (Professional Workplace Communication)
        p3_b = (
            K.page_title(f"Mock Exam {m_idx} &bull; Task 3 (Email &amp; Communication)", kicker=f"Practical Exam {m_idx}: {m_title}", badge=f"ME{m_idx}.3")
            + exam_box(f"Task 3 (Professional Workplace Correspondence): {m_tasks[2]}", marks=12)
            + K.fill_notes("Candidate Email Drafting Area (Subject, Salutation, Body, Sign-Off)", 135)
        )
        pages.append(K.page(p3_b, header=(BOOK, f"Mock {m_idx} &bull; Task 3"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 4 of Mock: Task 4 (Security Incident & Sign-Off)
        p4_b = (
            K.page_title(f"Mock Exam {m_idx} &bull; Task 4 (Security Incident)", kicker=f"Practical Exam {m_idx}: {m_title}", badge=f"ME{m_idx}.4")
            + exam_box(f"Task 4 (Cybersecurity Incident Triage &amp; Reporting): {m_tasks[3]}", marks=11)
            + K.fill_notes("Candidate Incident Triage &amp; Action Report", 75)
            + K.box_html(
                f"<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:10pt;'>"
                f"<span>Mock {m_idx} Total Marks: ______ / 50</span>"
                f"<span>Status: [ &nbsp; ] Pass &emsp; [ &nbsp; ] Refer</span>"
                f"<span>Assessor Sign-Off: ____________________</span>"
                f"</div>",
                title="Practical Exam Summary &amp; Sign-Off"
            )
        )
        pages.append(K.page(p4_b, header=(BOOK, f"Mock {m_idx} &bull; Summary"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # -------------------------------------------------------------------------
    # 6 ADVANCED DIGITAL SOFTWARE LABS (Pages 64 to 75 &bull; 2 Pages per Lab)
    # -------------------------------------------------------------------------
    advanced_labs = [
        ("Lab 1: Cloud Storage Architecture & Access Permissions", "LAB1",
         "Enterprise cloud directory structures, multi-user sharing, and permission tiers.",
         "cloud server data storage network infrastructure",
         "<b>Cloud Security Framework:</b> In shared cloud drives (such as SharePoint, Google Drive, or Nextcloud), giving everyone 'Edit' access to main folders is dangerous because anyone can accidentally delete important files.<br><br>"
         "<b>The 3 Standard Permission Tiers:</b><br>"
         "&bull; <b>Viewer (Read-Only):</b> People can view and read files, but cannot make any changes or delete anything. Ideal for company policies and reference guides.<br>"
         "&bull; <b>Commenter:</b> People can read the document and leave feedback notes in the margins, but cannot change the text itself.<br>"
         "&bull; <b>Editor:</b> Assigned project team members who have permission to write, edit, and update the document.<br><br>"
         "<b>Version History &amp; Recovery:</b> If someone accidentally deletes text or corrupts a file, click <code>File &rarr; Info &rarr; Version History</code> to view previous saved versions and restore the document in one click.",
         "Standard Operating Checklist: Tiered Permissions",
         [("1. Root Folder Setup", "Create a structured project folder with format: <code>[Dept]_[ProjectName]_[Year]</code>."),
          ("2. Subfolder Partitioning", "Establish segregated subfolders: <code>01_Reference</code> (Read-Only), <code>02_WIP</code> (Edit for Team), <code>03_Confidential</code> (Restricted)."),
          ("3. Link Security Configuration", "Disable 'Anyone with the link' public sharing. Enforce organisational email domain authentication with 30-day password expiry.")],
         "Applied Workplace Scenario & Lab Task",
         "Scenario: You are deploying a shared cloud workspace for a regional healthcare recruitment drive involving 40 confidential applicant CVs and an open interviewer schedule.<br><br>"
         "<b>Required Lab Deliverables:</b><br>"
         "1. Diagram a 3-tier folder structure ensuring interviewers cannot edit master candidate scorecards.<br>"
         "2. Write the exact permission settings (Read-only, Edit, Restricted) for 3 distinct user groups.<br>"
         "3. Outline the 4-step emergency recovery procedure if an interviewer accidentally deletes the schedule."),

        ("Lab 2: Advanced Spreadsheet Modelling & Data Validation", "LAB2",
         "Formulas, absolute referencing, conditional formatting, and error diagnostics.",
         "financial spreadsheet data analysis charts monitor",
         "<b>Spreadsheet Accuracy:</b> Workplace spreadsheets handle payroll, stock budgets, and invoices. A single missing dollar sign in an absolute reference (like <code>B1</code> instead of <code>$B$1</code>) causes calculations to shift and produce massive errors when autofilled down a column.<br><br>"
         "<b>Data Validation (Dropdown Menus):</b> Restricting user typing to pre-set dropdown lists (e.g. 'Approved Expense Categories') stops people making spelling mistakes that break lookup formulas like <code>=VLOOKUP()</code> and <code>=IF()</code>.<br><br>"
         "<b>Handling Common Errors:</b><br>"
         "&bull; <code>#DIV/0!</code>: You are trying to divide by zero or an empty cell.<br>"
         "&bull; <code>#VALUE!</code>: A formula is trying to do math on a word or text string (e.g. typing £15 instead of formatting as currency).<br>"
         "&bull; <code>#REF!</code>: A cell used in your formula was accidentally deleted.<br>"
         "&bull; <code>#####</code>: The column is simply too narrow to display the number—double-click the column boundary line to widen it!",
         "Standard Operating Checklist: Formula Modelling",
         [("1. Absolute Cell Locking", "Lock tax rates or exchange rate parameters using <code>$</code> syntax (e.g. <code>=A2 * $E$1</code>) before dragging fill handles."),
          ("2. Dynamic Dropdown Lists", "Implement Data Validation &rarr; List &rarr; specify source range to enforce uniform category naming conventions."),
          ("3. Conditional Alerts", "Apply conditional formatting rules to highlight values exceeding budget limits in bold red with light pink shading.")],
         "Applied Workplace Scenario & Lab Task",
         "Scenario: You are designing an automated departmental petty cash and travel reimbursement model for 15 field technicians.<br><br>"
         "<b>Required Lab Deliverables:</b><br>"
         "1. Construct the formula to calculate mileage allowance (&pound;0.45/mile) referencing locked cell <code>$C$1</code>.<br>"
         "2. Write the syntax for an <code>=IF()</code> statement that flags any expense over &pound;100 as 'REQUIRES SENIOR SIGN-OFF'.<br>"
         "3. Detail how to identify and resolve a <code>#VALUE!</code> error caused by text characters in a numerical column."),

        ("Lab 3: Professional Business Correspondence & Netiquette", "LAB3",
         "Email architecture, confidentiality etiquette, thread management, and calendar invites.",
         "business executive typing email laptop clean desk",
         "<b>Professional Email Architecture:</b> Business email is a permanent legal record. Messages must have a concise, descriptive subject line (e.g. <code>[URGENT] Q3 Financial Audit Review - Action Required by 17:00</code>), professional salutation, structured body paragraphs, and a compliant corporate signature banner.<br><br>"
         "<b>The Confidentiality Imperative (CC vs BCC):</b> The UK Information Commissioner's Office (ICO) penalises organisations thousands of pounds for exposing customer email addresses by using the CC field instead of BCC during group mailings.<br><br>"
         "<b>Calendar Meeting Invites:</b> Scheduling meetings via digital calendars (Outlook, Teams, Google Calendar) requires checking availability, setting meeting locations or video links, and providing a clear agenda.",
         "Standard Operating Checklist: Email Governance",
         [("1. Subject Line Protocol", "Always include project prefix, topic summary, and response deadline."),
          ("2. BCC Privacy Rule", "Any distribution list to external clients or patients MUST utilise BCC to comply with UK Data Protection regulations."),
          ("3. Meeting Invitation Workflow", "Include agenda bullet points, video conference URL, and attachments directly within calendar invites.")],
         "Applied Workplace Scenario & Lab Task",
         "Scenario: A critical delivery of medical training equipment has been delayed by 72 hours, impacting a scheduled apprentice certification day.<br><br>"
         "<b>Required Lab Deliverables:</b><br>"
         "1. Draft the formal email to the Lead Course Instructor acknowledging the delay and presenting two contingency solutions.<br>"
         "2. Explain why individual student email addresses must be placed in BCC rather than CC.<br>"
         "3. Create a structured calendar meeting invitation with agenda to review contingency options at 08:30 tomorrow."),

        ("Lab 4: Cybersecurity Vulnerability Triage & Phishing Defence", "LAB4",
         "Detecting social engineering, spoofed domains, ransomware vectors, and incident logging.",
         "cybersecurity lock shield data protection screen",
         "<b>How Phishing Works:</b> Cybercriminals rarely hack complicated software; they trick people by pretending to be trusted colleagues, managers, or organisations. They create panic ('Act within 1 hour!') and disguise fake links behind official-looking buttons.<br><br>"
         "<b>Inspecting Email Headers &amp; Links:</b> Always check the actual email address after the @ symbol (e.g. <code>@hmrc-tax-refund.co.uk</code> is fake; real government emails end strictly in <code>@hmrc.gov.uk</code>). Hover your mouse over links to see the real destination address.<br><br>"
         "<b>Emergency Incident Steps:</b> If you click a bad link or enter a password by mistake, immediately disconnect your device from the Wi-Fi or unplug the internet cable. Do NOT turn off the computer (this preserves memory evidence for IT investigators), and report the incident immediately.",
         "Standard Operating Checklist: Threat Triage",
         [("1. Header & Domain Inspection", "Verify sender email domain exactly (e.g. <code>@hmrc-tax-refund.co.uk</code> vs legitimate <code>@hmrc.gov.uk</code>)."),
          ("2. Link Destination Hover", "Hover without clicking to inspect the true hyperlinked URL in the browser status bar."),
          ("3. Incident Escalation", "Disconnect Wi-Fi / ethernet immediately, notify InfoSec officer, and log incident details.")],
         "Applied Workplace Scenario & Lab Task",
         "Scenario: An employee in accounts payable receives an urgent email appearing to come from the Managing Director requesting an immediate &pound;8,500 bank transfer to an unknown vendor account.<br><br>"
         "<b>Required Lab Deliverables:</b><br>"
         "1. Identify 4 distinct red flags that indicate this email is a Business Email Compromise (BEC) attack.<br>"
         "2. Complete a clear 4-point Cybersecurity Incident Triage Log.<br>"
         "3. Outline the verification protocol required before any unusual financial transfer is authorised."),

        ("Lab 5: Corporate Document Processing & Accessibility", "LAB5",
         "Semantic heading styles, automated TOC, alt-text for screen readers, and PDF conversion.",
         "professional printing document review proofreading desk",
         "<b>Document Accessibility (WCAG Standards):</b> Documents must be accessible to everyone, including people using screen-reading software or screen magnifiers. Merely making text bigger and bold does not make it a real heading.<br><br>"
         "<b>Why Styles Matter:</b> Applying true Heading Styles (Heading 1, Heading 2, Heading 3) lets screen readers jump directly between chapters and lets Word build an automatic Table of Contents with correct page numbers in one click.<br><br>"
         "<b>Descriptive Alt-Text:</b> Every image, logo, and chart must have a clear 1-sentence Alt-Text description so visually impaired readers understand what is displayed.",
         "Standard Operating Checklist: Document Accessibility",
         [("1. Semantic Hierarchy", "Apply Heading 1 for document titles, Heading 2 for major chapters, Heading 3 for subsections."),
          ("2. Visual Accessibility", "Ensure minimum text contrast ratio of 4.5:1. Never convey meaning through colour alone."),
          ("3. Alternative Text (Alt-Text)", "Provide concise descriptions of functional images, charts, and diagrams for screen readers.")],
         "Applied Workplace Scenario & Lab Task",
         "Scenario: You are standardising a 12-page unformatted draft of the company Employee Health & Safety Handbook.<br><br>"
         "<b>Required Lab Deliverables:</b><br>"
         "1. Reorganise the provided raw text outline into a semantic Heading 1 &rarr; Heading 2 &rarr; Heading 3 hierarchy.<br>"
         "2. Write appropriate, descriptive Alt-Text for an infographic showing workplace emergency evacuation routes.<br>"
         "3. Describe the 3 checks required before exporting the document as an accessible, tagged PDF/A file."),

        ("Lab 6: Online Research, Source Reliability & Copyright Compliance", "LAB6",
         "The CRAAP evaluation model, copyright licensing, Creative Commons, and data synthesis.",
         "academic research digital library search internet books",
         "<b>Fact-Checking Online Information:</b> The internet contains enormous amounts of useful information alongside outdated guides, biased adverts, and outright misinformation. Always evaluate websites using the <b>CRAAP test</b> (Currency, Relevance, Authority, Accuracy, Purpose).<br><br>"
         "<b>Understanding Copyright:</b> Under the Copyright, Designs and Patents Act 1988, text and photos found on Google Images belong to their creators. You cannot copy images into company brochures without permission or a commercial licence.<br><br>"
         "<b>Creative Commons (CC):</b> Free legal licences that let creators share their work with the public. For example, <b>CC-BY</b> means you can use the image as long as you give credit (attribution) to the original creator.",
         "Standard Operating Checklist: Information Verification",
         [("1. Currency & Authority Audit", "Verify publication date and author credentials (peer-reviewed, government statistical agency, or recognised trade body)."),
          ("2. Cross-Verification Rule", "Never cite a critical statistic without confirming it across at least two independent primary sources."),
          ("3. Licensing Compliance", "Verify Creative Commons licences (CC-BY, CC-SA). Avoid CC-NC assets in commercial business publications.")],
         "Applied Workplace Scenario & Lab Task",
         "Scenario: You are conducting market research to advise executive directors on choosing an commercial cloud telephone system (VoIP).<br><br>"
         "<b>Required Lab Deliverables:</b><br>"
         "1. Apply the 5 criteria of the CRAAP test to evaluate a vendor promotional white paper vs a consumer watchdog report.<br>"
         "2. Explain the legal restrictions of using a 'Creative Commons Attribution-NonCommercial (CC BY-NC)' image in a commercial company brochure.<br>"
         "3. Compile an annotated corporate research brief comparing two verified telecom providers.")
    ]

    lab_start_page = p_curr
    for i, (lab_title, badge, lead, photo_kw, theory_html, sop_title, sop_steps, task_title, task_html) in enumerate(advanced_labs, 1):
        # Page 1 of Lab: Advanced Concept, Interface & SOP Checklist
        p1_lab = (
            K.page_title(lab_title, kicker="Advanced Digital Software Lab &bull; Part 1: Theory &amp; SOP", badge=badge)
            + digital_hero_image(f"lab{i}", height_mm=40)
            + K.box_html(f"<div style='font-size:10pt; line-height:1.38;'>{theory_html}</div>", title="Workplace Technical Architecture &amp; Governance")
            + K.box_html(
                "<table style='width:100%; border-collapse:collapse; font-size:9.6pt; line-height:1.32;'>"
                + "".join(f"<tr><td style='padding:4px; border-bottom:1px solid #e2e8f0; width:170px;'><b>{step_name}:</b></td>"
                          f"<td style='padding:4px; border-bottom:1px solid #e2e8f0;'>{step_desc}</td></tr>"
                          for step_name, step_desc in sop_steps)
                + "</table>",
                title=sop_title
            )
        )
        pages.append(K.page(p1_lab, header=(BOOK, f"{badge} &bull; SOP"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2 of Lab: Hands-On Scenario & Software Lab Task
        l_shot = ui_shot_box(*LAB_UI_SHOTS[i], height_mm=64) if i in LAB_UI_SHOTS else ""
        p2_lab = (
            K.page_title(f"{badge} &bull; Applied Workplace Hands-On Task", kicker="Advanced Digital Software Lab &bull; Part 2: Hands-On Lab", badge=badge)
            + l_shot
            + K.box_html(f"<div style='font-size:10.2pt; line-height:1.42;'>{task_html}</div>", title=task_title)
            + K.fill_notes("Candidate Command Steps &amp; Technical Implementation Log", min_mm=(26 if l_shot else 55))
            + K.box_html(
                "<div style='display:flex; justify-content:space-between; align-items:center; gap:4mm; font-weight:bold; font-size:9.6pt; white-space:nowrap;'>"
                "<span>Lab Task Completed: [ &nbsp; ] Yes &emsp; [ &nbsp; ] In Progress</span>"
                "<span>Lead Tutor Verification: ____________________</span>"
                "</div>",
                title="Software Lab Sign-Off &amp; Competency Endorsement"
            )
        )
        pages.append(K.page(p2_lab, header=(BOOK, f"{badge} &bull; Lab Task"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # -------------------------------------------------------------------------
    # WORKPLACE IT FRAMEWORKS & DIAGNOSTICS (Pages 76 to 79 &bull; 4 Pages)
    # -------------------------------------------------------------------------
    extra_it_pages = [
        ("Workplace File Format &amp; Extension Directory", "IT.REF1",
         "Classification of corporate file formats, compression archives, and software associations.",
         "computer server hard drive data technology storage",
         "<table style='width:100%; border-collapse:collapse; font-size:9.8pt; line-height:1.38;'>"
         "<tr style='background:#f1f5f9;'><th style='padding:5px; text-align:left;'>Extension</th><th style='padding:5px; text-align:left;'>Category</th><th style='padding:5px; text-align:left;'>Associated Software</th><th style='padding:5px; text-align:left;'>Security &amp; Everyday Use Notes</th></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>.pdf</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Document</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Adobe Acrobat / Edge</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Preserves formatting on all screens; read-only default for final reports.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>.docx / .odt</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Word Processing</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Word / Google Docs</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Standard editable documents. Never open untrusted files with macros.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>.xlsx / .csv</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Spreadsheet</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Excel / Google Sheets</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>.csv is plain text numbers; .xlsx supports formulas, formatting, and charts.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>.png / .jpg</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Image / Photo</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Photos / Browser</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>.png supports transparent backgrounds; .jpg is standard for photographs.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>.zip</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Compressed Folder</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>File Explorer / WinZip</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Bundles multiple files together into a smaller file size for easy emailing.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>.exe / .bat</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Executable Code</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Windows Core</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Runs applications directly. <b>Extreme danger in email attachments!</b></td></tr>"
         "</table>",
         "Golden Rule: Never double-click an executable attachment (.exe, .scr, .vbs) received via email, even if the sender appears familiar!"),

        ("Spreadsheet Error Diagnostics &amp; Function Syntax", "IT.REF2",
         "Troubleshooting calculation errors, reference issues, and formula syntax anomalies.",
         "calculator accounting finance numbers calculation",
         "<table style='width:100%; border-collapse:collapse; font-size:9.8pt; line-height:1.38;'>"
         "<tr style='background:#f1f5f9;'><th style='padding:5px; text-align:left;'>Error Code</th><th style='padding:5px; text-align:left;'>Root Cause</th><th style='padding:5px; text-align:left;'>Plain English Fix</th></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>#DIV/0!</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Dividing by zero or an empty cell.</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Wrap formula in <code>=IF(B2=0, 0, A2/B2)</code> or verify divisor cell has a number.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>#VALUE!</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Mathematical formula applied to text.</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Check that referenced cells contain only digits, not letters or typed symbols.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>#REF!</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>A cell referenced in the formula was deleted.</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Undo deletion (<code>Ctrl + Z</code>) or retype the formula with the correct cell.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>#NAME?</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Misspelled function name (e.g. =AVRAGE).</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Check function spelling: <code>=AVERAGE()</code>, <code>=SUM()</code>, <code>=COUNT()</code>.</td></tr>"
         "<tr><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'><b>#####</b></td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Column width is too narrow for the number.</td><td style='padding:4.5px; border-bottom:1px solid #e2e8f0;'>Double-click the column boundary line at the top to widen the column.</td></tr>"
         "</table>",
         "Pro-Tip: Always use the Formula Auditing toolbar (Trace Precedents / Trace Dependents) to visualise how formulas link across large workbooks."),

        ("Cybersecurity Incident Escalation &amp; GDPR Action Flowchart", "IT.REF3",
         "Official procedures for reporting unauthorised data access and suspected cyber incidents.",
         "cybersecurity lock shield data protection screen",
         "<div style='font-size:10.2pt; line-height:1.45;'>"
         "<p><b>Phase 1 &bull; Immediate Containment (Minutes 0&ndash;15):</b><br>"
         "&bull; Disconnect device from Wi-Fi or unplug the network cable immediately.<br>"
         "&bull; Do NOT turn off the computer (turning it off erases memory clues that IT investigators need).<br>"
         "&bull; Alert your line manager and the designated IT Security / Data Protection Officer.</p>"
         "<p><b>Phase 2 &bull; Investigation &amp; Triage (Hours 1&ndash;24):</b><br>"
         "&bull; Identify what data was exposed: Does it contain sensitive personal data (medical notes, bank details)?<br>"
         "&bull; Check login logs to see how far the breach reached.</p>"
         "<p><b>Phase 3 &bull; Legal Regulatory Disclosure (Within 72 Hours):</b><br>"
         "&bull; Under UK GDPR, high-risk personal data breaches must be reported to the <b>Information Commissioner's Office (ICO) within 72 hours</b>.<br>"
         "&bull; Notify affected customers or patients without delay if their rights and privacy are at risk.</p>"
         "</div>",
         "Legal Mandate: Fines for non-reporting under UK GDPR can reach &pound;17.5 million or 4% of global annual turnover, whichever is greater."),

        ("Workplace Digital Hygiene &amp; Device Ergonomics Audit", "IT.REF4",
         "Personal compliance audit for password security, multi-factor tokens, and postural health.",
         "office team computer meeting collaborative training",
         "<div style='font-size:10.2pt; line-height:1.45;'>"
         "<p><b>Digital Security Hygiene Checklist:</b><br>"
         "[ &nbsp; ] Passphrases consist of three random, memorable words (minimum 14 characters).<br>"
         "[ &nbsp; ] Multi-factor authentication (MFA) enabled on email, cloud drives, and internal portals.<br>"
         "[ &nbsp; ] Lock workstation screen (<code>Win + L</code>) whenever stepping away from desk.<br>"
         "[ &nbsp; ] Automatic software updates and anti-virus definitions set to auto-install overnight.<br>"
         "[ &nbsp; ] Work files saved exclusively on encrypted cloud backup drives, never on local desktop.</p>"
         "<p><b>Health &amp; Safety DSE Ergonomic Checklist:</b><br>"
         "[ &nbsp; ] Top of computer monitor positioned at eye level; distance 50&ndash;70 cm from face.<br>"
         "[ &nbsp; ] Forearms rest horizontal to desk surface; wrists remain straight during typing.<br>"
         "[ &nbsp; ] Lumbar spine supported by adjustable ergonomic backrest; feet flat on floor or footrest.<br>"
         "[ &nbsp; ] <b>20-20-20 rule implemented:</b> Every 20 minutes, look at an object 20 feet away for 20 seconds.</p>"
         "</div>",
         "Lead Instructor Endorsement: Maintaining daily digital hygiene and physical ergonomics ensures long-term career productivity and regulatory compliance.")
    ]

    it_ref_start_page = p_curr
    for i, (it_title, badge, lead, photo_kw, content_html, box_rule) in enumerate(extra_it_pages, 1):
        visual_block = (
            gdpr_escalation_flowchart()
            if badge == "IT.REF3"
            else (
                ui_shot_box(*IT_UI_SHOTS[i], height_mm=56)
                if i in IT_UI_SHOTS
                else digital_hero_image(f"it_ref{i}", height_mm=46)
            )
        )
        it_body = (
            K.page_title(it_title, kicker="National Standards &amp; Workplace IT Guide", badge=badge)
            + visual_block
            + K.box_html(content_html, title="Workplace Technical Specification &amp; Architecture")
            + K.rule_box("Core Workplace Data &amp; IT Mandate", f"<p style='margin:0;'>{box_rule}</p>")
            + K.fill_notes("Personal Implementation Notes &amp; Enterprise Protocols", 12)
        )
        pages.append(K.page(it_body, header=(BOOK, f"{badge} &bull; IT Framework"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # -------------------------------------------------------------------------
    # REFERENCE SECTION &bull; WORKED SOLUTIONS & DIRECTORY (Pages 80 to 85)
    # -------------------------------------------------------------------------
    ref_start_page = p_curr
    ref_blocks = []
    # Unit solutions
    for title_str, sol_html in ssr.DIGITAL_SKILLS_SOLUTIONS["units"]:
        ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=950))
    # Mock solutions
    for title_str, sol_html in ssr.DIGITAL_SKILLS_SOLUTIONS["mocks"]:
        ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=950))
    # Shortcuts (split at 600 chars to avoid tall columns)
    ref_blocks.extend(split_tall_ref_block("Universal Operating System &amp; Browser Shortcuts", ssr.DIGITAL_SKILLS_SHORTCUTS, max_chars=600))
    append_split_glossary_and_index(
        ref_blocks,
        ssr.DIGITAL_SKILLS_GLOSSARY, "Digital Skills &amp; Cybersecurity Glossary",
        ssr.DIGITAL_SKILLS_INDEX, "Digital Skills Curriculum Index"
    )

    ref_page_list = K.ref_pages("Solutions &amp; Shortcuts", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Practical Workflow Solutions &amp; Official Guidance",
                                cols=2, theme=cover_theme, notes_title="Candidate Error Analysis &amp; Security Checklist")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # -------------------------------------------------------------------------
    # COMPETENCY PASSPORT & CERTIFICATION (Pages 86 and 87)
    # -------------------------------------------------------------------------
    # Page 86: Competency Passport
    cm_start_page = p_curr
    cm_body = (
        K.page_title("Digital Skills Competency Passport", kicker="National Standards Mastery Audit", badge="CP")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:10.5pt; line-height:1.45;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:6px; text-align:left;'>Domain</th><th>Level</th><th>Assessment Mode</th><th>Status</th><th>Date</th></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>1. Using Devices &amp; Handling Info</td><td style='text-align:center;'>Entry 3 / Level 1</td><td style='text-align:center;'>Folder Structure Task</td><td style='text-align:center;'>[ &nbsp; ] Competent</td><td>&nbsp;</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>2. Creating &amp; Editing</td><td style='text-align:center;'>Entry 3 / Level 1</td><td style='text-align:center;'>Spreadsheet &amp; Chart</td><td style='text-align:center;'>[ &nbsp; ] Competent</td><td>&nbsp;</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>3. Communicating</td><td style='text-align:center;'>Entry 3 / Level 1</td><td style='text-align:center;'>Formal Email &amp; Calendar</td><td style='text-align:center;'>[ &nbsp; ] Competent</td><td>&nbsp;</td></tr>"
            "<tr><td style='padding:6px; border-bottom:1px solid #e2e8f0;'>4. Transacting</td><td style='text-align:center;'>Entry 3 / Level 1</td><td style='text-align:center;'>E-Commerce &amp; Form Data</td><td style='text-align:center;'>[ &nbsp; ] Competent</td><td>&nbsp;</td></tr>"
            "<tr><td style='padding:6px;'>5. Being Safe &amp; Responsible</td><td style='text-align:center;'>Entry 3 / Level 1</td><td style='text-align:center;'>Security &amp; GDPR Audit</td><td style='text-align:center;'>[ &nbsp; ] Competent</td><td>&nbsp;</td></tr>"
            "</table>",
            title="National Digital Competency Verification"
        )
        + K.cartoon_tip(get_cartoon("subi tutor writing notes"), "Subi",
                        "Retain this signed passport in your professional portfolio as evidence of digital literacy for employers and apprenticeship standards.")
        + K.fill_notes("Personal Professional Development Targets", 30)
    )
    pages.append(K.page(cm_body, header=(BOOK, "Competency Passport"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Page 87: Official Certificate
    cert_start_page = p_curr
    cert_body = (
        K.page_title("Certificate of Digital Competence", kicker="National Curriculum Milestone Sign-Off", badge="CERT")
        + digital_hero_image("cert", height_mm=58)
        + K.box_html(
            "<div style='text-align:center; padding:10px; font-size:11pt; line-height:1.55;'>"
            "<p>This certifies that</p>"
            "<p style='font-size:18pt; font-weight:bold; border-bottom:2px solid var(--accent); display:inline-block; min-width:320px; padding-bottom:4px;'>&nbsp;</p>"
            "<p>has completed the Digital Skills Entry 3 &amp; Level 1 curriculum and successfully passed all 4 mixed real-life job scenario examinations.</p>"
            "<table style='width:100%; margin-top:14px; font-size:10.2pt; border-collapse:collapse;'>"
            "<tr><td style='text-align:left;'><b>Lead Instructor:</b> Subi</td><td style='text-align:right;'><b>Date Verified:</b> _______________</td></tr>"
            "<tr><td style='text-align:left;'><b>Practical Exam Score:</b> ______ / 50</td><td style='text-align:right;'><b>Exam Centre:</b> Master Functional Skills</td></tr>"
            "</table>"
            "</div>",
            title="Master Functional Skills &bull; Certificate of Digital Competence"
        )
        + K.fill_notes("Final Examination Tips &amp; Digital Safety Reminders", 20)
    )
    pages.append(K.page(cert_body, header=(BOOK, "Competency Certificate"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # -------------------------------------------------------------------------
    # POPULATE PAGES 2 & 3 WITH COMPLETE 2-PAGE TABLE OF CONTENTS
    # -------------------------------------------------------------------------
    toc_p1_groups = [
        ("Foundation Knowledge &amp; Qualification Framework", [
            ("FM.1", "Hardware, Operating Systems &amp; Cloud Storage Architecture", "4"),
            ("FM.2", "National Curriculum Diagnostic Skills Audit &amp; Self-Assessment", "5"),
            ("FM.3", "The 5 Core DfE Skill Areas &amp; Examination Blueprint", "6"),
            ("FM.4", "Learner Competency Milestone Tracker &amp; Target Log", "7"),
        ]),
        ("10 Practical Curriculum Units &bull; All 5 DfE Domains (4 Pages Each)", [
            ("Unit 1", "Operating Systems, File Hierarchy &amp; Cloud Storage (Domain 1)", "8"),
            ("Unit 2", "Advanced Search Syntax &amp; Information Verification (Domain 1)", "12"),
            ("Unit 3", "Professional Word Processing &amp; Structured Documents (Domain 2)", "16"),
            ("Unit 4", "Spreadsheet Modelling, Formulas &amp; Functions (Domain 2)", "20"),
            ("Unit 5", "Presentation Design, Multimedia &amp; Visual Slides (Domain 2)", "24"),
            ("Unit 6", "Professional Email Etiquette, CC/BCC &amp; Data Privacy (Domain 3)", "28"),
            ("Unit 7", "Video Conferencing, Screen Sharing &amp; Online Collaboration (Domain 3)", "32"),
            ("Unit 8", "E-Commerce Navigation, Secure Payments &amp; Online Shopping (Domain 4)", "36"),
            ("Unit 9", "Public Digital Services, GOV.UK Portals &amp; Online Forms (Domain 4)", "40"),
            ("Unit 10", "Cybersecurity, Passwords, MFA &amp; UK GDPR Compliance (Domain 5)", "44"),
        ])
    ]

    toc_p2_groups = [
        ("4 Mixed Real-Life Job Mock Examinations (4 Pages Each)", [
            ("Mock 1", "Medical Practice Portal &amp; Patient Records Administration", "48"),
            ("Mock 2", "Community Food Bank Logistics &amp; Stock Tracking Spreadsheet", "52"),
            ("Mock 3", "Apprentice Training Hub &amp; E-Learning Administration", "56"),
            ("Mock 4", "Digital Library Archive &amp; Asset Loan Management", "60"),
        ]),
        ("6 Advanced Digital Software Workflow Laboratories (2 Pages Each)", [
            ("Lab 1", "Cloud Storage Architecture &amp; Access Permissions (View, Edit, Manage)", "64"),
            ("Lab 2", "Advanced Spreadsheet Modelling &amp; Data Validation Dropdowns", "66"),
            ("Lab 3", "Professional Business Correspondence, Dispute Letters &amp; Invites", "68"),
            ("Lab 4", "Cybersecurity Vulnerability Triage &amp; Phishing Incident Logging", "70"),
            ("Lab 5", "Corporate Document Processing, Alt-Text &amp; Accessible PDF Tagging", "72"),
            ("Lab 6", "Online Research, Source Reliability (CRAAP Test) &amp; Copyright", "74"),
        ]),
        ("Workplace IT Frameworks, Worked Solutions &amp; Official Certification", [
            ("IT.REF1", "Workplace File Format, Compression &amp; Extension Directory", "76"),
            ("IT.REF2", "Spreadsheet Error Diagnostics (#VALUE!, #REF!) &amp; Function Syntax", "77"),
            ("IT.REF3", "Cybersecurity Incident Escalation &amp; 72-Hour GDPR Flowchart", "78"),
            ("IT.REF4", "Workplace Digital Security Hygiene &amp; 20-20-20 Ergonomics Audit", "79"),
            ("REF.1", "Comprehensive Worked Solutions: Units 1 to 10 Practical Drills", "80"),
            ("REF.2", "Comprehensive Worked Solutions: Practical Mock Exams 1 to 4", "82"),
            ("REF.3", "Universal Operating System Shortcuts, Glossary &amp; Curriculum Index", "83"),
            ("CP", "Digital Skills Competency Passport (National Standards Sign-Off)", "86"),
            ("CERT", "Master Functional Skills Official Certificate of Digital Competence", "87"),
        ])
    ]

    pages[1] = digital_skills_toc_p1(
        "Digital Skills &bull; Digital Skills (E3 &amp; L1)",
        "Comprehensive National Standards Handbook &bull; The 5 Core Skill Areas &amp; Units 1 to 10",
        "CONTENTS",
        toc_p1_groups,
        footer=BOOK
    )

    pages[2] = digital_skills_toc_p2(
        "Digital Skills &bull; Digital Skills (E3 &amp; L1)",
        "Workplace Scenario Mock Exams, Advanced Software Labs &amp; Technical Reference Directory",
        "CONTENTS",
        toc_p2_groups,
        footer=BOOK
    )

    if (len(pages) + 1) % 2 != 0:
        pages.append(K.page(
            K.page_title("Personal Digital Skills Study Notes", kicker="Learner Revision Space", badge="NT")
            + K.fill_lines("Key Shortcuts, Software Notes &amp; Tutor Targets", gap_mm=8.5, min_mm=210),
            header=(BOOK, "Notes"), footer=BOOK, page_no=p_curr
        ))
    pages.append(K.back_cover(back_cov))

    pdf_path = DOWNLOADS / "MasterFunctionalSkills_Digital_Skills_Handbook.pdf"
    print(f"Total Pages Assembled: {len(pages)}")
    res = K.render_pdf(pages, pdf_path, theme=cover_theme, entry3=False, title="Master Functional Skills - Digital Skills Handbook")
    print(f"Rendered: {res['pdf']} ({len(pages)} pages) | Overflows: {res.get('overflow', [])}")
    return pdf_path


# =============================================================================
# 4. BKSB Remediation Workbook (A4 ~88 Pages)
# =============================================================================
def build_bksb_remediation_workbook():
    print("\n" + "="*70)
    print("BUILDING: MasterFunctionalSkills_BKSB_Remediation_Workbook.pdf")
    print("="*70)

    BOOK = "BKSB & OneAdvanced Gap-Fixing Workbook"
    front_cov = COV / "bksb_remediation_cover_page-1.png"
    back_cov = COV / "bksb_remediation_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    pages = []
    _bksb_it = iter(BKSB_PHOTOS)

    def P(kw):
        p = K.PHOTO_DIR / next(_bksb_it)
        if not p.exists():
            raise FileNotFoundError(f"Missing BKSB Remediation photo: {p}")
        return p.resolve()

    # p1: Front Cover
    pages.append(K.front_cover(front_cov))

    # Pages 2 and 3 will be populated with the 2-page TOC at the end of compilation
    pages.append("")  # Page 2: TOC Part 1 placeholder
    pages.append("")  # Page 3: TOC Part 2 placeholder

    # p4: Study Method
    p3_body = (
        K.page_title("The BKSB & OneAdvanced Gap-Fixing Method", kicker="Tutor Step-by-Step Method", badge="MT")
        + K.hero_image(P("tutor teaching adult student smiling classroom"), "Targeting the exact mistake turns repeated errors into lasting exam confidence.", 46)
        + K.box_html(
            "<div style='font-size:11.5pt; line-height:1.6;'>"
            "<p><b>Step 1 &bull; Spotting the Mistake:</b> Identify the exact maths or grammar point flagged by the online check.</p>"
            "<p><b>Step 2 &bull; Spotting Why It Went Wrong:</b> Review the golden rule and see why the wrong answer was picked.</p>"
            "<p><b>Step 3 &bull; Worked Example &amp; Tips:</b> Study the step-by-step worked example alongside Subi's tutor tips.</p>"
            "<p><b>Step 4 &bull; Independent Retry Drills:</b> Solve 3 targeted drill questions in the workbook without looking at the solutions.</p>"
            "<p><b>Step 5 &bull; Check &amp; Sign-Off:</b> Check your answers against the Stage 2 solutions and record your score on your tracker.</p>"
            "</div>",
            title="The 5-Step Gap-Fixing Routine"
        )
        + K.tip_pair("Never rush through online tests. 60% of wrong answers on BKSB stem from misreading the question, not lack of mathematical ability.",
                     "Watch out for decimal time! Entering 2.15 for 2 hours 15 minutes is the single most common mistake in functional maths.",
                     golden_title="Tutor Golden Rule", watch_title="Online Test Trap!")
        + K.fill_notes("My Personal Error Patterns &amp; Focus Areas", 22)
    )
    pages.append(K.page(p3_body, header=(BOOK, "How It Works"), footer=BOOK, page_no=4))

    # p5: Algorithmic Marking Traps
    p4_body = (
        K.page_title("Algorithmic Marking Traps &amp; Insights", kicker="Online Platform Mechanics", badge="TR")
        + K.box_html(
            "<div style='font-size:11pt; line-height:1.5;'>"
            "<p>Online diagnostic platforms like BKSB and OneAdvanced use rigid algorithmic answer-checking engines. Even if your mathematical reasoning is sound, the engine will award zero marks for any of the following input flaws:</p>"
            "<table style='width:100%; border-collapse:collapse; margin-top:8px;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:5px; text-align:left;'>Input Error</th><th style='padding:5px; text-align:left;'>What the Student Entered</th><th style='padding:5px; text-align:left;'>What the System Required</th></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Missing Pence Zero</td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>&pound;14.5</td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>&pound;14.50</b> (2 decimal places mandatory)</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Omitted Units</td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>45</td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>45 m&sup2;</b> or <b>45 kg</b> (where prompt requests units)</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>Premature Rounding</td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'>12.6</td><td style='padding:5px; border-bottom:1px solid #e2e8f0;'><b>12.67</b> (rounded intermediate numbers corrupt total)</td></tr>"
            "<tr><td style='padding:5px;'>Double Unit Symbols</td><td style='padding:5px;'>&pound;24.50</td><td style='padding:5px;'><b>24.50</b> (when &pound; symbol is already printed outside box)</td></tr>"
            "</table></div>",
            title="Why Online Platforms Mark Correct Answers Wrong"
        )
        + K.cartoon_tip(get_cartoon("subi tutor explaining"), "Subi",
                        "Look closely at the answer box! If the &pound; sign is already printed outside the text input box, DO NOT type &pound; inside the box. Typing '&pound;25.00' into a box preceded by '&pound;' causes the system to read '&pound;&pound;25.00' and mark it wrong!")
        + K.fill_notes("Personal Checklist for Online Computer Tests", 22)
    )
    pages.append(K.page(p4_body, header=(BOOK, "Algorithmic Traps"), footer=BOOK, page_no=5))

    # p6: Four Common Mistake Types
    p5_body = (
        K.page_title("Four Common Mistake Types", kicker="Why Mistakes Happen", badge="CL")
        + K.hero_image(P("adult student thinking puzzled desk study"), "Understanding why a mistake happened is the first step toward fixing it for good.", 50)
        + K.box_html(
            "<div style='display:grid; grid-template-columns:1fr 1fr; gap:12px; font-size:11pt;'>"
            "<div><b>Type A &bull; Wrong Method:</b> Picking an incorrect rule or flipping an operation (e.g. multiplying by 0.15 instead of dividing by 0.85 for reverse discount).</div>"
            "<div><b>Type B &bull; Computer Format Slip:</b> Right number, but missing pence zeros, units, or rounding makes the computer mark it wrong.</div>"
            "<div><b>Type C &bull; Missed Instruction:</b> Overlooking key words in the question (e.g. <i>'rounded to 1 decimal place'</i> or <i>'excluding VAT'</i>).</div>"
            "<div><b>Type D &bull; Arithmetic Slips:</b> Simple adding, subtracting, or copying slips under timed pressure.</div>"
            "</div>",
            title="The 4 Reasons Answers Lose Marks"
        )
        + K.rule_box("The Golden Rule of Error Logging",
                     "<p>For every red X on your screen, label whether it was Type A, B, C, or D. If Type A, study the worked fix. If Type B, note the format rule. If Type C, underline key question words.</p>")
        + K.fill_notes("My Most Frequent Mistake Type &amp; Fix Habit", 22)
    )
    pages.append(K.page(p5_body, header=(BOOK, "Mistake Types"), footer=BOOK, page_no=6))

    # p7: Score Tracker
    p6_body = (
        K.page_title("Personal Progress Tracker", kicker="Scores &amp; Progress Monitoring", badge="TR")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:9pt; text-align:center; line-height:1.25;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:2.5px; text-align:left;'>Mode</th><th style='text-align:left;'>Topic Focus</th><th>Strand</th><th>Initial BKSB</th><th>Drill 1</th><th>Drill 2</th><th>Drill 3</th><th>Status</th></tr>"
            + "".join(f"<tr><td style='padding:2px; border-bottom:1px solid #e2e8f0; text-align:left;'><b>{ssc.BKSB_MODES[i-1]['badge']}</b></td>"
                      f"<td style='border-bottom:1px solid #e2e8f0; text-align:left;'>{ssc.BKSB_MODES[i-1]['title'][:24]}...</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>{ssc.BKSB_MODES[i-1]['strand']}</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ X ]</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ &nbsp; ]</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ &nbsp; ]</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>[ &nbsp; ]</td>"
                      f"<td style='border-bottom:1px solid #e2e8f0;'>Pass</td></tr>"
                      for i in range(1, 25))
            + "</table>",
            title="The 24 Learning Milestones"
        )
        + K.fill_notes("Target Study Schedule with Tutor Subi", 14)
    )
    pages.append(K.page(p6_body, header=(BOOK, "Score Tracker"), footer=BOOK, page_no=7))

    # pp8–p55: 24 Topic Mistake Guides & Retry Drills (2 pages per mode = 48 pages)
    p_curr = 8
    bksb_mode_pages = {}
    for m_idx, mode in enumerate(ssc.BKSB_MODES, start=1):
        bksb_mode_pages[m_idx] = p_curr
        m_title = mode["title"]
        m_strand = mode["strand"]
        badge = mode["badge"]
        kw = mode["kw"]
        diag = mode["diagnosis"]
        rule = mode["golden_rule"]
        fix = mode["model_fix"]
        drills = mode["drills"]

        # Page 1 of Mode: Common Mistake Guide & Worked Model Fix
        p1_b = (
            K.page_title(f"Mode {m_idx} &bull; {m_title}", kicker=f"Common Mistake Guide &bull; Strand: {m_strand}", badge=badge)
            + K.hero_image(P(kw), f"Spot and Fix This Common Mistake: {m_title}", 48)
            + K.box_html(
                f"<div style='font-size:10.5pt; line-height:1.45;'>{diag}</div>",
                title="Why Learners Lose Marks Here"
            )
            + K.rule_box(f"Golden Rule &bull; Mode {m_idx}", f"<p style='margin:0;'>{rule}</p>")
            + K.box_html(
                f"<div style='font-size:10pt; line-height:1.4;'>{fix}</div>",
                title="Tutor Worked Model Fix"
            )
            + K.fill_notes("Personal Recovery Notes &amp; Golden Rule Summary", 18)
        )
        pages.append(K.page(p1_b, header=(BOOK, f"Mode {m_idx} &bull; Guide"), footer=BOOK, page_no=p_curr))
        p_curr += 1

        # Page 2 of Mode: Retry & Master Drills (3 independent drills)
        d1_extra = ""
        grid_mm = 22
        if m_idx == 10:
            grid_mm = 13
            d1_extra = (
                "<div style='text-align:center; margin:1.5mm 0 1mm 0;'>"
                "<svg viewBox='0 0 260 165' style='width:68mm; height:43mm; background:#fff; border:1px solid #cbd5e1; border-radius:4px;'>"
                "<polygon points='46,16 116,16 116,72 214,72 214,142 46,142' fill='#dcfce7' stroke='#166534' stroke-width='2.2'/>"
                "<line x1='116' y1='72' x2='116' y2='142' stroke='#15803d' stroke-width='1.2' stroke-dasharray='4,3'/>"
                "<text x='38' y='83' font-size='11' font-weight='700' fill='#0f172a' text-anchor='end'>9 m</text>"
                "<text x='81' y='12' font-size='11' font-weight='700' fill='#0f172a' text-anchor='middle'>5 m</text>"
                "<text x='122' y='48' font-size='11' font-weight='700' fill='#0f172a' text-anchor='start'>4 m</text>"
                "<text x='165' y='67' font-size='11' font-weight='700' fill='#0f172a' text-anchor='middle'>7 m</text>"
                "<text x='220' y='111' font-size='11' font-weight='700' fill='#0f172a' text-anchor='start'>5 m</text>"
                "<text x='130' y='157' font-size='11' font-weight='700' fill='#0f172a' text-anchor='middle'>12 m</text>"
                "</svg></div>"
            )

        def _drill_space(lbl: str) -> str:
            if m_idx <= 16:
                return K.fill_grid(lbl, min_mm=grid_mm)
            return K.fill_lines(lbl.replace("Working Grid", "Written Answer"), gap_mm=8.0, min_mm=20)

        p2_b = (
            K.page_title(f"Mode {m_idx} &bull; Retry &amp; Master Drills", kicker="Independent Practice Booklets &bull; Stage 1 Check", badge=f"{badge}.R")
            + exam_box(f"Drill {m_idx}.1: {drills[0]}{d1_extra}", marks=3)
            + _drill_space(f"Your Working Grid &bull; Drill {m_idx}.1")
            + exam_box(f"Drill {m_idx}.2: {drills[1]}", marks=3)
            + _drill_space(f"Your Working Grid &bull; Drill {m_idx}.2")
            + exam_box(f"Drill {m_idx}.3: {drills[2]}", marks=4)
            + _drill_space(f"Your Working Grid &bull; Drill {m_idx}.3")
            + K.box_html(
                f"<div style='display:flex; justify-content:space-between; font-weight:bold; font-size:11pt;'>"
                f"<span>Drills Completed: [ &nbsp; ] All 3 Correct</span>"
                f"<span>Self-Check Score: _____ / 10</span>"
                f"<span>Mode {m_idx} Mastered: [ &nbsp; ] YES</span>"
                f"</div>",
                title="Candidate Mastery Sign-Off"
            )
        )
        pages.append(K.page(p2_b, header=(BOOK, f"Mode {m_idx} &bull; Retry Drills"), footer=BOOK, page_no=p_curr))
        p_curr += 1

    # pp55–p62: 8 Specialist Interface & Rapid Diagnostic Workshops (8 pages)
    spec_workshops = [
        ("Online Drop-down Selectors &amp; Multi-Field Entry", "ws1",
         "Eliminating navigation and data entry errors in digital test portals.",
         "office worker computer monitor keyboard typing",
         "<b>Drop-down Mechanics:</b> Many BKSB and Pearson onscreen tests require selecting units or qualifiers from a secondary drop-down list. If you compute the correct number but leave the drop-down on default, the algorithm marks the entire question zero.<br>"
         "<b>Verification Step:</b> Always read the question sentence aloud to confirm the selected drop-down word matches grammatical context.<br>"
         "<b>Multi-Field Tab Traps:</b> Use the mouse to click directly into each input box rather than pressing Tab.",
         "Practice Drill: A financial scenario asks for annual gross salary and monthly take-home pay across two separate fields. Enter both with exact pence format."),
        ("Coordinate Plotting &amp; Graph Scale Interpretation", "ws2",
         "Mastering interactive chart tools and grid calibration on screen.",
         "architectural blueprint drafting pencil ruler",
         "<b>Digital Graph Interfaces:</b> When clicking to plot a point on an interactive scatter graph, zoom in if possible to ensure the crosshairs align with grid intersections.<br>"
         "<b>Axis Calibration Traps:</b> Always check what each small square represents (e.g. 5 small squares = 10 units means 1 square = 2 units, NOT 1 unit!).",
         "Practice Drill: Identify the scale calibration of a grid where 4 squares represent 50 litres of fuel. Determine the exact value represented by 7 squares."),
        ("Formula Entry Syntax &amp; Mathematical Keypads", "ws3",
         "Translating written mathematical working into digital exam input boxes.",
         "calculator accounting finance numbers calculation",
         "<b>Digital Math Keypads:</b> When an online exam asks for an equation or check, use standard characters: <code>*</code> or <code>x</code> for multiply, <code>/</code> for divide, <code>^</code> or superscript for powers.<br>"
         "<b>Parentheses Rule:</b> Always enclose compound operations in brackets: <code>(45 + 15) / 2 = 30</code>, whereas <code>45 + 15 / 2 = 52.5</code>.",
         "Practice Drill: Express the mathematical check for 28 &times; 14 = 392 using reverse division in digital input format."),
        ("Drag-and-Drop Matching &amp; Sequence Ordering", "ws4",
         "Navigating kinetic UI questions without accidental placement errors.",
         "computer programmer code software development screen",
         "<b>Drag-and-Drop Mechanics:</b> Ensure the dragged box snaps into the target slot with a visual highlight border before releasing the mouse button.<br>"
         "<b>Sequence Questions:</b> Re-read the full sequence from start to finish after placing all items to verify logical chronological flow.",
         "Practice Drill: Arrange four stages of an emergency workplace evacuation procedure into chronological sequence."),
        ("Rapid Diagnostic Challenge &bull; Part 1 (Maths Number &amp; Finance)", "ws5",
         "Timed 10-minute quick practice sprint across high-frequency number traps.",
         "business finance money calculator currency desk",
         "<b>Rapid Challenge 1:</b> Work out 15% discount on &pound;460.<br>"
         "<b>Rapid Challenge 2:</b> An invoice is &pound;750 + 20% VAT. Calculate gross payable.<br>"
         "<b>Rapid Challenge 3:</b> Share &pound;960 in the ratio 3:5.<br>"
         "<b>Rapid Challenge 4:</b> Convert 3 hours 36 minutes to decimal hours.",
         "Your Working Grid &bull; Rapid Sprint 1"),
        ("Rapid Diagnostic Challenge &bull; Part 2 (Maths Measures &amp; Geometry)", "ws6",
         "Timed 10-minute quick practice sprint across compound units and shapes.",
         "construction engineer site surveyor measuring tape",
         "<b>Rapid Challenge 1:</b> Calculate area of circle with diameter 8 m (&pi; = 3.14).<br>"
         "<b>Rapid Challenge 2:</b> Van travels 150 miles at 50 mph. Find travel time.<br>"
         "<b>Rapid Challenge 3:</b> Cylinder radius 1 m, height 3 m. Calculate volume in litres.<br>"
         "<b>Rapid Challenge 4:</b> Ladder height 4 m, base 3 m. Calculate ladder length.",
         "Your Working Grid &bull; Rapid Sprint 2"),
        ("Rapid Diagnostic Challenge &bull; Part 3 (English SPaG &amp; Punctuation)", "ws7",
         "Timed 10-minute quick practice sprint across high-frequency grammar traps.",
         "writing document contract legal notes fountain pen",
         "<b>Rapid Challenge 1:</b> Fix the comma splice: 'The report was late, the data was accurate.'<br>"
         "<b>Rapid Challenge 2:</b> Insert apostrophe: 'The trainees tools were inspected.'<br>"
         "<b>Rapid Challenge 3:</b> Correct the homophone: 'Their going to collect there passes.'<br>"
         "<b>Rapid Challenge 4:</b> Eliminate the contraction: 'We couldn't verify the records.'",
         "Your Working Grid &bull; Rapid Sprint 3"),
        ("Rapid Diagnostic Challenge &bull; Part 4 (English Reading &amp; Synthesis)", "ws8",
         "Timed 10-minute quick practice sprint across bias and comparison questions.",
         "student studying books library academic reading",
         "<b>Rapid Challenge 1:</b> Identify one fact and one opinion in a transport press release.<br>"
         "<b>Rapid Challenge 2:</b> Explain the implicit meaning of 'kicking the problem into the long grass'.<br>"
         "<b>Rapid Challenge 3:</b> Write a comparative sentence contrasting Text A and Text B using 'Whereas'.<br>"
         "<b>Rapid Challenge 4:</b> Identify two organisational features in a guidance brochure.",
         "Your Working Grid &bull; Rapid Sprint 4")
    ]

    bksb_ws_start_page = p_curr
    for ws_title, badge, lead, photo_kw, theory_html, drill_title in spec_workshops:
        ws_space = (
            K.fill_grid("Your Working Grid &bull; Challenge Solution", min_mm=45)
            if badge in ("ws2", "ws3", "ws5", "ws6")
            else K.fill_lines("Your Written Response &bull; Challenge Solution", gap_mm=8.5, min_mm=45)
        )
        ws_body = (
            K.page_title(ws_title, kicker="Online Question Format &amp; Rapid Practice Sprint", badge=badge.upper())
            + K.hero_image(P(photo_kw), lead, 48)
            + K.box_html(f"<div style='font-size:10.5pt; line-height:1.45;'>{theory_html}</div>", title="Key Steps &amp; Quick Tips")
            + K.box_html(f"<div style='font-size:11pt; font-weight:bold; color:var(--accent);'>{drill_title}</div>", title="Practice Question")
            + ws_space
        )
        pages.append(K.page(ws_body, header=(BOOK, "Quick Practice"), footer=BOOK, page_no=p_curr))
        p_curr += 1
    # pp63–p78: 4 Full Sectional Practice Papers (16 pages)
    bksb_dp_start_page = p_curr
    for paper in ssc.BKSB_PAPERS:
        p_title = paper["title"]
        badge = paper["badge"]
        dp_q_num = 1
        for p_page in paper["pages"]:
            stim_items = [q for q in p_page["questions"] if q.get("marks", 0) == 0]
            marked_items = [q for q in p_page["questions"] if q.get("marks", 0) > 0]
            if badge == "DP4":
                if marked_items:
                    t_item = marked_items[0]
                    content_blocks = (
                        K.box_html(f"<div style='font-size:10pt; line-height:1.4;'>{t_item['q']}</div>",
                                   title=f"Writing Task Brief [{t_item['marks']} Marks]")
                        + K.fill_lines("Planning Box (Audience, Purpose, Layout &amp; Key Points)", gap_mm=7.5, min_mm=26)
                        + K.fill_lines("Your Written Response (Part 1)", gap_mm=8.0, min_mm=65)
                    )
                else:
                    s_html = "".join(f"<p style='margin:0 0 4px 0; font-size:10pt;'>{q['q']}</p>" for q in stim_items)
                    content_blocks = (
                        K.box_html(s_html, title="Continue &amp; Proofread Your Response")
                        + K.fill_lines("Your Written Response (Continued)", gap_mm=8.0, min_mm=135)
                    )
            elif stim_items and not marked_items:
                s_html = "".join(f"<div style='font-size:9.8pt; line-height:1.38; margin-bottom:4px;'>{q['q']}</div>" for q in stim_items)
                content_blocks = (
                    K.box_html(s_html, title="Reading Source Text")
                    + K.fill_lines("Key Facts, Notes &amp; Evidence Quotes", gap_mm=8.5, min_mm=36)
                )
            else:
                q_stack_items = [
                    {
                        "q": re.sub(r"^<b>Question\s+\d+:</b>\s*", "", q_item["q"]),
                        "marks": q_item.get("marks", 0),
                    }
                    for q_item in marked_items
                ]
                is_maths_dp = badge in ("DP1", "DP2")
                content_blocks = K.practice_stack(
                    q_stack_items,
                    start=dp_q_num,
                    grid=is_maths_dp,
                    fill=True,
                    answer_label=("Answer:" if is_maths_dp else None),
                )
                dp_q_num += len(q_stack_items)

            p_body = (
                K.page_title(f"{p_title} &bull; {p_page['subtitle']}", kicker="Timed Practice Paper", badge=badge)
                + K.box_html(f"<div style='font-size:9.5pt; line-height:1.35;'>{p_page['intro']}</div>", title="Instructions &amp; Permitted Equipment")
                + content_blocks
            )
            pages.append(K.page(p_body, header=(BOOK, f"{badge} &bull; Timed Practice"), footer=BOOK, page_no=p_curr))
            p_curr += 1


    # pp63–p82: Back matter reference section (via K.ref_pages)
    ref_start_page = p_curr
    ref_blocks = []
    # Solutions for all 24 Modes
    for m_idx in range(1, 25):
        for title_str, sol_html in ssr.BKSB_STAGE2_SOLUTIONS[m_idx]:
            ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=950))
    # Solutions for 4 Diagnostic Papers
    for p_num in range(1, 5):
        for title_str, sol_html in ssr.BKSB_PAPERS_SOLUTIONS.get(p_num, []):
            ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=950))
    # Solutions for Workshops WS1–WS8
    for title_str, sol_html in getattr(ssr, "BKSB_WORKSHOP_SOLUTIONS", []):
        ref_blocks.extend(split_tall_ref_block(title_str, sol_html, max_chars=950))
    # Golden rules
    ref_blocks.extend(split_tall_ref_block("Master Golden Rules Directory", ssr.BKSB_GOLDEN_RULES, max_chars=950))
    append_split_glossary_and_index(
        ref_blocks,
        ssr.BKSB_GLOSSARY, "Key Terms &amp; Test Format Glossary",
        ssr.BKSB_INDEX, "Gap-Fixing &amp; Topic Index"
    )

    ref_page_list = K.ref_pages("Worked Solutions &amp; Directory", ref_blocks,
                                BOOK, start_page=p_curr, subtitle="Complete Step-by-Step Worked Models for All 72 Retry Drills &amp; Practice Tasks",
                                cols=2, theme=cover_theme, notes_title="Error Notes &amp; Golden Rule Checklist")
    pages.extend(ref_page_list)
    p_curr += len(ref_page_list)

    # Progress Check Log & Certificate
    rl_start_page = p_curr
    rl_body = (
        K.page_title("Progress Check Log", kicker="Learning Progress Review", badge="LG")
        + K.box_html(
            "<table style='width:100%; border-collapse:collapse; font-size:10.5pt; text-align:center; line-height:1.4;'>"
            "<tr style='background:#f1f5f9;'><th style='padding:5px; text-align:left;'>Assessment Milestone</th><th>Initial Working Level</th><th>Post-Workbook Level</th><th>Target Functional Level</th><th>Sign-Off</th></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0; text-align:left;'>BKSB Starting Checks</td><td>Level 1 (42%)</td><td>Level 2 (84%)</td><td>Level 2 Pass</td><td>Subi</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0; text-align:left;'>OneAdvanced Progress Check 1</td><td>Level 1 Borderline</td><td>Level 2 Secure</td><td>Level 2 Pass</td><td>Subi</td></tr>"
            "<tr><td style='padding:5px; border-bottom:1px solid #e2e8f0; text-align:left;'>OneAdvanced Progress Check 2</td><td>Level 2 Emerging</td><td>Level 2 High Pass</td><td>Level 2 Pass</td><td>Subi</td></tr>"
            "<tr><td style='padding:5px; text-align:left;'>Final Exam Readiness Audit</td><td>Level 2 Secure</td><td>Level 2 Distinction</td><td>Level 2 Pass</td><td>Subi</td></tr>"
            "</table>",
            title="Your Progress Record"
        )
        + K.cartoon_tip(get_cartoon("subi tutor writing notes"), "Subi",
                        "Celebrate your progress! Moving from Level 1 Emerging to Level 2 Secure shows real progress in fixing core maths and English gaps.")
        + K.fill_notes("Personal Reflections &amp; Future Learning Targets", 18)
    )
    pages.append(K.page(rl_body, header=(BOOK, "Progress Log"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Certificate
    cert_start_page = p_curr
    cert_body = (
        K.page_title("Certificate of Completion", kicker="Workbook Sign-Off", badge="CERT")
        + K.hero_image(P("adult student graduation diploma celebration success"), "Fixing common mistakes builds lasting exam confidence.", 50)
        + K.box_html(
            "<div style='text-align:center; padding:10px; font-size:11.5pt; line-height:1.5;'>"
            "<p style='margin:0 0 4px 0;'>This certifies that</p>"
            "<p style='font-size:16pt; font-weight:bold; border-bottom:2px solid var(--accent); display:inline-block; min-width:300px; padding-bottom:3px; margin:4px 0;'>&nbsp;</p>"
            "<p style='margin:4px 0;'>has completed all 24 High-Frequency Mistake Guides and demonstrated Level 2 readiness on independent retry drills.</p>"
            "<table style='width:100%; margin-top:12px; font-size:10.5pt; border-collapse:collapse;'>"
            "<tr><td style='text-align:left;'><b>Lead Tutor:</b> Subi</td><td style='text-align:right;'><b>Date Verified:</b> _______________</td></tr>"
            "<tr><td style='text-align:left;'><b>Practice Score:</b> 72 / 72 Drills</td><td style='text-align:right;'><b>Exam Centre:</b> Master Functional Skills</td></tr>"
            "</table>"
            "</div>",
            title="Master Functional Skills &bull; Certificate of Completion"
        )
        + K.fill_notes("Final Examination Tips &amp; Golden Rule Memory Reminders", 18)
    )
    pages.append(K.page(cert_body, header=(BOOK, "Mastery Certificate"), footer=BOOK, page_no=p_curr))
    p_curr += 1

    # Populate Pages 2 & 3 with Complete 2-Page Table of Contents (Dynamic Page Numbers)
    bksb_math_modes = [
        (m["badge"], m["title"], str(bksb_mode_pages[i + 1]))
        for i, m in enumerate(ssc.BKSB_MODES[:16])
    ]
    bksb_eng_modes = [
        (m["badge"], m["title"], str(bksb_mode_pages[16 + i + 1]))
        for i, m in enumerate(ssc.BKSB_MODES[16:])
    ]
    bksb_ws_rows = [
        (badge.upper(), ws_t.split("&bull;")[-1].strip(), str(bksb_ws_start_page + i))
        for i, (ws_t, badge, *_) in enumerate(spec_workshops)
    ]
    bksb_dp_rows = [
        (p["badge"], p["title"].split(": ")[-1], str(bksb_dp_start_page + i*4))
        for i, p in enumerate(ssc.BKSB_PAPERS)
    ]

    toc_p1_groups = [
        ("Getting Started &amp; Study Method", [
            ("FM.1", "The 5-Step Gap-Fixing Routine &amp; Study Guide", "4"),
            ("FM.2", "Computer Marking Traps &amp; Online Answer Format", "5"),
            ("FM.3", "Four Common Mistake Types &amp; How to Spot Them", "6"),
            ("FM.4", "Personal Progress Tracker &amp; Study Schedule", "7"),
        ]),
        ("Mathematics High-Frequency Failure Modes (M01–M16 &bull; 2 Pages Each)", bksb_math_modes),
    ]

    toc_p2_groups = [
        ("English SPaG &amp; Reading Failure Modes (E17–E24 &bull; 2 Pages Each)", bksb_eng_modes),
        ("Online Format &amp; Quick Practice Sprints (1 Page Each)", bksb_ws_rows),
        ("Timed Practice Papers, Worked Solutions &amp; Sign-Off", bksb_dp_rows + [
            ("REF.1", "Stage 2 Step-by-Step Worked Models for All 72 Retry Drills &amp; Sprints", str(ref_start_page)),
            ("REF.2", "Master Golden Rules, Glossary &amp; Topic Index", str(ref_start_page + max(1, len(ref_page_list) - 2))),
            ("LOG", "Progress Check Log", str(rl_start_page)),
            ("CERT", "Master Functional Skills Official Certificate of Completion", str(cert_start_page)),
        ]),
    ]

    pages[1] = bksb_toc_p1(
        "BKSB &amp; OneAdvanced &bull; Gap-Fixing Workbook",
        "Targeted Practice Workbook &bull; Part 1: Study Method &amp; Mathematics Modes",
        "CONTENTS",
        toc_p1_groups,
        footer=BOOK
    )

    pages[2] = bksb_toc_p2(
        "BKSB &amp; OneAdvanced &bull; Gap-Fixing Workbook",
        "Part 2: English Literacy Modes, Rapid Sprints, Practice Papers &amp; Worked Solutions",
        "CONTENTS",
        toc_p2_groups,
        footer=BOOK
    )

    # Keep duplex even page count before back cover
    if (len(pages) + 1) % 2 != 0:
        pages.append(K.page(
            K.page_title("Personal Gap-Fixing Study Notes", kicker="Learner Revision Space", badge="NT")
            + K.fill_lines("Extra Golden Rules, Tricky Questions &amp; Tutor Targets", gap_mm=8.5, min_mm=210),
            header=(BOOK, "Notes"), footer=BOOK, page_no=p_curr
        ))
    pages.append(K.back_cover(back_cov))
    pdf_path = DOWNLOADS / "MasterFunctionalSkills_BKSB_Remediation_Workbook.pdf"
    print(f"Total Pages Assembled: {len(pages)}")
    res = K.render_pdf(pages, pdf_path, theme=cover_theme, entry3=False, title="Master Functional Skills - BKSB & OneAdvanced Gap-Fixing Workbook")
    print(f"Rendered: {res['pdf']} ({len(pages)} pages) | Overflows: {res.get('overflow', [])}")
    return pdf_path

# =============================================================================
# Main Dispatcher
# =============================================================================
def main():
    import argparse
    parser = argparse.ArgumentParser(description="Build Master Functional Skills Specialist Suite (A4)")
    parser.add_argument("--book", choices=["maths_l2", "english_l2", "digital", "bksb", "all"], default="all",
                        help="Select publication to build")
    args = parser.parse_args()

    books_to_build = []
    if args.book in ("maths_l2", "all"):
        books_to_build.append(("Mock Pack Maths L2", build_mock_maths_l2))
    if args.book in ("english_l2", "all"):
        books_to_build.append(("Mock Pack English L2", build_mock_english_l2))
    if args.book in ("digital", "all"):
        books_to_build.append(("Digital Skills Handbook", build_digital_skills_handbook))
    if args.book in ("bksb", "all"):
        books_to_build.append(("BKSB & OneAdvanced Gap-Fixing Workbook", build_bksb_remediation_workbook))

    generated_pdfs = []
    for name, builder_fn in books_to_build:
        print(f"\nStarting build: {name}")
        pdf = builder_fn()
        generated_pdfs.append(pdf)

    print("\n" + "="*70)
    print("SPECIALIST SUITE BUILD COMPLETE! Run sync_and_sample.py to sync and create previews.")
    print("="*70)
    for p in generated_pdfs:
        print(f"  - {p.name}")

if __name__ == "__main__":
    main()
