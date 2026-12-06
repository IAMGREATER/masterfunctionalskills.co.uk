#!/usr/bin/env python3
"""
build_english_slc_guide.py
Compiles the complete 44-page Master Publication:
MasterFunctionalSkills_English_SLC_Mastery_Guide.pdf

Covers Entry 3 (E3.1–E3.7), Level 1 (L1.1–L1.8), and Level 2 (L2.1–L2.10)
Speaking, Listening & Communicating across Pearson Edexcel, Open Awards,
City & Guilds, NCFE, and AQA.

Includes:
- Complete multi-board specification tables & DfE L2.1–L2.10 outcome mapping
- Task 1 Presentation + Q&A and Task 2 Group Discussion walkthroughs & models
- Printable 5-Card Cue-Card Templates & Worked Exemplars
- Worked & Blank Printable 2-Column Active Listening Grids
- Assessor Record Sheet Deconstruction & Exemplar Witness Testimony
- Full Mock Scenarios, Phrase Banks, Worked Solutions & Glossary
"""

import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from book_framework import SHARED_CSS, render_book_to_pdf

BOOK_TITLE = "Functional Skills English • SLC Mastery Guide (E3, L1 & L2)"
THEME_HEX = "#0f4c5c"
ACCENT_HEX = "#d97706"

EXTRA_CSS = f"""
<style>
  :root {{
    --theme: {THEME_HEX};
    --accent: {ACCENT_HEX};
  }}
  .page {{
    padding: 11mm 14mm 14mm 14mm;
  }}
  .slc-badge {{
    display: inline-block;
    background: {THEME_HEX};
    color: #ffffff;
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 7pt;
    padding: 1.5px 6px;
    border-radius: 4px;
    margin-right: 4px;
    vertical-align: middle;
  }}
  .slc-badge-gold {{
    background: #fef3c7;
    color: #92400e;
    border: 1px solid #f59e0b;
  }}
  .slc-badge-teal {{
    background: #ccfbf1;
    color: #115e59;
    border: 1px solid #5eead4;
  }}
  .slc-badge-purple {{
    background: #f3e8ff;
    color: #6b21a8;
    border: 1px solid #d8b4fe;
  }}
  .cue-card {{
    background: #ffffff;
    border: 2px dashed #0f4c5c;
    border-radius: 8px;
    padding: 8px 12px;
    margin-bottom: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  }}
  .cue-card-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.5px solid #cbd5e1;
    padding-bottom: 4px;
    margin-bottom: 5px;
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 8.5pt;
    color: {THEME_HEX};
  }}
  .cue-lines {{
    background: repeating-linear-gradient(transparent, transparent 19px, #cbd5e1 19px, #cbd5e1 20px);
    min-height: 78px;
    margin-top: 3px;
  }}
  .transcript-turn {{
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-left: 4px solid {THEME_HEX};
    border-radius: 5px;
    padding: 5px 9px;
    margin-bottom: 5px;
    font-size: 8pt;
    line-height: 1.38;
  }}
  .dialogue-box {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 7px 10px;
    margin: 5px 0;
    font-size: 8pt;
    line-height: 1.42;
  }}
  .toc-row {{
    display: flex;
    justify-content: space-between;
    border-bottom: 1px dotted #cbd5e1;
    padding: 2.5px 0;
    font-size: 8pt;
  }}
  .toc-sec {{
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 8.4pt;
    color: {THEME_HEX};
    margin: 6px 0 2px 0;
    border-bottom: 1.5px solid {THEME_HEX};
    padding-bottom: 1.5px;
  }}
  .check-box {{
    display: inline-block;
    width: 10px;
    height: 10px;
    border: 1.5px solid #475569;
    border-radius: 2px;
    margin-right: 5px;
    vertical-align: middle;
  }}
  .slc-cover {{
    width: 210mm;
    height: 297mm;
    background: linear-gradient(155deg, #071921 0%, #0f4c5c 58%, #0a2e38 100%);
    color: #ffffff;
    padding: 22mm 18mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
  }}
</style>
"""


def page_shell(strand: str, body_html: str, page_no: int) -> str:
    return f"""
<div class="page">
  <div class="page-header">
    <div class="page-header-title">{BOOK_TITLE}</div>
    <div class="page-header-strand">{strand}</div>
  </div>
  <div style="flex:1 1 auto; overflow:hidden;">
    {body_html}
  </div>
  <div class="page-footer">
    <span>Master Functional Skills &bull; masterfunctionalskills.co.uk &bull; Open Awards &amp; Pearson Edexcel Aligned</span>
    <span class="page-num">Page {page_no}</span>
  </div>
</div>
"""


def build_cover_front() -> str:
    return """
<div class="page cover-full-page">
  <div class="slc-cover">
    <div>
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14mm;">
        <div>
          <div style="font-family:'Montserrat',sans-serif; font-weight:900; font-size:13pt; letter-spacing:2px; color:#fbbf24;">MASTER FUNCTIONAL SKILLS</div>
          <div style="font-size:9pt; letter-spacing:1.4px; color:#bae6fd; font-weight:700; margin-top:2px;">FUNCTIONAL SKILLS ENGLISH &bull; SPEAKING, LISTENING &amp; COMMUNICATING</div>
        </div>
        <div style="background:#fbbf24; color:#0f172a; font-family:'Montserrat',sans-serif; font-weight:900; font-size:10pt; padding:6px 14px; border-radius:20px; white-space:nowrap;">E3 &bull; L1 &bull; L2</div>
      </div>
      <div style="display:inline-block; border:1.5px solid #fbbf24; color:#fde68a; font-size:8pt; font-weight:700; padding:4px 12px; border-radius:4px; letter-spacing:1px;">COMPLETE MASTERY GUIDE &amp; PRINTABLE TOOLKIT</div>
    </div>

    <div style="margin:8mm 0;">
      <div style="font-family:'Montserrat',sans-serif; font-weight:900; font-size:44pt; line-height:0.95; letter-spacing:1px; color:#ffffff; text-transform:uppercase;">SPEAKING<br><span style="color:#fbbf24;">LISTENING</span><br>&amp; COMMUNICATING</div>
      <div style="width:72mm; height:3px; background:#fbbf24; margin:8mm 0 6mm 0;"></div>
      <div style="font-size:13pt; line-height:1.45; color:#e0f2fe; max-width:155mm;">
        Master Presentations, Q&amp;A, Group Discussions, Active Listening Grids, Cue Cards &amp; Official Assessor Record Sheets across <strong>Entry 3, Level 1 &amp; Level 2</strong>.
      </div>
      <div style="display:flex; flex-wrap:wrap; gap:8px; margin-top:8mm;">
        <span style="border:1px solid rgba(255,255,255,0.45); background:rgba(255,255,255,0.08); padding:5px 12px; border-radius:6px; font-size:8.5pt; font-weight:700;">DfE E3.1&ndash;L2.10 Mapped</span>
        <span style="border:1px solid rgba(255,255,255,0.45); background:rgba(255,255,255,0.08); padding:5px 12px; border-radius:6px; font-size:8.5pt; font-weight:700;">Pearson Edexcel &amp; Open Awards</span>
        <span style="border:1px solid rgba(255,255,255,0.45); background:rgba(255,255,255,0.08); padding:5px 12px; border-radius:6px; font-size:8.5pt; font-weight:700;">Printable Cue Cards &amp; Grids</span>
        <span style="border:1px solid rgba(255,255,255,0.45); background:rgba(255,255,255,0.08); padding:5px 12px; border-radius:6px; font-size:8.5pt; font-weight:700;">Assessor Record Sheets</span>
      </div>
    </div>

    <div style="background:rgba(15,23,42,0.55); border:1px solid rgba(186,230,253,0.3); border-left:5px solid #fbbf24; border-radius:6px; padding:10px 14px;">
      <div style="font-family:'Montserrat',sans-serif; font-weight:800; font-size:8.5pt; color:#fbbf24; margin-bottom:3px;">WHY THIS COMPONENT IS MANDATORY</div>
      <div style="font-size:8.6pt; color:#f1f5f9; line-height:1.45;">
        You cannot achieve your full Functional Skills English qualification without passing Speaking, Listening &amp; Communicating (SLC) alongside Reading and Writing. This manual gives you every marking guide, printable template, and Band-level spoken model needed to pass first time.
      </div>
    </div>

    <div style="border-top:1px solid rgba(255,255,255,0.25); padding-top:8px; display:flex; justify-content:space-between; font-size:8pt; color:#cbd5e1; font-weight:700;">
      <span>OFQUAL REGULATED SPECIFICATION &bull; ENTRY 3, LEVEL 1 &amp; LEVEL 2</span>
      <span style="color:#fbbf24;">OFFICIAL STUDY &amp; EXAM MANUAL</span>
    </div>
  </div>
</div>
"""


def build_cover_back() -> str:
    return """
<div class="page cover-full-page">
  <div class="slc-cover">
    <div>
      <div style="display:flex; justify-content:space-between; font-family:'Montserrat',sans-serif; font-weight:800; font-size:8.5pt; color:#fbbf24; border-bottom:1px solid rgba(255,255,255,0.25); padding-bottom:6px;">
        <span>MASTER FUNCTIONAL SKILLS &bull; ENTRY 3, LEVEL 1 &amp; LEVEL 2</span>
        <span>OFFICIAL PUBLICATION</span>
      </div>
      <h1 style="color:#fbbf24; font-size:20pt; margin-top:10mm; line-height:1.18;">Everything you need to pass Speaking, Listening &amp; Communicating first time</h1>
      <p style="color:#e2e8f0; font-size:9.5pt; line-height:1.55; margin-top:4mm;">
        Designed for adult learners, apprentices, ESOL progression students, and tutors across <strong>Pearson Edexcel, Open Awards, City &amp; Guilds, NCFE, and AQA</strong>. Master every statutory Department for Education outcome from <strong>E3.1&ndash;E3.7</strong> and <strong>L1.1&ndash;L1.8</strong> right up to <strong>L2.1&ndash;L2.10</strong>.
      </p>
    </div>

    <div style="background:rgba(15,23,42,0.55); border:1px solid rgba(186,230,253,0.28); border-radius:8px; padding:14px 16px;">
      <div style="font-family:'Montserrat',sans-serif; font-weight:800; font-size:9.5pt; color:#fbbf24; margin-bottom:8px;">INSIDE THIS PUBLICATION</div>
      <ul style="margin:0; padding-left:18px; color:#f8fafc; font-size:8.8pt; line-height:1.6;">
        <li><strong>Complete DfE E3.1&ndash;L2.10 Standards:</strong> Every statutory bullet mapped directly to Task 1 and Task 2 evidence criteria.</li>
        <li><strong>Multi-Board Exam Breakdown:</strong> Exact timings, group sizes, and remote webcam rules for Open Awards &amp; Pearson Edexcel.</li>
        <li><strong>Annotated Presentation &amp; Discussion Models:</strong> Full L1 &amp; L2 transcripts tagged with exact criterion badges.</li>
        <li><strong>Printable Cue-Card Templates &amp; 2-Column Listening Grids:</strong> Ready-to-use exam sheets for note-taking and Q&amp;A tracking.</li>
        <li><strong>Assessor Record Sheet Guidance:</strong> Understand exactly how assessors verify every criterion and avoid automatic fails.</li>
      </ul>
    </div>

    <div style="background:rgba(251,191,36,0.12); border:1px solid rgba(251,191,36,0.45); border-left:5px solid #fbbf24; border-radius:6px; padding:10px 14px;">
      <div style="font-weight:800; color:#fbbf24; font-size:8.8pt;">Dyslexia-Friendly &amp; Classroom Ready</div>
      <div style="color:#f1f5f9; font-size:8.4pt; margin-top:2px;">Printed on gentle cream canvas (#FDFBF7) using Lexend &amp; Montserrat typography, structured cue frames, and clear signposting.</div>
    </div>

    <div style="border-top:1px solid rgba(255,255,255,0.22); padding-top:8px; display:flex; justify-content:space-between; align-items:flex-end; font-size:8pt; color:#cbd5e1;">
      <div>
        <div style="font-weight:800; color:#ffffff;">Master Functional Skills Publishing</div>
        <div>Approved Assessment Support Materials &bull; Great Britain</div>
        <div>masterfunctionalskills.co.uk</div>
      </div>
      <div style="background:#ffffff; color:#0f172a; padding:4px 10px; border-radius:4px; font-family:'JetBrains Mono',monospace; font-size:8pt; font-weight:700;">
        MFS-ENG-SLC-ALL
      </div>
    </div>
  </div>
</div>
"""


