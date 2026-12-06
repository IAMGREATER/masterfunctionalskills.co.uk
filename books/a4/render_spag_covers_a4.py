#!/usr/bin/env python3
"""
books/a4/render_spag_covers_a4.py
=============================================================================
Generates redesigned A4 front & back covers for all 3 SPaG Guides (L2, L1, E3)
matching the bold READING / MATHEMATICS cover hierarchy, plus plain-English
copy, and refreshes the 4 SPaG 3D book mockups in assets/img/books/.

Outputs:
  - scratch/book_build_v2/spag_{l2,l1,e3}_mastery_cover.{html,pdf}
  - scratch/book_build_v2/spag_mastery_cover.{html,pdf}
  - assets/img/books/spag_{l2,l1,e3}_mastery_cover-01.png & -02.png (150 DPI)
  - assets/img/books/spag_mastery_cover_page-1.png & -2.png (150 DPI)
  - assets/img/books/3d_spag_{l2,l1,e3}_mastery.png & 3d_spag_mastery.png
=============================================================================
"""

import os
import shutil
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent.parent
BOOKS_IMG_DIR = PROJECT_DIR / "assets" / "img" / "books"
SCRATCH_DIR = PROJECT_DIR / "scratch" / "book_build_v2"
CHROME_BIN = "/usr/lib/chromium/chromium"
PHOTO_PATH = Path("/home/subi/Nextcloud/NVMe469GB/Work/Pearson Writing Guide/Cover Mockups/cover_writing_hands.jpg")

SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
BOOKS_IMG_DIR.mkdir(parents=True, exist_ok=True)


SPAG_COVERS = [
    {
        "stem": "spag_l2_mastery_cover",
        "mock_out": "3d_spag_l2_mastery.png",
        "level_badge": "LEVEL 2",
        "edition_pill": "SPELLING & GRAMMAR &bull; STEP-BY-STEP GUIDE",
        "title_1": "SPELLING, PUNCTUATION",
        "title_2": "&amp; GRAMMAR GUIDE",
        "subtitle": "Clear rules and practice for spelling, punctuation and grammar at Level 2",
        "pills": ["Tricky Spellings", "Full Punctuation", "Proofreading Practice", "Full Answer Key"],
        "footer_spec": "COVERS ALL UK LEVEL 2 EXAM TOPICS",
        "footer_ed": "OFFICIAL STUDY GUIDE",
        "bg_css": "radial-gradient(circle at 80% 20%, #581c87 0%, #3b0764 50%, #1e0338 100%)",
        "bg_flat": "#3b0764",
        "accent": "#fbbf24",
        "accent_soft": "#fde68a",
        "badge_text": "#3b0764",
        "spine_rgb": (59, 7, 100),
        "spine_accent_rgb": (251, 191, 36),
        "back_headline": "Everything you need for spelling, punctuation and grammar at Level 2",
        "back_desc": "Written in plain, everyday English for adult learners and apprentices preparing for Level 2 English Writing. Each topic puts simple rules on the left page and real-life practice on the right page.",
        "back_features": [
            ("Easy 2-Page Layout:", "Clear rules and worked examples on the left; step-by-step practice on the right."),
            ("Dyslexia-Friendly Pages:", "Soft cream background and clear Lexend text designed to reduce glare and eye strain."),
            ("Real-Life Proofreading:", "Spot and fix mistakes in everyday work emails, letters, notices, and reports."),
            ("Full Answer Key:", "Complete answers and helpful tips for every task, drill, and practice paper."),
        ],
        "isbn": "978-1-912345-85-2",
    },
    {
        "stem": "spag_l1_mastery_cover",
        "mock_out": "3d_spag_l1_mastery.png",
        "level_badge": "LEVEL 1",
        "edition_pill": "SPELLING & GRAMMAR &bull; STEP-BY-STEP GUIDE",
        "title_1": "SPELLING, PUNCTUATION",
        "title_2": "&amp; GRAMMAR GUIDE",
        "subtitle": "Clear rules and practice for spelling, punctuation and grammar at Level 1",
        "pills": ["Spelling Rules", "Clear Sentences", "Everyday Punctuation", "Full Answer Key"],
        "footer_spec": "COVERS ALL UK LEVEL 1 EXAM TOPICS",
        "footer_ed": "OFFICIAL STUDY GUIDE",
        "bg_css": "radial-gradient(circle at 80% 20%, #047857 0%, #064e3b 50%, #022c22 100%)",
        "bg_flat": "#064e3b",
        "accent": "#34d399",
        "accent_soft": "#fde68a",
        "badge_text": "#064e3b",
        "spine_rgb": (6, 78, 59),
        "spine_accent_rgb": (52, 211, 153),
        "back_headline": "Everything you need for spelling, punctuation and grammar at Level 1",
        "back_desc": "Built for learners preparing for Level 1 Functional Skills English Writing. Clear, friendly explanations and realistic workplace tasks help you write accurate sentences and pass with confidence.",
        "back_features": [
            ("Easy 2-Page Layout:", "Clear rules and worked examples on the left; step-by-step practice on the right."),
            ("Dyslexia-Friendly Pages:", "Soft cream background and clear Lexend text designed to reduce glare and eye strain."),
            ("Real-Life Proofreading:", "Spot and fix everyday mistakes in emails, messages, letters, and workplace notes."),
            ("Full Answer Key:", "Complete answers and helpful tips for every task, drill, and practice paper."),
        ],
        "isbn": "978-1-912345-84-5",
    },
    {
        "stem": "spag_e3_mastery_cover",
        "mock_out": "3d_spag_e3_mastery.png",
        "level_badge": "ENTRY 3",
        "edition_pill": "SPELLING & GRAMMAR &bull; STEP-BY-STEP GUIDE",
        "title_1": "SPELLING, PUNCTUATION",
        "title_2": "&amp; GRAMMAR GUIDE",
        "subtitle": "Clear, step-by-step spelling, punctuation and sentence skills for Entry 3",
        "pills": ["Spelling Patterns", "Sentence Punctuation", "Simple Grammar", "Full Answer Key"],
        "footer_spec": "COVERS ALL UK ENTRY 3 EXAM TOPICS",
        "footer_ed": "OFFICIAL STUDY GUIDE",
        "bg_css": "radial-gradient(circle at 80% 20%, #9a3412 0%, #7c2d12 50%, #431407 100%)",
        "bg_flat": "#7c2d12",
        "accent": "#fbbf24",
        "accent_soft": "#fde68a",
        "badge_text": "#7c2d12",
        "spine_rgb": (124, 45, 18),
        "spine_accent_rgb": (245, 158, 11),
        "back_headline": "Everything you need to build strong spelling, punctuation and sentence skills",
        "back_desc": "Designed especially for Entry 3 learners building confidence in English Writing. Short, friendly lessons and everyday examples help you master capitals, full stops, commas, and key spellings.",
        "back_features": [
            ("Easy 2-Page Layout:", "Clear rules and worked examples on the left; step-by-step practice on the right."),
            ("Dyslexia-Friendly Pages:", "Soft cream background and clear Lexend text designed to reduce glare and eye strain."),
            ("Real-Life Proofreading:", "Practise spotting and fixing mistakes in short emails, signs, and everyday notes."),
            ("Full Answer Key:", "Complete answers and helpful tips for every task, drill, and practice paper."),
        ],
        "isbn": "978-1-912345-83-8",
    },
    {
        "stem": "spag_mastery_cover",
        "mock_out": "3d_spag_mastery.png",
        "level_badge": "LEVELS 1 & 2",
        "edition_pill": "SPELLING & GRAMMAR &bull; COMPLETE HANDBOOK",
        "title_1": "SPELLING, PUNCTUATION",
        "title_2": "&amp; GRAMMAR GUIDE",
        "subtitle": "Clear rules, punctuation tips and proofreading practice for Levels 1 &amp; 2",
        "pills": ["25 Core Units", "150+ Drills", "Proofreading Practice", "Full Answer Key"],
        "footer_spec": "COVERS ALL UK LEVEL 1 &amp; 2 EXAM TOPICS",
        "footer_ed": "OFFICIAL STUDY GUIDE",
        "bg_css": "radial-gradient(circle at 80% 20%, #6b21a8 0%, #3b0764 55%, #1e0338 100%)",
        "bg_flat": "#3b0764",
        "accent": "#fbbf24",
        "accent_soft": "#fde68a",
        "badge_text": "#3b0764",
        "spine_rgb": (59, 7, 100),
        "spine_accent_rgb": (251, 191, 36),
        "back_headline": "Build accurate spelling, punctuation and grammar across Levels 1 &amp; 2",
        "back_desc": "Almost half of the marks in Functional Skills English Writing depend on spelling, punctuation, and grammar. This plain-English handbook breaks every rule down into simple steps with before-and-after examples.",
        "back_features": [
            ("25 Targeted Grammar Units:", "Fix comma splices, run-on sentences, apostrophes, homophones, and verb tenses."),
            ("Clear Punctuation Rules:", "Simple guides for full stops, commas, colons, apostrophes, and speech marks."),
            ("150+ Quick Practice Drills:", "Hands-on practice tasks to spot and correct common mistakes fast."),
            ("Pre-Exam Checklists:", "A quick 5-minute checking routine so you never lose easy marks on exam day."),
        ],
        "isbn": "978-1-912345-85-2",
        "page_suffix": "_page",
    },
]