def build_slc_book():
    pages = []

    # PAGE 1: Front Cover
    pages.append(build_cover_front())

    # PAGE 2: Welcome, Accessibility & Table of Contents
    p2 = """
    <h1>Welcome &amp; Complete Table of Contents</h1>
    <p>Speaking, Listening &amp; Communicating (SLC) is a required part of Functional Skills English that is marked by your centre and checked by the exam board. Whether you are sitting <strong>Pearson Edexcel</strong>, <strong>Open Awards</strong>, <strong>City &amp; Guilds</strong>, <strong>NCFE</strong>, or <strong>AQA</strong>, you must demonstrate every statutory DfE criterion across the assessed speaking tasks.</p>

    <div class="card-concept" style="border-left-color:#0f4c5c; background:#f0fdfa;">
      <strong style="color:#0f4c5c;">Dyslexia-Friendly Study Architecture:</strong> Gentle cream canvas (#FDFBF7), Lexend typography, left-aligned text, colour-coded criterion tags, and tear-out/printable cue cards and 2-column listening grids.
    </div>

    <div class="grid-2" style="margin-top:4px;">
      <div>
        <div class="toc-sec">Part 1: Foundations &amp; Statutory Standards</div>
        <div class="toc-row"><span>Multi-Board Exam Matrix (Pearson &amp; Open Awards)</span><strong>p. 3</strong></div>
        <div class="toc-row"><span>DfE Standards: Entry 3 &amp; Level 1 (E3.1&ndash;L1.8)</span><strong>p. 4</strong></div>
        <div class="toc-row"><span>DfE Standards: Level 2 (L2.1&ndash;L2.10) Mapped</span><strong>p. 5</strong></div>
        <div class="toc-row"><span>Assessor Record Sheet Deconstructed</span><strong>p. 6</strong></div>
        <div class="toc-row"><span>Completed Example Assessor Record Sheet</span><strong>p. 7</strong></div>
        <div class="toc-row"><span>My Confidence Check</span><strong>p. 8</strong></div>

        <div class="toc-sec">Part 2: Entry 3 SLC (E3.1&ndash;E3.7)</div>
        <div class="toc-row"><span>E3 Listening for Key Details &amp; Asking Questions</span><strong>p. 9</strong></div>
        <div class="toc-row"><span>E3 Candidate Question Builder Drill</span><strong>p. 10</strong></div>
        <div class="toc-row"><span>E3 Expressing Opinions &amp; Group Turn-Taking</span><strong>p. 11</strong></div>
        <div class="toc-row"><span>E3 Discussion Phrase Bank &amp; Drill</span><strong>p. 12</strong></div>
        <div class="toc-row"><span>E3 Mini Mock 1: Community Volunteering Day</span><strong>p. 13</strong></div>
        <div class="toc-row"><span>E3 Mini Mock 2: Workplace Breakroom Snacks</span><strong>p. 14</strong></div>

        <div class="toc-sec">Part 3: Level 1 SLC (L1.1&ndash;L1.8)</div>
        <div class="toc-row"><span>L1 Task 1: 3&ndash;4 Min Short Talk &amp; Model Script</span><strong>p. 15</strong></div>
        <div class="toc-row"><span>L1 Task 1 Talk Planner &amp; Peer Q&amp;A Drill</span><strong>p. 16</strong></div>
        <div class="toc-row"><span>L1 Task 2: 10-Min Formal Discussion &amp; Model</span><strong>p. 17</strong></div>
        <div class="toc-row"><span>L1 Interjection, Listening &amp; Register Swaps</span><strong>p. 18</strong></div>
        <div class="toc-row"><span>L1 Practice Assessment Pack (Tasks 1 &amp; 2)</span><strong>p. 19</strong></div>
        <div class="toc-row"><span>L1 Candidate Self-Audit &amp; Feedback Form</span><strong>p. 20</strong></div>
      </div>

      <div>
        <div class="toc-sec">Part 4: Level 2 SLC Mastery (L2.1&ndash;L2.10)</div>
        <div class="toc-row"><span>L2 Task 1: 5-Min Presentation &amp; 4-Min Q&amp;A</span><strong>p. 21</strong></div>
        <div class="toc-row"><span>L2 Task 1 Full Worked Model &amp; Q&amp;A Defence</span><strong>p. 22</strong></div>
        <div class="toc-row"><span>L2 Strategic Questioning &amp; Probing (L2.4)</span><strong>p. 23</strong></div>
        <div class="toc-row"><span>L2 Task 2: 15-Min Discussion Architecture</span><strong>p. 24</strong></div>
        <div class="toc-row"><span>L2 Task 2 Annotated Transcript (4-Day Week)</span><strong>p. 25</strong></div>
        <div class="toc-row"><span>L2 Pre-Discussion Research Sheets (Example)</span><strong>p. 26</strong></div>
        <div class="toc-row"><span>L2 Signposting, Register &amp; Redirects (L2.7/9/10)</span><strong>p. 27</strong></div>
        <div class="toc-row"><span>L2 Online Webcam &amp; Screen-Share Exam Rules</span><strong>p. 28</strong></div>
        <div class="toc-row"><span>L2 Full Mock Exam A: Hybrid Work &amp; Wellbeing</span><strong>p. 29</strong></div>
        <div class="toc-row"><span>L2 Full Mock Exam B: AI &amp; Customer Ethics</span><strong>p. 30</strong></div>

        <div class="toc-sec">Part 5: Printable Cue Cards, Grids &amp; Forms</div>
        <div class="toc-row"><span>How to Build 5-Card Cue Cards (Worked Set)</span><strong>p. 31</strong></div>
        <div class="toc-row"><span>Printable Cue-Card Templates (Cards 1&ndash;3)</span><strong>p. 32</strong></div>
        <div class="toc-row"><span>Printable Cue-Card Templates (Cards 4&ndash;5)</span><strong>p. 33</strong></div>
        <div class="toc-row"><span>2-Column Active Listening Grid (Worked)</span><strong>p. 34</strong></div>
        <div class="toc-row"><span>Printable Blank 2-Column Listening Grid</span><strong>p. 35</strong></div>
        <div class="toc-row"><span>Printable Pre-Discussion Research Sheet</span><strong>p. 36</strong></div>
        <div class="toc-row"><span>Printable Mock Assessor Record Sheet</span><strong>p. 37</strong></div>
        <div class="toc-row"><span>Peer Observation &amp; Reflection Sheet</span><strong>p. 38</strong></div>

        <div class="toc-sec">Part 6: Phrase Banks, Solutions &amp; Glossary</div>
        <div class="toc-row"><span>High-Scoring Spoken Phrase Bank (18 Stems)</span><strong>p. 39</strong></div>
        <div class="toc-row"><span>Worked Solutions for All Practice Drills</span><strong>p. 40</strong></div>
        <div class="toc-row"><span>Multi-Board Exam Day Troubleshooting Guide</span><strong>p. 41</strong></div>
        <div class="toc-row"><span>SLC Glossary (A&ndash;Z) &amp; Quick Subject Index</span><strong>p. 42</strong></div>
        <div class="toc-row"><span>Candidate Exam-Day Pledge &amp; Sign-Off</span><strong>p. 43</strong></div>
      </div>
    </div>
    """
    pages.append(page_shell("Introduction &bull; Table of Contents", p2, 2))

    # PAGE 3: Multi-Board Assessment Matrix
    p3 = """
    <h1>Multi-Board SLC Assessment Matrix (E3, L1 &amp; L2)</h1>
    <p>All UK awarding organisations follow the exact same statutory Department for Education (DfE) Subject Content for Speaking, Listening &amp; Communicating. However, task structure, group sizes, and preparation paperwork vary slightly between boards such as <strong>Pearson Edexcel</strong> and <strong>Open Awards</strong>.</p>

    <table class="data-table">
      <thead>
        <tr>
          <th style="width:16%;">Level</th>
          <th style="width:28%;">Task 1 Format &amp; Timing</th>
          <th style="width:28%;">Task 2 Format &amp; Timing</th>
          <th style="width:28%;">Board Notes (Edexcel &amp; Open Awards)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Entry 3</strong><br><span class="tag-pill tag-red">E3.1&ndash;E3.7</span></td>
          <td><strong>Informal / Semi-Formal Discussion 1</strong><br>3&ndash;5 learners (~10 mins). Listening to a straightforward explanation/topic and asking clear questions.</td>
          <td><strong>Group Discussion 2</strong><br>3&ndash;5 learners (~10 mins). Sharing opinions clearly and taking turns politely on an everyday or workplace issue.</td>
          <td>No formal individual presentation required at E3. Topics must be familiar (workplace safety, local facilities, daily routines).</td>
        </tr>
        <tr>
          <td><strong>Level 1</strong><br><span class="tag-pill tag-green">L1.1&ndash;L1.8</span></td>
          <td><strong>Short Talk / Explanation + Q&amp;A</strong><br>3&ndash;4 minute individual talk on a familiar/straightforward topic + 2&ndash;3 mins peer Q&amp;A (3&ndash;4 learners).</td>
          <td><strong>Formal Group Discussion</strong><br>~10 minutes (3&ndash;5 learners). Expressing opinions backed by simple facts/evidence and reaching a shared conclusion.</td>
          <td><strong>Open Awards &amp; Edexcel:</strong> Candidates may use brief bullet-point cue cards (never a full script). Assessors complete an individual Record Sheet.</td>
        </tr>
        <tr>
          <td><strong>Level 2</strong><br><span class="tag-pill tag-blue">L2.1&ndash;L2.10</span></td>
          <td><strong>Formal Presentation + Extended Q&amp;A</strong><br>5-minute structured presentation on a complex/prepared subject + 4-minute audience Q&amp;A (total ~9 mins per speaker).</td>
          <td><strong>Formal Group Discussion</strong><br>15 minutes (3&ndash;5 learners). Complex/unfamiliar subject requiring advance research notes, persuasive evidence, and constructive redirects.</td>
          <td><strong>Mandatory Pre-Discussion Research:</strong> Pearson &amp; Open Awards require written research notes submitted prior to Task 2. Video recording required for remote/IQA sampling.</td>
        </tr>
      </tbody>
    </table>

    <div class="grid-2" style="margin-top:6px;">
      <div class="card-method">
        <strong style="color:#16a34a;">Pearson Edexcel Assessment Rules</strong>
        <ul style="margin:4px 0 0 16px; padding:0;">
          <li><strong>Task 1 Independent Handover:</strong> At Level 2, the assessor stays silent at the end of your talk. You must invite peer questions yourself.</li>
          <li><strong>Group Size:</strong> Minimum 3 candidates (or 2 candidates + 1 assessor acting only as facilitator/questioner where permitted by centre policy).</li>
          <li><strong>Pass Threshold:</strong> Binary Pass/Fail per criterion. Every single statement (e.g. L2.1&ndash;L2.10) must be evidenced across the tasks.</li>
        </ul>
      </div>
      <div class="card-concept">
        <strong style="color:#0284c7;">Open Awards Assessment Rules</strong>
        <ul style="margin:4px 0 0 16px; padding:0;">
          <li><strong>Controlled Topics &amp; Sign-Off:</strong> Centres use Open Awards controlled briefs or approved equivalents; candidates sign an authenticity declaration.</li>
          <li><strong>Evidence Portfolio:</strong> Assessor Record Sheet must pair every ticked outcome with specific timestamped or quoted spoken evidence.</li>
          <li><strong>Cue Cards &amp; Slides:</strong> Brief visual slides or numbered bullet cue cards are welcomed; reading word-for-word from notes triggers a fail on L1.4/L2.5.</li>
        </ul>
      </div>
    </div>

    <div class="card-trap" style="margin-top:4px;">
      <strong style="color:#dc2626;">Examiner Warning &bull; The "All-or-Nothing" Rule:</strong> Unlike Reading or Writing where 62% can pass, SLC has <strong>no partial compensation</strong>. Even if you give a brilliant 5-minute presentation, failing to ask a detailed question to a peer (L2.4) or failing to interject politely during Task 2 (L2.10) means you cannot be signed off as a Pass until reassessed.
    </div>
    """
    pages.append(page_shell("Foundations &bull; Multi-Board Assessment Matrix", p3, 3))

    # PAGE 4: DfE Standards E3 & L1
    p4 = """
    <h1>Statutory DfE Standards: Entry 3 &amp; Level 1</h1>
    <p>Below are the exact statutory Department for Education (DfE) criteria used by Open Awards, Pearson Edexcel, City &amp; Guilds, NCFE, and AQA to assess Entry 3 and Level 1 learners.</p>

    <h3>Entry 3 Subject Content (E3.1&ndash;E3.7)</h3>
    <table class="data-table">
      <thead>
        <tr><th style="width:10%;">Code</th><th style="width:55%;">Official Entry 3 Requirement</th><th style="width:35%;">What the Assessor Looks For</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>E3.1</strong></td><td>Identify and extract relevant information and detail in straightforward explanations</td><td>Listening quietly to a peer or tutor and accurately recalling 2+ key facts.</td></tr>
        <tr><td><strong>E3.2</strong></td><td>Make requests and ask concise questions using appropriate language in different contexts</td><td>Asking clear, polite who/what/when/how questions after an explanation.</td></tr>
        <tr><td><strong>E3.3</strong></td><td>Communicate information and opinions clearly on a range of topics</td><td>Speaking clearly at steady volume so everyone in the room hears you.</td></tr>
        <tr><td><strong>E3.4</strong></td><td>Respond appropriately to questions on a range of straightforward topics</td><td>Answering a peer's question directly instead of giving a one-word shrug.</td></tr>
        <tr><td><strong>E3.5</strong></td><td>Follow and understand the main points of discussions</td><td>Nodding, eye contact, and referencing what another speaker just said.</td></tr>
        <tr><td><strong>E3.6</strong></td><td>Make relevant contributions to group discussions</td><td>Sharing at least 2&ndash;3 relevant ideas connected to the group topic.</td></tr>
        <tr><td><strong>E3.7</strong></td><td>Respect the turn-taking rights of others during discussions, using appropriate language for interjection</td><td>Waiting for a pause and using polite phrases (<em>"Excuse me, can I add..."</em>).</td></tr>
      </tbody>
    </table>

    <h3 style="margin-top:8px;">Level 1 Subject Content (L1.1&ndash;L1.8)</h3>
    <table class="data-table">
      <thead>
        <tr><th style="width:10%;">Code</th><th style="width:55%;">Official Level 1 Requirement</th><th style="width:35%;">Assessed Task &amp; Evidence</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>L1.1</strong></td><td>Identify relevant information and lines of argument in explanations or presentations</td><td>Task 1 (Peer Talks) &amp; Task 2: Tracking speaker points accurately.</td></tr>
        <tr><td><strong>L1.2</strong></td><td>Make requests and ask relevant questions to obtain specific information in different contexts</td><td>Task 1 Q&amp;A &amp; Task 2: Asking focused follow-up questions.</td></tr>
        <tr><td><strong>L1.3</strong></td><td>Respond effectively to detailed questions</td><td>Task 1 Q&amp;A: Explaining your reasons clearly when questioned by peers.</td></tr>
        <tr><td><strong>L1.4</strong></td><td>Communicate information, ideas and opinions clearly and accurately on a range of topics</td><td>Task 1 Talk &amp; Task 2: Structured opening, middle, and ending.</td></tr>
        <tr><td><strong>L1.5</strong></td><td>Express opinions and arguments and support them with evidence</td><td>Task 1 &amp; Task 2: Giving reasons, workplace facts, or examples.</td></tr>
        <tr><td><strong>L1.6</strong></td><td>Follow and understand discussions and make contributions relevant to the situation and the subject</td><td>Task 2: Staying on topic and building on group ideas.</td></tr>
        <tr><td><strong>L1.7</strong></td><td>Use appropriate phrases, registers and adapt contributions to take account of audience, purpose and medium</td><td>Task 1 &amp; Task 2: Polite formal/semi-formal English, zero slang.</td></tr>
        <tr><td><strong>L1.8</strong></td><td>Respect the turn-taking rights of others during discussions, using appropriate language for interjection</td><td>Task 2: Zero interrupting over peers; inviting quieter members in.</td></tr>
      </tbody>
    </table>
    """
    pages.append(page_shell("Standards &bull; Entry 3 &amp; Level 1 (E3.1&ndash;L1.8)", p4, 4))

    # PAGE 5: DfE Standards Level 2 (L2.1–L2.10)
    p5 = """
    <h1>Statutory DfE Standards: Level 2 (L2.1&ndash;L2.10)</h1>
    <p>Level 2 is equivalent to GCSE Grade 4 (C) and demands confident command of extended presentations, evidence-backed persuasion, strategic questioning, and active discussion management.</p>

    <table class="data-table">
      <thead>
        <tr>
          <th style="width:9%;">Code</th>
          <th style="width:46%;">Official Level 2 Subject Content Statement</th>
          <th style="width:15%;">Task(s)</th>
          <th style="width:30%;">Concrete Pass Evidence Required</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><strong>L2.1</strong></td><td>Identify relevant information from extended explanations or presentations</td><td>Task 1 (Listener)<br>Task 2</td><td>Recall specific facts/statistics from a peer's 5-min presentation when questioning or summarising.</td></tr>
        <tr><td><strong>L2.2</strong></td><td>Follow narratives and lines of argument</td><td>Task 1 &amp; Task 2</td><td>Track the logical chain of an argument and respond to its core reasoning rather than a side detail.</td></tr>
        <tr><td><strong>L2.3</strong></td><td>Respond effectively to detailed or extended questions and feedback</td><td>Task 1 (Q&amp;A)<br>Task 2</td><td>Handle challenging multi-part peer questions calmly, adding extra workplace facts or examples.</td></tr>
        <tr><td><strong>L2.4</strong></td><td>Make requests and ask detailed and pertinent questions to obtain specific information in a range of contexts</td><td>Task 1 (Q&amp;A)<br>Task 2</td><td>Ask probing, multi-layered questions (e.g. querying costs, risks, or exceptions) after peer talks.</td></tr>
        <tr><td><strong>L2.5</strong></td><td>Communicate information, ideas and opinions clearly and effectively, providing further detail and development if required</td><td>Task 1 (Speaker)<br>Task 2</td><td>Deliver a structured 5-minute talk from cue cards (not read verbatim) and elaborate points naturally.</td></tr>
        <tr><td><strong>L2.6</strong></td><td>Express opinions and arguments and support them with relevant and persuasive evidence</td><td>Task 1 &amp; Task 2</td><td>Back opinions with statistics, trial results, case studies, or statutory policies (not bare personal feelings).</td></tr>
        <tr><td><strong>L2.7</strong></td><td>Use language that is effective, accurate and appropriate to context and situation</td><td>Task 1 &amp; Task 2</td><td>Maintain formal/professional register, accurate vocabulary, and rhetorical signposting throughout.</td></tr>
        <tr><td><strong>L2.8</strong></td><td>Make relevant and constructive contributions to move a discussion forward</td><td>Task 2</td><td>Synthesise viewpoints, propose compromises, or raise a fresh angle so the group reaches consensus.</td></tr>
        <tr><td><strong>L2.9</strong></td><td>Adapt contributions to discussions to suit audience, purpose and medium</td><td>Task 1 &amp; Task 2</td><td>Adjust tone, camera/mic clarity (if online), and explanations to match non-specialist peers.</td></tr>
        <tr><td><strong>L2.10</strong></td><td>Interject and redirect discussion using appropriate language and register</td><td>Task 2</td><td>Politely step in (<em>"Could I come in here to consider..."</em>) and steer off-topic peers back to the brief.</td></tr>
      </tbody>
    </table>

    <div class="grid-2" style="margin-top:6px;">
      <div class="card-tip">
        <strong style="color:#d97706;">Golden Rule &bull; The 2-Column Grid Secret:</strong> Assessors look for explicit proof of <strong>L2.1</strong> and <strong>L2.2</strong>. Jotting peers' claims in a 2-column listening grid lets you quote them directly (<em>"Building on Thomas's point about the 65% drop in sick days..."</em>).
      </div>
      <div class="card-trap">
        <strong style="color:#dc2626;">Common Level 2 Fail Trigger &bull; L2.8 &amp; L2.10:</strong> Repeating what someone already said (<em>"I agree with Amara"</em>) does NOT pass L2.8 or L2.10. You must <strong>add new evidence</strong> or <strong>diplomatically steer the group</strong> forward.
      </div>
    </div>
    """
    pages.append(page_shell("Standards &bull; Level 2 (L2.1&ndash;L2.10)", p5, 5))

    # PAGE 6: Assessor Record Sheet Deconstructed
    p6 = """
    <h1>The Official Assessor Record Sheet Deconstructed</h1>
    <p>Whether your centre enters you with <strong>Pearson Edexcel</strong> or <strong>Open Awards</strong>, your pass is awarded on the <strong>Assessor Record Sheet</strong> (also called the Observation Record or Witness Testimony). Understanding how assessors mark this sheet removes all exam-day mystery.</p>

    <div class="card-concept">
      <strong style="color:#0f4c5c;">How Assessors Actually Score You:</strong> Assessors cannot simply write <em>"Spoke well — Pass."</em> External quality assurers (EQAs) require <strong>specific behavioural evidence and verbatim quotes</strong> linked to every criterion code (<code>L2.1</code> to <code>L2.10</code>) alongside signed pre-discussion notes and recording timestamps.
    </div>

    <table class="data-table">
      <thead>
        <tr><th style="width:24%;">Record Sheet Section</th><th style="width:38%;">What the Assessor Must Record</th><th style="width:38%;">How You Guarantee the Tick</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>1. Centre &amp; Cohort Metadata</strong></td><td>Centre ID, Assessor name, assessment date, level, and names/roles of all 3&ndash;5 cohort candidates.</td><td>State your full name clearly at the start of the recording and use peers' names naturally.</td></tr>
        <tr><td><strong>2. Task 1 Presentation Log</strong></td><td>Presentation topic, exact start/end duration (~5 mins L2; 3&ndash;4 mins L1), use of cue cards/slides.</td><td>Stick strictly to timing; hold small numbered cue cards at chest height; avoid reading slides word-for-word.</td></tr>
        <tr><td><strong>3. Task 1 Q&amp;A Evidence</strong></td><td>Questions asked BY you to peers (<code>L2.4</code>) AND your responses TO peer questions (<code>L2.3</code>).</td><td>Ask at least 2 detailed questions across peers' talks and give 30&ndash;45 second evidenced replies to questions asked of you.</td></tr>
        <tr><td><strong>4. Task 2 Research Verification</strong></td><td>Confirmation that written pre-discussion research notes were prepared and submitted beforehand.</td><td>Submit a neat 1-page bullet-point research sheet citing at least 2 named facts/statistics before Task 2 starts.</td></tr>
        <tr><td><strong>5. Task 2 Discussion Matrix</strong></td><td>Dated/timed evidence across <code>L2.5&ndash;L2.10</code>: evidence cited, building on peers, polite interjections, redirects.</td><td>Speak 4&ndash;6 balanced times across 15 minutes; cite research; link to peers by name; help summarise at minute 13&ndash;15.</td></tr>
      </tbody>
    </table>

    <div class="grid-2" style="margin-top:6px;">
      <div class="card-method">
        <strong style="color:#16a34a;">The "Tutor Silence" Rule (Task 1 Handover)</strong>
        <p style="margin:3px 0 0 0;">In official Level 2 assessments, the assessor stays silent when you finish your 5-minute talk. Do <strong>not</strong> freeze and stare at the tutor! Say: <em>"Thank you for listening. I would now like to invite any questions from the group."</em></p>
      </div>
      <div class="card-exam">
        <strong style="color:#7c3aed;">IQA &amp; Recording Compliance</strong>
        <p style="margin:3px 0 0 0;">Open Awards and Pearson Edexcel require audio-visual recordings of sample assessments for Internal Quality Assurance (IQA) and Standards Verification. Frame your head and shoulders clearly on camera.</p>
      </div>
    </div>
    """
    pages.append(page_shell("Guidance &bull; Assessor Record Sheet Deconstructed", p6, 6))

    # PAGE 7: Completed Assessor Record Sheet Exemplar
    p7 = """
    <h1>Example Completed Assessor Record Sheet (Level 2)</h1>
    <p>Study this authentic Level 2 Assessor Record Sheet example answer for a 3-candidate cohort (<strong>Constantin</strong>, <strong>Thomas</strong>, and <strong>Amara</strong>) to see the exact detail assessors record to confirm a clean Pass.</p>

    <div class="workplace-memo" style="margin-top:3px;">
      <div style="display:flex; justify-content:space-between; font-weight:800; color:#0f4c5c; border-bottom:1px solid #cbd5e1; padding-bottom:3px; margin-bottom:4px;">
        <span>EXAMPLE ASSESSOR RECORD SHEET &bull; PEARSON EDEXCEL / OPEN AWARDS L2</span>
        <span>COHORT RESULT: PASS</span>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:4px; font-size:7.6pt;">
        <div><strong>Assessor:</strong> Subi (Lead Functional Skills Assessor)</div>
        <div><strong>Candidates:</strong> Constantin (A), Thomas (B), Amara (C)</div>
        <div><strong>Task 1 (Cand A):</strong> Dealing with Difficult Customers (5m 10s + 4m Q&amp;A)</div>
        <div><strong>Task 2 (Group):</strong> Should Companies Move to a 4-Day Working Week? (15m)</div>
      </div>
    </div>

    <table class="data-table">
      <thead>
        <tr><th style="width:10%;">Code</th><th style="width:32%;">Criterion Focus</th><th style="width:10%;">Result</th><th style="width:48%;">Assessor Recorded Evidence (Candidate A: Constantin)</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>L2.1</strong></td><td>Relevant info from extended talks</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Extracted key points from Thomas's and Amara's talks, referencing staffing figures accurately during Q&amp;A.</td></tr>
        <tr><td><strong>L2.2</strong></td><td>Follow lines of argument</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Tracked Amara's childcare logistics argument in Task 2 and addressed shift-timing constraints directly.</td></tr>
        <tr><td><strong>L2.3</strong></td><td>Respond to detailed questions</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Answered Thomas's probing question on verbal abuse policy and Amara's query on no-receipt returns clearly.</td></tr>
        <tr><td><strong>L2.4</strong></td><td>Ask detailed, pertinent questions</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Asked Thomas: <em>"How would your training proposal cover temporary agency staff during peak December shifts?"</em></td></tr>
        <tr><td><strong>L2.5</strong></td><td>Communicate clearly &amp; develop</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Delivered 5-min talk from 5 bulleted cue cards with steady pace, clear signposting, and natural eye contact.</td></tr>
        <tr><td><strong>L2.6</strong></td><td>Support opinions with evidence</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Cited 70% customer churn statistic in Task 1 and warehouse 10&ndash;15 mile daily walking data in Task 2.</td></tr>
        <tr><td><strong>L2.7</strong></td><td>Effective, appropriate language</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Maintained professional workplace register throughout; zero slang or aggressive phrasing.</td></tr>
        <tr><td><strong>L2.8</strong></td><td>Constructive contributions</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Proposed rotating rest days as a practical compromise bridging Thomas's wellbeing model and Amara's cover concern.</td></tr>
        <tr><td><strong>L2.9</strong></td><td>Adapt to audience &amp; purpose</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Defined retail KPIs plainly for peers from admin/warehousing backgrounds; checked audience understanding.</td></tr>
        <tr><td><strong>L2.10</strong></td><td>Polite interject &amp; redirect</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Politely interjected at 09:40: <em>"Sorry to come in there, Amara — should we look at how managers schedule shift cover?"</em></td></tr>
      </tbody>
    </table>
    """
    pages.append(page_shell("Guidance &bull; Completed Record Sheet Example Answer", p7, 7))

    # PAGE 8: Candidate Diagnostic Self-Audit Matrix
    p8 = """
    <h1>My Confidence Check</h1>
    <p>Before beginning your preparation, rate your current confidence (<strong>1 = Needs Work</strong>, <strong>2 = Developing</strong>, <strong>3 = Exam Ready</strong>) across all core Speaking, Listening &amp; Communicating skills.</p>

    <table class="data-table">
      <thead>
        <tr><th style="width:12%;">Code(s)</th><th style="width:58%;">Core Spoken &amp; Listening Competency</th><th style="width:10%;">1</th><th style="width:10%;">2</th><th style="width:10%;">3</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>E3.1 / L2.1</strong></td><td>I can listen actively to a 3&ndash;5 minute talk and note down 3+ specific facts without interrupting.</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
        <tr><td><strong>E3.2 / L2.4</strong></td><td>I can ask detailed open follow-up questions (how/why/what if) rather than simple yes/no questions.</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
        <tr><td><strong>L1.4 / L2.5</strong></td><td>I can present for 3&ndash;5 minutes using short bullet-point cue cards without reading full sentences.</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
        <tr><td><strong>E3.4 / L2.3</strong></td><td>I can answer unexpected or challenging audience questions calmly using workplace evidence.</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
        <tr><td><strong>L1.5 / L2.6</strong></td><td>I back up my opinions with statistics, real studies, or examples instead of saying "I just think...".</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
        <tr><td><strong>L1.7 / L2.7</strong></td><td>I use formal, respectful English and avoid filler slang ("like", "yeah basically", "innit").</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
        <tr><td><strong>L2.8</strong></td><td>I build on other people's points by name and propose practical compromises to move talks forward.</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
        <tr><td><strong>E3.7 / L2.10</strong></td><td>I wait for natural pauses to interject politely and help steer off-topic chats back to the task.</td><td><span class="check-box"></span></td><td><span class="check-box"></span></td><td><span class="check-box"></span></td></tr>
      </tbody>
    </table>

    <div class="card-tip" style="margin-top:6px;">
      <strong style="color:#d97706;">Tutor Action Plan:</strong> Any row you ticked as <strong>1</strong> or <strong>2</strong> should be your top priority in Parts 2&ndash;5. Use the printable 2-column listening grid (p. 35) and phrase bank (p. 39) in every rehearsal!
    </div>
    <div class="workspace-ruled" style="min-height:145px;">My Top 3 Speaking &amp; Listening Goals Before Assessment Day...</div>
    """
    pages.append(page_shell("Skills Check &bull; My Confidence Check", p8, 8))

    # PAGE 9: Entry 3 Task A — Listening & Asking Questions
    p9 = """
    <h1>Entry 3 &bull; Listening &amp; Asking Clear Questions</h1>
    <p><span class="slc-badge">E3.1</span> <span class="slc-badge">E3.2</span> At Entry 3, you are assessed in supportive small-group conversations. You must show that you can listen carefully to straightforward workplace or everyday explanations and ask clear, polite questions to check details.</p>

    <div class="grid-2">
      <div class="card-concept">
        <strong style="color:#0284c7;">Active Listening Signals (E3.1)</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li>Look at the person speaking and nod gently to show attention.</li>
          <li>Listen for <strong>key numbers, times, dates, and safety rules</strong>.</li>
          <li>Jot down 2&ndash;3 quick reminder words while they speak.</li>
        </ul>
      </div>
      <div class="card-method">
        <strong style="color:#16a34a;">The 4 Question Starters (E3.2)</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li><strong>"Could you tell me what time...?"</strong> (Checking schedule)</li>
          <li><strong>"Where do we need to put...?"</strong> (Checking location)</li>
          <li><strong>"Who should I speak to if...?"</strong> (Checking responsibility)</li>
          <li><strong>"What happens if someone...?"</strong> (Checking contingency)</li>
        </ul>
      </div>
    </div>

    <h3>Worked Dialogue Model &bull; Warehouse Morning Shift Briefing</h3>
    <div class="dialogue-box">
      <p><strong>Supervisor (Sam):</strong> "Good morning team. Today we have three lorries arriving at Bay 2 between 09:30 and 11:00. All chilled boxes must go straight into Fridge C. Please wear your high-vis vests and steel-toe boots at all times. If a pallet is damaged, leave it by the red line and tell Nadia."</p>
      <p><strong>Candidate (Priya &mdash; E3.1 &amp; E3.2 Pass):</strong> "Thanks, Sam. You mentioned three lorries at Bay 2 from 09:30 <span class="slc-badge slc-badge-teal">E3.1</span>. Could you tell me which barcode scanner we should use for Fridge C, and what we should do if Nadia is on her break when a damaged pallet arrives?" <span class="slc-badge slc-badge-gold">E3.2</span></p>
      <p style="margin-bottom:0;"><strong>Supervisor (Sam):</strong> "Great questions, Priya. Use Scanner 4 on the charging dock, and if Nadia is away, please log it with Hassan at the main desk."</p>
    </div>

    <div class="card-trap">
      <strong style="color:#dc2626;">Entry 3 Trap:</strong> Do not just say <em>"Okay, got it"</em> when asked if you have any questions! You must ask at least <strong>one clear, polite request or question</strong> to pass E3.2.
    </div>
    """
    pages.append(page_shell("Entry 3 &bull; Listening &amp; Questions (E3.1&ndash;E3.2)", p9, 9))

    # PAGE 10: Entry 3 Practice Drill
    p10 = """
    <h1>Entry 3 &bull; Candidate Question Builder Drill</h1>
    <p><span class="slc-badge">E3.1</span> <span class="slc-badge">E3.2</span> Read this short workplace announcement aloud with a partner, extract the three key facts, and write two polite questions you could ask.</p>

    <div class="card-practice">
      <strong style="color:#0f4c5c;">Spoken Announcement Scenario: Community Centre Open Day</strong>
      <p style="margin:4px 0 0 0;"><em>"Hello everyone. Next Saturday, 14 November, our community centre is hosting a Winter Jobs &amp; Training Fair from 10:00 am to 2:00 pm in the Main Hall. Local employers will have stalls offering apprenticeships and part-time shop roles. Volunteers need to arrive by 09:15 to help set up tables and hand out welcome packs at the front door. Tea and sandwiches will be provided in Room 3."</em></p>
    </div>

    <h3>Part A: Extract 3 Key Facts (E3.1)</h3>
    <div class="workspace-ruled" style="min-height:80px;">1. Date &amp; Time of Fair: ______________________________________________________
2. Volunteer Arrival Time &amp; Job: _______________________________________________
3. Where Refreshments Are: __________________________________________________</div>

    <h3>Part B: Write 2 Polite, Clear Follow-Up Questions (E3.2)</h3>
    <p style="font-size:8pt; color:#475569;">Tip: Ask about parking, uniform/dress code, or what to do if visitors need extra help.</p>
    <div class="workspace-ruled" style="min-height:105px;">Question 1: __________________________________________________________________

Question 2: __________________________________________________________________</div>

    <div class="card-tip">
      <strong style="color:#d97706;">Check Solutions on Page 40:</strong> Practise saying your two questions out loud at a calm, steady pace before checking the benchmark answers on page 40.
    </div>
    """
    pages.append(page_shell("Entry 3 &bull; Question Builder Drill", p10, 10))

    # PAGE 11: Entry 3 Expressing Opinions & Turn-Taking
    p11 = """
    <h1>Entry 3 &bull; Expressing Opinions &amp; Turn-Taking</h1>
    <p><span class="slc-badge">E3.3</span> <span class="slc-badge">E3.4</span> <span class="slc-badge">E3.5</span> <span class="slc-badge">E3.6</span> <span class="slc-badge">E3.7</span> In your second Entry 3 discussion, you share simple opinions with 2&ndash;4 peers, answer straightforward questions, and respect everyone's turn to speak.</p>

    <div class="grid-3">
      <div class="card-concept">
        <strong style="color:#0284c7;">Give Opinion + Reason</strong>
        <p style="margin:3px 0 0 0;">Always add <em>"because..."</em>:<br><em>"I think we should add more benches <strong>because</strong> older visitors need a rest."</em></p>
      </div>
      <div class="card-method">
        <strong style="color:#16a34a;">Polite Turn-Taking</strong>
        <p style="margin:3px 0 0 0;">Never talk over a peer. Wait for a breath pause and say:<br><em>"Excuse me, may I add something?"</em></p>
      </div>
      <div class="card-tip">
        <strong style="color:#d97706;">Invite Quieter Peers</strong>
        <p style="margin:3px 0 0 0;">Assessors love teamwork:<br><em>"What do you think about this, Maya?"</em></p>
      </div>
    </div>

    <h3>Worked Group Discussion Model &bull; Improving Our Local Park</h3>
    <div class="dialogue-box">
      <p><strong>Leo:</strong> "In my opinion, the park needs brighter path lights first, because it gets very dark after 4 pm in winter and people feel unsafe walking home." <span class="slc-badge slc-badge-teal">E3.3</span></p>
      <p><strong>Maya:</strong> "I agree with Leo about the lights <span class="slc-badge slc-badge-teal">E3.5</span>. Could I also suggest putting two extra recycling bins near the playground? Last Sunday there were plastic bottles on the grass." <span class="slc-badge slc-badge-purple">E3.6 / E3.7</span></p>
      <p><strong>Leo:</strong> "That is a good idea, Maya. Do you think the council can afford both lights and bins this year?" <span class="slc-badge slc-badge-gold">E3.2</span></p>
      <p style="margin-bottom:0;"><strong>Maya:</strong> "Yes, bins are quite cheap to install, so maybe we can ask for bins right away and lights next month." <span class="slc-badge slc-badge-teal">E3.4</span></p>
    </div>

    <div class="card-trap">
      <strong style="color:#dc2626;">Entry 3 Traps to Avoid:</strong> (1) Sitting silently for 5 minutes; (2) Interrupting mid-sentence; (3) Giving one-word answers like <em>"Yeah"</em> or <em>"Dunno"</em> when asked a question.
    </div>
    """
    pages.append(page_shell("Entry 3 &bull; Opinions &amp; Turn-Taking (E3.3&ndash;E3.7)", p11, 11))

    # PAGE 12: Entry 3 Phrase Bank & Drill
    p12 = """
    <h1>Entry 3 &bull; Discussion Phrase Bank &amp; Drill</h1>
    <p>Practise using polite Entry 3 phrases so your contributions sound natural, clear, and respectful during your group assessment.</p>

    <table class="data-table">
      <thead>
        <tr><th style="width:28%;">Speaking Purpose</th><th style="width:72%;">Ready-to-Use Entry 3 Phrases</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Sharing an Opinion (E3.3)</strong></td><td>"In my opinion, we should..." / "I feel that... because..." / "From my experience at work..."</td></tr>
        <tr><td><strong>Showing You Listened (E3.5)</strong></td><td>"I agree with [Name] because..." / "That is a helpful point about..."</td></tr>
        <tr><td><strong>Polite Disagreement (E3.6)</strong></td><td>"I see what you mean, however I think..." / "That could work, or maybe we could try..."</td></tr>
        <tr><td><strong>Joining In Politely (E3.7)</strong></td><td>"Excuse me, could I add a quick point?" / "May I say something about that?"</td></tr>
        <tr><td><strong>Inviting Others (E3.7)</strong></td><td>"What do you think, [Name]?" / "Does anyone else have an idea?"</td></tr>
      </tbody>
    </table>

    <h3>Practice Drill: Fix These Weak Entry 3 Contributions</h3>
    <div class="card-practice">
      <p><strong>1. Weak:</strong> <em>(Interrupting loudly)</em> "No, that's stupid, nobody goes to the park in rain!"</p>
      <div class="workspace-ruled" style="min-height:46px;">Rewrite politely (E3.7): _______________________________________________________</div>
      <p style="margin-top:6px;"><strong>2. Weak:</strong> <em>(When asked why training helps)</em> "Good." (1-word reply)</p>
      <div class="workspace-ruled" style="min-height:46px;">Expand clearly with a reason (E3.4): ___________________________________________</div>
    </div>
    """
    pages.append(page_shell("Entry 3 &bull; Phrase Bank &amp; Drill", p12, 12))

    # PAGE 13: E3 Mini Mock 1
    p13 = """
    <h1>Entry 3 &bull; Mini Mock Discussion 1</h1>
    <p><span class="slc-badge">E3.1&ndash;E3.7</span> Practise this 10-minute group discussion with 2&ndash;4 classmates or your tutor. Take 5 minutes before speaking to jot down 2 ideas below.</p>

    <div class="card-concept">
      <strong style="color:#0f4c5c;">Scenario Brief: Planning a Neighbourhood Volunteering Day</strong>
      <p style="margin:4px 0 0 0;">Your college or workplace wants to spend one Saturday volunteering in the local community. As a group, decide: (1) Which project to choose (litter pick, painting a community hall, or planting flowers at a care home); (2) What tools or safety gear people need; and (3) How to advertise it to neighbours.</p>
    </div>

    <div class="grid-2">
      <div class="card-practice">
        <strong>My 2 Ideas + Reasons (E3.3 / E3.6)</strong>
        <div class="workspace-ruled" style="min-height:110px;">Idea 1: _______________________________
Reason: ______________________________
Idea 2: _______________________________
Reason: ______________________________</div>
      </div>
      <div class="card-practice">
        <strong>Questions I Will Ask Peers (E3.2)</strong>
        <div class="workspace-ruled" style="min-height:110px;">1. ___________________________________

2. ___________________________________</div>
      </div>
    </div>

    <div class="card-method">
      <strong style="color:#16a34a;">Post-Practice Self-Check:</strong>
      <span class="check-box"></span> Listened quietly (E3.1) &nbsp;
      <span class="check-box"></span> Asked 2 questions (E3.2) &nbsp;
      <span class="check-box"></span> Shared 2+ ideas (E3.3/E3.6) &nbsp;
      <span class="check-box"></span> Took turns politely (E3.7)
    </div>
    """
    pages.append(page_shell("Entry 3 &bull; Mini Mock 1", p13, 13))

    # PAGE 14: E3 Mini Mock 2
    p14 = """
    <h1>Entry 3 &bull; Mini Mock Discussion 2</h1>
    <p><span class="slc-badge">E3.1&ndash;E3.7</span> Practise a workplace scenario requiring clear agreement and practical problem-solving.</p>

    <div class="card-concept">
      <strong style="color:#0f4c5c;">Scenario Brief: Improving Our Staff Breakroom &amp; Healthy Snacks</strong>
      <p style="margin:4px 0 0 0;">Your manager has given your team a budget of &pound;150 to improve the workplace breakroom. Discuss as a group: (1) What food, drinks, or equipment would help staff most; (2) How to keep the kitchen clean and tidy on busy shifts; and (3) Who will check supplies each week.</p>
    </div>

    <div class="grid-2">
      <div class="card-practice">
        <strong>Role Card Prompts (Pick One)</strong>
        <ul style="margin:4px 0 0 15px; padding:0; font-size:8pt;">
          <li><strong>Speaker A:</strong> Wants fresh fruit, herbal teas, and a new microwave.</li>
          <li><strong>Speaker B:</strong> Worried about messy sinks and wants a cleaning rota.</li>
          <li><strong>Speaker C:</strong> Wants cheaper snacks for night-shift workers.</li>
        </ul>
      </div>
      <div class="card-tip">
        <strong style="color:#d97706;">Key Goal: Reach a Shared Decision</strong>
        <p style="margin:3px 0 0 0;">At the end of 10 minutes, one person should summarise what the group agreed: <em>"So overall, we agree to spend &pound;100 on..."</em></p>
      </div>
    </div>

    <div class="workspace-ruled" style="min-height:110px;">My Discussion Notes, Peer Names &amp; Agreed Decision:
</div>
    """
    pages.append(page_shell("Entry 3 &bull; Mini Mock 2", p14, 14))

    # PAGE 15: Level 1 Task 1 Short Talk
    p15 = """
    <h1>Level 1 Task 1 &bull; Delivering a 3&ndash;4 Minute Short Talk</h1>
    <p><span class="slc-badge">L1.3</span> <span class="slc-badge">L1.4</span> <span class="slc-badge">L1.5</span> <span class="slc-badge">L1.7</span> At Level 1, Task 1 moves from informal chat to a structured <strong>3&ndash;4 minute short talk or explanation</strong> followed by peer questions. Use bulleted cue cards &mdash; never read a full written essay aloud.</p>

    <div class="grid-4">
      <div class="card-concept" style="margin-bottom:0;"><strong>1. Greeting (20s)</strong><br>Welcome peers, state topic clearly, explain why it matters.</div>
      <div class="card-method" style="margin-bottom:0;"><strong>2. Point 1 (60s)</strong><br>Main benefit or first key step with 1 clear example.</div>
      <div class="card-tip" style="margin-bottom:0;"><strong>3. Point 2 (60s)</strong><br>Practical safety/cost details with simple facts.</div>
      <div class="card-exam" style="margin-bottom:0;"><strong>4. Close &amp; Q&amp;A</strong><br>Summarise main message and invite questions politely.</div>
    </div>

    <h3 style="margin-top:8px;">Worked Level 1 Short Talk Example &bull; "Safe Cycling to College &amp; Work"</h3>
    <div class="dialogue-box">
      <p><strong>Opening:</strong> "Good morning everyone. Today I am going to talk for three minutes about why cycling to college or work is a great choice, and three easy ways to stay safe on busy town roads." <span class="slc-badge slc-badge-teal">L1.4 / L1.7</span></p>
      <p><strong>Body (With Evidence):</strong> "First, cycling saves money. A monthly bus pass costs around &pound;65 in our town, whereas cycling costs nothing after buying a second-hand bike <span class="slc-badge slc-badge-gold">L1.5</span>. Second, to stay safe, always wear a bright reflective vest, fit front white and rear red lights, and signal clearly before turning right."</p>
      <p><strong>Closing &amp; Q&amp;A Handover:</strong> "To sum up, cycling keeps you fit, saves over &pound;700 a year, and is very safe if you wear visible gear. Thank you for listening &mdash; does anyone have any questions?"</p>
      <p style="margin-bottom:0;"><strong>Sample Q&amp;A Reply (L1.3):</strong> <em>Peer asks: "What about rainy winter days?"</em> &rarr; "Good question! I carry lightweight waterproof trousers in my backpack and use mudguards, which takes two minutes to put on before setting off."</p>
    </div>
    """
    pages.append(page_shell("Level 1 &bull; Task 1 Short Talk (L1.3&ndash;L1.5, L1.7)", p15, 15))

    # PAGE 16: Level 1 Task 1 Talk Planner & Q&A Drill
    p16 = """
    <h1>Level 1 &bull; Short Talk Planner &amp; Peer Q&amp;A Drill</h1>
    <p><span class="slc-badge">L1.1</span> <span class="slc-badge">L1.2</span> <span class="slc-badge">L1.4</span> Plan your own 3&ndash;4 minute Level 1 talk in bullet points below (never full paragraphs), then practise writing specific L1.2 questions for a peer's talk.</p>

    <div class="card-practice">
      <strong>Choose a Topic:</strong> (A) Managing Exam Stress &bull; (B) Healthy Cooking on a Budget &bull; (C) Why Volunteering Helps Your CV &bull; (D) A Skill from Your Job
      <div class="workspace-ruled" style="min-height:110px;">Opening Hook &amp; Purpose: ____________________________________________________
Key Point 1 + Fact/Example: ___________________________________________________
Key Point 2 + Fact/Example: ___________________________________________________
Closing Summary + Q&amp;A Invitation: _____________________________________________</div>
    </div>

    <h3>Peer Q&amp;A Practice Drill (L1.2): Write 2 Specific Questions</h3>
    <p style="font-size:8pt;">Imagine a classmate just gave a short talk about <em>"Starting an Apprenticeship in Retail"</em> and mentioned working Saturdays and learning till software.</p>
    <div class="workspace-ruled" style="min-height:76px;">1. Specific Question on Training / Software: _______________________________________

2. Specific Question on Weekend Hours / Balance: _________________________________</div>
    """
    pages.append(page_shell("Level 1 &bull; Short Talk Planner &amp; Q&amp;A Drill", p16, 16))

    # PAGE 17: Level 1 Task 2 Formal Group Discussion
    p17 = """
    <h1>Level 1 Task 2 &bull; 10-Minute Formal Group Discussion</h1>
    <p><span class="slc-badge">L1.5</span> <span class="slc-badge">L1.6</span> <span class="slc-badge">L1.7</span> <span class="slc-badge">L1.8</span> In Level 1 Task 2, 3&ndash;5 learners hold a structured 10-minute formal discussion. Every learner must support opinions with reasons/evidence, use polite formal register, and take turns respectfully.</p>

    <h3>Worked Level 1 Discussion Extract &bull; "Banning Disposable Cups in Canteens"</h3>
    <div class="dialogue-box">
      <p><strong>Tariq:</strong> "I believe our college canteen should stop giving out single-use plastic and paper cups. In our induction leaflet it said the canteen throws away over 1,500 cups a week, which creates huge landfill waste." <span class="slc-badge slc-badge-gold">L1.5</span></p>
      <p><strong>Chloe:</strong> "Following on from Tariq's statistic <span class="slc-badge slc-badge-teal">L1.6</span>, I agree we need less waste, though what happens if a student forgets their reusable mug? Perhaps we could charge 25p extra for a paper cup instead of a total ban." <span class="slc-badge slc-badge-purple">L1.7 / L1.8</span></p>
      <p><strong>Tariq:</strong> "That is a fair compromise, Chloe. What do you think about offering a &pound;2 reusable college cup at reception, Ben?" <span class="slc-badge slc-badge-teal">L1.8</span></p>
      <p style="margin-bottom:0;"><strong>Ben:</strong> "Yes, a cheap reusable cup plus a 25p discount on hot drinks would encourage everyone to bring their own cup within a month."</p>
    </div>

    <div class="grid-2" style="margin-top:6px;">
      <div class="card-method">
        <strong style="color:#16a34a;">3 Keys to Passing Level 1 Task 2</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li>Cite at least 1 concrete fact, price, or example (<code>L1.5</code>).</li>
          <li>Mention a peer's name when replying (<code>L1.6</code>).</li>
          <li>Stay calm, polite, and free of casual slang (<code>L1.7</code>).</li>
        </ul>
      </div>
      <div class="card-trap">
        <strong style="color:#dc2626;">Examiner Trap &bull; Dominating or Hiding</strong>
        <p style="margin:3px 0 0 0;">Talking nonstop for 6 minutes without letting others speak fails <strong>L1.8</strong>. Saying only two short sentences across 10 minutes fails <strong>L1.6</strong>.</p>
      </div>
    </div>
    """
    pages.append(page_shell("Level 1 &bull; Task 2 Group Discussion (L1.5&ndash;L1.8)", p17, 17))

    # PAGE 18: Level 1 Register Swaps & Interjection Drill
    p18 = """
    <h1>Level 1 &bull; Register Control &amp; Polite Interjection</h1>
    <p><span class="slc-badge">L1.7</span> <span class="slc-badge">L1.8</span> Level 1 assessors check that you adapt your spoken language from casual everyday chat to polite, clear discussion register.</p>

    <table class="data-table">
      <thead>
        <tr><th style="width:45%;">Too Informal / Rude (Risk of Fail)</th><th style="width:55%;">Polite Level 1 Register (Pass Standard)</th></tr>
      </thead>
      <tbody>
        <tr><td>"Wait, hang on, you're totally wrong about buses!"</td><td>"Excuse me, could I share a different view on the bus timetable?"</td></tr>
        <tr><td>"Yeah, stuff like that is dead annoying innit."</td><td>"Yes, delays like that are very frustrating for commuters."</td></tr>
        <tr><td>"I dunno, maybe ask the boss or whatever."</td><td>"I am not certain, so I would suggest checking with the shift supervisor."</td></tr>
        <tr><td>"Shut up a sec, I want to say something."</td><td>"Could I just come in here for a moment to add a point?"</td></tr>
      </tbody>
    </table>

    <h3>Practice Drill: Upgrade These 3 Spoken Sentences to Level 1 Standard</h3>
    <div class="card-practice">
      <p><strong>1.</strong> "Basically, I reckon banning cars in town is a rubbish idea."</p>
      <div class="workspace-ruled" style="min-height:42px;">Upgrade (L1.5 &amp; L1.7): ______________________________________________________</div>
      <p style="margin-top:5px;"><strong>2.</strong> "You didn't explain how much the gym membership costs, mate."</p>
      <div class="workspace-ruled" style="min-height:42px;">Upgrade (L1.2 &amp; L1.7): ______________________________________________________</div>
      <p style="margin-top:5px;"><strong>3.</strong> "Hold on, we're chatting about football instead of the budget!"</p>
      <div class="workspace-ruled" style="min-height:42px;">Upgrade politely (L1.8): _____________________________________________________</div>
    </div>
    """
    pages.append(page_shell("Level 1 &bull; Register Swaps &amp; Interjection Drill", p18, 18))

    # PAGE 19: Level 1 Practice Assessment Pack
    p19 = """
    <h1>Level 1 &bull; Practice Assessment Pack (Tasks 1 &amp; 2)</h1>
    <p>Use these authentic Pearson Edexcel &amp; Open Awards style Level 1 practice briefs for classroom mocks or tutor-led video calls.</p>

    <div class="card-concept">
      <strong style="color:#0f4c5c;">Task 1 Practice Briefs (3&ndash;4 Minute Short Talk + Q&amp;A)</strong>
      <ul style="margin:4px 0 0 16px; padding:0;">
        <li><strong>Option 1 (Workplace):</strong> Explain an important health and safety procedure in your workplace or college workshop and why staff must follow it.</li>
        <li><strong>Option 2 (Everyday Life):</strong> Give a short talk on three practical ways households can cut monthly energy or food bills.</li>
        <li><strong>Option 3 (Community):</strong> Present an idea for a new club, sport, or evening class in your local town and how it would benefit residents.</li>
      </ul>
    </div>

    <div class="card-method" style="margin-top:6px;">
      <strong style="color:#16a34a;">Task 2 Practice Brief (10-Minute Group Discussion &bull; 3&ndash;5 Learners)</strong>
      <p style="margin:4px 0 0 0;"><strong>Topic:</strong> <em>Should mobile phones be strictly banned during working hours or lessons?</em></p>
      <p style="margin:3px 0 0 0;">Discuss: (1) Impact on concentration, customer service, and safety; (2) Emergencies and childcare contact needs; (3) Whether a "break-time only" rule is fairer than a complete ban.</p>
    </div>

    <div class="workspace-ruled" style="min-height:110px;">My Task 2 Prep Notes (2 Supporting Facts + 1 Compromise Proposal):
</div>
    """
    pages.append(page_shell("Level 1 &bull; Practice Assessment Pack", p19, 19))

    # PAGE 20: Level 1 Self-Audit & Mock Feedback
    p20 = """
    <h1>Level 1 &bull; Mock Assessment Self-Review Sheet</h1>
    <p>Complete this checklist right after rehearsing Level 1 Task 1 and Task 2 to confirm every outcome <strong>L1.1&ndash;L1.8</strong> is evidenced.</p>

    <table class="data-table">
      <thead>
        <tr><th style="width:12%;">Code</th><th style="width:68%;">Level 1 Verification Question</th><th style="width:20%;">Met?</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>L1.1</strong></td><td>Did I accurately note or recall main facts from a peer's short talk?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
        <tr><td><strong>L1.2</strong></td><td>Did I ask at least 2 clear, specific questions during Q&amp;A or discussion?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
        <tr><td><strong>L1.3</strong></td><td>Did I answer peers' questions clearly with extra helpful details?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
        <tr><td><strong>L1.4</strong></td><td>Did my 3&ndash;4 minute talk have a clear opening, body, and conclusion without reading a script?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
        <tr><td><strong>L1.5</strong></td><td>Did I support my opinions with facts, prices, or workplace examples?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
        <tr><td><strong>L1.6</strong></td><td>Did I stay on topic and connect my comments to what others said?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
        <tr><td><strong>L1.7</strong></td><td>Did I keep my tone polite, formal, and easy for everyone to understand?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
        <tr><td><strong>L1.8</strong></td><td>Did I wait for natural pauses and avoid talking over classmates?</td><td><span class="check-box"></span> Yes &nbsp; <span class="check-box"></span> Retry</td></tr>
      </tbody>
    </table>

    <div class="workspace-ruled" style="min-height:95px;">Tutor / Peer Feedback &amp; Next Steps for Level 2 Readiness:
</div>
    """
    pages.append(page_shell("Level 1 &bull; Mock Self-Review Sheet", p20, 20))

    # PAGE 21: Level 2 Task 1 Blueprint
    p21 = """
    <h1>Level 2 Task 1 &bull; 5-Minute Presentation &amp; 4-Min Q&amp;A</h1>
    <p><span class="slc-badge">L2.1</span> <span class="slc-badge">L2.3</span> <span class="slc-badge">L2.4</span> <span class="slc-badge">L2.5</span> <span class="slc-badge">L2.6</span> <span class="slc-badge">L2.7</span> <span class="slc-badge">L2.9</span> At Level 2, your Task 1 presentation must run for <strong>5 minutes</strong> on a detailed workplace, civic, or academic topic, followed by <strong>4 minutes of extended Q&amp;A</strong> led independently by you.</p>

    <div class="grid-2">
      <div class="card-concept">
        <strong style="color:#0284c7;">5-Minute Architecture (The 1-3-1 Rule)</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li><strong>Minute 0:00&ndash;0:45 (Hook &amp; Roadmap):</strong> Welcome group, hook with a vivid fact/question, preview 3 sections.</li>
          <li><strong>Minute 0:45&ndash;4:15 (3 Structured Pillars):</strong> Cause/Problem &rarr; Solutions/Rules &rarr; Measured Impact/Evidence.</li>
          <li><strong>Minute 4:15&ndash;5:00 (Summary &amp; Handover):</strong> Restate thesis clearly and invite questions independently.</li>
        </ul>
      </div>
      <div class="card-method">
        <strong style="color:#16a34a;">Surviving the 4-Minute Extended Q&amp;A (L2.3)</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li><strong>Step 1 &mdash; Validate:</strong> <em>"Thank you, Thomas, that is an important operational question."</em></li>
          <li><strong>Step 2 &mdash; Direct Answer + Evidence:</strong> Answer directly and cite a workplace rule, figure, or example.</li>
          <li><strong>Step 3 &mdash; Check Satisfaction:</strong> <em>"Does that clarify how our store handles that situation?"</em></li>
        </ul>
      </div>
    </div>

    <div class="card-trap" style="margin-top:6px;">
      <strong style="color:#dc2626;">Critical Level 2 Traps in Task 1:</strong>
      <ul style="margin:3px 0 0 16px; padding:0;">
        <li><strong>Reading Off Slides or a Script:</strong> Staring down at paragraphs or reading bullet-by-bullet from your screen fails <strong>L2.5</strong> and <strong>L2.9</strong>. Keep slides visual (3&ndash;5 words per bullet) and glance only at small hand-held cue cards.</li>
        <li><strong>Finishing Too Early (Under 4 Minutes):</strong> Speaking too fast out of nerves cuts out development detail. Rehearse with a stopwatch so you pace at ~125 words per minute.</li>
        <li><strong>One-Sentence Q&amp;A Replies:</strong> Giving a 5-second answer fails <strong>L2.3</strong> ("detailed or extended questions"). Aim for 25&ndash;40 seconds per answer.</li>
      </ul>
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Task 1 Presentation Blueprint", p21, 21))

    # PAGE 22: Level 2 Task 1 Full Worked Model
    p22 = """
    <h1>Level 2 Task 1 &bull; Worked Example Answer &amp; Q&amp;A Defence</h1>
    <p>Study this accredited Level 2 presentation model (<strong>Constantin</strong>, Retail &amp; Customer Service) demonstrating <code>L2.5</code>, <code>L2.6</code>, <code>L2.7</code>, <code>L2.9</code>, and <code>L2.3</code>.</p>

    <div class="transcript-turn">
      <strong>Card 1 &mdash; Opening Hook &amp; Roadmap (0:00&ndash;0:45):</strong><br>
      "Good afternoon Subi, Thomas, and Amara. Have you ever watched a calm shop floor turn tense in ten seconds because of one frustrated customer? Today I want to share practical de-escalation steps for dealing with difficult customers. I will cover why customers become upset, three golden rules every frontline worker can use, and the results our store achieved." <span class="slc-badge slc-badge-teal">L2.5 / L2.9</span>
    </div>
    <div class="transcript-turn">
      <strong>Cards 2&ndash;3 &mdash; Evidence &amp; Three Golden Rules (0:45&ndash;3:45):</strong><br>
      "Research shows over 70% of customers stop using a business not because of price, but because they felt ignored or treated rudely <span class="slc-badge slc-badge-gold">L2.6</span>. Most customers do not arrive wanting an argument; long queues or faulty items trigger stress. Our store uses three rules: first, listen actively without interrupting; second, apologise for their frustration to show empathy rather than blame; third, offer a clear practical solution such as a replacement or credit voucher."
    </div>
    <div class="transcript-turn">
      <strong>Card 4 &mdash; Impact &amp; Independent Q&amp;A Handover (3:45&ndash;5:00):</strong><br>
      "Across six months of using this approach, formal customer complaints at our branch dropped by 25% <span class="slc-badge slc-badge-gold">L2.6</span>, and new staff reported feeling far more confident under pressure. Thank you for listening. I would now welcome any questions from Thomas or Amara." <span class="slc-badge slc-badge-teal">L2.7</span>
    </div>

    <h3>Extended Q&amp;A Defence Model (L2.3)</h3>
    <div class="dialogue-box">
      <p><strong>Thomas (L2.4 Question):</strong> "Constantin, your three rules work for frustrated shoppers, but what happens if a customer becomes verbally abusive and shouts insults at a junior cashier?"</p>
      <p><strong>Constantin (L2.3 Model Reply):</strong> "Thank you, Thomas, that is a crucial distinction. Empathy never means accepting abuse. Our store operates a zero-tolerance policy: staff stay calm, politely state <em>'I want to help you, but I cannot continue if you shout'</em>, and immediately call the duty manager via headset. Protecting staff safety always comes before completing a sale."</p>
      <p style="margin-bottom:0;"><strong>Amara (L2.4 Question):</strong> "What if someone demands a cash refund for a faulty item without any receipt?"</p>
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Task 1 Worked Example Answer &amp; Q&amp;A", p22, 22))

    # PAGE 23: Level 2 Strategic Questioning (L2.4)
    p23 = """
    <h1>Level 2 &bull; Strategic Questioning &amp; Probing (L2.4)</h1>
    <p><span class="slc-badge">L2.1</span> <span class="slc-badge">L2.2</span> <span class="slc-badge">L2.4</span> To pass <strong>L2.4</strong>, you must ask <em>detailed and pertinent questions to obtain specific information</em>. Simple closed questions like <em>"Did you enjoy it?"</em> or <em>"Is that expensive?"</em> fail L2.4.</p>

    <table class="data-table">
      <thead>
        <tr><th style="width:22%;">Question Tier</th><th style="width:42%;">Example Question</th><th style="width:36%;">Assessor Verdict</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Closed (E3/Weak)</strong></td><td>"Did your store complaints go down?"</td><td><strong>Fail at L2:</strong> Speaker already stated 25% drop; invites a 1-word "Yes".</td></tr>
        <tr><td><strong>Basic Open (L1)</strong></td><td>"What do you do if a customer has no receipt?"</td><td><strong>Pass at L1 / Borderline L2:</strong> Clear, but lacks context detail.</td></tr>
        <tr><td><strong>Probing Detailed (L2.4)</strong></td><td>"You mentioned offering vouchers instead of cash; how do you handle situations where a customer claims consumer rights on a faulty &pound;200 appliance without a paper receipt?"</td><td><strong>Clear L2.4 Pass:</strong> References speaker's claim (L2.1), probes a real exception, and requests specific policy detail.</td></tr>
      </tbody>
    </table>

    <h3>The 3-Part L2.4 Question Formula</h3>
    <div class="card-method">
      <strong>[1. Quote What You Heard (L2.1)] + [2. Identify a Gap / Real-World Exception] + [3. Ask Specific Open Question]</strong><br>
      <em>Example:</em> "You explained that remote workers save &pound;2,800 on rail fares &mdash; however, what support would your proposal give to new apprentices who struggle to learn practical skills from home without face-to-face mentoring?"
    </div>

    <h3>Practice Drill (L2.4): Upgrade Two Weak Questions</h3>
    <div class="card-practice">
      <p><strong>Speaker's Claim:</strong> <em>"Switching our delivery vans to electric models will cut fuel spending by &pound;14,500 a year."</em></p>
      <div class="workspace-ruled" style="min-height:92px;">1. Upgrade "Are electric vans expensive?" into an L2.4 probing question (cost/payback):
______________________________________________________________________________
2. Write a second L2.4 question about winter range or rural charging delays:
______________________________________________________________________________</div>
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Strategic Questioning (L2.4)", p23, 23))

    # PAGE 24: Level 2 Task 2 Blueprint
    p24 = """
    <h1>Level 2 Task 2 &bull; 15-Minute Formal Group Discussion</h1>
    <p><span class="slc-badge">L2.5</span> <span class="slc-badge">L2.6</span> <span class="slc-badge">L2.7</span> <span class="slc-badge">L2.8</span> <span class="slc-badge">L2.9</span> <span class="slc-badge">L2.10</span> Task 2 is a formal 15-minute group discussion on a complex issue with 3&ndash;5 candidates. Unlike casual debate, the goal is <strong>collaborative reasoning</strong> backed by pre-prepared evidence.</p>

    <div class="grid-3">
      <div class="card-concept">
        <strong style="color:#0284c7;">Phase 1: Opening (0&ndash;3m)</strong>
        <p style="margin:3px 0 0 0;">Frame the issue clearly, invite first views, and state your evidence-backed starting stance (<code>L2.5</code>, <code>L2.6</code>).</p>
      </div>
      <div class="card-method">
        <strong style="color:#16a34a;">Phase 2: Analysis (3&ndash;12m)</strong>
        <p style="margin:3px 0 0 0;">Compare sectors, weigh costs vs benefits, ask peers questions (<code>L2.4</code>), and redirect tangents politely (<code>L2.10</code>).</p>
      </div>
      <div class="card-exam">
        <strong style="color:#7c3aed;">Phase 3: Consensus (12&ndash;15m)</strong>
        <p style="margin:3px 0 0 0;">Propose balanced compromises and deliver a clear group summary to move forward (<code>L2.8</code>).</p>
      </div>
    </div>

    <h3 style="margin-top:6px;">How to Prove L2.8 ("Move a Discussion Forward") &amp; L2.10 ("Redirect")</h3>
    <table class="data-table">
      <thead>
        <tr><th style="width:24%;">Criterion</th><th style="width:38%;">What Fails</th><th style="width:38%;">What Guarantees a Pass</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>L2.8 Constructive Move Forward</strong></td><td>Repeating a point already agreed, or getting stuck arguing yes vs no.</td><td><em>"To balance Thomas's productivity stats with Amara's childcare concern, could we propose core hours from 10 am to 3 pm?"</em></td></tr>
        <tr><td><strong>L2.10 Polite Interject &amp; Redirect</strong></td><td>Interrupting abruptly (<em>"Stop, you're off topic"</em>) or letting a peer ramble for 4 minutes.</td><td><em>"Sorry to come in briefly, Leo &mdash; that's a good personal story, though we have four minutes left to decide on shift cover."</em></td></tr>
      </tbody>
    </table>

    <div class="card-tip" style="margin-top:5px;">
      <strong style="color:#d97706;">Golden Rule &bull; The 4-to-6 Contribution Rhythm:</strong> In a 15-minute discussion with 3&ndash;4 people, aim to speak <strong>4 to 6 times</strong> for 30&ndash;60 seconds each, plus short supportive links and questions.
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Task 2 Discussion Architecture", p24, 24))

    # PAGE 25: Level 2 Task 2 Annotated Transcript
    p25 = """
    <h1>Level 2 Task 2 &bull; Annotated Discussion Transcript</h1>
    <p>Topic: <strong>"Should Companies Move to a 4-Day Working Week?"</strong> Watch how <strong>Thomas</strong>, <strong>Amara</strong>, and <strong>Constantin</strong> hit every criterion from <code>L2.5</code> to <code>L2.10</code>.</p>

    <div class="transcript-turn">
      <strong>Thomas (Opening with Pilot Evidence &mdash; L2.5, L2.6):</strong><br>
      "To start our discussion, recent results from the UK 4-day week trial across 61 companies showed sick days fell by 65%, revenue rose by 1.4%, and 92% of firms kept the policy permanently. Under the 100:80:100 model &mdash; 100% pay for 80% hours and 100% output &mdash; staff become far more focused."
    </div>
    <div class="transcript-turn">
      <strong>Amara (Counter-Perspective &amp; Audience Adaptation &mdash; L2.2, L2.6, L2.9):</strong><br>
      "Those corporate pilot figures are encouraging, Thomas, yet we must consider frontline sectors like admin, retail, and healthcare. If an employer squeezes 40 hours into four 10-hour days from 8 am to 6 pm, working parents face severe school pick-up and childcare conflicts."
    </div>
    <div class="transcript-turn">
      <strong>Constantin (Building + Proposing Compromise &mdash; L2.8, L2.6):</strong><br>
      "Building on Amara's concern about long shifts, in warehousing staff already walk 10 to 15 miles a day, so 10-hour shifts would increase fatigue injuries. Instead of a compulsory 4-day rule, could companies offer a flexible rotated option so customer desks stay staffed five days a week?"
    </div>
    <div class="transcript-turn">
      <strong>Amara (Polite Redirect &amp; Moving Forward &mdash; L2.10, L2.8):</strong><br>
      "Sorry to come in here &mdash; we have covered office and warehouse roles thoroughly, so should we now agree how businesses should pilot this fairly? I would suggest an optional three-month trial with clear customer-cover KPIs."
    </div>
    <div class="transcript-turn">
      <strong>Thomas (Final Synthesis &mdash; L2.7, L2.8):</strong><br>
      "That brings our points together cleanly. Overall, we conclude that while the 4-day week boosts wellbeing and cuts absenteeism, it should be introduced as a flexible, sector-appropriate option rather than a rigid one-size-fits-all mandate."
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Annotated Discussion Transcript", p25, 25))

    # PAGE 26: Level 2 Pre-Discussion Research Preparation
    p26 = """
    <h1>Level 2 &bull; Pre-Discussion Research Submission</h1>
    <p><span class="slc-badge">L2.6</span> Both <strong>Pearson Edexcel</strong> and <strong>Open Awards</strong> require candidates at Level 2 to prepare and submit brief written research notes prior to Task 2. You may bring your approved sheet into the room as a memory prompt (not as a script).</p>

    <h3>Example Discussion Notes Sheet (Cohort Model)</h3>
    <table class="data-table">
      <thead>
        <tr><th style="width:24%;">Candidate &amp; Focus</th><th style="width:30%;">Research Source Cited</th><th style="width:46%;">Key Prepared Evidence Bullets</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Constantin</strong><br>Warehouse &amp; Retail Operations</td><td>Operational Manual Handling &amp; Shift Fatigue Study</td><td>&bull; Staff walk 10&ndash;15 miles/day.<br>&bull; 10-hr shifts raise strain injuries.<br>&bull; Propose rotated rest days for 5-day cover.</td></tr>
        <tr><td><strong>Thomas</strong><br>Wellbeing &amp; Output</td><td>UK 4-Day Week Pilot Report (61 Employers)</td><td>&bull; 65% drop in sick days.<br>&bull; 1.4% average revenue rise; 92% retained.<br>&bull; 100:80:100 productivity model.</td></tr>
        <tr><td><strong>Amara</strong><br>Childcare &amp; Service Cover</td><td>Family Impact &amp; Frontline Retail Brief</td><td>&bull; 8am&ndash;6pm clashes with 3:15pm school pick-up.<br>&bull; Clinics/shops cannot shut Fridays.<br>&bull; Propose voluntary flexible choice.</td></tr>
      </tbody>
    </table>

    <div class="grid-2" style="margin-top:6px;">
      <div class="card-method">
        <strong style="color:#16a34a;">What Makes Strong Research Notes?</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li>At least <strong>2 named facts, percentages, or case studies</strong>.</li>
          <li>Both a <strong>supporting argument</strong> and a <strong>counter-argument</strong>.</li>
          <li>One realistic compromise solution ready for minute 10.</li>
        </ul>
      </div>
      <div class="card-trap">
        <strong style="color:#dc2626;">Mandatory Rule:</strong> Never copy whole Wikipedia paragraphs onto your research sheet. Bullet points only (max 150 words) &mdash; see printable template on page 36!
      </div>
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Pre-Discussion Research Notes", p26, 26))

    # PAGE 27: Level 2 Signposting, Register & Redirects
    p27 = """
    <h1>Level 2 &bull; Signposting, Register &amp; Polite Redirects</h1>
    <p><span class="slc-badge">L2.7</span> <span class="slc-badge">L2.9</span> <span class="slc-badge">L2.10</span> High-performing Level 2 speakers guide their listeners effortlessly using formal discourse markers, respectful disagreement, and diplomatic redirects.</p>

    <table class="data-table">
      <thead>
        <tr><th style="width:26%;">Criterion Function</th><th style="width:74%;">High-Impact Level 2 Spoken Expressions</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Building on a Peer (L2.2/L2.8)</strong></td><td>"Building directly on Amara's point regarding childcare..." / "That connects closely to Thomas's pilot figure..."</td></tr>
        <tr><td><strong>Diplomatic Disagreement (L2.7)</strong></td><td>"I recognise the strength of that argument; however, from an operational standpoint..." / "Whilst I agree in principle, the evidence suggests..."</td></tr>
        <tr><td><strong>Polite Interjection (L2.10)</strong></td><td>"Excuse me for stepping in briefly, may I raise an important counter-point before we move on?"</td></tr>
        <tr><td><strong>Redirecting Off-Topic Talk (L2.10)</strong></td><td>"That is an interesting example, though in the interest of time, could we refocus on how our policy affects frontline budgets?"</td></tr>
        <tr><td><strong>Adapting to Audience (L2.9)</strong></td><td>"To put that technical term plainly, 'ergonomic strain' simply means physical injury from repetitive lifting."</td></tr>
      </tbody>
    </table>

    <h3>Practice Drill (L2.8 &amp; L2.10): Diplomatic Redirection</h3>
    <div class="card-practice">
      <p><strong>Scenario:</strong> During a 15-minute discussion on <em>"Reducing Plastic Waste in Local Supermarkets"</em>, a peer spends two minutes telling a story about their holiday in Spain. Write how you would politely acknowledge them, redirect the group back to UK supermarket rules, and move the discussion forward (<code>L2.10</code> + <code>L2.8</code>).</p>
      <div class="workspace-ruled" style="min-height:86px;">My L2.10 / L2.8 Response: _____________________________________________________
______________________________________________________________________________
______________________________________________________________________________</div>
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Signposting &amp; Redirects (L2.7, L2.9, L2.10)", p27, 27))

    # PAGE 28: Online & Remote SLC Exam Protocol
    p28 = """
    <h1>Online Webcam &amp; Screen-Share Exam Protocol</h1>
    <p>Many Pearson Edexcel and Open Awards centres assess SLC remotely over Microsoft Teams or Zoom for IQA recording. Virtual assessments follow strict technical rules so assessors can verify body language and authenticity.</p>

    <div class="grid-2">
      <div class="card-concept">
        <strong style="color:#0284c7;">Camera &amp; Environment Standards</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li>Position webcam at <strong>eye level</strong> showing head, shoulders, and hands in bright front light.</li>
          <li>Show your desk or cue cards if requested to confirm zero hidden full-text scripts.</li>
          <li>Choose a quiet room; silence phone notifications and close browser tabs.</li>
        </ul>
      </div>
      <div class="card-method">
        <strong style="color:#16a34a;">Screen-Sharing Slides Safely</strong>
        <ul style="margin:3px 0 0 15px; padding:0;">
          <li>Test screen-sharing <strong>10 minutes before</strong> the recording starts.</li>
          <li>Use 4&ndash;5 clean visual slides (charts/headings only &mdash; max 15 words per slide).</li>
          <li>Keep physical cue cards in hand so your eyes stay near the webcam lens, not reading the corner of your monitor.</li>
        </ul>
      </div>
    </div>

    <div class="card-tip" style="margin-top:6px;">
      <strong style="color:#d97706;">Showing Active Listening on Video Calls (L2.1 / L2.10):</strong>
      <ul style="margin:3px 0 0 16px; padding:0;">
        <li>Keep your microphone unmuted when appropriate in small 3&ndash;4 person groups (or unmute smoothly before raising a hand).</li>
        <li>Look at the webcam while nodding gently and writing on your <strong>2-column listening notepad</strong>.</li>
        <li>Always address fellow remote candidates by name (<em>"To follow up on Priya's slide on energy costs..."</em>) because audio cues matter hugely online.</li>
      </ul>
    </div>

    <div class="card-trap">
      <strong style="color:#dc2626;">Online Fail Warning:</strong> Reading a Word document or AI script off a second screen behind your webcam is immediately obvious to assessors (eyes darting left-to-right) and causes instant disqualification under exam malpractice rules.
    </div>
    """
    pages.append(page_shell("Protocol &bull; Online Webcam &amp; Screen-Share Rules", p28, 28))

    # PAGE 29: Level 2 Full Mock Exam Scenario A
    p29 = """
    <h1>Level 2 &bull; Full Mock Exam Scenario A</h1>
    <p>Simulate full Pearson Edexcel / Open Awards Level 2 conditions with 2&ndash;3 peers (5m Presentation + 4m Q&amp;A + 15m Discussion).</p>

    <div class="card-concept">
      <strong style="color:#0f4c5c;">Task 1 Mock Brief (5 Mins Talk + 4 Mins Q&amp;A): Workplace Hybrid Working &amp; Wellbeing</strong>
      <p style="margin:4px 0 0 0;">Deliver a 5-minute presentation on: <strong>"How Employers Can Protect Staff Mental Health in Hybrid and Remote Teams."</strong> Include: (1) Two measurable wellbeing risks (isolation, always-on emails); (2) Two practical employer solutions; and (3) Expected staff retention benefits. Lead your own Q&amp;A handover.</p>
    </div>

    <div class="card-method" style="margin-top:6px;">
      <strong style="color:#16a34a;">Task 2 Mock Brief (15-Min Group Discussion): Compulsory "Right to Disconnect" Law</strong>
      <p style="margin:4px 0 0 0;"><strong>Question:</strong> <em>Should UK law ban employers from emailing or messaging staff outside contracted hours?</em></p>
      <div class="grid-3" style="margin-top:5px;">
        <div style="background:#fff; padding:6px; border:1px solid #bbf7d0; border-radius:4px; font-size:7.6pt;"><strong>Candidate A (HR Focus):</strong> Argue for strict switch-off rules to cut burnout and sick leave.</div>
        <div style="background:#fff; padding:6px; border:1px solid #bbf7d0; border-radius:4px; font-size:7.6pt;"><strong>Candidate B (Logistics/Healthcare):</strong> Highlight emergency cover and global time-zone flexibility needs.</div>
        <div style="background:#fff; padding:6px; border:1px solid #bbf7d0; border-radius:4px; font-size:7.6pt;"><strong>Candidate C (Operations):</strong> Propose delayed-send email rules and exempt on-call allowances.</div>
      </div>
    </div>

    <div class="workspace-ruled" style="min-height:92px;">Mock Scenario A &bull; My 3 Key Evidence Points &amp; Compromise Proposal:
</div>
    """
    pages.append(page_shell("Level 2 &bull; Full Mock Scenario A", p29, 29))

    # PAGE 30: Level 2 Full Mock Exam Scenario B
    p30 = """
    <h1>Level 2 &bull; Full Mock Exam Scenario B</h1>
    <p>Second complete Level 2 assessment simulation set in a modern digital and customer-service context.</p>

    <div class="card-concept">
      <strong style="color:#0f4c5c;">Task 1 Mock Brief (5 Mins Talk + 4 Mins Q&amp;A): Digital Skills &amp; Career Mobility</strong>
      <p style="margin:4px 0 0 0;">Deliver a 5-minute presentation on: <strong>"Why Digital Literacy &amp; Cybersecurity Awareness Are Essential in Every Non-IT Career."</strong> Cover: (1) Real workplace risks (phishing, GDPR breaches); (2) Everyday digital tools needed in retail, care, and trades; and (3) Practical steps for staff training.</p>
    </div>

    <div class="card-method" style="margin-top:6px;">
      <strong style="color:#16a34a;">Task 2 Mock Brief (15-Min Group Discussion): AI Chatbots vs Human Customer Service</strong>
      <p style="margin:4px 0 0 0;"><strong>Question:</strong> <em>Should public services and banks replace telephone call-centres with 24/7 AI chatbots?</em></p>
      <ul style="margin:4px 0 0 16px; padding:0; font-size:8pt;">
        <li>Explore speed and cost savings for simple queries (balance checks, opening times).</li>
        <li>Evaluate risks for elderly, vulnerable, or distressed customers facing complex problems.</li>
        <li>Agree a practical hybrid service model (e.g. instant human escalation button).</li>
      </ul>
    </div>

    <div class="card-tip" style="margin-top:5px;">
      <strong style="color:#d97706;">Assessor Audit Reminder:</strong> Record this 15-minute mock on your phone or laptop and tick yourself against the Printable Assessor Record Sheet on page 37!
    </div>
    """
    pages.append(page_shell("Level 2 &bull; Full Mock Scenario B", p30, 30))

    # PAGE 31: How to Build 5-Card Cue Cards (Worked Exemplar Set)
    p31 = """
    <h1>How to Build &amp; Use 5-Card Presentation Cue Cards</h1>
    <p><span class="slc-badge">L1.4</span> <span class="slc-badge">L2.5</span> Cue cards keep your presentation structured without turning you into a robot reading an essay. Follow the <strong>5-Card Golden Rule</strong>: maximum 4&ndash;5 short bullet points per card, 6&ndash;10 words per bullet, large handwriting, and key figures highlighted in yellow.</p>

    <div class="grid-2">
      <div class="cue-card">
        <div class="cue-card-head"><span>CARD 1: HOOK &amp; ROADMAP</span><span>0:00&ndash;0:45</span></div>
        <ul style="margin:0; padding-left:15px; font-size:7.8pt; line-height:1.45;">
          <li>Welcome Subi, Thomas &amp; Amara.</li>
          <li>Hook: Shop floor turns tense in 10 secs.</li>
          <li>Topic: Handling difficult customers calmly.</li>
          <li>3 Parts: Causes &rarr; 3 Rules &rarr; Store Results.</li>
        </ul>
      </div>
      <div class="cue-card">
        <div class="cue-card-head"><span>CARD 2: WHY UPSET + STATISTIC</span><span>0:45&ndash;1:50</span></div>
        <ul style="margin:0; padding-left:15px; font-size:7.8pt; line-height:1.45;">
          <li>Causes: Queues, faulty goods, ignored.</li>
          <li>Insight: Few want to argue on arrival.</li>
          <li><mark style="background:#fef08a;">STAT: 70%+ leave due to rude service.</mark></li>
        </ul>
      </div>
      <div class="cue-card">
        <div class="cue-card-head"><span>CARD 3: THREE GOLDEN RULES</span><span>1:50&ndash;3:30</span></div>
        <ul style="margin:0; padding-left:15px; font-size:7.8pt; line-height:1.45;">
          <li>Rule 1: Listen actively &mdash; no interrupting.</li>
          <li>Rule 2: Apologise for frustration (empathy).</li>
          <li>Rule 3: Practical fix (swap, refund, voucher).</li>
        </ul>
      </div>
      <div class="cue-card">
        <div class="cue-card-head"><span>CARD 4: IMPACT &amp; HANDOVER</span><span>3:30&ndash;5:00</span></div>
        <ul style="margin:0; padding-left:15px; font-size:7.8pt; line-height:1.45;">
          <li><mark style="background:#fef08a;">RESULT: Complaints fell 25% in 6 months.</mark></li>
          <li>Staff feel calmer under weekend rush.</li>
          <li>Summary + Thank audience.</li>
          <li><strong>HANDOVER: Invite Qs myself (Tutor silent).</strong></li>
        </ul>
      </div>
    </div>

    <div class="cue-card">
      <div class="cue-card-head"><span>CARD 5: ANTICIPATED Q&amp;A DEFENCE (L2.3)</span><span>4:00 Q&amp;A</span></div>
      <ul style="margin:0; padding-left:15px; font-size:7.8pt; line-height:1.42;">
        <li><strong>If asked about verbal abuse:</strong> Zero tolerance; stay polite, warn once, call duty manager on headset.</li>
        <li><strong>If asked about no-receipt returns:</strong> No cash refund; offer like-for-like exchange, store voucher, or card lookup.</li>
      </ul>
    </div>
    """
    pages.append(page_shell("Toolkit &bull; Worked 5-Card Cue-Card Example", p31, 31))

    # PAGE 32: Printable Cue-Card Templates (Cards 1-3)
    p32 = """
    <h1>Printable Cue-Card Templates (Cards 1&ndash;3)</h1>
    <p>Photocopy or print this page and cut along the dashed borders to create your official bullet-point presentation cards (bullet prompts only &mdash; no full paragraphs!).</p>

    <div class="cue-card">
      <div class="cue-card-head"><span>CARD 1: GREETING, HOOK &amp; 3-PART ROADMAP</span><span>TARGET: 0:00&ndash;0:45</span></div>
      <div style="font-size:7.5pt; color:#64748b;">Prompts: Welcome peers by name &bull; Opening question/statistic &bull; Preview your 3 main sections</div>
      <div class="cue-lines" style="min-height:92px;"></div>
    </div>

    <div class="cue-card">
      <div class="cue-card-head"><span>CARD 2: CONTEXT, PROBLEM &amp; KEY STATISTIC</span><span>TARGET: 0:45&ndash;2:15</span></div>
      <div style="font-size:7.5pt; color:#64748b;">Prompts: Why this issue matters &bull; Highlight 1&ndash;2 verified facts/numbers (L1.5 / L2.6)</div>
      <div class="cue-lines" style="min-height:92px;"></div>
    </div>

    <div class="cue-card">
      <div class="cue-card-head"><span>CARD 3: SOLUTIONS, RULES OR MAIN ARGUMENTS</span><span>TARGET: 2:15&ndash;3:45</span></div>
      <div style="font-size:7.5pt; color:#64748b;">Prompts: 2&ndash;3 clear steps or examples &bull; Plain-English explanation of technical terms (L2.9)</div>
      <div class="cue-lines" style="min-height:92px;"></div>
    </div>
    """
    pages.append(page_shell("Printable &bull; Cue-Card Templates (Cards 1&ndash;3)", p32, 32))

    # PAGE 33: Printable Cue-Card Templates (Cards 4-5)
    p33 = """
    <h1>Printable Cue-Card Templates (Cards 4&ndash;5)</h1>
    <p>Card 4 keeps your ending crisp and reminds you to lead the Q&amp;A handover without waiting for the assessor. Card 5 prepares you for tough Level 2 audience questions (<code>L2.3</code>).</p>

    <div class="cue-card">
      <div class="cue-card-head"><span>CARD 4: IMPACT, SUMMARY &amp; INDEPENDENT Q&amp;A HANDOVER</span><span>TARGET: 3:45&ndash;5:00</span></div>
      <div style="font-size:7.5pt; color:#64748b;">Prompts: Measurable results/benefits &bull; 1-sentence conclusion &bull; "Thank you &mdash; I welcome your questions."</div>
      <div class="cue-lines" style="min-height:110px;"></div>
    </div>

    <div class="cue-card">
      <div class="cue-card-head"><span>CARD 5: ANTICIPATED Q&amp;A DEFENCE BANK (L1.3 / L2.3)</span><span>TARGET: 4:00 Q&amp;A</span></div>
      <div style="font-size:7.5pt; color:#64748b;">Prompts: Likely counter-question 1 (Cost / Time) &bull; Likely counter-question 2 (Safety / Exceptions)</div>
      <div class="cue-lines" style="min-height:126px;"></div>
    </div>

    <div class="card-tip">
      <strong style="color:#d97706;">Exam-Day Card Check:</strong> Punch a corner hole and loop a treasury tag or paperclip through Cards 1&ndash;5 so you never drop them out of order!
    </div>
    """
    pages.append(page_shell("Printable &bull; Cue-Card Templates (Cards 4&ndash;5)", p33, 33))

    # PAGE 34: Worked 2-Column Active Listening Grid
    p34 = """
    <h1>The 2-Column Active Listening Grid (Worked Example)</h1>
    <p><span class="slc-badge">L1.1</span> <span class="slc-badge">L2.1</span> <span class="slc-badge">L2.2</span> <span class="slc-badge">L2.4</span> Writing full sentences while a classmate presents makes you miss half their talk. Instead, split a blank notepad page into a <strong>2-Column Active Listening Grid</strong> before the exam begins.</p>

    <table class="data-table">
      <thead>
        <tr>
          <th style="width:22%;">Speaker &amp; Topic</th>
          <th style="width:40%;">Column 1: Key Facts &amp; Claims Heard (L2.1 / L2.2)</th>
          <th style="width:38%;">Column 2: Planned Question / Link to Add (L2.4 / L2.8)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Thomas (Task 1)</strong><br><em>Staff Training for Seasonal Temps</em></td>
          <td>&bull; Peak Dec errors cost &pound;4,200.<br>&bull; Proposes 2-hr shadowing shift.<br>&bull; Claims buddy system cuts till mistakes by 40%.</td>
          <td><strong>L2.4 Question:</strong> <em>"How would senior staff cover their own till queues during a 2-hour shadowing shift on a busy Saturday?"</em></td>
        </tr>
        <tr>
          <td><strong>Amara (Task 1)</strong><br><em>Reducing Office Paper Waste</em></td>
          <td>&bull; Printer usage = 18,000 sheets/quarter.<br>&bull; Wants double-sided default + cloud sign-off.<br>&bull; Saves &pound;950/year.</td>
          <td><strong>L2.4 Question:</strong> <em>"Which customer contracts still require physical wet signatures by law, and how will they be stored?"</em></td>
        </tr>
        <tr>
          <td><strong>Task 2 Group</strong><br><em>4-Day Working Week</em></td>
          <td>&bull; Thomas: 65% fewer sick days.<br>&bull; Amara: 8am&ndash;6pm hurts school runs.<br>&bull; Cost/cover risk on Fridays.</td>
          <td><strong>L2.8 Compromise Link:</strong> <em>"Building on Amara's childcare point, propose rotated rest days instead of shutting Fridays."</em></td>
        </tr>
      </tbody>
    </table>

    <div class="card-concept" style="margin-top:6px;">
      <strong style="color:#0f4c5c;">Why Assessors Love the 2-Column Grid:</strong> Every time you glance down at Column 2, you naturally use a peer's name, quote their exact statistic (<code>L2.1</code>), and ask a razor-sharp question (<code>L2.4</code>) instead of panicking in silence when Q&amp;A opens!
    </div>
    """
    pages.append(page_shell("Toolkit &bull; Worked 2-Column Listening Grid", p34, 34))

    # PAGE 35: Printable Blank 2-Column Active Listening Grid
    p35 = """
    <h1>Printable Blank 2-Column Active Listening Grid</h1>
    <p>Bring a printed copy of this sheet (or copy the layout onto blank exam paper) to track peer presentations in Task 1 and group claims in Task 2.</p>

    <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:5px; padding:6px 10px; margin-bottom:6px; font-size:8pt;">
      <strong>Peer Seating / Name Order (Write Left to Right):</strong> &nbsp; 1. __________________ &nbsp; 2. __________________ &nbsp; 3. __________________ &nbsp; 4. __________________
    </div>

    <table class="data-table">
      <thead>
        <tr>
          <th style="width:20%;">Speaker / Task</th>
          <th style="width:42%;">Column 1: Key Facts, Figures &amp; Arguments Heard</th>
          <th style="width:38%;">Column 2: Follow-Up Question / Link to Build On</th>
        </tr>
      </thead>
      <tbody>
        <tr><td style="height:46mm; vertical-align:top;"><strong>Speaker 1:</strong><br><span style="color:#94a3b8;">Topic:</span></td><td></td><td></td></tr>
        <tr><td style="height:46mm; vertical-align:top;"><strong>Speaker 2:</strong><br><span style="color:#94a3b8;">Topic:</span></td><td></td><td></td></tr>
        <tr><td style="height:46mm; vertical-align:top;"><strong>Speaker 3:</strong><br><span style="color:#94a3b8;">Topic:</span></td><td></td><td></td></tr>
        <tr><td style="height:48mm; vertical-align:top;"><strong>Task 2 Group Notes:</strong><br><span style="color:#94a3b8;">Consensus:</span></td><td></td><td></td></tr>
      </tbody>
    </table>
    """
    pages.append(page_shell("Printable &bull; Blank 2-Column Listening Grid", p35, 35))

    # PAGE 36: Printable Pre-Discussion Research Sheet
    p36 = """
    <h1>Printable Pre-Discussion Research Submission Sheet</h1>
    <p>Complete this sheet in bullet points before your Level 2 Task 2 Group Discussion (or Level 1 extended discussion) and submit it to your assessor as evidence of advance preparation.</p>

    <div class="workplace-memo">
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px; font-size:8pt;">
        <div><strong>Candidate Name:</strong> _______________________________</div>
        <div><strong>Level:</strong> &nbsp; <span class="check-box"></span> Level 1 &nbsp; <span class="check-box"></span> Level 2</div>
        <div><strong>Discussion Topic:</strong> _______________________________</div>
        <div><strong>Date:</strong> ________________________________________</div>
      </div>
    </div>

    <h3>1. Sources Consulted (Articles, Workplace Policies, Reports)</h3>
    <div class="workspace-ruled" style="min-height:54px;">Source 1: ____________________________________________________________________