def build_cover_html(cfg: dict) -> str:
    photo_uri = PHOTO_PATH.resolve().as_uri()
    pat_id = f"pat_{cfg['stem']}"
    pills_html = "".join(f'<div class="pill-badge">{p}</div>' for p in cfg["pills"])
    feat_html = "".join(
        f'<div class="feature-item"><span class="feature-bullet">&#10004;</span>'
        f'<span><b>{bold}</b> {rest}</span></div>'
        for bold, rest in cfg["back_features"]
    )
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>{cfg['level_badge']} Spelling, Punctuation &amp; Grammar Cover</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@700;800;900&family=Oswald:wght@400;500;600;700&family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<style>
@page {{ size: 210mm 297mm; margin: 0; }}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{
  margin: 0;
  padding: 0;
  font-family: 'Open Sans', Arial, sans-serif;
  background: {cfg['bg_flat']};
  color: #ffffff;
  -webkit-font-smoothing: antialiased;
}}
.cover-page {{
  width: 210mm;
  height: 297mm;
  page-break-after: always;
  break-after: page;
  position: relative;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 18mm 18mm 16mm 18mm;
  overflow: hidden;
  background: {cfg['bg_css']};
}}
.cover-page::before {{
  content: "";
  position: absolute;
  top: -120px;
  right: -120px;
  width: 450px;
  height: 450px;
  background: radial-gradient(circle, rgba(255, 229, 0, 0.14) 0%, transparent 70%);
  pointer-events: none;
}}
.front-top {{
  position: relative;
  z-index: 2;
  padding-top: 2mm;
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
  color: {cfg['accent']};
}}
.series-sub {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  font-size: 8.5pt;
  letter-spacing: 1.8px;
  text-transform: uppercase;
  color: #ffffff;
  opacity: 0.92;
}}
.level-badge {{
  background: {cfg['accent']};
  color: {cfg['badge_text']};
  padding: 6px 18px;
  border-radius: 20px;
  font-family: 'Montserrat', sans-serif;
  font-weight: 900;
  font-size: 9.5pt;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  box-shadow: 0 4px 12px rgba(0,0,0,0.22);
}}
.edition-pill {{
  display: inline-block;
  margin: 8px 0 0 0;
  padding: 4px 14px;
  border-radius: 4px;
  border: 1px solid {cfg['accent']};
  background: rgba(0,0,0,0.3);
  color: {cfg['accent']};
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 8pt;
  letter-spacing: 1.2px;
  text-transform: uppercase;
}}
.knockout-container {{
  width: 100%;
  margin: 1mm 0;
  position: relative;
  z-index: 2;
}}
.knockout-svg {{
  width: 100%;
  height: 94mm;
  display: block;
  overflow: visible;
}}
.front-mid {{
  position: relative;
  z-index: 2;
  margin-bottom: 3mm;
}}
.title-group {{
  margin: 0;
  text-align: left;
}}
.main-title-1 {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 900;
  font-size: 35pt;
  line-height: 1.02;
  letter-spacing: 0.4px;
  text-transform: uppercase;
  color: #ffffff;
  margin: 0;
  white-space: nowrap;
}}
.main-title-2 {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 33pt;
  line-height: 1.06;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  color: {cfg['accent_soft']};
  margin: 4px 0 0 0;
  white-space: nowrap;
}}
.subtitle {{
  font-family: 'Open Sans', Arial, sans-serif;
  font-size: 13pt;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.94);
  margin: 12px 0 0 0;
  line-height: 1.38;
  max-width: 162mm;
}}
.badge-pills-row {{
  display: flex;
  gap: 8px;
  margin-top: 14px;
  flex-wrap: wrap;
}}
.pill-badge {{
  background: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.28);
  color: #ffffff;
  padding: 6px 13px;
  border-radius: 6px;
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  font-size: 8pt;
  letter-spacing: 0.5px;
  text-transform: uppercase;
}}
.front-footer {{
  border-top: 1px solid rgba(255, 255, 255, 0.22);
  padding-top: 10px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  position: relative;
  z-index: 2;
}}
.footer-spec {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  font-size: 7.5pt;
  letter-spacing: 1.4px;
  text-transform: uppercase;
  color: rgba(255, 255, 255, 0.85);
}}
.footer-edition {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 7.5pt;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  color: {cfg['accent']};
}}