Source 2: ____________________________________________________________________</div>

    <h3>2. Three Key Supporting Facts, Statistics or Case Studies (L1.5 / L2.6)</h3>
    <div class="workspace-ruled" style="min-height:86px;">&bull; ___________________________________________________________________________
&bull; ___________________________________________________________________________
&bull; ___________________________________________________________________________</div>

    <h3>3. Counter-Argument &amp; Potential Drawbacks to Acknowledge</h3>
    <div class="workspace-ruled" style="min-height:60px;">&bull; ___________________________________________________________________________
&bull; ___________________________________________________________________________</div>

    <h3>4. Practical Compromise / Recommendation to Move Discussion Forward (L2.8)</h3>
    <div class="workspace-ruled" style="min-height:54px;">&bull; ___________________________________________________________________________</div>
    """
    pages.append(page_shell("Printable &bull; Pre-Discussion Research Sheet", p36, 36))

    # PAGE 37: Printable Mock Assessor Record Sheet
    p37 = """
    <h1>Printable Mock Assessor / Observation Record Sheet</h1>
    <p>Tutors or peer study partners can use this sheet during mock rehearsals to verify every statutory criterion across Level 1 and Level 2.</p>

    <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:5px; padding:6px 10px; margin-bottom:6px; font-size:8pt;">
      <strong>Candidate:</strong> ______________________ &nbsp; <strong>Observer:</strong> ______________________ &nbsp; <strong>Level:</strong> <span class="check-box"></span> E3 &nbsp; <span class="check-box"></span> L1 &nbsp; <span class="check-box"></span> L2 &nbsp; <strong>Date:</strong> __________
    </div>

    <table class="data-table">
      <thead>
        <tr><th style="width:12%;">L2 / L1</th><th style="width:36%;">Skill Observed</th><th style="width:12%;">Pass?</th><th style="width:40%;">Specific Quotes / Evidence Notes</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>L2.1 / L1.1</strong></td><td>Extracts relevant points from talks</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.2 / L1.6</strong></td><td>Follows line of argument</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.3 / L1.3</strong></td><td>Responds effectively to questions</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.4 / L1.2</strong></td><td>Asks detailed/pertinent questions</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.5 / L1.4</strong></td><td>Communicates clearly &amp; develops</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.6 / L1.5</strong></td><td>Supports views with evidence</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.7 / L1.7</strong></td><td>Effective register &amp; language</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.8</strong></td><td>Moves discussion forward</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.9 / L1.7</strong></td><td>Adapts to audience &amp; medium</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
        <tr><td><strong>L2.10 / L1.8</strong></td><td>Polite interjection &amp; redirect</td><td><span class="check-box"></span> P &nbsp;<span class="check-box"></span> R</td><td style="height:17px;"></td></tr>
      </tbody>
    </table>
    <div style="font-size:7.6pt; color:#475569; margin-top:4px;"><strong>Mock Verdict:</strong> <span class="check-box"></span> Ready for Official Assessment &nbsp; <span class="check-box"></span> Rehearse highlighted criteria before booking</div>
    """
    pages.append(page_shell("Printable &bull; Mock Assessor Record Sheet", p37, 37))

    # PAGE 38: Peer Observation & Reflection Sheet
    p38 = """
    <h1>Peer Observation &amp; Post-Mock Reflection Form</h1>
    <p>Reflect immediately after watching back your mock recording or receiving peer feedback. Identifying one small habit (like speaking too quickly or forgetting to name peers) transforms borderline performances into effortless Passes.</p>

    <div class="grid-2">
      <div class="card-practice">
        <strong>1. Pace, Volume &amp; Cue-Card Control</strong>
        <div class="workspace-ruled" style="min-height:85px;">Actual Task 1 Duration: _____ mins _____ secs
Did I read off paper/screen? [ ] Never [ ] Briefly
Did I lead Q&amp;A handover smoothly? [ ] Yes [ ] No</div>
      </div>
      <div class="card-practice">
        <strong>2. Evidence &amp; Active Listening</strong>
        <div class="workspace-ruled" style="min-height:85px;">How many stats/facts did I cite? ______
How many peers did I name? ______
Best L2.4 / L1.2 question I asked:</div>
      </div>
    </div>

    <div class="card-practice" style="margin-top:4px;">
      <strong>3. Two Strengths &amp; One Target to Improve Before Official Exam Day</strong>
      <div class="workspace-ruled" style="min-height:110px;">Strength 1: ___________________________________________________________________
Strength 2: ___________________________________________________________________
One Target to Improve: _______________________________________________________</div>
    </div>
    """
    pages.append(page_shell("Printable &bull; Peer Observation &amp; Reflection", p38, 38))

    # PAGE 39: Complete Spoken Phrase Bank (18 High-Scoring Stems)
    p39 = """
    <h1>High-Scoring Spoken Phrase Bank (18 Exam Stems)</h1>
    <p>Memorise one or two stems from each category so you always sound fluent, structured, and authoritative in both presentations and discussions.</p>

    <div class="grid-2">
      <div class="card-concept">
        <strong>Presenting &amp; Signposting (Task 1)</strong>
        <ol style="margin:3px 0 0 16px; padding:0; font-size:7.8pt; line-height:1.45;">
          <li>"Today I will examine three key aspects of..."</li>
          <li>"To put this into perspective, recent figures show..."</li>
          <li>"Turning now to my second recommendation..."</li>
          <li>"In plain terms, what this policy means is..."</li>
          <li>"To summarise my main recommendations..."</li>
          <li>"Thank you for listening; I welcome your questions."</li>
        </ol>
      </div>
      <div class="card-method">
        <strong>Questioning &amp; Clarifying (Q&amp;A / L2.4)</strong>
        <ol style="margin:3px 0 0 16px; padding:0; font-size:7.8pt; line-height:1.45;" start="7">
          <li>"You mentioned [fact]; could you clarify how...?"</li>
          <li>"What contingency plan exists if...?"</li>
          <li>"How would that affect part-time or shift workers?"</li>
          <li>"Could you explain the cost implications of...?"</li>
          <li>"Thank you for raising that; in practice..."</li>
          <li>"Does that fully answer your question?"</li>
        </ol>
      </div>
    </div>

    <div class="card-tip" style="margin-top:4px;">
      <strong>Group Discussion, Compromise &amp; Polite Redirects (Task 2 &bull; L2.8 &amp; L2.10)</strong>
      <ol style="margin:3px 0 0 16px; padding:0; font-size:8pt; line-height:1.48;" start="13">
        <li>"Building directly on [Name]'s point regarding..." (Shows active listening)</li>
        <li>"I understand why you favour that; however, the evidence on [topic] suggests..." (Respectful contrast)</li>
        <li>"Could I interject briefly to bring [Name] into the conversation?" (Inclusive turn-taking)</li>
        <li>"Sorry to step in, [Name] &mdash; that's useful background, though should we return to..." (Polite redirect)</li>
        <li>"To bridge both viewpoints, perhaps we could compromise by..." (Moving discussion forward)</li>
        <li>"So, summarising what we have agreed as a group..." (Leadership close)</li>
      </ol>
    </div>
    """
    pages.append(page_shell("Reference &bull; Spoken Phrase Bank", p39, 39))

    # PAGE 40: Worked Solutions for All Practice Drills
    p40 = """
    <h1>Worked Solutions for All Practice Drills</h1>
    <p>Compare your spoken and written drill answers against these accredited benchmark models.</p>

    <div class="card-concept">
      <strong>Page 10 &bull; Entry 3 Question Builder Drill (E3.1 &amp; E3.2)</strong>
      <p style="margin:2px 0 0 0; font-size:7.9pt;"><strong>Part A (E3.1):</strong> 1. Saturday 14 November, 10:00 am&ndash;2:00 pm. | 2. Arrive by 09:15 to set up tables and hand out welcome packs. | 3. Room 3.<br>
      <strong>Part B (E3.2):</strong> Q1: <em>"Excuse me, is there free parking for volunteers on Saturday morning?"</em> | Q2: <em>"Should volunteers wear smart clothes or a college lanyard?"</em></p>
    </div>

    <div class="card-method">
      <strong>Page 12 &bull; Entry 3 Register Fixes (E3.4 &amp; E3.7)</strong>
      <p style="margin:2px 0 0 0; font-size:7.9pt;">1. <em>"Excuse me, may I add a point? I think people still visit the park in winter if paths are lit."</em><br>
      2. <em>"Training is really helpful because it teaches new staff safe lifting and builds confidence."</em></p>
    </div>

    <div class="card-tip">
      <strong>Page 16 &amp; Page 18 &bull; Level 1 Q&amp;A &amp; Register Upgrades</strong>
      <p style="margin:2px 0 0 0; font-size:7.9pt;"><strong>p. 16 Qs:</strong> 1. <em>"How long did it take you to feel confident using the till software?"</em> | 2. <em>"How do you manage Saturday shifts alongside college coursework?"</em><br>
      <strong>p. 18 Upgrades:</strong> 1. <em>"In my view, banning all cars could hurt elderly shoppers unless bus services improve first."</em> | 2. <em>"Could you tell me the monthly cost of gym membership?"</em> | 3. <em>"Sorry to interrupt, could we come back to the budget items so we finish on time?"</em></p>
    </div>

    <div class="card-exam">
      <strong>Page 23 &amp; Page 27 &bull; Level 2 Probing Questions &amp; Redirects</strong>
      <p style="margin:2px 0 0 0; font-size:7.9pt;"><strong>p. 23 Qs:</strong> 1. <em>"You noted &pound;14,500 fuel savings; how many years will it take for those savings to pay back the upfront cost of leasing electric vans?"</em> | 2. <em>"How does battery range drop in freezing winter traffic, and do depot chargers cope overnight?"</em><br>
      <strong>p. 27 Redirect:</strong> <em>"Thank you, Sam &mdash; it sounds like a great trip, though with five minutes left, let's bring the focus back to how UK supermarkets can cut single-use packaging."</em></p>
    </div>
    """
    pages.append(page_shell("Reference &bull; Worked Drill Solutions", p40, 40))

    # PAGE 41: Multi-Board Exam Day Checklist & Troubleshooting
    p41 = """
    <h1>Multi-Board Exam Day Checklist &amp; Troubleshooting</h1>
    <p>Follow this final 10-point check before entering your classroom or joining your Microsoft Teams / Zoom SLC assessment.</p>

    <div class="grid-2">
      <div class="card-practice">
        <strong>Before You Speak (Checklist)</strong>
        <ul style="margin:3px 0 0 15px; padding:0; font-size:7.9pt; line-height:1.45;">
          <li><span class="check-box"></span> Cue cards 1&ndash;5 numbered in order (bullets only).</li>
          <li><span class="check-box"></span> Pre-discussion research sheet submitted (L2 Task 2).</li>
          <li><span class="check-box"></span> Blank 2-column listening grid &amp; pen ready.</li>
          <li><span class="check-box"></span> Peers' names noted left-to-right.</li>
          <li><span class="check-box"></span> Mic, camera &amp; slide share tested (if remote).</li>
        </ul>
      </div>
      <div class="card-trap">
        <strong>Quick Troubleshooting Under Pressure</strong>
        <ul style="margin:3px 0 0 15px; padding:0; font-size:7.9pt; line-height:1.45;">
          <li><strong>Mind goes blank?</strong> Pause for 2 seconds, breathe, glance at your yellow highlighted cue card.</li>
          <li><strong>Forgot a tough Q&amp;A detail?</strong> Be honest &amp; professional: <em>"I don't have the exact figure to hand, though our policy principle is..."</em></li>
          <li><strong>Peer talks non-stop?</strong> Wait for a breath pause and use a polite <code>L2.10</code> redirect.</li>
        </ul>
      </div>
    </div>

    <div class="card-concept" style="margin-top:6px;">
      <strong style="color:#0f4c5c;">Final Golden Summary Across Pearson Edexcel &amp; Open Awards:</strong> Speak clearly, never read a word-for-word script, back every opinion with real evidence, listen actively using your 2-column grid, ask probing questions by name, and help move the group towards a constructive conclusion!
    </div>
    """
    pages.append(page_shell("Reference &bull; Exam Day Checklist", p41, 41))

    # PAGE 42: Glossary & Index
    p42 = """
    <h1>SLC Glossary (A&ndash;Z) &amp; Quick Subject Index</h1>
    <div class="grid-2">
      <div>
        <h3>Key Terminology Glossary</h3>
        <div style="font-size:7.8pt; line-height:1.42;">
          <p><strong>Active Listening:</strong> Concentrating fully on a speaker, showing non-verbal cues, and recording key points to respond accurately.</p>
          <p><strong>Assessor Record Sheet:</strong> Official Pearson Edexcel / Open Awards form logging timed evidence against every statutory outcome.</p>
          <p><strong>Consensus:</strong> A shared agreement or balanced compromise reached at the close of a group discussion.</p>
          <p><strong>Cue Cards:</strong> Small hand-held prompt cards containing short bullet points and highlighted facts (never full sentences).</p>
          <p><strong>Interjection:</strong> Stepping politely into a conversation during a pause using respectful phrasing (<code>E3.7</code>, <code>L1.8</code>, <code>L2.10</code>).</p>
          <p><strong>IQA (Internal Quality Assurance):</strong> Centre sampling of recorded assessments to confirm assessor grading fairness.</p>
          <p><strong>Line of Argument:</strong> The logical chain of claims, reasons, and evidence presented by a speaker (<code>L2.2</code>).</p>
          <p><strong>Probing Question:</strong> A detailed open question that tests assumptions, costs, or exceptions (<code>L2.4</code>).</p>
          <p><strong>Redirect:</strong> Guiding a wandering discussion politely back onto the set brief (<code>L2.10</code>).</p>
          <p><strong>Register:</strong> Adapting vocabulary and tone (formal vs informal) to fit the audience and situation (<code>L1.7</code>, <code>L2.7</code>).</p>
        </div>
      </div>

      <div>
        <h3>Alphabetical Quick Subject Index</h3>
        <table class="data-table">
          <thead><tr><th>Topic / Template</th><th>Pages</th></tr></thead>
          <tbody>
            <tr><td>Assessor Record Sheet (Example &amp; Blank)</td><td>pp. 6&ndash;7, 37</td></tr>
            <tr><td>Cue-Card Templates (Worked &amp; Printable)</td><td>pp. 31&ndash;33</td></tr>
            <tr><td>DfE Standards (E3.1&ndash;E3.7, L1.1&ndash;L1.8)</td><td>p. 4</td></tr>
            <tr><td>DfE Standards (L2.1&ndash;L2.10)</td><td>p. 5</td></tr>
            <tr><td>Entry 3 Walkthroughs &amp; Mocks</td><td>pp. 9&ndash;14</td></tr>
            <tr><td>Level 1 Walkthroughs &amp; Practice Pack</td><td>pp. 15&ndash;20</td></tr>
            <tr><td>Level 2 Task 1 Presentation &amp; Q&amp;A</td><td>pp. 21&ndash;23</td></tr>
            <tr><td>Level 2 Task 2 Group Discussion &amp; Transcript</td><td>pp. 24&ndash;27</td></tr>
            <tr><td>Multi-Board Rules (Open Awards &amp; Edexcel)</td><td>p. 3</td></tr>
            <tr><td>Online Webcam &amp; Screen-Share Rules</td><td>p. 28</td></tr>
            <tr><td>Pre-Discussion Research Sheet</td><td>pp. 26, 36</td></tr>
            <tr><td>Spoken Phrase Bank (18 Stems)</td><td>p. 39</td></tr>
            <tr><td>2-Column Active Listening Grid</td><td>pp. 34&ndash;35</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    """
    pages.append(page_shell("Reference &bull; Glossary &amp; Subject Index", p42, 42))

    # PAGE 43: Candidate Exam-Day Pledge & Tutor Sign-Off
    p43 = """
    <h1>Candidate Exam-Day Pledge &amp; Tutor Sign-Off</h1>
    <p>Review your five non-negotiable commitments before sitting your official Speaking, Listening &amp; Communicating assessment.</p>

    <div class="card-concept">
      <strong style="color:#0f4c5c;">My 5 SLC Exam Commitments</strong>
      <ol style="margin:4px 0 0 18px; padding:0; line-height:1.6;">
        <li><strong>Bullet Prompts Only:</strong> I will speak naturally from numbered cue cards and never read a script word-for-word.</li>
        <li><strong>Independent Q&amp;A Handover:</strong> At the end of my talk, I will thank the audience and invite questions myself without waiting for tutor prompts.</li>
        <li><strong>2-Column Listening Notes:</strong> I will track every peer's facts and prepare specific follow-up questions using their names.</li>
        <li><strong>Evidence-Backed Arguments:</strong> I will support opinions with verified facts, statistics, or workplace examples and submit my Task 2 research sheet in advance.</li>
        <li><strong>Respectful Leadership:</strong> I will listen patiently, interject politely, propose compromises, and help keep the discussion focused.</li>
      </ol>
    </div>

    <div class="workspace-ruled" style="min-height:115px;">Candidate Target Level &amp; Assessment Date: _____________________________________
Personal Reminders &amp; Notes: ___________________________________________________</div>

    <div class="workplace-memo" style="margin-top:8px;">
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; font-size:8.5pt;">
        <div><strong>Candidate Signature:</strong> _________________________</div>
        <div><strong>Tutor / Assessor Endorsement:</strong> _________________</div>
      </div>
    </div>
    """
    pages.append(page_shell("Readiness &bull; Candidate Pledge &amp; Sign-Off", p43, 43))

    # PAGE 44: Back Cover
    pages.append(build_cover_back())

    full_html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>{BOOK_TITLE}</title>
{SHARED_CSS}
{EXTRA_CSS}
</head>
<body>
{"".join(pages)}
</body>
</html>
"""
    render_book_to_pdf(full_html, "MasterFunctionalSkills_English_SLC_Mastery_Guide.pdf")


if __name__ == "__main__":
    build_slc_book()