/* BACK COVER */
.back-cover {{
  background: {cfg['bg_css']};
}}
.back-header {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.16);
  padding-bottom: 12px;
}}
.back-badge {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 900;
  font-size: 8.5pt;
  letter-spacing: 1.5px;
  text-transform: uppercase;
  color: {cfg['accent']};
}}
.back-headline {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 17pt;
  line-height: 1.25;
  color: {cfg['accent_soft']};
  margin: 16px 0 10px 0;
}}
.back-desc {{
  font-size: 9.5pt;
  line-height: 1.55;
  color: rgba(255, 255, 255, 0.92);
  margin-bottom: 18px;
}}
.features-card {{
  background: rgba(0, 0, 0, 0.24);
  border: 1px solid rgba(255, 255, 255, 0.16);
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
  color: {cfg['accent']};
  margin-bottom: 12px;
}}
.feature-item {{
  display: flex;
  gap: 10px;
  margin-bottom: 9px;
  font-size: 8.8pt;
  line-height: 1.45;
  color: rgba(255, 255, 255, 0.92);
}}
.feature-item:last-child {{ margin-bottom: 0; }}
.feature-bullet {{ color: {cfg['accent']}; font-weight: 900; }}
.companion-callout {{
  background: rgba(255, 255, 255, 0.09);
  border-left: 3.5px solid {cfg['accent']};
  padding: 12px 14px;
  border-radius: 4px;
  margin-bottom: 16px;
}}
.companion-callout-title {{
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 8.8pt;
  color: {cfg['accent']};
  margin-bottom: 4px;
}}
.companion-callout-text {{
  font-size: 8.2pt;
  line-height: 1.45;
  color: rgba(255, 255, 255, 0.88);
}}
.back-footer {{
  border-top: 1px solid rgba(255, 255, 255, 0.18);
  padding-top: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
.publisher-block {{
  font-size: 7.8pt;
  color: rgba(255, 255, 255, 0.78);
  line-height: 1.45;
}}
.barcode-wrapper {{
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
  border-radius: 4px;
  overflow: hidden;
}}
</style>
</head>
<body>

<div class="cover-page">
  <div class="front-top">
    <div class="front-header">
      <div class="brand-block">
        <div class="series-title">MASTER FUNCTIONAL SKILLS</div>
        <div class="series-sub">FUNCTIONAL SKILLS ENGLISH</div>
      </div>
      <div class="level-badge">{cfg['level_badge']}</div>
    </div>
    <div class="edition-pill">{cfg['edition_pill']}</div>
  </div>

  <div class="knockout-container" style="filter: drop-shadow(0 14px 28px rgba(0, 0, 0, 0.6));">
    <svg class="knockout-svg" viewBox="0 0 1000 420" preserveAspectRatio="none">
      <defs>
        <pattern id="{pat_id}" patternUnits="userSpaceOnUse" width="1000" height="420">
          <image href="{photo_uri}" x="0" y="-30" width="1000" height="480" preserveAspectRatio="xMidYMid slice"/>
        </pattern>
      </defs>
      <text x="500" y="188" font-family="'Oswald', 'Bebas Neue', sans-serif" font-weight="500" font-size="212" letter-spacing="4px" text-anchor="middle" fill="url(#{pat_id})" stroke="#ffffff" stroke-width="1.6" paint-order="stroke fill">SPELLING &amp;</text>
      <text x="500" y="394" font-family="'Oswald', 'Bebas Neue', sans-serif" font-weight="500" font-size="212" letter-spacing="4px" text-anchor="middle" fill="url(#{pat_id})" stroke="#ffffff" stroke-width="1.6" paint-order="stroke fill">GRAMMAR</text>
    </svg>
  </div>

  <div class="front-mid">
    <div class="title-group">
      <h1 class="main-title-1">{cfg['title_1']}</h1>
      <h2 class="main-title-2">{cfg['title_2']}</h2>
    </div>
    <p class="subtitle">{cfg['subtitle']}</p>
    <div class="badge-pills-row">{pills_html}</div>
  </div>

  <div class="front-footer">
    <div class="footer-spec">{cfg['footer_spec']}</div>
    <div class="footer-edition">{cfg['footer_ed']}</div>
  </div>
</div>

<div class="cover-page back-cover">
  <div class="back-top">
    <div class="back-header">
      <div class="back-badge">MASTER FUNCTIONAL SKILLS &bull; {cfg['level_badge']}</div>
      <div class="back-badge">OFFICIAL STUDY GUIDE</div>
    </div>
    <h3 class="back-headline">{cfg['back_headline']}</h3>
    <p class="back-desc">{cfg['back_desc']}</p>

    <div class="features-card">
      <div class="features-title">INSIDE THIS STUDY GUIDE</div>
      {feat_html}
    </div>

    <div class="companion-callout">
      <div class="companion-callout-title">PAIR WITH OUR WRITING GUIDES</div>
      <div class="companion-callout-text">
        Use alongside the <b>Master Functional Skills Writing Core Guide</b> to practise letters, emails, articles, and reports.
      </div>
    </div>
  </div>

  <div class="back-footer">
    <div class="publisher-block">
      <strong>Published by Master Functional Skills</strong><br>
      masterfunctionalskills.co.uk<br>
      Plain-English Dyslexia-Friendly Edition
    </div>
    <div class="barcode-wrapper">
      <svg width="142" height="42" viewBox="0 0 142 42" xmlns="http://www.w3.org/2000/svg">
        <rect width="142" height="42" fill="#ffffff" rx="3"/>
        <rect x="8" y="3" width="2.5" height="27" fill="#1e293b"/>
        <rect x="12" y="3" width="1.5" height="27" fill="#1e293b"/>
        <rect x="16" y="3" width="3" height="27" fill="#1e293b"/>
        <rect x="21" y="3" width="1" height="27" fill="#1e293b"/>
        <rect x="24" y="3" width="4" height="27" fill="#1e293b"/>
        <rect x="30" y="3" width="1.5" height="27" fill="#1e293b"/>
        <rect x="34" y="3" width="2" height="27" fill="#1e293b"/>
        <rect x="39" y="3" width="3" height="27" fill="#1e293b"/>
        <rect x="44" y="3" width="1" height="27" fill="#1e293b"/>
        <rect x="48" y="3" width="3.5" height="27" fill="#1e293b"/>
        <rect x="54" y="3" width="1.5" height="27" fill="#1e293b"/>
        <rect x="58" y="3" width="2" height="27" fill="#1e293b"/>
        <rect x="63" y="3" width="3" height="27" fill="#1e293b"/>
        <rect x="68" y="3" width="1.5" height="27" fill="#1e293b"/>
        <rect x="72" y="3" width="4" height="27" fill="#1e293b"/>
        <rect x="78" y="3" width="1.5" height="27" fill="#1e293b"/>
        <rect x="82" y="3" width="2" height="27" fill="#1e293b"/>
        <rect x="86" y="3" width="3" height="27" fill="#1e293b"/>
        <rect x="92" y="3" width="1.5" height="27" fill="#1e293b"/>
        <rect x="96" y="3" width="4" height="27" fill="#1e293b"/>
        <rect x="102" y="3" width="2" height="27" fill="#1e293b"/>
        <rect x="106" y="3" width="1" height="27" fill="#1e293b"/>
        <rect x="110" y="3" width="3" height="27" fill="#1e293b"/>
        <rect x="115" y="3" width="2" height="27" fill="#1e293b"/>
        <rect x="120" y="3" width="3.5" height="27" fill="#1e293b"/>
        <rect x="126" y="3" width="1.5" height="27" fill="#1e293b"/>
        <rect x="130" y="3" width="2.5" height="27" fill="#1e293b"/>
        <text x="71" y="37" font-family="'Open Sans', Arial, sans-serif" font-size="7" font-weight="600" fill="#334155" text-anchor="middle">{cfg['isbn']}</text>
      </svg>
    </div>
  </div>
</div>

</body>
</html>
"""


def find_perspective_coeffs(source_coords, target_coords):
    matrix = []
    for (s_x, s_y), (t_x, t_y) in zip(source_coords, target_coords):
        matrix.append([s_x, s_y, 1, 0, 0, 0, -t_x * s_x, -t_x * s_y])
        matrix.append([0, 0, 0, s_x, s_y, 1, -t_y * s_x, -t_y * s_y])
    A = np.matrix(matrix, dtype=float)
    B = np.array(target_coords).reshape(8)
    res = np.dot(np.linalg.inv(A.T * A) * A.T, B)
    return np.array(res).reshape(8)


def render_almost_square_book(cover_path: Path, out_path: Path, base_rgb: tuple, accent_rgb: tuple):
    """Matches generate_perfect_square_books.py geometry used across all 3d_*.png shop covers."""
    cover_img = Image.open(cover_path).convert("RGBA")
    cw, ch = cover_img.size

    canvas_w, canvas_h = 800, 800
    canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))

    s_tl = (196, 64)
    s_tr = (215, 58)
    s_br = (215, 742)
    s_bl = (196, 736)

    c_tl = s_tr
    c_tr = (704, 70)
    c_br = (704, 730)
    c_bl = s_br

    body_sh_mask = Image.new("L", (canvas_w, canvas_h), 0)
    b_draw = ImageDraw.Draw(body_sh_mask)
    b_draw.polygon(
        [(s_tl[0] - 8, s_tl[1] + 10), (c_tr[0] + 14, c_tr[1] + 10), (c_br[0] + 14, c_br[1] + 16), (s_bl[0] - 8, s_bl[1] + 16)],
        fill=130,
    )
    body_sh_mask = body_sh_mask.filter(ImageFilter.GaussianBlur(22))

    floor_sh_mask = Image.new("L", (canvas_w, canvas_h), 0)
    f_draw = ImageDraw.Draw(floor_sh_mask)
    f_draw.ellipse([180, 728, 725, 764], fill=160)
    f_draw.line([(200, 738), (704, 731)], fill=210, width=5)
    floor_sh_mask = floor_sh_mask.filter(ImageFilter.GaussianBlur(12))

    canvas.paste(Image.new("RGBA", (canvas_w, canvas_h), (7, 13, 30, 65)), mask=body_sh_mask)
    canvas.paste(Image.new("RGBA", (canvas_w, canvas_h), (7, 13, 30, 95)), mask=floor_sh_mask)

    spine_canvas_w, spine_canvas_h = 100, 1000
    spine_raw = Image.new("RGBA", (spine_canvas_w, spine_canvas_h), (0, 0, 0, 0))
    sp_draw = ImageDraw.Draw(spine_raw)
    for x in range(spine_canvas_w):
        ratio = x / float(spine_canvas_w)
        light_factor = 0.65 + 0.35 * np.sin(ratio * np.pi)
        r = int(base_rgb[0] * light_factor)
        g = int(base_rgb[1] * light_factor)
        b = int(base_rgb[2] * light_factor)
        sp_draw.line([(x, 0), (x, spine_canvas_h)], fill=(r, g, b, 255))

    if accent_rgb:
        sp_draw.rectangle([0, 30, spine_canvas_w, 70], fill=accent_rgb + (255,))

    s_coeffs = find_perspective_coeffs(
        [s_tl, s_tr, s_br, s_bl],
        [(0, 0), (spine_canvas_w, 0), (spine_canvas_w, spine_canvas_h), (0, spine_canvas_h)],
    )
    warped_spine = spine_raw.transform((canvas_w, canvas_h), Image.Transform.PERSPECTIVE, s_coeffs, Image.Resampling.BICUBIC)
    canvas.alpha_composite(warped_spine)

    c_coeffs = find_perspective_coeffs([c_tl, c_tr, c_br, c_bl], [(0, 0), (cw, 0), (cw, ch), (0, ch)])
    warped_cover = cover_img.transform((canvas_w, canvas_h), Image.Transform.PERSPECTIVE, c_coeffs, Image.Resampling.BICUBIC)
    canvas.alpha_composite(warped_cover)

    cr_layer = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    cr_draw = ImageDraw.Draw(cr_layer)
    cr_draw.line([(c_tl[0], c_tl[1]), (c_bl[0], c_bl[1])], fill=(255, 255, 255, 120), width=1)
    cr_draw.line([(c_tl[0] - 1, c_tl[1]), (c_bl[0] - 1, c_bl[1])], fill=(0, 0, 0, 70), width=1)
    canvas.alpha_composite(cr_layer)

    canvas.save(out_path, "PNG", optimize=True)
    print(f"Rendered 3D mockup -> {out_path}")


def main():
    for cfg in SPAG_COVERS:
        stem = cfg["stem"]
        html_path = SCRATCH_DIR / f"{stem}.html"
        pdf_path = SCRATCH_DIR / f"{stem}.pdf"
        html_path.write_text(build_cover_html(cfg), encoding="utf-8")

        subprocess.run(
            [
                CHROME_BIN,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_path}",
                str(html_path),
            ],
            check=True,
        )

        out_prefix = SCRATCH_DIR / stem
        subprocess.run(["pdftoppm", "-png", "-r", "150", str(pdf_path), str(out_prefix)], check=True)

        p1_src = SCRATCH_DIR / f"{stem}-1.png"
        p2_src = SCRATCH_DIR / f"{stem}-2.png"

        if cfg.get("page_suffix") == "_page":
            p1_dst = BOOKS_IMG_DIR / f"{stem}_page-1.png"
            p2_dst = BOOKS_IMG_DIR / f"{stem}_page-2.png"
        else:
            p1_dst = BOOKS_IMG_DIR / f"{stem}-01.png"
            p2_dst = BOOKS_IMG_DIR / f"{stem}-02.png"

        shutil.copy2(p1_src, p1_dst)
        shutil.copy2(p2_src, p2_dst)
        print(f"Deployed covers -> {p1_dst.name}, {p2_dst.name}")

        mock_dst = BOOKS_IMG_DIR / cfg["mock_out"]
        render_almost_square_book(p1_dst, mock_dst, cfg["spine_rgb"], cfg["spine_accent_rgb"])


if __name__ == "__main__":
    main()
