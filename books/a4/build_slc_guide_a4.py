#!/usr/bin/env python3
"""
build_slc_guide_a4.py
=====================
Compiles MasterFunctionalSkills_English_SLC_Mastery_Guide.pdf on the shared
a4_kit engine (A4 portrait, duplex even page count, zero overflows, Subi lead tutor,
plain English, verified UK photos, 4 crisp inline SVGs, and full-page writing boxes).

Covers Entry 3 (E3.1-E3.7), Level 1 (L1.1-L1.8), and Level 2 (L2.1-L2.10)
Speaking, Listening & Communicating across Pearson Edexcel, Open Awards,
City & Guilds, NCFE, and AQA.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import a4_kit as K

PROJECT_DIR = HERE.parent.parent
DOWNLOADS = PROJECT_DIR / "assets" / "downloads"

BOOK = "English SLC Mastery Guide (E3, L1 & L2)"
HDR_BOOK = "ENGLISH SLC MASTERY GUIDE"

EXTRA_CSS = """
.slc-badge {
  display: inline-block;
  background: var(--accent);
  color: #ffffff;
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 7.5pt;
  padding: 1.5px 6px;
  border-radius: 4px;
  margin-right: 3px;
  vertical-align: middle;
}
.slc-badge-gold { background: #fef3c7; color: #92400e; border: 1px solid #f59e0b; }
.slc-badge-teal { background: #ccfbf1; color: #115e59; border: 1px solid #5eead4; }
.slc-badge-purple { background: #f3e8ff; color: #6b21a8; border: 1px solid #d8b4fe; }
.slc-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 3.5mm; margin: 1.5mm 0 2.5mm 0; }
.slc-grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 3mm; margin: 1.5mm 0 2.5mm 0; }
.slc-grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 2.5mm; margin: 1.5mm 0 2.5mm 0; }
.slc-card {
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-left: 3.5px solid var(--accent);
  border-radius: 5px;
  padding: 2.4mm 3mm;
  font-size: 9.2pt;
  line-height: 1.38;
}
.slc-card.green { border-left-color: #16a34a; background: #f0fdf4; }
.slc-card.blue  { border-left-color: #0284c7; background: #f0f9ff; }
.slc-card.amber { border-left-color: #d97706; background: #fffbeb; }
.slc-card.red   { border-left-color: #dc2626; background: #fef2f2; }
.slc-card.purple { border-left-color: #7c3aed; background: #faf5ff; }
.slc-card.teal  { border-left-color: #0f4c5c; background: #f0fdfa; }
.slc-card ul, .slc-card ol { margin: 1.2mm 0 0 4.5mm; padding: 0; }
.slc-card li { margin-bottom: 1mm; }
.slc-turn {
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-left: 4px solid var(--accent);
  border-radius: 5px;
  padding: 2.3mm 3.2mm;
  margin-bottom: 2.2mm;
  font-size: 9.2pt;
  line-height: 1.38;
}
.slc-dialogue {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 2.6mm 3.4mm;
  margin: 1.8mm 0 2.4mm 0;
  font-size: 9.2pt;
  line-height: 1.4;
}
.slc-dialogue p { margin: 0 0 1.8mm 0; }
.slc-dialogue p:last-child { margin-bottom: 0; }
.cue-card {
  background: #ffffff;
  border: 1.8px dashed var(--accent);
  border-radius: 7px;
  padding: 2.4mm 3.2mm;
  margin-bottom: 2.4mm;
  display: flex;
  flex-direction: column;
}
.cue-card-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1.2px solid #cbd5e1;
  padding-bottom: 1.2mm;
  margin-bottom: 1.4mm;
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 8.6pt;
  color: var(--accent);
}
.cue-lines-fill {
  flex: 1 1 auto;
  min-height: 36mm;
  background-image: repeating-linear-gradient(
    to bottom,
    transparent 0,
    transparent 8mm,
    #cbd5e1 8mm,
    #cbd5e1 8.35mm
  );
  margin-top: 1.2mm;
}
.slc-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 8.8pt;
  line-height: 1.34;
  margin: 1.4mm 0 2.4mm 0;
}
.slc-table th {
  background: var(--accent);
  color: #ffffff;
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  padding: 1.9mm 2.3mm;
  text-align: left;
  border: 1px solid #94a3b8;
}
.slc-table td {
  padding: 1.7mm 2.3mm;
  border: 1px solid #cbd5e1;
  vertical-align: top;
}
.slc-table tr:nth-child(even) td { background: #f8fafc; }
.slc-table.compact {
  font-size: 8.1pt;
  line-height: 1.24;
  margin: 0.8mm 0 1.5mm 0;
}
.slc-table.compact th { padding: 1.3mm 1.8mm; }
.slc-table.compact td { padding: 1.15mm 1.8mm; }
.chk {
  display: inline-block;
  width: 3.1mm;
  height: 3.1mm;
  border: 1.3px solid #334155;
  border-radius: 0.7mm;
  margin-right: 1.4mm;
  vertical-align: -0.4mm;
  background: #ffffff;
}
.slc-checklist {
  list-style: none;
  padding-left: 0;
  margin: 1.4mm 0 0 0;
  font-size: 9pt;
  line-height: 1.48;
}
.slc-checklist li { margin-bottom: 1.4mm; }
.slc-memo {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-top: 3px solid var(--accent);
  border-radius: 5px;
  padding: 2.3mm 3.2mm;
  margin: 1.5mm 0 2.4mm 0;
  font-size: 9pt;
  line-height: 1.38;
}
.tag-pill {
  display: inline-block;
  font-size: 7.4pt;
  font-weight: 700;
  padding: 0.5mm 1.8mm;
  border-radius: 3px;
  margin-top: 1mm;
}
.tag-red { background: #fee2e2; color: #991b1b; }
.tag-green { background: #dcfce7; color: #166534; }
.tag-blue { background: #dbeafe; color: #1e40af; }
.slc-lead { font-size: 9.6pt; line-height: 1.42; margin: 0 0 2.2mm 0; color: #1e293b; }
.slc-h3 {
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  font-size: 10.2pt;
  color: var(--accent);
  margin: 2.2mm 0 1.4mm 0;
}
"""


def _photo(filename: str, caption: str, height_mm: float = 45.0) -> str:
    path = K.PHOTO_DIR / "writing_l1_companion" / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing verified photo: {path}")
    return K.split_hero_card(
        path.resolve(),
        caption=caption,
        height_mm=min(46.0, float(height_mm or 45.0)),
        pos="center 10%",
        kicker="REAL ASSESSMENT CONTEXT",
        margin="0.6mm 0 2mm 0",
    )


def svg_131_timeline() -> str:
    """SVG 1: Level 2 5-Minute 1-3-1 Presentation Timing Bar."""
    return (
        "<div style='margin:1.5mm 0 2.5mm 0; text-align:center;'>"
        "<svg viewBox='0 0 680 112' style='width:100%; height:29mm; background:#ffffff; border:1px solid #cbd5e1; border-radius:6px;'>"
        "<text x='340' y='18' text-anchor='middle' font-family='Montserrat,sans-serif' font-size='11.5' font-weight='800' fill='#0f4c5c'>Level 2 Task 1 &bull; 5-Minute Talk Timing Plan (The 1-3-1 Model)</text>"
        "<rect x='24' y='30' width='126' height='46' rx='6' fill='#dbeafe' stroke='#0284c7' stroke-width='1.8'/>"
        "<text x='87' y='49' text-anchor='middle' font-size='10.5' font-weight='800' fill='#075985'>1. Hook &amp; Plan</text>"
        "<text x='87' y='65' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0c4a6e'>0:00 &ndash; 0:45</text>"
        "<line x1='154' y1='53' x2='170' y2='53' stroke='#0f4c5c' stroke-width='2.2'/>"
        "<polygon points='170,48 179,53 170,58' fill='#0f4c5c'/>"
        "<rect x='182' y='30' width='316' height='46' rx='6' fill='#dcfce7' stroke='#16a34a' stroke-width='1.8'/>"
        "<text x='340' y='49' text-anchor='middle' font-size='10.5' font-weight='800' fill='#14532d'>3 Core Pillars (Problem &bull; Rules &bull; Proof)</text>"
        "<text x='340' y='65' text-anchor='middle' font-size='9.5' font-weight='700' fill='#166534'>0:45 &ndash; 4:15 (~125 words/min)</text>"
        "<line x1='502' y1='53' x2='518' y2='53' stroke='#0f4c5c' stroke-width='2.2'/>"
        "<polygon points='518,48 527,53 518,58' fill='#0f4c5c'/>"
        "<rect x='530' y='30' width='126' height='46' rx='6' fill='#fef3c7' stroke='#d97706' stroke-width='1.8'/>"
        "<text x='593' y='49' text-anchor='middle' font-size='10.5' font-weight='800' fill='#92400e'>1. Close &amp; Q&amp;A</text>"
        "<text x='593' y='65' text-anchor='middle' font-size='9.5' font-weight='700' fill='#78350f'>4:15 &ndash; 5:00 (+4m Q&amp;A)</text>"
        "<text x='340' y='98' text-anchor='middle' font-size='9.5' font-weight='700' fill='#334155'>Remember: The tutor stays quiet at 5:00 &mdash; invite audience questions yourself!</text>"
        "</svg></div>"
    )


def svg_discussion_flow() -> str:
    """SVG 2: Level 2 15-Minute 3-Phase Discussion Architecture."""
    return (
        "<div style='margin:1.5mm 0 2.5mm 0; text-align:center;'>"
        "<svg viewBox='0 0 680 118' style='width:100%; height:30mm; background:#ffffff; border:1px solid #cbd5e1; border-radius:6px;'>"
        "<text x='340' y='18' text-anchor='middle' font-family='Montserrat,sans-serif' font-size='11.5' font-weight='800' fill='#0f4c5c'>Level 2 Task 2 &bull; 15-Minute Group Discussion Flow (L2.5&ndash;L2.10)</text>"
        "<rect x='22' y='30' width='186' height='50' rx='6' fill='#f0f9ff' stroke='#0284c7' stroke-width='1.8'/>"
        "<text x='115' y='49' text-anchor='middle' font-size='10.5' font-weight='800' fill='#0369a1'>Phase 1: Opening (0&ndash;3m)</text>"
        "<text x='115' y='66' text-anchor='middle' font-size='9' fill='#0f172a'>Set focus &amp; give first fact (L2.6)</text>"
        "<line x1='212' y1='55' x2='232' y2='55' stroke='#0f4c5c' stroke-width='2.2'/>"
        "<polygon points='232,50 241,55 232,60' fill='#0f4c5c'/>"
        "<rect x='244' y='30' width='196' height='50' rx='6' fill='#f0fdf4' stroke='#16a34a' stroke-width='1.8'/>"
        "<text x='342' y='49' text-anchor='middle' font-size='10.5' font-weight='800' fill='#15803d'>Phase 2: Deep Analysis (3&ndash;12m)</text>"
        "<text x='342' y='66' text-anchor='middle' font-size='9' fill='#0f172a'>Ask peers (L2.4) &amp; redirect (L2.10)</text>"
        "<line x1='444' y1='55' x2='464' y2='55' stroke='#0f4c5c' stroke-width='2.2'/>"
        "<polygon points='464,50 473,55 464,60' fill='#0f4c5c'/>"
        "<rect x='476' y='30' width='182' height='50' rx='6' fill='#faf5ff' stroke='#7c3aed' stroke-width='1.8'/>"
        "<text x='567' y='49' text-anchor='middle' font-size='10.5' font-weight='800' fill='#6d28d9'>Phase 3: Agree Plan (12&ndash;15m)</text>"
        "<text x='567' y='66' text-anchor='middle' font-size='9' fill='#0f172a'>Offer compromise &amp; summarise (L2.8)</text>"
        "<text x='340' y='103' text-anchor='middle' font-size='9.5' font-weight='700' fill='#334155'>Aim for 4 to 6 spoken turns (30&ndash;60 seconds each), naming peers and quoting facts.</text>"
        "</svg></div>"
    )


def svg_webcam_framing() -> str:
    """SVG 3: Eye-Level Webcam Framing & Cue-Card Setup Diagram."""
    return (
        "<div style='margin:1.5mm 0 2.5mm 0; text-align:center;'>"
        "<svg viewBox='0 0 680 142' style='width:100%; height:37mm; background:#ffffff; border:1px solid #cbd5e1; border-radius:6px;'>"
        "<text x='340' y='18' text-anchor='middle' font-family='Montserrat,sans-serif' font-size='11.5' font-weight='800' fill='#0f4c5c'>Online Exam Setup &bull; Camera Framing, Lighting &amp; Cue Cards</text>"
        "<rect x='26' y='28' width='220' height='100' rx='8' fill='#f8fafc' stroke='#0f4c5c' stroke-width='2'/>"
        "<circle cx='136' cy='62' r='17' fill='#cbd5e1' stroke='#334155' stroke-width='1.6'/>"
        "<path d='M92,126 C92,94 180,94 180,126 Z' fill='#94a3b8' stroke='#334155' stroke-width='1.6'/>"
        "<circle cx='136' cy='34' r='4.5' fill='#16a34a'/>"
        "<text x='146' y='37' font-size='8.5' font-weight='700' fill='#166534'>Eye-level lens</text>"
        "<rect x='158' y='88' width='46' height='32' rx='3' fill='#fef3c7' stroke='#d97706' stroke-width='1.5'/>"
        "<text x='181' y='103' text-anchor='middle' font-size='8' font-weight='800' fill='#92400e'>Card 1</text>"
        "<text x='181' y='113' text-anchor='middle' font-size='7' fill='#78350f'>Chest high</text>"
        "<rect x='272' y='30' width='186' height='44' rx='5' fill='#f0fdf4' stroke='#16a34a' stroke-width='1.5'/>"
        "<text x='282' y='48' font-size='9.5' font-weight='800' fill='#166534'>1. Bright Front Light</text>"
        "<text x='282' y='63' font-size='8.5' fill='#1e293b'>Window or lamp in front of face.</text>"
        "<rect x='474' y='30' width='182' height='44' rx='5' fill='#f0f9ff' stroke='#0284c7' stroke-width='1.5'/>"
        "<text x='484' y='48' font-size='9.5' font-weight='800' fill='#0369a1'>2. Head &amp; Shoulders</text>"
        "<text x='484' y='63' font-size='8.5' fill='#1e293b'>Assessor sees hands &amp; cards.</text>"
        "<rect x='272' y='84' width='186' height='44' rx='5' fill='#fffbeb' stroke='#d97706' stroke-width='1.5'/>"
        "<text x='282' y='102' font-size='9.5' font-weight='800' fill='#b45309'>3. 2-Column Pad on Desk</text>"
        "<text x='282' y='117' font-size='8.5' fill='#1e293b'>Jot peer facts while nodding.</text>"
        "<rect x='474' y='84' width='182' height='44' rx='5' fill='#fef2f2' stroke='#dc2626' stroke-width='1.5'/>"
        "<text x='484' y='102' font-size='9.5' font-weight='800' fill='#b91c1c'>4. Zero Script Reading</text>"
        "<text x='484' y='117' font-size='8.5' fill='#1e293b'>Eyes stay near webcam lens.</text>"
        "</svg></div>"
    )


def svg_cue_card_loop() -> str:
    """SVG 4: 5-Card Presentation & Independent Q&A Loop."""
    return (
        "<div style='margin:1.5mm 0 2.5mm 0; text-align:center;'>"
        "<svg viewBox='0 0 680 104' style='width:100%; height:27mm; background:#ffffff; border:1px solid #cbd5e1; border-radius:6px;'>"
        "<text x='340' y='17' text-anchor='middle' font-family='Montserrat,sans-serif' font-size='11' font-weight='800' fill='#0f4c5c'>How Your 5 Cue Cards Flow Straight Into Q&amp;A</text>"
        "<rect x='18' y='28' width='112' height='46' rx='5' fill='#f0fdfa' stroke='#0f4c5c' stroke-width='1.6'/>"
        "<text x='74' y='47' text-anchor='middle' font-size='9.5' font-weight='800' fill='#0f4c5c'>Card 1: Hook</text>"
        "<text x='74' y='62' text-anchor='middle' font-size='8.5' fill='#334155'>Greeting + 3 parts</text>"
        "<rect x='146' y='28' width='112' height='46' rx='5' fill='#f0fdf4' stroke='#16a34a' stroke-width='1.6'/>"
        "<text x='202' y='47' text-anchor='middle' font-size='9.5' font-weight='800' fill='#166534'>Card 2: Facts</text>"
        "<text x='202' y='62' text-anchor='middle' font-size='8.5' fill='#334155'>Why it matters + %</text>"
        "<rect x='274' y='28' width='112' height='46' rx='5' fill='#eff6ff' stroke='#0284c7' stroke-width='1.6'/>"
        "<text x='330' y='47' text-anchor='middle' font-size='9.5' font-weight='800' fill='#0369a1'>Card 3: Steps</text>"
        "<text x='330' y='62' text-anchor='middle' font-size='8.5' fill='#334155'>3 clear rules/ideas</text>"
        "<rect x='402' y='28' width='116' height='46' rx='5' fill='#fef3c7' stroke='#d97706' stroke-width='1.6'/>"
        "<text x='460' y='47' text-anchor='middle' font-size='9.5' font-weight='800' fill='#92400e'>Card 4: Close</text>"
        "<text x='460' y='62' text-anchor='middle' font-size='8.5' fill='#334155'>Results + Invite Qs</text>"
        "<rect x='534' y='28' width='128' height='46' rx='5' fill='#faf5ff' stroke='#7c3aed' stroke-width='1.6'/>"
        "<text x='598' y='47' text-anchor='middle' font-size='9.5' font-weight='800' fill='#6d28d9'>Card 5: Q&amp;A Shield</text>"
        "<text x='598' y='62' text-anchor='middle' font-size='8.5' fill='#334155'>Ready replies (L2.3)</text>"
        "<text x='340' y='92' text-anchor='middle' font-size='9' font-weight='700' fill='#334155'>6&ndash;10 words per bullet point &bull; Key numbers highlighted in yellow &bull; Loop cards with a paperclip</text>"
        "</svg></div>"
    )


def build_slc_book() -> Path:
    print("=" * 70)
    print("BUILDING: MasterFunctionalSkills_English_SLC_Mastery_Guide.pdf")
    print("=" * 70)

    front_cov = PROJECT_DIR / "assets" / "img" / "books" / "slc_mastery_cover_page-1.png"
    back_cov = PROJECT_DIR / "assets" / "img" / "books" / "slc_mastery_cover_page-2.png"
    cover_theme = K.theme_from_cover(front_cov)

    content_pages: list[tuple[str, str, str, str]] = []

    def add_p(part: str, toc_label: str, hdr_sub: str, body_html: str) -> int:
        page_no = 3 + len(content_pages)
        content_pages.append((part, toc_label, hdr_sub, body_html))
        return page_no

    # -------------------------------------------------------------------------
    # PART 1: Foundations & Official Standards
    # -------------------------------------------------------------------------
    p_matrix = add_p(
        "Foundations", "Multi-Board Exam Matrix (Edexcel &amp; Open Awards)", "Foundations &bull; Exam Matrix",
        K.page_title("Multi-Board Assessment Matrix (E3, L1 &amp; L2)", kicker="Official UK Curriculum", badge="P1")
        + "<p class='slc-lead'>All UK awarding organisations follow the exact same Department for Education (DfE) standards for Speaking, Listening &amp; Communicating. Task lengths, group sizes, and paperwork differ slightly between boards such as <strong>Pearson Edexcel</strong> and <strong>Open Awards</strong>.</p>"
        + _photo("d08_team_meeting_room4.jpg", "Practising in small groups of 3 to 5 builds calm confidence before your real sitting.", 33)
        + """
        <table class="slc-table compact">
          <thead>
            <tr><th style="width:15%;">Level</th><th style="width:28%;">Task 1 Format &amp; Timing</th><th style="width:28%;">Task 2 Format &amp; Timing</th><th style="width:29%;">Board Notes (Edexcel &amp; Open Awards)</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>Entry 3</strong><br><span class="tag-pill tag-red">E3.1&ndash;E3.7</span></td><td><strong>Straightforward Discussion 1</strong><br>3&ndash;5 learners (~10 mins). Listen carefully to a clear talk and ask polite questions.</td><td><strong>Group Discussion 2</strong><br>3&ndash;5 learners (~10 mins). Share simple opinions and take turns politely on a familiar topic.</td><td>No solo talk required at E3. Topics must stay everyday (workplace safety, local services, routines).</td></tr>
            <tr><td><strong>Level 1</strong><br><span class="tag-pill tag-green">L1.1&ndash;L1.8</span></td><td><strong>Short Talk + Peer Q&amp;A</strong><br>3&ndash;4 minute solo talk on a straightforward topic + 2&ndash;3 mins Q&amp;A (3&ndash;4 learners).</td><td><strong>Formal Group Discussion</strong><br>~10 minutes (3&ndash;5 learners). Back opinions with simple facts and reach a shared decision.</td><td>Brief bullet cue cards allowed (never a full script). Assessors complete an individual Record Sheet.</td></tr>
            <tr><td><strong>Level 2</strong><br><span class="tag-pill tag-blue">L2.1&ndash;L2.10</span></td><td><strong>Formal Presentation + Q&amp;A</strong><br>5-minute structured presentation on a detailed topic + 4-minute audience Q&amp;A (~9 mins total).</td><td><strong>Formal Group Discussion</strong><br>15 minutes (3&ndash;5 learners). Detailed topic requiring written prep notes, facts, and polite redirects.</td><td>Both boards check pre-discussion notes before Task 2. Video recordings are sampled for quality checks.</td></tr>
          </tbody>
        </table>
        <div class="slc-grid-2">
          <div class="slc-card green"><strong>Pearson Edexcel Rules</strong><ul><li><strong>You Lead Q&amp;A:</strong> At Level 2, the assessor stays silent when your talk ends. Invite peer questions yourself.</li><li><strong>Pass Rule:</strong> Every outcome (e.g. L2.1&ndash;L2.10) must be ticked as a Pass.</li></ul></div>
          <div class="slc-card blue"><strong>Open Awards Rules</strong><ul><li><strong>Briefs &amp; Sign-Off:</strong> Learners use set topic briefs and sign an honesty declaration.</li><li><strong>Quotes Needed:</strong> Assessors match each ticked skill to real spoken quotes.</li></ul></div>
        </div>
        """
        + K.watch_out("Unlike Reading or Writing where 60% can pass, Speaking &amp; Listening has no partial score. Even a strong 5-minute talk will not pass overall if you forget to ask a peer a detailed question (L2.4) or interject politely in Task 2 (L2.10).", title="The All-or-Nothing Rule")
    )

    p_e3l1_std = add_p(
        "Foundations", "DfE Standards: Entry 3 &amp; Level 1 (E3.1&ndash;L1.8)", "Standards &bull; E3 &amp; Level 1",
        K.page_title("Official DfE Standards: Entry 3 &amp; Level 1", kicker="Official Checklist", badge="STD")
        + "<p class='slc-lead'>Below are the exact official Department for Education (DfE) outcomes used by Pearson Edexcel, Open Awards, City &amp; Guilds, NCFE, and AQA for Entry 3 and Level 1 learners.</p>"
        + """
        <div class="slc-h3" style="margin:1.2mm 0 0.8mm 0;">Entry 3 Criteria (E3.1&ndash;E3.7)</div>
        <table class="slc-table compact">
          <thead><tr><th style="width:10%;">Code</th><th style="width:54%;">Official Entry 3 Requirement</th><th style="width:36%;">What the Assessor Checks</th></tr></thead>
          <tbody>
            <tr><td><strong>E3.1</strong></td><td>Identify and extract relevant information and detail in straightforward explanations</td><td>Listen quietly to a tutor or peer and repeat 2+ key facts accurately.</td></tr>
            <tr><td><strong>E3.2</strong></td><td>Make requests and ask concise questions using appropriate language in different contexts</td><td>Ask clear who/what/when/where/how questions after listening.</td></tr>
            <tr><td><strong>E3.3</strong></td><td>Communicate information and opinions clearly on a range of topics</td><td>Speak clearly at steady volume so everyone hears you.</td></tr>
            <tr><td><strong>E3.4</strong></td><td>Respond appropriately to questions on a range of straightforward topics</td><td>Give helpful answers instead of a one-word shrug.</td></tr>
            <tr><td><strong>E3.5</strong></td><td>Follow and understand the main points of discussions</td><td>Nod, keep eye contact, and reply to what a classmate said.</td></tr>
            <tr><td><strong>E3.6</strong></td><td>Make relevant contributions to group discussions</td><td>Share 2&ndash;3 on-topic ideas connected to the group task.</td></tr>
            <tr><td><strong>E3.7</strong></td><td>Respect the turn-taking rights of others during discussions, using appropriate language for interjection</td><td>Wait for a pause and say <em>"Excuse me, may I add..."</em>.</td></tr>
          </tbody>
        </table>
        <div class="slc-h3" style="margin:1.5mm 0 0.8mm 0;">Level 1 Criteria (L1.1&ndash;L1.8)</div>
        <table class="slc-table compact">
          <thead><tr><th style="width:10%;">Code</th><th style="width:54%;">Official Level 1 Requirement</th><th style="width:36%;">Task &amp; Evidence</th></tr></thead>
          <tbody>
            <tr><td><strong>L1.1</strong></td><td>Identify relevant information and lines of argument in explanations or presentations</td><td>Task 1 (Listener) &amp; Task 2: Track speaker points accurately.</td></tr>
            <tr><td><strong>L1.2</strong></td><td>Make requests and ask relevant questions to obtain specific information in different contexts</td><td>Task 1 Q&amp;A &amp; Task 2: Ask focused follow-up questions.</td></tr>
            <tr><td><strong>L1.3</strong></td><td>Respond effectively to detailed questions</td><td>Task 1 Q&amp;A: Explain reasons clearly when asked by peers.</td></tr>
            <tr><td><strong>L1.4</strong></td><td>Communicate information, ideas and opinions clearly and accurately on a range of topics</td><td>Task 1 Talk &amp; Task 2: Clear start, middle, and ending.</td></tr>
            <tr><td><strong>L1.5</strong></td><td>Express opinions and arguments and support them with evidence</td><td>Task 1 &amp; Task 2: Back views with prices, facts, or examples.</td></tr>
            <tr><td><strong>L1.6</strong></td><td>Follow and understand discussions and make contributions relevant to the situation and the subject</td><td>Task 2: Stay on topic and build on group points.</td></tr>
            <tr><td><strong>L1.7</strong></td><td>Use appropriate phrases, registers and adapt contributions to take account of audience, purpose and medium</td><td>Task 1 &amp; Task 2: Polite everyday/formal English, no slang.</td></tr>
            <tr><td><strong>L1.8</strong></td><td>Respect the turn-taking rights of others during discussions, using appropriate language for interjection</td><td>Task 2: Never interrupt rudely; invite quieter peers in.</td></tr>
          </tbody>
        </table>
        """
    )

    p_l2_std = add_p(
        "Foundations", "DfE Standards: Level 2 (L2.1&ndash;L2.10)", "Standards &bull; Level 2",
        K.page_title("Official DfE Standards: Level 2 (L2.1&ndash;L2.10)", kicker="GCSE Grade 4 Equivalent", badge="L2")
        + "<p class='slc-lead'>Level 2 requires a structured 5-minute presentation, evidence-backed persuasion, detailed follow-up questions, and polite leadership across a 15-minute group discussion.</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:9%;">Code</th><th style="width:45%;">Official Level 2 Statement</th><th style="width:14%;">Task(s)</th><th style="width:32%;">What Earns the Pass Tick</th></tr></thead>
          <tbody>
            <tr><td><strong>L2.1</strong></td><td>Identify relevant information from extended explanations or presentations</td><td>Task 1 &amp; 2</td><td>Quote specific numbers or claims from a peer's 5-min talk.</td></tr>
            <tr><td><strong>L2.2</strong></td><td>Follow narratives and lines of argument</td><td>Task 1 &amp; 2</td><td>Respond to a speaker's core chain of reasons directly.</td></tr>
            <tr><td><strong>L2.3</strong></td><td>Respond effectively to detailed or extended questions and feedback</td><td>Task 1 Q&amp;A</td><td>Answer tough multi-part peer questions calmly with workplace proof.</td></tr>
            <tr><td><strong>L2.4</strong></td><td>Make requests and ask detailed and pertinent questions to obtain specific information</td><td>Task 1 &amp; 2</td><td>Ask probing questions (costs, risks, exceptions) after peer talks.</td></tr>
            <tr><td><strong>L2.5</strong></td><td>Communicate information, ideas and opinions clearly and effectively, providing further detail if required</td><td>Task 1 &amp; 2</td><td>Speak clearly from bullet cue cards (not a script) and expand points.</td></tr>
            <tr><td><strong>L2.6</strong></td><td>Express opinions and arguments and support them with relevant and persuasive evidence</td><td>Task 1 &amp; 2</td><td>Back opinions with trial figures, workplace stats, or clear examples.</td></tr>
            <tr><td><strong>L2.7</strong></td><td>Use language that is effective, accurate and appropriate to context and situation</td><td>Task 1 &amp; 2</td><td>Keep a polite, formal tone with clear linking words and no slang.</td></tr>
            <tr><td><strong>L2.8</strong></td><td>Make relevant and constructive contributions to move a discussion forward</td><td>Task 2</td><td>Propose realistic compromises or link views toward agreement.</td></tr>
            <tr><td><strong>L2.9</strong></td><td>Adapt contributions to discussions to suit audience, purpose and medium</td><td>Task 1 &amp; 2</td><td>Explain technical words plainly; speak clearly on mic/camera if online.</td></tr>
            <tr><td><strong>L2.10</strong></td><td>Interject and redirect discussion using appropriate language and register</td><td>Task 2</td><td>Step in politely and steer off-topic chat back to the task.</td></tr>
          </tbody>
        </table>
        """
        + K.tip_pair(
            "Jot speakers' key numbers in a 2-column listening grid so you can quote them by name: 'Building on Thomas's point about the 65% drop in sick days...'",
            "Just saying 'I agree with Amara' does NOT pass L2.8 or L2.10. Always add a new fact, cost check, or fair compromise.",
            golden_title="2-Column Grid Secret",
            watch_title="Common L2.8 &amp; L2.10 Trap",
        )
    )

    p_record_decon = add_p(
        "Foundations", "Assessor Record Sheet Explained", "Guidance &bull; Record Sheet",
        K.page_title("How the Assessor Record Sheet Works", kicker="Inside the Marking Form", badge="REC")
        + "<p class='slc-lead'>Across Pearson Edexcel, Open Awards, and every UK board, your pass is confirmed on an <strong>Assessor Record Sheet</strong> (also called an Observation Record). Knowing how it works takes away all exam-day guesswork.</p>"
        + K.box_html(
            "<p style='margin:0;'>Assessors cannot just write <em>'Spoke well &mdash; Pass.'</em> Both <strong>IQA</strong> (Internal Quality Assurance — your centre's own second checker) and <strong>EQA</strong> (External Quality Assurance — the exam board checker) require <strong>exact spoken quotes and timings</strong> matched to every code from <code>L2.1</code> to <code>L2.10</code>, plus signed notes and recording timestamps.</p>",
            title="What Internal &amp; External Checkers Look For",
        )
        + """
        <table class="slc-table">
          <thead><tr><th style="width:24%;">Form Section</th><th style="width:38%;">What the Assessor Notes</th><th style="width:38%;">How You Make It Easy to Tick</th></tr></thead>
          <tbody>
            <tr><td><strong>1. Group &amp; Date Details</strong></td><td>Centre ID, Assessor name, assessment date, level, and candidate names.</td><td>Say your full name clearly at the start and use classmates' names naturally.</td></tr>
            <tr><td><strong>2. Task 1 Presentation Log</strong></td><td>Talk topic, exact start/end length (~5 mins L2; 3&ndash;4 mins L1), cue cards used.</td><td>Keep to time; hold small numbered cue cards at chest height; avoid reading slides.</td></tr>
            <tr><td><strong>3. Task 1 Q&amp;A Log</strong></td><td>Questions asked BY you (<code>L2.4</code>) and your answers TO peer questions (<code>L2.3</code>).</td><td>Ask 2+ probing questions across talks and give 30-second backed answers.</td></tr>
            <tr><td><strong>4. Task 2 Research Check</strong></td><td>Proof that written prep notes were planned and handed in before Task 2.</td><td>Bring a neat 1-page bullet sheet naming 2+ real facts or figures.</td></tr>
            <tr><td><strong>5. Task 2 Discussion Log</strong></td><td>Timed quotes proving evidence cited, building on others, and polite redirects.</td><td>Speak 4&ndash;6 times over 15 mins; name peers; help summarise near minute 13.</td></tr>
          </tbody>
        </table>
        """
        + K.tip_pair(
            "At Level 2, the assessor stays quiet when your 5-minute talk finishes. Do not freeze! Smile and say: 'Thank you for listening. I now welcome any questions from the group.'",
            "Quality checks often require video/audio recording of sample sittings. Keep your head, shoulders, and cue cards clearly in frame if sitting online.",
            golden_title="Tutor Silence Rule (Task 1)",
            watch_title="Recording Check",
        )
    )

    p_record_ex = add_p(
        "Foundations", "Worked Assessor Record Sheet (Subi &amp; Cohort)", "Guidance &bull; Worked Record",
        K.page_title("Completed Assessor Record Sheet Example", kicker="Real Level 2 Sample", badge="EX")
        + "<p class='slc-lead'>Study this completed Level 2 Assessor Record Sheet for a 3-learner group (<strong>Constantin</strong>, <strong>Thomas</strong>, and <strong>Amara</strong>) assessed by Lead Tutor <strong>Subi</strong>.</p>"
        + """
        <div class="slc-memo">
          <div style="display:flex; justify-content:space-between; font-weight:800; color:var(--accent); border-bottom:1px solid #cbd5e1; padding-bottom:1.5mm; margin-bottom:1.5mm;">
            <span>WORKED ASSESSOR RECORD SHEET &bull; PEARSON EDEXCEL / OPEN AWARDS L2</span>
            <span>RESULT: PASS</span>
          </div>
          <div class="slc-grid-2" style="margin:0; gap:1.5mm;">
            <div><strong>Assessor:</strong> Subi (Lead Functional Skills Tutor)</div>
            <div><strong>Candidates:</strong> Constantin (A), Thomas (B), Amara (C)</div>
            <div><strong>Task 1 (Cand A):</strong> Difficult Customers (5m 10s + 4m Q&amp;A)</div>
            <div><strong>Task 2 (Group):</strong> 4-Day Working Week (15m)</div>
          </div>
        </div>
        <table class="slc-table">
          <thead><tr><th style="width:9%;">Code</th><th style="width:28%;">Skill Focus</th><th style="width:10%;">Mark</th><th style="width:53%;">Assessor Notes Recorded for Candidate A (Constantin)</th></tr></thead>
          <tbody>
            <tr><td><strong>L2.1</strong></td><td>Key facts from talks</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Extracted staffing and cost figures accurately from Thomas's and Amara's talks.</td></tr>
            <tr><td><strong>L2.2</strong></td><td>Follow argument lines</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Followed Amara's childcare logistics point and replied directly to shift timings.</td></tr>
            <tr><td><strong>L2.3</strong></td><td>Answer tough questions</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Explained store verbal-abuse policy and no-receipt consumer rights steps clearly.</td></tr>
            <tr><td><strong>L2.4</strong></td><td>Ask detailed questions</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Asked Thomas: <em>"How would your training cover temp staff during peak December shifts?"</em></td></tr>
            <tr><td><strong>L2.5</strong></td><td>Speak &amp; develop points</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Presented 5m talk smoothly from 5 bulleted cue cards at clear steady pace.</td></tr>
            <tr><td><strong>L2.6</strong></td><td>Use persuasive proof</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Cited 70% customer loss figure in Task 1 and warehouse 10&ndash;15 mile shift data in Task 2.</td></tr>
            <tr><td><strong>L2.7</strong></td><td>Formal polite English</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Used respectful workplace vocabulary throughout with zero casual slang.</td></tr>
            <tr><td><strong>L2.8</strong></td><td>Move talk forward</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Suggested rotated rest days as a bridge between Thomas's plan and Amara's cover worry.</td></tr>
            <tr><td><strong>L2.9</strong></td><td>Adapt to listeners</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Explained retail KPIs plainly for peers from admin and warehouse roles.</td></tr>
            <tr><td><strong>L2.10</strong></td><td>Polite redirect</td><td><span class="slc-badge slc-badge-teal">PASS</span></td><td>Stepped in calmly at 09:40: <em>"Sorry, Amara &mdash; should we check manager shift cover next?"</em></td></tr>
          </tbody>
        </table>
        """
    )

    p_conf = add_p(
        "Foundations", "My Speaking &amp; Listening Confidence Check", "Skills Check",
        K.page_title("My Confidence Check", kicker="Before You Start", badge="CHK")
        + "<p class='slc-lead'>Tick how confident you feel right now (<strong>1 = Needs Work</strong>, <strong>2 = Getting There</strong>, <strong>3 = Exam Ready</strong>).</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:14%;">Codes</th><th style="width:62%;">Core Speaking &amp; Listening Skill</th><th style="width:8%;">1</th><th style="width:8%;">2</th><th style="width:8%;">3</th></tr></thead>
          <tbody>
            <tr><td><strong>E3.1 / L2.1</strong></td><td>Listen calmly to a 3&ndash;5 minute talk and jot down 3+ exact facts without interrupting.</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
            <tr><td><strong>E3.2 / L2.4</strong></td><td>Ask detailed open questions (how / why / what if) instead of simple yes/no questions.</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
            <tr><td><strong>L1.4 / L2.5</strong></td><td>Give a 3&ndash;5 minute talk from short bullet cue cards without reading full sentences.</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
            <tr><td><strong>E3.4 / L2.3</strong></td><td>Answer tricky follow-up questions calmly with real workplace reasons or examples.</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
            <tr><td><strong>L1.5 / L2.6</strong></td><td>Back up opinions with real numbers, stories, or rules rather than "I just feel...".</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
            <tr><td><strong>L1.7 / L2.7</strong></td><td>Keep spoken English clear, polite, and free from filler slang ("like", "basically").</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
            <tr><td><strong>L2.8</strong></td><td>Build on peers by name and suggest fair compromises to keep discussions moving.</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
            <tr><td><strong>E3.7 / L2.10</strong></td><td>Wait for natural pauses to join in politely and steer wandering chats back on track.</td><td><span class="chk"></span></td><td><span class="chk"></span></td><td><span class="chk"></span></td></tr>
          </tbody>
        </table>
        """
        + K.golden_rule("Focus first on any skill where you ticked 1 or 2. Use the 2-column listening grid and phrase bank in Parts 5 and 6 during every practice talk with Tutor Subi or your study group.", title="Subi's Action Plan")
        + K.fill_lines("My Top 3 Speaking &amp; Listening Goals Before Exam Day", gap_mm=8.5, min_mm=58)
    )

    # -------------------------------------------------------------------------
    # PART 2: Entry 3 SLC (E3.1–E3.7)
    # -------------------------------------------------------------------------
    p_e3_listen = add_p(
        "Entry 3", "E3 Listening for Details &amp; Asking Questions", "Entry 3 &bull; Listening &amp; Questions",
        K.page_title("Entry 3 &bull; Listening &amp; Asking Clear Questions", kicker="Outcomes E3.1 &amp; E3.2", badge="E3")
        + "<p class='slc-lead'><span class='slc-badge'>E3.1</span> <span class='slc-badge'>E3.2</span> At Entry 3, you take part in friendly small-group chats. Show that you listen carefully to everyday or work talks and ask polite, clear questions to check important details.</p>"
        + _photo("f12_t1_staff_breakroom_talk.jpg", "Everyday workplace briefings are the exact style of conversation tested at Entry 3.", 46)
        + """
        <div class="slc-grid-2">
          <div class="slc-card blue"><strong>Active Listening Signals (E3.1)</strong><ul><li>Look at the speaker and nod gently to show attention.</li><li>Listen for <strong>times, places, dates, and safety rules</strong>.</li><li>Jot down 2&ndash;3 key words on your pad while they speak.</li></ul></div>
          <div class="slc-card green"><strong>4 Clear Question Starters (E3.2)</strong><ul><li><strong>"Could you tell me what time...?"</strong></li><li><strong>"Where do we need to put...?"</strong></li><li><strong>"Who should I speak to if...?"</strong></li><li><strong>"What happens if someone...?"</strong></li></ul></div>
        </div>
        <div class="slc-h3">Worked Example &bull; Warehouse Morning Shift Briefing</div>
        <div class="slc-dialogue">
          <p><strong>Supervisor (Sam):</strong> "Good morning team. Three lorries arrive at Bay 2 between 09:30 and 11:00 today. All chilled boxes go straight into Fridge C. Wear high-vis vests and safety boots at all times. Leave any damaged pallet by the red line and tell Nadia."</p>
          <p><strong>Candidate (Priya &mdash; E3.1 &amp; E3.2 Pass):</strong> "Thanks, Sam. You mentioned three lorries at Bay 2 from 09:30 <span class="slc-badge slc-badge-teal">E3.1</span>. Could you tell me which scanner to use for Fridge C, and what to do if Nadia is on her break?" <span class="slc-badge slc-badge-gold">E3.2</span></p>
          <p><strong>Supervisor (Sam):</strong> "Great questions, Priya. Use Scanner 4 on the charger, and log damaged stock with Hassan if Nadia is away."</p>
        </div>
        """
        + K.watch_out("Never just nod and say 'Okay, got it' when asked if you have any questions! Ask at least one clear, polite question to earn your E3.2 tick.", title="Entry 3 Trap")
    )

    p_e3_drill = add_p(
        "Entry 3", "E3 Question Builder Drill", "Entry 3 &bull; Question Drill",
        K.page_title("Entry 3 &bull; Candidate Question Builder Drill", kicker="Practice E3.1 &amp; E3.2", badge="E3.D")
        + "<p class='slc-lead'>Read this short announcement aloud with a partner, write down three key facts you heard, then write two polite questions to ask afterwards.</p>"
        + K.box_html(
            "<p style='margin:0;'><em>\"Hello everyone. Next Saturday, 14 November, our community centre is hosting a Winter Jobs &amp; Training Fair from 10:00 am to 2:00 pm in the Main Hall. Local employers will have stalls with apprenticeships and part-time shop roles. Volunteers should arrive by 09:15 to set up tables and hand out welcome packs at the front door. Tea and sandwiches will be served in Room 3.\"</em></p>",
            title="Spoken Announcement &bull; Community Centre Open Day",
        )
        + K.fill_lines("Part A (E3.1): Write 3 Key Facts You Heard (Date/Time, Volunteer Arrival, Refreshments)", gap_mm=8.5, min_mm=44)
        + K.fill_lines("Part B (E3.2): Write 2 Polite Follow-Up Questions (e.g. parking, dress code, visitor help)", gap_mm=8.5, min_mm=58)
        + K.golden_rule("Practise saying your two questions out loud calmly before checking the model answers in Part 6.", title="Quick Spoken Check")
    )

    p_e3_opinions = add_p(
        "Entry 3", "E3 Sharing Opinions &amp; Turn-Taking", "Entry 3 &bull; Opinions &amp; Turns",
        K.page_title("Entry 3 &bull; Expressing Opinions &amp; Turn-Taking", kicker="Outcomes E3.3&ndash;E3.7", badge="E3")
        + "<p class='slc-lead'><span class='slc-badge'>E3.3</span> <span class='slc-badge'>E3.4</span> <span class='slc-badge'>E3.5</span> <span class='slc-badge'>E3.6</span> <span class='slc-badge'>E3.7</span> In your second Entry 3 chat, share simple ideas with 2&ndash;4 classmates, answer straightforward questions, and respect everyone's turn to speak.</p>"
        + """
        <div class="slc-grid-3">
          <div class="slc-card blue"><strong>Opinion + Reason</strong><br>Always add <em>"because..."</em>:<br><em>"We need extra benches <strong>because</strong> older visitors need a rest."</em></div>
          <div class="slc-card green"><strong>Polite Interjection</strong><br>Wait for a breath pause and say:<br><em>"Excuse me, may I add something?"</em></div>
          <div class="slc-card amber"><strong>Invite Quiet Peers</strong><br>Show real teamwork:<br><em>"What do you think about this, Maya?"</em></div>
        </div>
        <div class="slc-h3">Worked Group Chat Model &bull; Improving Our Local Park</div>
        <div class="slc-dialogue">
          <p><strong>Leo:</strong> "In my opinion, the park needs brighter path lights first, because it gets very dark after 4 pm in winter and people feel unsafe walking home." <span class="slc-badge slc-badge-teal">E3.3</span></p>
          <p><strong>Maya:</strong> "I agree with Leo about the lights <span class="slc-badge slc-badge-teal">E3.5</span>. Could I also suggest putting two extra recycling bins by the swings? Last Sunday there were plastic bottles on the grass." <span class="slc-badge slc-badge-purple">E3.6 / E3.7</span></p>
          <p><strong>Leo:</strong> "Good idea, Maya. Do you think the council can afford both lights and bins this year?" <span class="slc-badge slc-badge-gold">E3.2</span></p>
          <p><strong>Maya:</strong> "Yes, bins are quite cheap to fit, so maybe we can ask for bins now and lights next month." <span class="slc-badge slc-badge-teal">E3.4</span></p>
        </div>
        """
        + K.watch_out("Avoid sitting silent for 5 minutes, talking over someone mid-sentence, or giving one-word replies like 'Yeah' or 'Dunno' when asked a question.", title="Entry 3 Traps to Avoid")
        + K.fill_lines("Notes: One Opinion + Reason I Can Use in My Own Group Chat", gap_mm=8.5, min_mm=34)
    )

    p_e3_phrases = add_p(
        "Entry 3", "E3 Discussion Phrase Bank &amp; Fixes", "Entry 3 &bull; Phrase Bank",
        K.page_title("Entry 3 &bull; Discussion Phrase Bank &amp; Drill", kicker="Clear &amp; Polite Phrasing", badge="E3.P")
        + "<p class='slc-lead'>Practise these polite Entry 3 sentence starters so you sound natural, clear, and respectful throughout your group chat.</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:28%;">Speaking Purpose</th><th style="width:72%;">Ready-to-Use Entry 3 Phrases</th></tr></thead>
          <tbody>
            <tr><td><strong>Sharing an Opinion (E3.3)</strong></td><td>"In my opinion, we should..." / "I feel that... because..." / "From my job experience..."</td></tr>
            <tr><td><strong>Showing You Listened (E3.5)</strong></td><td>"I agree with [Name] because..." / "That is a helpful point about..."</td></tr>
            <tr><td><strong>Polite Contrast (E3.6)</strong></td><td>"I see what you mean, though I think..." / "That could work, or maybe we could try..."</td></tr>
            <tr><td><strong>Joining In Politely (E3.7)</strong></td><td>"Excuse me, could I add a quick point?" / "May I say something about that?"</td></tr>
            <tr><td><strong>Inviting Others (E3.7)</strong></td><td>"What do you think, [Name]?" / "Does anyone else have an idea?"</td></tr>
          </tbody>
        </table>
        """
        + K.box_html(
            "<p style='margin:0 0 4px 0;'><strong>1. Weak (Interrupting loudly):</strong> \"No, that's stupid, nobody visits the park in the rain!\" <em>&rarr; Rewrite politely using E3.7.</em></p>"
            "<p style='margin:0;'><strong>2. Weak (One-word reply):</strong> <em>Asked why training helps</em> &rarr; \"Good.\" <em>&rarr; Expand clearly with a 'because...' reason (E3.4).</em></p>",
            title="Practice Drill: Fix These Two Weak Replies",
        )
        + K.fill_lines("Your Polite Rewrites (Item 1 and Item 2)", gap_mm=8.5, min_mm=60)
    )

    p_e3_mock1 = add_p(
        "Entry 3", "E3 Mini Mock 1: Neighbourhood Volunteering", "Entry 3 &bull; Mini Mock 1",
        K.page_title("Entry 3 &bull; Mini Mock Discussion 1", kicker="Full Group Practice E3.1&ndash;E3.7", badge="E3.M1")
        + "<p class='slc-lead'>Practise this 10-minute group chat with 2&ndash;4 classmates or Tutor Subi. Take 5 minutes beforehand to plan your ideas and questions below.</p>"
        + K.box_html(
            "<p style='margin:0;'><strong>Task Brief:</strong> Your college or workplace wants to spend one Saturday volunteering locally. As a group, agree: (1) Which project to pick (litter pick, painting a hall, or planting care-home flowers); (2) What safety gear or tools people need; and (3) How to invite neighbours.</p>",
            title="Scenario Brief: Neighbourhood Volunteering Day",
        )
        + K.two_col(
            K.fill_lines("My 2 Ideas + Reasons (E3.3 / E3.6)", gap_mm=8.5, min_mm=96),
            K.fill_lines("2 Questions I Will Ask Peers (E3.2)", gap_mm=8.5, min_mm=96),
            fill=True, gap_mm=4,
        )
        + K.box_html(
            "<div><span class='chk'></span> Listened quietly (E3.1) &nbsp;&nbsp; <span class='chk'></span> Asked 2 questions (E3.2) &nbsp;&nbsp; <span class='chk'></span> Shared 2+ ideas (E3.3/E3.6) &nbsp;&nbsp; <span class='chk'></span> Took turns politely (E3.7)</div>",
            title="Quick Self-Check After Practice",
        )
    )

    p_e3_mock2 = add_p(
        "Entry 3", "E3 Mini Mock 2: Workplace Breakroom Budget", "Entry 3 &bull; Mini Mock 2",
        K.page_title("Entry 3 &bull; Mini Mock Discussion 2", kicker="Workplace Practice E3.1&ndash;E3.7", badge="E3.M2")
        + "<p class='slc-lead'>Practise reaching a fair team decision on spending a small workplace budget together.</p>"
        + K.box_html(
            "<p style='margin:0;'><strong>Task Brief:</strong> Your manager has given your team <strong>&pound;150</strong> to improve the workplace breakroom. Agree as a group: (1) What food, drinks, or kit will help most staff; (2) How to keep the sink and tables clean; and (3) Who checks supplies weekly.</p>",
            title="Scenario Brief: Improving Our Staff Breakroom",
        )
        + """
        <div class="slc-grid-2">
          <div class="slc-card blue"><strong>Pick a Role Card to Rehearse</strong><ul><li><strong>Speaker A:</strong> Wants fresh fruit, herbal teas, and a new microwave.</li><li><strong>Speaker B:</strong> Worried about messy sinks and wants a cleaning rota.</li><li><strong>Speaker C:</strong> Wants filling, low-cost snacks for night-shift staff.</li></ul></div>
          <div class="slc-card amber"><strong>Goal: Reach a Shared Agreement</strong><br>In the last minute, one learner should sum up clearly: <em>"So overall, we agree to spend &pound;90 on the microwave and fruit, and &pound;60 on tea and snacks..."</em></div>
        </div>
        """
        + K.fill_lines("My Discussion Notes, Peer Names &amp; Final Group Decision", gap_mm=8.5, min_mm=90)
    )

    # -------------------------------------------------------------------------
    # PART 3: Level 1 SLC (L1.1–L1.8)
    # -------------------------------------------------------------------------
    p_l1_t1 = add_p(
        "Level 1", "L1 Task 1: 3&ndash;4 Min Short Talk &amp; Model", "Level 1 &bull; Task 1 Talk",
        K.page_title("Level 1 Task 1 &bull; Delivering a 3&ndash;4 Minute Talk", kicker="Outcomes L1.3, L1.4, L1.5, L1.7", badge="L1")
        + "<p class='slc-lead'><span class='slc-badge'>L1.3</span> <span class='slc-badge'>L1.4</span> <span class='slc-badge'>L1.5</span> <span class='slc-badge'>L1.7</span> At Level 1, Task 1 is a short <strong>3&ndash;4 minute talk or explanation</strong> followed by peer questions. Use short bullet cue cards &mdash; never read a written essay aloud.</p>"
        + """
        <div class="slc-grid-4">
          <div class="slc-card blue"><strong>1. Greeting (20s)</strong><br>Welcome peers, name your topic, explain why it matters.</div>
          <div class="slc-card green"><strong>2. Point 1 (60s)</strong><br>First key benefit or step with one concrete example.</div>
          <div class="slc-card amber"><strong>3. Point 2 (60s)</strong><br>Practical safety or cost details with clear facts.</div>
          <div class="slc-card purple"><strong>4. Close &amp; Q&amp;A</strong><br>Sum up your message and invite audience questions.</div>
        </div>
        <div class="slc-h3">Worked Level 1 Short Talk &bull; "Safe Cycling to College &amp; Work"</div>
        <div class="slc-dialogue">
          <p><strong>Opening:</strong> "Good morning everyone. Today I am talking for three minutes about why cycling to college or work is worthwhile, and three simple steps to stay safe on busy roads." <span class="slc-badge slc-badge-teal">L1.4 / L1.7</span></p>
          <p><strong>Body (With Proof):</strong> "First, cycling saves real money. A monthly town bus pass costs around &pound;65, whereas cycling costs nothing once you own a used bike <span class="slc-badge slc-badge-gold">L1.5</span>. Second, stay visible: wear a bright reflective vest, use front white and rear red lights, and signal early before turning right."</p>
          <p><strong>Closing &amp; Q&amp;A Handover:</strong> "To sum up, cycling keeps you fit, saves over &pound;700 a year, and stays safe with good lights and clear signals. Thank you for listening &mdash; does anyone have any questions?"</p>
          <p><strong>Sample Q&amp;A Reply (L1.3):</strong> <em>Peer asks: "What about heavy winter rain?"</em> &rarr; "Good question! I carry thin waterproof trousers in my bag and fit mudguards, which takes two minutes before riding."</p>
        </div>
        """
        + K.golden_rule("Speak slightly slower than normal chat and pause for one second between points so peers can write down facts for their questions.", title="Pace &amp; Clarity Tip")
    )

    p_l1_plan = add_p(
        "Level 1", "L1 Short Talk Planner &amp; Q&amp;A Drill", "Level 1 &bull; Talk Planner",
        K.page_title("Level 1 &bull; Short Talk Planner &amp; Q&amp;A Drill", kicker="Practice L1.1, L1.2 &amp; L1.4", badge="L1.P")
        + "<p class='slc-lead'>Plan your own 3&ndash;4 minute Level 1 talk in short bullets below (never full paragraphs), then write two clear L1.2 questions for a classmate's talk.</p>"
        + K.box_html(
            "<p style='margin:0;'><strong>Pick One Talk Topic:</strong> (A) Managing Exam Stress &bull; (B) Healthy Cooking on a Budget &bull; (C) Why Volunteering Helps Your CV &bull; (D) A Useful Skill from Your Job</p>",
            title="Part 1 &bull; Plan Your Short Talk (Bullet Points Only)",
        )
        + K.fill_lines("Opening Hook &amp; 2 Main Points (+ 1 Fact Each) + Closing Q&amp;A Invite", gap_mm=8.5, min_mm=72)
        + K.box_html(
            "<p style='margin:0;'><strong>Peer Talk Scenario:</strong> A classmate just spoke about <em>'Starting an Apprenticeship in Retail'</em>, mentioning Saturday shifts and learning till software. Write two specific follow-up questions (L1.2).</p>",
            title="Part 2 &bull; Peer Q&amp;A Drill (L1.2)",
        )
        + K.fill_lines("Question 1 (Till Software / Training) &amp; Question 2 (Weekend Hours Balance)", gap_mm=8.5, min_mm=56)
    )

    p_l1_t2 = add_p(
        "Level 1", "L1 Task 2: 10-Min Formal Discussion", "Level 1 &bull; Task 2 Discussion",
        K.page_title("Level 1 Task 2 &bull; 10-Minute Formal Discussion", kicker="Outcomes L1.5&ndash;L1.8", badge="L1")
        + "<p class='slc-lead'><span class='slc-badge'>L1.5</span> <span class='slc-badge'>L1.6</span> <span class='slc-badge'>L1.7</span> <span class='slc-badge'>L1.8</span> In Level 1 Task 2, 3&ndash;5 learners discuss a real-life topic for about 10 minutes. Back your views with simple facts, use polite formal English, and share speaking time fairly.</p>"
        + "<div class='slc-h3'>Worked Level 1 Extract &bull; \"Banning Disposable Cups in Canteens\"</div>"
        + """
        <div class="slc-dialogue">
          <p><strong>Tariq:</strong> "I believe our college canteen should stop handing out single-use cups. Our student leaflet says the canteen bins over 1,500 cups each week, creating unnecessary landfill waste." <span class="slc-badge slc-badge-gold">L1.5</span></p>
          <p><strong>Chloe:</strong> "Following on from Tariq's number <span class="slc-badge slc-badge-teal">L1.6</span>, I agree we need less waste, though what if someone forgets their travel mug? Perhaps we could charge 25p extra for a paper cup instead of a full ban." <span class="slc-badge slc-badge-purple">L1.7 / L1.8</span></p>
          <p><strong>Tariq:</strong> "That sounds like a fair compromise, Chloe. What do you think about selling &pound;2 reusable cups at reception, Ben?" <span class="slc-badge slc-badge-teal">L1.8</span></p>
          <p><strong>Ben:</strong> "Yes, a &pound;2 cup plus 25p off hot drinks would encourage almost everyone to switch within a month."</p>
        </div>
        <div class="slc-grid-2">
          <div class="slc-card green"><strong>3 Keys to Passing L1 Task 2</strong><ul><li>Share at least 1 real price, number, or example (<code>L1.5</code>).</li><li>Use a classmate's name when replying (<code>L1.6</code>).</li><li>Keep your tone polite and free from casual slang (<code>L1.7</code>).</li></ul></div>
          <div class="slc-card red"><strong>Examiner Trap &bull; Too Loud or Too Quiet</strong><br>Talking non-stop for 5 minutes without letting others in fails <strong>L1.8</strong>. Saying only two short sentences in 10 minutes fails <strong>L1.6</strong>.</div>
        </div>
        """
        + K.fill_lines("My Practice Notes: One Compromise Idea I Could Suggest", gap_mm=8.5, min_mm=34)
    )

    p_l1_reg = add_p(
        "Level 1", "L1 Polite Register &amp; Interjection Drill", "Level 1 &bull; Register &amp; Interrupting",
        K.page_title("Level 1 &bull; Register Control &amp; Polite Interjection", kicker="Outcomes L1.7 &amp; L1.8", badge="L1.R")
        + "<p class='slc-lead'>Level 1 assessors check that you shift cleanly from casual street chat to calm, respectful discussion phrasing.</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:45%;">Too Informal / Blunt (Risk of Fail)</th><th style="width:55%;">Polite Level 1 Standard (Pass)</th></tr></thead>
          <tbody>
            <tr><td>"Wait, hang on, you're totally wrong about buses!"</td><td>"Excuse me, could I share a different view on the bus timetable?"</td></tr>
            <tr><td>"Yeah, stuff like that is dead annoying innit."</td><td>"Yes, late buses like that are very frustrating for commuters."</td></tr>
            <tr><td>"I dunno, maybe ask the boss or whatever."</td><td>"I am not certain, so I suggest checking with the shift supervisor."</td></tr>
            <tr><td>"Quiet a sec, I want to say something."</td><td>"Could I just come in here for a moment to add a point?"</td></tr>
          </tbody>
        </table>
        """
        + K.box_html(
            "<p style='margin:0 0 3px 0;'><strong>1.</strong> \"Basically, I reckon banning cars in town is a rubbish idea.\" <em>&rarr; Upgrade cleanly (L1.5 &amp; L1.7).</em></p>"
            "<p style='margin:0 0 3px 0;'><strong>2.</strong> \"You didn't say how much the gym pass costs, mate.\" <em>&rarr; Ask politely (L1.2 &amp; L1.7).</em></p>"
            "<p style='margin:0;'><strong>3.</strong> \"Hold on, we're chatting about football instead of the budget!\" <em>&rarr; Redirect respectfully (L1.8).</em></p>",
            title="Practice Drill: Rewrite These 3 Sentences for Level 1",
        )
        + K.fill_lines("Your Level 1 Upgrades (1, 2 and 3)", gap_mm=8.5, min_mm=72)
    )

    p_l1_pack = add_p(
        "Level 1", "L1 Practice Assessment Pack (Tasks 1 &amp; 2)", "Level 1 &bull; Practice Pack",
        K.page_title("Level 1 &bull; Practice Assessment Pack", kicker="Edexcel &amp; Open Awards Style", badge="L1.PK")
        + "<p class='slc-lead'>Use these realistic Pearson Edexcel and Open Awards practice topics for classroom mock talks or Tutor Subi video rehearsals.</p>"
        + """
        <div class="slc-card blue">
          <strong>Task 1 Short Talk Options (3&ndash;4 Mins + Q&amp;A)</strong>
          <ul>
            <li><strong>Workplace:</strong> Explain an important safety rule in your job or workshop and why every staff member must follow it.</li>
            <li><strong>Everyday Life:</strong> Share three practical ways a household can cut monthly energy or food spending.</li>
            <li><strong>Community:</strong> Pitch a new club, sport, or evening class for your neighbourhood and who it would help.</li>
          </ul>
        </div>
        <div class="slc-card green">
          <strong>Task 2 Group Discussion Brief (10 Minutes &bull; 3&ndash;5 Learners)</strong>
          <p style="margin:2px 0 0 0;"><strong>Topic:</strong> <em>Should mobile phones be banned during all work shifts and college lessons?</em><br>
          Discuss: (1) Impact on focus, safety, and customer care; (2) Family emergencies and childcare calls; (3) Whether a "breaks-only" rule works better than a full ban.</p>
        </div>
        """
        + K.fill_lines("My Task 2 Prep Notes (2 Supporting Facts + 1 Fair Compromise)", gap_mm=8.5, min_mm=98)
    )

    p_l1_audit = add_p(
        "Level 1", "L1 Mock Self-Review Sheet (L1.1&ndash;L1.8)", "Level 1 &bull; Self-Review",
        K.page_title("Level 1 &bull; Mock Assessment Self-Review Sheet", kicker="Check Every Skill", badge="L1.CK")
        + "<p class='slc-lead'>Tick every outcome right after rehearsing Level 1 Task 1 and Task 2 to spot anything needing one more practice run.</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:12%;">Code</th><th style="width:68%;">Level 1 Verification Check</th><th style="width:20%;">Met?</th></tr></thead>
          <tbody>
            <tr><td><strong>L1.1</strong></td><td>Did I accurately note main facts from a peer's short talk?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
            <tr><td><strong>L1.2</strong></td><td>Did I ask at least 2 clear, specific questions in Q&amp;A or group talk?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
            <tr><td><strong>L1.3</strong></td><td>Did I answer peers' questions clearly with extra helpful detail?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
            <tr><td><strong>L1.4</strong></td><td>Did my 3&ndash;4 min talk have a clear opening, body, and close without a script?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
            <tr><td><strong>L1.5</strong></td><td>Did I back up my opinions with prices, facts, or workplace examples?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
            <tr><td><strong>L1.6</strong></td><td>Did I stay on topic and link my points to what classmates said?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
            <tr><td><strong>L1.7</strong></td><td>Did I keep my tone polite, clear, and free from casual slang?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
            <tr><td><strong>L1.8</strong></td><td>Did I wait for pauses and never talk over peers?</td><td><span class="chk"></span> Yes &nbsp;<span class="chk"></span> Retry</td></tr>
          </tbody>
        </table>
        """
        + K.fill_lines("Tutor / Peer Feedback &amp; Next Steps Before Sitting Level 1", gap_mm=8.5, min_mm=82)
    )

    # -------------------------------------------------------------------------
    # PART 4: Level 2 SLC Mastery (L2.1–L2.10)
    # -------------------------------------------------------------------------
    p_l2_t1 = add_p(
        "Level 2", "L2 Task 1: 5-Min Presentation &amp; 4-Min Q&amp;A", "Level 2 &bull; Task 1 Blueprint",
        K.page_title("Level 2 Task 1 &bull; 5-Min Presentation &amp; 4-Min Q&amp;A", kicker="Outcomes L2.1, L2.3&ndash;L2.7, L2.9", badge="L2")
        + "<p class='slc-lead'><span class='slc-badge'>L2.1</span> <span class='slc-badge'>L2.3</span> <span class='slc-badge'>L2.4</span> <span class='slc-badge'>L2.5</span> <span class='slc-badge'>L2.6</span> <span class='slc-badge'>L2.7</span> <span class='slc-badge'>L2.9</span> Deliver a structured <strong>5-minute talk</strong> on a detailed subject, then lead your own <strong>4-minute audience Q&amp;A</strong> smoothly.</p>"
        + svg_131_timeline()
        + """
        <div class="slc-grid-2">
          <div class="slc-card blue"><strong>5-Minute Structure (The 1-3-1 Rule)</strong><ul><li><strong>0:00&ndash;0:45 (Hook &amp; Plan):</strong> Greet audience, hook with a question or fact, preview 3 parts.</li><li><strong>0:45&ndash;4:15 (3 Clear Pillars):</strong> Problem &rarr; Rules / Solutions &rarr; Real Results.</li><li><strong>4:15&ndash;5:00 (Summary &amp; Invite):</strong> Restate main point and invite questions yourself.</li></ul></div>
          <div class="slc-card green"><strong>Surviving Extended Q&amp;A (L2.3)</strong><ul><li><strong>1. Thank &amp; Confirm:</strong> <em>"Thank you, Thomas &mdash; that's a fair safety question."</em></li><li><strong>2. Direct Answer + Proof:</strong> Give a 25&ndash;40 sec answer using policy or numbers.</li><li><strong>3. Check Back:</strong> <em>"Does that cover how our team handles that?"</em></li></ul></div>
        </div>
        <div class="slc-card red">
          <strong>Critical Level 2 Traps in Task 1</strong>
          <ul>
            <li><strong>Reading Slides or Scripts:</strong> Looking down at paragraphs or reading bullet lines word-for-word fails <strong>L2.5</strong> and <strong>L2.9</strong>. Keep slides short (3&ndash;5 words) and glance only at cue cards.</li>
            <li><strong>Rushing Under 4 Minutes:</strong> Practise with a phone timer at ~125 words/minute so you develop points properly.</li>
            <li><strong>5-Second Answers:</strong> Short yes/no answers fail <strong>L2.3</strong> &mdash; always add an example or workplace rule.</li>
          </ul>
        </div>
        """
    )

    p_l2_model = add_p(
        "Level 2", "L2 Task 1 Full Worked Model &amp; Q&amp;A Defence", "Level 2 &bull; Worked Model",
        K.page_title("Level 2 Task 1 &bull; Full Spoken Model &amp; Q&amp;A Defence", kicker="Accredited Pass Standard", badge="L2.M")
        + "<p class='slc-lead'>Read this complete Level 2 talk by <strong>Constantin</strong> (Customer Service) showing <code>L2.5</code>, <code>L2.6</code>, <code>L2.7</code>, <code>L2.9</code>, and full extended <code>L2.3</code> Q&amp;A replies.</p>"
        + _photo("f11_t2_library_help_desk.jpg", "Frontline customer care scenarios give rich real-world examples for Task 1 talks.", 38)
        + """
        <div class="slc-turn"><strong>Card 1 &mdash; Hook &amp; Plan (0:00&ndash;0:45):</strong><br>"Good afternoon Subi, Thomas, and Amara. Have you ever seen a calm shop floor turn tense in ten seconds over one upset shopper? Today I will explain three practical steps for handling difficult customers: why stress starts, three golden rules for frontline staff, and our branch results." <span class="slc-badge slc-badge-teal">L2.5 / L2.9</span></div>
        <div class="slc-turn"><strong>Cards 2&ndash;3 &mdash; Proof &amp; 3 Golden Rules (0:45&ndash;3:45):</strong><br>"Surveys show over 70% of shoppers leave a business not over price, but because they felt ignored <span class="slc-badge slc-badge-gold">L2.6</span>. Most customers do not want an argument; queues or faulty items cause frustration. Our store follows three rules: listen without interrupting; show empathy for their frustration; and offer a practical fix like an exchange or store voucher."</div>
        <div class="slc-turn"><strong>Card 4 &mdash; Results &amp; Q&amp;A Handover (3:45&ndash;5:00):</strong><br>"After six months using these steps, branch complaints fell by 25% <span class="slc-badge slc-badge-gold">L2.6</span> and new starters felt calmer on weekends. Thank you for listening &mdash; I welcome any questions from Thomas or Amara." <span class="slc-badge slc-badge-teal">L2.7</span></div>
        <div class="slc-h3">Extended Q&amp;A Defence Model (L2.3 Complete Replies)</div>
        <div class="slc-dialogue">
          <p><strong>Thomas (L2.4 Question):</strong> "Your three rules fit normal complaints, Constantin, but what if someone shouts verbal abuse at a young cashier?"</p>
          <p><strong>Constantin (L2.3 Reply 1):</strong> "Thank you, Thomas &mdash; staff safety comes first. Our zero-tolerance rule states staff stay calm, say <em>'I want to help, yet I cannot continue while you shout'</em>, and press the headset alert for the duty manager straight away."</p>
          <p><strong>Amara (L2.4 Question):</strong> "What if a customer demands a cash refund for a faulty item without a paper receipt?"</p>
          <p><strong>Constantin (L2.3 Reply 2):</strong> "Good challenge, Amara. Without a receipt or till card lookup we cannot hand out cash due to fraud rules; however, under UK consumer law for faulty goods, showing a bank statement on their phone lets us offer an immediate like-for-like swap or store credit note. Does that make sense for your shift team?"</p>
        </div>
        """
    )

    p_l2_q = add_p(
        "Level 2", "L2 Asking Probing Questions (L2.4)", "Level 2 &bull; Strategic Questions",
        K.page_title("Level 2 &bull; Asking Detailed Probing Questions (L2.4)", kicker="Outcomes L2.1, L2.2 &amp; L2.4", badge="L2.Q")
        + "<p class='slc-lead'><span class='slc-badge'>L2.1</span> <span class='slc-badge'>L2.2</span> <span class='slc-badge'>L2.4</span> Passing <strong>L2.4</strong> means asking <em>detailed, specific questions</em> that test costs, timeframes, or exceptions &mdash; never quick yes/no queries.</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:22%;">Question Level</th><th style="width:42%;">Example Question</th><th style="width:36%;">Assessor Verdict</th></tr></thead>
          <tbody>
            <tr><td><strong>Closed (Weak)</strong></td><td>"Did store complaints drop?"</td><td><strong>Fail at L2:</strong> Speaker already gave 25%; invites a 1-word "Yes".</td></tr>
            <tr><td><strong>Basic Open (L1)</strong></td><td>"What happens with no receipt?"</td><td><strong>Passes L1 / Weak L2:</strong> Clear, yet too brief without speaker context.</td></tr>
            <tr><td><strong>Detailed Probing (L2.4)</strong></td><td>"You mentioned vouchers instead of cash; how do you follow consumer rights if a &pound;200 faulty kettle has no paper receipt?"</td><td><strong>Strong L2.4 Pass:</strong> Quotes speaker (L2.1), probes a real rule gap, seeks detail.</td></tr>
          </tbody>
        </table>
        """
        + K.box_html(
            "<p style='margin:0;'><strong>[1. Quote What You Heard (L2.1)] + [2. Spot a Real Exception or Cost] + [3. Ask an Open How/Why/What Question]</strong><br>"
            "<em>Example:</em> \"You said remote staff save &pound;2,800 on rail fares &mdash; however, how would your plan support new apprentices who need in-person mentoring?\"</p>",
            title="The 3-Part L2.4 Question Formula",
        )
        + K.box_html(
            "<p style='margin:0;'><strong>Speaker Claim:</strong> <em>\"Switching our delivery vans to electric models will cut annual fuel costs by &pound;14,500.\"</em><br>"
            "1. Upgrade \"Are electric vans expensive?\" into a detailed L2.4 question about payback time.<br>"
            "2. Write a second L2.4 question about cold winter driving range or depot charging delays.</p>",
            title="Practice Drill (L2.4): Upgrade Both Questions",
        )
        + K.fill_lines("Your Two Detailed L2.4 Questions (1 and 2)", gap_mm=8.5, min_mm=56)
    )

    p_l2_t2 = add_p(
        "Level 2", "L2 Task 2: 15-Min Discussion Architecture", "Level 2 &bull; Task 2 Blueprint",
        K.page_title("Level 2 Task 2 &bull; 15-Minute Group Discussion Plan", kicker="Outcomes L2.5&ndash;L2.10", badge="L2.D")
        + "<p class='slc-lead'><span class='slc-badge'>L2.5</span> <span class='slc-badge'>L2.6</span> <span class='slc-badge'>L2.7</span> <span class='slc-badge'>L2.8</span> <span class='slc-badge'>L2.9</span> <span class='slc-badge'>L2.10</span> Work together for 15 minutes in groups of 3&ndash;5 learners using your advance research notes to weigh sides and reach a practical conclusion.</p>"
        + svg_discussion_flow()
        + """
        <div class="slc-grid-3">
          <div class="slc-card blue"><strong>Phase 1: Open (0&ndash;3m)</strong><br>State the question clearly and share one researched fact (<code>L2.5</code>, <code>L2.6</code>).</div>
          <div class="slc-card green"><strong>Phase 2: Test (3&ndash;12m)</strong><br>Weigh costs vs benefits, ask peers (<code>L2.4</code>), and redirect tangents (<code>L2.10</code>).</div>
          <div class="slc-card purple"><strong>Phase 3: Agree (12&ndash;15m)</strong><br>Offer fair compromises and sum up the group view (<code>L2.8</code>).</div>
        </div>
        <div class="slc-h3">Exactly How to Pass L2.8 &amp; L2.10</div>
        <table class="slc-table">
          <thead><tr><th style="width:24%;">Criterion</th><th style="width:36%;">What Fails</th><th style="width:40%;">What Guarantees the Tick</th></tr></thead>
          <tbody>
            <tr><td><strong>L2.8 Moving Forward</strong></td><td>Repeating a point already made, or staying stuck on yes vs no.</td><td><em>"To balance Thomas's wellbeing stats with Amara's childcare point, could we offer core hours from 10 am to 3 pm?"</em></td></tr>
            <tr><td><strong>L2.10 Polite Redirect</strong></td><td>Snapping abruptly (<em>"Stop, off topic!"</em>) or letting someone ramble 4 minutes.</td><td><em>"Sorry to come in briefly, Leo &mdash; that's a vivid story, though with four minutes left let's check shift cover."</em></td></tr>
          </tbody>
        </table>
        """
        + K.golden_rule("Aim to speak 4 to 6 balanced times across 15 minutes (30&ndash;60 seconds each), plus brief supportive replies and probing questions.", title="The 4-to-6 Contribution Rhythm")
    )

    p_l2_trans = add_p(
        "Level 2", "L2 Task 2 Worked Transcript (4-Day Week)", "Level 2 &bull; Annotated Transcript",
        K.page_title("Level 2 Task 2 &bull; Annotated Discussion Transcript", kicker="Worked Group Model", badge="L2.T")
        + "<p class='slc-lead'>Topic: <strong>\"Should Companies Move to a 4-Day Working Week?\"</strong> Watch how <strong>Thomas</strong>, <strong>Amara</strong>, and <strong>Constantin</strong> earn every tick from <code>L2.5</code> to <code>L2.10</code>.</p>"
        + """
        <div class="slc-turn"><strong>Thomas (Opening with Trial Data &mdash; L2.5, L2.6):</strong><br>"To open, UK 4-day week trial results across 61 companies showed sick days fell 65%, revenue rose 1.4%, and 92% kept the policy. Under the 100:80:100 rule &mdash; full pay for 80% hours and 100% output &mdash; teams stay sharper."</div>
        <div class="slc-turn"><strong>Amara (Counter-Point &amp; Audience Fit &mdash; L2.2, L2.6, L2.9):</strong><br>"Those office trial figures look promising, Thomas, yet we must consider frontline retail and care teams. Compressing 40 hours into four 10-hour days from 8 am to 6 pm clashes badly with school pick-up times."</div>
        <div class="slc-turn"><strong>Constantin (Building + Compromise &mdash; L2.8, L2.6):</strong><br>"Building on Amara's shift point, warehouse staff already walk 10 to 15 miles a day, so 10-hour shifts raise strain risks. Rather than a forced 4-day rule, could firms offer rotated rest days so desks stay open five days?"</div>
        <div class="slc-turn"><strong>Amara (Polite Redirect &amp; Moving On &mdash; L2.10, L2.8):</strong><br>"Sorry to step in briefly &mdash; we have covered office and warehouse roles thoroughly, so should we now agree how employers should test this fairly? I propose an optional three-month pilot with clear customer-cover checks."</div>
        <div class="slc-turn"><strong>Thomas (Closing Summary &mdash; L2.7, L2.8):</strong><br>"That brings our views together clearly. Overall, we agree the 4-day week cuts burnout, provided companies offer it as a flexible, sector-fit option rather than one rigid rule."</div>
        """
        + K.golden_rule("Notice how every speaker uses peers' names, brings a concrete fact, and actively helps the group move toward a balanced decision.", title="Why This Cohort Passed Cleanly")
    )

    p_l2_res = add_p(
        "Level 2", "L2 Pre-Discussion Research Notes (Model)", "Level 2 &bull; Research Notes",
        K.page_title("Level 2 &bull; Pre-Discussion Research Notes", kicker="Mandatory Task 2 Prep", badge="L2.N")
        + "<p class='slc-lead'><span class='slc-badge'>L2.6</span> Both <strong>Pearson Edexcel</strong> and <strong>Open Awards</strong> require Level 2 candidates to prepare brief bulleted research notes before Task 2. You take this sheet in as a prompt &mdash; never as a full script.</p>"
        + _photo("d06_payroll_email.jpg", "Checking reliable facts and workplace figures beforehand keeps your arguments persuasive.", 42)
        + """
        <div class="slc-h3">Worked Notes Sheet (3-Learner Cohort Example)</div>
        <table class="slc-table">
          <thead><tr><th style="width:24%;">Candidate &amp; Angle</th><th style="width:30%;">Source Noted</th><th style="width:46%;">Prepared Bullet Evidence</th></tr></thead>
          <tbody>
            <tr><td><strong>Constantin</strong><br>Warehouse &amp; Retail</td><td>Manual Handling &amp; Shift Fatigue Study</td><td>&bull; Staff walk 10&ndash;15 miles/day.<br>&bull; 10-hr shifts increase strain.<br>&bull; Compromise: rotated rest days.</td></tr>
            <tr><td><strong>Thomas</strong><br>Wellbeing &amp; Output</td><td>UK 4-Day Week Pilot (61 Firms)</td><td>&bull; 65% drop in sick leave.<br>&bull; 1.4% sales rise; 92% stayed.<br>&bull; 100:80:100 pay/output rule.</td></tr>
            <tr><td><strong>Amara</strong><br>Childcare &amp; Cover</td><td>Family &amp; Frontline Retail Brief</td><td>&bull; 8am&ndash;6pm misses 3:15pm school run.<br>&bull; Shops/clinics need Friday staff.<br>&bull; Compromise: voluntary choice.</td></tr>
          </tbody>
        </table>
        <div class="slc-grid-2">
          <div class="slc-card green"><strong>3 Signs of Strong Notes</strong><ul><li>2+ named facts, % figures, or real examples.</li><li>Both one reason FOR and one reason AGAINST.</li><li>One fair compromise ready for minute 10.</li></ul></div>
          <div class="slc-card red"><strong>Strict Limit:</strong> Short bullets only (under 150 words). Never print out whole web articles &mdash; see your blank sheet on page 36!</div>
        </div>
        """
    )

    p_l2_redir = add_p(
        "Level 2", "L2 Signposting, Tone &amp; Polite Redirects", "Level 2 &bull; Redirects (L2.7/9/10)",
        K.page_title("Level 2 &bull; Signposting, Register &amp; Polite Redirects", kicker="Outcomes L2.7, L2.9 &amp; L2.10", badge="L2.P")
        + "<p class='slc-lead'>Strong Level 2 speakers guide the conversation smoothly using formal linking expressions, respectful disagreement, and calm redirects.</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:27%;">Discussion Skill</th><th style="width:73%;">High-Scoring Level 2 Spoken Phrases</th></tr></thead>
          <tbody>
            <tr><td><strong>Building on a Peer (L2.2/8)</strong></td><td>"Building directly on Amara's point about childcare..." / "That links closely to Thomas's trial figure..."</td></tr>
            <tr><td><strong>Polite Disagreement (L2.7)</strong></td><td>"I see the strength of that view; however, operationally..." / "While I agree in principle, the numbers show..."</td></tr>
            <tr><td><strong>Polite Interjection (L2.10)</strong></td><td>"Excuse me for stepping in briefly &mdash; may I raise an important practical point before we move on?"</td></tr>
            <tr><td><strong>Steering Off-Topic Chat (L2.10)</strong></td><td>"That is a useful story, though to stay within our time, could we focus back on supermarket costs?"</td></tr>
            <tr><td><strong>Adapting Terms (L2.9)</strong></td><td>"In everyday words, 'ergonomic strain' simply means muscle injury from repeating heavy lifts."</td></tr>
          </tbody>
        </table>
        """
        + K.box_html(
            "<p style='margin:0;'><strong>Scenario:</strong> During a 15-minute talk on <em>'Cutting Plastic Waste in Local Supermarkets'</em>, a classmate spends two minutes describing their holiday in Spain. Write how you thank them politely, bring the group back to UK shops, and move forward (<code>L2.10</code> + <code>L2.8</code>).</p>",
            title="Practice Drill (L2.8 &amp; L2.10): Diplomatic Redirect",
        )
        + K.fill_lines("Your Spoken L2.10 / L2.8 Response", gap_mm=8.5, min_mm=72)
    )

    p_online = add_p(
        "Level 2", "Online Webcam &amp; Screen-Share Exam Rules", "Protocol &bull; Online Sittings",
        K.page_title("Online Webcam &amp; Screen-Share Exam Protocol", kicker="Teams / Zoom Assessment Rules", badge="CAM")
        + "<p class='slc-lead'>Many Pearson Edexcel and Open Awards sittings take place over Microsoft Teams or Zoom so recordings can be checked. Follow these camera and audio rules cleanly.</p>"
        + svg_webcam_framing()
        + """
        <div class="slc-grid-2">
          <div class="slc-card blue"><strong>Camera &amp; Room Setup</strong><ul><li>Put your webcam at <strong>eye level</strong> showing head, shoulders, and hands in bright front light.</li><li>Hold up blank desk space or cue cards if asked, to show zero hidden scripts.</li><li>Mute phones and close noisy browser tabs beforehand.</li></ul></div>
          <div class="slc-card green"><strong>Sharing Slides Safely</strong><ul><li>Test screen-sharing <strong>10 minutes before</strong> recording begins.</li><li>Keep slides visual (headings/charts only &mdash; max 15 words per slide).</li><li>Hold physical cue cards near the webcam so eyes stay forward.</li></ul></div>
        </div>
        """
        + K.tip_pair(
            "Keep your mic ready in 3-4 person groups, look toward the webcam while writing on your 2-column pad, and always name peers online ('To follow up on Priya's slide on energy costs...').",
            "Reading a hidden script or AI draft off a second screen behind your camera shows clear left-to-right eye scanning and leads to exam disqualification.",
            golden_title="Active Listening on Video (L2.1 / L2.10)",
            watch_title="Online Malpractice Warning",
        )
    )

    p_mock_a = add_p(
        "Level 2", "L2 Full Mock Scenario A: Hybrid Work &amp; Wellbeing", "Level 2 &bull; Mock Scenario A",
        K.page_title("Level 2 &bull; Full Mock Exam Scenario A", kicker="5m Talk + 4m Q&amp;A + 15m Discussion", badge="L2.MA")
        + "<p class='slc-lead'>Rehearse full Pearson Edexcel and Open Awards Level 2 timings with 2&ndash;3 study partners or Tutor Subi.</p>"
        + """
        <div class="slc-card teal">
          <strong>Task 1 Brief (5 Mins Talk + 4 Mins Q&amp;A): Staff Mental Health in Hybrid Teams</strong>
          <p style="margin:2px 0 0 0;">Present a 5-minute talk on: <strong>"How Employers Can Protect Wellbeing in Hybrid and Remote Teams."</strong> Cover: (1) Two real risks (isolation, late-night emails); (2) Two practical employer steps; and (3) Retention benefits. Lead your own Q&amp;A handover.</p>
        </div>
        <div class="slc-card green">
          <strong>Task 2 Brief (15-Min Discussion): "Right to Switch Off" Law</strong>
          <p style="margin:2px 0 3px 0;"><strong>Question:</strong> <em>Should UK law ban employers from messaging staff outside contracted shift hours?</em></p>
          <div class="slc-grid-3" style="margin:0;">
            <div style="background:#fff; padding:2mm; border:1px solid #bbf7d0; border-radius:4px; font-size:8.4pt;"><strong>Candidate A (HR):</strong> Argue strict switch-off rules cut burnout and sick leave.</div>
            <div style="background:#fff; padding:2mm; border:1px solid #bbf7d0; border-radius:4px; font-size:8.4pt;"><strong>Candidate B (Care/Logistics):</strong> Highlight emergency cover and flexible parent hours.</div>
            <div style="background:#fff; padding:2mm; border:1px solid #bbf7d0; border-radius:4px; font-size:8.4pt;"><strong>Candidate C (Ops):</strong> Suggest delayed-send emails and paid on-call cover.</div>
          </div>
        </div>
        """
        + K.fill_lines("Mock Scenario A &bull; My 3 Key Evidence Points &amp; Compromise Proposal", gap_mm=8.5, min_mm=88)
    )

    p_mock_b = add_p(
        "Level 2", "L2 Full Mock Scenario B: Digital Skills &amp; AI Ethics", "Level 2 &bull; Mock Scenario B",
        K.page_title("Level 2 &bull; Full Mock Exam Scenario B", kicker="5m Talk + 4m Q&amp;A + 15m Discussion", badge="L2.MB")
        + "<p class='slc-lead'>Second full Level 2 rehearsal set in a modern digital workplace and customer service context.</p>"
        + """
        <div class="slc-card teal">
          <strong>Task 1 Brief (5 Mins Talk + 4 Mins Q&amp;A): Digital Skills &amp; Workplace Safety</strong>
          <p style="margin:2px 0 0 0;">Present a 5-minute talk on: <strong>"Why Everyday Digital Literacy &amp; Scam Awareness Matter in Every Non-IT Job."</strong> Cover: (1) Real risks (phishing links, UK GDPR data leaks); (2) Core tools used in retail, care, and trades; and (3) Simple staff training steps.</p>
        </div>
        <div class="slc-card green">
          <strong>Task 2 Brief (15-Min Discussion): AI Chatbots vs Human Phone Teams</strong>
          <p style="margin:2px 0 2px 0;"><strong>Question:</strong> <em>Should banks and local councils replace phone helplines with 24/7 AI chatbots?</em></p>
          <ul>
            <li>Weigh speed and cost savings for simple queries (opening times, balance checks).</li>
            <li>Consider barriers for elderly, stressed, or vulnerable callers with urgent problems.</li>
            <li>Agree a fair mixed model (for example, a clear "speak to a person" button).</li>
          </ul>
        </div>
        """
        + K.golden_rule("Record your 15-minute mock on your phone or laptop and score yourself against the Printable Assessor Record Sheet in Part 5.", title="Assessor Self-Check Tip")
        + K.fill_lines("Mock Scenario B &bull; My Key Evidence Points &amp; Hybrid Service Proposal", gap_mm=8.5, min_mm=66)
    )

    # -------------------------------------------------------------------------
    # PART 5: Printable Cue Cards, Grids & Forms
    # -------------------------------------------------------------------------
    p_cue_ex = add_p(
        "Toolkit", "How to Build 5-Card Cue Cards (Worked Set)", "Toolkit &bull; 5-Card Cue Set",
        K.page_title("How to Build 5-Card Presentation Cue Cards", kicker="Outcomes L1.4 &amp; L2.5", badge="CUE")
        + "<p class='slc-lead'>Cue cards keep your talk on track without reading an essay. Follow the <strong>5-Card Rule</strong>: max 4&ndash;5 short bullets per card, 6&ndash;10 words each, bold figures highlighted in yellow.</p>"
        + svg_cue_card_loop()
        + """
        <div class="slc-grid-2">
          <div class="cue-card"><div class="cue-card-head"><span>CARD 1: HOOK &amp; PLAN</span><span>0:00&ndash;0:45</span></div><ul style="margin:0; padding-left:4.5mm; font-size:8.6pt; line-height:1.4;"><li>Welcome Subi, Thomas &amp; Amara.</li><li>Hook: Shop floor turns tense in 10s.</li><li>Topic: Handling difficult customers calmly.</li><li>3 Parts: Causes &rarr; 3 Rules &rarr; Branch Proof.</li></ul></div>
          <div class="cue-card"><div class="cue-card-head"><span>CARD 2: WHY UPSET + STAT</span><span>0:45&ndash;1:50</span></div><ul style="margin:0; padding-left:4.5mm; font-size:8.6pt; line-height:1.4;"><li>Triggers: Long queues, faulty goods.</li><li>Note: Shoppers rarely want a fight.</li><li><mark style="background:#fef08a;">STAT: 70%+ leave due to rude service.</mark></li></ul></div>
          <div class="cue-card"><div class="cue-card-head"><span>CARD 3: 3 GOLDEN RULES</span><span>1:50&ndash;3:30</span></div><ul style="margin:0; padding-left:4.5mm; font-size:8.6pt; line-height:1.4;"><li>Rule 1: Listen &mdash; zero interrupting.</li><li>Rule 2: Show empathy for frustration.</li><li>Rule 3: Offer swap, voucher, or refund fix.</li></ul></div>
          <div class="cue-card"><div class="cue-card-head"><span>CARD 4: IMPACT &amp; Q&amp;A</span><span>3:30&ndash;5:00</span></div><ul style="margin:0; padding-left:4.5mm; font-size:8.6pt; line-height:1.4;"><li><mark style="background:#fef08a;">PROOF: Complaints fell 25% in 6 months.</mark></li><li>Staff feel calmer at weekends.</li><li><strong>HANDOVER: Invite Qs myself (Tutor quiet).</strong></li></ul></div>
        </div>
        <div class="cue-card" style="margin-bottom:0;">
          <div class="cue-card-head"><span>CARD 5: EXPECTED Q&amp;A DEFENCE (L2.3)</span><span>4:00 Q&amp;A</span></div>
          <ul style="margin:0; padding-left:4.5mm; font-size:8.6pt; line-height:1.4;">
            <li><strong>If asked about verbal abuse:</strong> Zero tolerance; stay calm, warn politely, call duty manager on headset.</li>
            <li><strong>If asked about no-receipt items:</strong> No cash; use bank-statement proof for faulty swap or store credit.</li>
          </ul>
        </div>
        """
    )

    p_cue_13 = add_p(
        "Toolkit", "Printable Cue-Card Templates (Cards 1&ndash;3)", "Printable &bull; Cue Cards 1&ndash;3",
        K.page_title("Printable Cue-Card Templates (Cards 1&ndash;3)", kicker="Cut Along Dashed Lines", badge="PR1")
        + "<p class='slc-lead'>Print this sheet and cut around the dashed edges to build your numbered cue cards (short bullet prompts only &mdash; never full paragraphs!).</p>"
        + """
        <div style="display:flex; flex-direction:column; flex:1 1 auto; gap:2.5mm;">
          <div class="cue-card" style="flex:1 1 0; margin-bottom:0;"><div class="cue-card-head"><span>CARD 1: GREETING, HOOK &amp; 3-PART PLAN</span><span>0:00&ndash;0:45</span></div><div style="font-size:8.2pt; color:#64748b;">Prompts: Greet Subi &amp; peers by name &bull; Opening fact/question &bull; Preview 3 sections</div><div class="cue-lines-fill"></div></div>
          <div class="cue-card" style="flex:1 1 0; margin-bottom:0;"><div class="cue-card-head"><span>CARD 2: BACKGROUND &amp; KEY STATISTIC</span><span>0:45&ndash;2:15</span></div><div style="font-size:8.2pt; color:#64748b;">Prompts: Why topic matters &bull; Highlight 1&ndash;2 checked facts/numbers (L1.5 / L2.6)</div><div class="cue-lines-fill"></div></div>
          <div class="cue-card" style="flex:1 1 0; margin-bottom:0;"><div class="cue-card-head"><span>CARD 3: MAIN RULES, STEPS OR IDEAS</span><span>2:15&ndash;3:45</span></div><div style="font-size:8.2pt; color:#64748b;">Prompts: 2&ndash;3 clear steps &bull; Plain-English explanation of any tricky terms (L2.9)</div><div class="cue-lines-fill"></div></div>
        </div>
        """
    )

    p_cue_45 = add_p(
        "Toolkit", "Printable Cue-Card Templates (Cards 4&ndash;5)", "Printable &bull; Cue Cards 4&ndash;5",
        K.page_title("Printable Cue-Card Templates (Cards 4&ndash;5)", kicker="Close &amp; Q&amp;A Shield", badge="PR2")
        + "<p class='slc-lead'>Card 4 reminds you to invite peer questions yourself without waiting for the tutor. Card 5 prepares calm answers for follow-up challenges (<code>L2.3</code>).</p>"
        + """
        <div style="display:flex; flex-direction:column; flex:1 1 auto; gap:3mm;">
          <div class="cue-card" style="flex:1 1 0; margin-bottom:0;"><div class="cue-card-head"><span>CARD 4: RESULTS, SUMMARY &amp; Q&amp;A HANDOVER</span><span>3:45&ndash;5:00</span></div><div style="font-size:8.2pt; color:#64748b;">Prompts: Measurable result &bull; 1-sentence conclusion &bull; "Thank you &mdash; I welcome your questions."</div><div class="cue-lines-fill"></div></div>
          <div class="cue-card" style="flex:1 1 0; margin-bottom:0;"><div class="cue-card-head"><span>CARD 5: EXPECTED Q&amp;A REPLIES (L1.3 / L2.3)</span><span>4:00 Q&amp;A</span></div><div style="font-size:8.2pt; color:#64748b;">Prompts: Tough question 1 (Cost / Time) &bull; Tough question 2 (Safety / Exceptions)</div><div class="cue-lines-fill"></div></div>
        </div>
        """
        + K.golden_rule("Punch a small corner hole and clip Cards 1&ndash;5 together in order so they never slide out of place.", title="Exam-Day Card Tip")
    )

    p_grid_ex = add_p(
        "Toolkit", "2-Column Active Listening Grid (Worked)", "Toolkit &bull; Worked Grid",
        K.page_title("The 2-Column Active Listening Grid (Worked)", kicker="Outcomes L1.1, L2.1, L2.2 &amp; L2.4", badge="GRD")
        + "<p class='slc-lead'>Writing full paragraphs while someone presents makes you miss half their talk. Instead, split a sheet into a <strong>2-Column Active Listening Grid</strong> before starting.</p>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:22%;">Speaker &amp; Topic</th><th style="width:39%;">Column 1: Key Facts Heard (L2.1 / L2.2)</th><th style="width:39%;">Column 2: Planned Question / Link (L2.4 / L2.8)</th></tr></thead>
          <tbody>
            <tr><td><strong>Thomas (Task 1)</strong><br><em>Seasonal Temp Training</em></td><td>&bull; Peak Dec errors cost &pound;4,200.<br>&bull; Suggests 2-hr shadowing shift.<br>&bull; Buddy system cuts errors 40%.</td><td><strong>L2.4 Question:</strong> <em>"How do senior staff cover their own till queues during a 2-hour shadowing shift on a busy Saturday?"</em></td></tr>
            <tr><td><strong>Amara (Task 1)</strong><br><em>Cutting Paper Waste</em></td><td>&bull; Uses 18,000 sheets per quarter.<br>&bull; Wants double-sided default + cloud.<br>&bull; Saves &pound;950/year.</td><td><strong>L2.4 Question:</strong> <em>"Which customer agreements still legally need wet ink signatures, and how will they be filed safely?"</em></td></tr>
            <tr><td><strong>Task 2 Group</strong><br><em>4-Day Working Week</em></td><td>&bull; Thomas: 65% drop in sick days.<br>&bull; Amara: 8am&ndash;6pm hurts school runs.<br>&bull; Friday cover worry.</td><td><strong>L2.8 Compromise Link:</strong> <em>"Building on Amara's childcare point, suggest rotated rest days instead of closing Fridays."</em></td></tr>
          </tbody>
        </table>
        """
        + K.golden_rule("Glancing down at Column 2 helps you naturally use a peer's name, repeat their exact figure (L2.1), and ask a crisp probing question (L2.4) the second Q&amp;A opens!", title="Why Assessors Love the 2-Column Grid")
        + K.fill_lines("Try It Yourself: Extra Questions I Could Ask Thomas or Amara", gap_mm=8.5, min_mm=42)
    )

    p_grid_blank = add_p(
        "Toolkit", "Printable Blank 2-Column Listening Grid", "Printable &bull; Listening Grid",
        K.page_title("Printable Blank 2-Column Active Listening Grid", kicker="Use During Task 1 &amp; Task 2", badge="PR3")
        + "<p class='slc-lead'>Bring a printed copy of this sheet (or draw two columns on blank notepad paper) to track speakers' claims and plan your questions.</p>"
        + "<div class='slc-memo'><strong>Peers' Names (Left to Right):</strong> &nbsp; 1. __________________ &nbsp; 2. __________________ &nbsp; 3. __________________ &nbsp; 4. __________________</div>"
        + """
        <table class="slc-table" style="flex:1 1 auto; height:195mm;">
          <thead><tr><th style="width:21%;">Speaker / Task</th><th style="width:41%;">Column 1: Key Facts &amp; Reasons Heard</th><th style="width:38%;">Column 2: Follow-Up Question / Link</th></tr></thead>
          <tbody>
            <tr><td><strong>Speaker 1:</strong><br><span style="color:#64748b;">Topic:</span></td><td>&nbsp;</td><td>&nbsp;</td></tr>
            <tr><td><strong>Speaker 2:</strong><br><span style="color:#64748b;">Topic:</span></td><td>&nbsp;</td><td>&nbsp;</td></tr>
            <tr><td><strong>Speaker 3:</strong><br><span style="color:#64748b;">Topic:</span></td><td>&nbsp;</td><td>&nbsp;</td></tr>
            <tr><td><strong>Task 2 Group:</strong><br><span style="color:#64748b;">Agreed Plan:</span></td><td>&nbsp;</td><td>&nbsp;</td></tr>
          </tbody>
        </table>
        """
    )

    p_res_blank = add_p(
        "Toolkit", "Printable Pre-Discussion Research Sheet", "Printable &bull; Research Sheet",
        K.page_title("Printable Pre-Discussion Research Sheet", kicker="Submit Before Task 2", badge="PR4")
        + "<p class='slc-lead'>Fill in short bullet points before your Level 2 (or Level 1) group discussion and hand this sheet to your assessor as preparation proof.</p>"
        + """
        <div class="slc-memo">
          <div class="slc-grid-2" style="margin:0; gap:1.5mm;">
            <div><strong>Candidate Name:</strong> ___________________________</div>
            <div><strong>Level:</strong> &nbsp; <span class="chk"></span> L1 &nbsp;&nbsp; <span class="chk"></span> L2</div>
            <div><strong>Discussion Topic:</strong> __________________________</div>
            <div><strong>Date:</strong> ___________________________________</div>
          </div>
        </div>
        """
        + K.fill_lines("1. Sources Checked (Articles, Workplace Policies, Reports)", gap_mm=8.0, min_mm=34)
        + K.fill_lines("2. Three Key Supporting Facts, Percentages or Examples (L1.5 / L2.6)", gap_mm=8.0, min_mm=48)
        + K.fill_lines("3. Counter-Argument &amp; Drawbacks to Weigh Fairly", gap_mm=8.0, min_mm=38)
        + K.fill_lines("4. Practical Compromise / Recommendation to Move Forward (L2.8)", gap_mm=8.0, min_mm=34)
    )

    p_assessor_blank = add_p(
        "Toolkit", "Printable Mock Assessor Sheet (E3, L1 &amp; L2)", "Printable &bull; Assessor Sheet",
        K.page_title("Printable Mock Assessor Record Sheet (E3, L1 &amp; L2)", kicker="Peer or Tutor Check", badge="PR5")
        + "<p class='slc-lead'>Tutors or study partners can use this sheet during practice runs to record spoken evidence across Entry 3, Level 1, and Level 2.</p>"
        + "<div class='slc-memo'><strong>Candidate:</strong> ____________________ &nbsp; <strong>Observer:</strong> ______________ &nbsp; <strong>Level:</strong> <span class='chk'></span> E3 &nbsp; <span class='chk'></span> L1 &nbsp; <span class='chk'></span> L2 &nbsp; <strong>Date:</strong> ________</div>"
        + """
        <table class="slc-table">
          <thead><tr><th style="width:20%;">E3 / L1 / L2 Code</th><th style="width:30%;">Skill Observed</th><th style="width:12%;">Result</th><th style="width:38%;">Exact Spoken Quotes / Evidence Notes</th></tr></thead>
          <tbody>
            <tr><td><strong>E3.1 / L1.1 / L2.1</strong></td><td>Picks out key facts from talks</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.5 / L1.6 / L2.2</strong></td><td>Follows main line of discussion</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.4 / L1.3 / L2.3</strong></td><td>Answers questions clearly</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.2 / L1.2 / L2.4</strong></td><td>Asks clear / probing questions</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.3 / L1.4 / L2.5</strong></td><td>Communicates clearly &amp; expands</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.6 / L1.5 / L2.6</strong></td><td>Supports views with evidence</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.3 / L1.7 / L2.7</strong></td><td>Polite register &amp; accurate tone</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.6 / L1.6 / L2.8</strong></td><td>Moves discussion forward</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.2 / L1.7 / L2.9</strong></td><td>Adapts to audience &amp; medium</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
            <tr><td><strong>E3.7 / L1.8 / L2.10</strong></td><td>Polite turn-taking &amp; redirects</td><td><span class="chk"></span> P &nbsp;<span class="chk"></span> R</td><td style="height:10mm;"></td></tr>
          </tbody>
        </table>
        """
        + "<div style='font-size:9pt; color:#334155; margin-top:2mm;'><strong>Mock Decision:</strong> <span class='chk'></span> Ready for Official Assessment &nbsp;&nbsp; <span class='chk'></span> Rehearse circled outcomes first</div>"
    )

    p_reflect = add_p(
        "Toolkit", "Peer Observation &amp; Reflection Sheet", "Printable &bull; Reflection Form",
        K.page_title("Peer Observation &amp; Post-Mock Reflection Form", kicker="Spot Quick Wins", badge="PR6")
        + "<p class='slc-lead'>Complete this check straight after listening back to your rehearsal or hearing tutor feedback. Fixing one small habit (pace, naming peers, or leading Q&amp;A) turns close sittings into solid passes.</p>"
        + K.two_col(
            K.fill_lines("1. Timing, Volume &amp; Cue Cards (Task 1 Time / Script Check)", gap_mm=8.5, min_mm=78),
            K.fill_lines("2. Facts Cited, Peer Names Used &amp; Best Question Asked", gap_mm=8.5, min_mm=78),
            fill=True, gap_mm=4,
        )
        + K.fill_lines("3. Two Things That Went Well + One Target for Official Exam Day", gap_mm=8.5, min_mm=96)
    )

    # -------------------------------------------------------------------------
    # PART 6: Phrase Banks, Solutions & Glossary
    # -------------------------------------------------------------------------
    p_stems = add_p(
        "Reference", "High-Scoring Spoken Phrase Bank (18 Stems)", "Reference &bull; Phrase Bank",
        K.page_title("High-Scoring Spoken Phrase Bank (18 Stems)", kicker="Memory Prompts", badge="PHR")
        + "<p class='slc-lead'>Practise two favourites from each group so you sound clear, calm, and structured throughout both Task 1 and Task 2.</p>"
        + """
        <div class="slc-grid-2">
          <div class="slc-card blue">
            <strong>Presenting &amp; Signposting (Task 1)</strong>
            <ol style="font-size:8.8pt; line-height:1.45;">
              <li>"Today I will examine three key parts of..."</li>
              <li>"To put this in context, recent figures show..."</li>
              <li>"Turning now to my second recommendation..."</li>
              <li>"In plain words, what this rule means is..."</li>
              <li>"To sum up my main recommendations..."</li>
              <li>"Thank you for listening; I welcome your questions."</li>
            </ol>
          </div>
          <div class="slc-card green">
            <strong>Questioning &amp; Defending (Q&amp;A / L2.4)</strong>
            <ol start="7" style="font-size:8.8pt; line-height:1.45;">
              <li>"You mentioned [fact]; could you clarify how...?"</li>
              <li>"What backup plan applies if...?"</li>
              <li>"How would that affect part-time or night staff?"</li>
              <li>"Could you explain the yearly cost of...?"</li>
              <li>"Thank you for raising that; in practice..."</li>
              <li>"Does that fully answer your question?"</li>
            </ol>
          </div>
        </div>
        <div class="slc-card amber">
          <strong>Group Discussion, Compromise &amp; Polite Redirects (Task 2 &bull; L2.8 &amp; L2.10)</strong>
          <ol start="13" style="font-size:9pt; line-height:1.48;">
            <li>"Building directly on [Name]'s point about..." (Shows active listening)</li>
            <li>"I see why you suggest that; however, the evidence on [topic] shows..." (Polite contrast)</li>
            <li>"Could I step in briefly to hear [Name]'s view?" (Fair turn-taking)</li>
            <li>"Sorry to step in, [Name] &mdash; that's useful context, though should we return to...?" (Polite redirect)</li>
            <li>"To bring both ideas together, perhaps we could compromise by..." (Moves discussion forward)</li>
            <li>"So, summarising what our group has agreed..." (Strong ending)</li>
          </ol>
        </div>
        """
        + K.fill_lines("My 3 Favourite Stems to Rehearse Out Loud", gap_mm=8.5, min_mm=44)
    )

    p_sols = add_p(
        "Reference", "Worked Answers for All Practice Drills", "Reference &bull; Drill Answers",
        K.page_title("Worked Answers for All Practice Drills", kicker="Compare Your Replies", badge="ANS")
        + "<p class='slc-lead'>Check your spoken and written drill attempts against these Tutor Subi model responses.</p>"
        + f"""
        <div class="slc-card blue">
          <strong>Page {p_e3_drill} &bull; Entry 3 Question Builder Drill (E3.1 &amp; E3.2)</strong>
          <p style="margin:2px 0 0 0;"><strong>Part A (E3.1):</strong> 1. Saturday 14 November, 10:00 am&ndash;2:00 pm. | 2. Arrive by 09:15 for tables &amp; welcome packs. | 3. Room 3.<br>
          <strong>Part B (E3.2):</strong> Q1: <em>"Excuse me, is there free parking for volunteers on Saturday?"</em> | Q2: <em>"Should helpers wear smart clothes or a college badge?"</em></p>
        </div>
        <div class="slc-card green">
          <strong>Page {p_e3_phrases} &bull; Entry 3 Polite Upgrades (E3.4 &amp; E3.7)</strong>
          <p style="margin:2px 0 0 0;">1. <em>"Excuse me, may I add a point? I think people still visit the park in winter if paths are well lit."</em><br>
          2. <em>"Training helps because it teaches new staff safe lifting and builds confidence."</em></p>
        </div>
        <div class="slc-card amber">
          <strong>Pages {p_l1_plan} &amp; {p_l1_reg} &bull; Level 1 Q&amp;A &amp; Register Upgrades</strong>
          <p style="margin:2px 0 0 0;"><strong>p. {p_l1_plan} Qs:</strong> 1. <em>"How long did it take you to feel confident on the till software?"</em> | 2. <em>"How do you fit Saturday shifts around college work?"</em><br>
          <strong>p. {p_l1_reg} Upgrades:</strong> 1. <em>"In my view, banning all cars could hurt older shoppers unless buses improve first."</em> | 2. <em>"Could you tell me the monthly gym fee?"</em> | 3. <em>"Sorry to step in &mdash; could we come back to our budget list?"</em></p>
        </div>
        <div class="slc-card purple">
          <strong>Pages {p_l2_q} &amp; {p_l2_redir} &bull; Level 2 Probing Questions &amp; Redirects</strong>
          <p style="margin:2px 0 0 0;"><strong>p. {p_l2_q} Qs:</strong> 1. <em>"You noted &pound;14,500 fuel savings; how many years before those savings pay back electric van leasing costs?"</em> | 2. <em>"How does cold winter weather reduce battery range, and can depot chargers cope overnight?"</em><br>
          <strong>p. {p_l2_redir} Redirect:</strong> <em>"Thank you, Sam &mdash; that sounds like a great trip, though with five minutes left, let's bring the focus back to cutting UK shop plastic."</em></p>
        </div>
        """
    )

    p_check = add_p(
        "Reference", "10-Point Exam Day Checklist &amp; Troubleshooting", "Reference &bull; Exam Checklist",
        K.page_title("10-Point Exam Day Checklist &amp; Troubleshooting", kicker="Before You Begin", badge="10P")
        + "<p class='slc-lead'>Run through all ten quick checks before stepping into your assessment room or joining your Teams/Zoom call.</p>"
        + """
        <div class="slc-grid-2">
          <div class="slc-card blue">
            <strong>Items 1&ndash;5 &bull; Kit &amp; Paperwork</strong>
            <ul class="slc-checklist">
              <li><span class="chk"></span> 1. Cue cards 1&ndash;5 numbered (short bullets only).</li>
              <li><span class="chk"></span> 2. Research sheet handed in (L2 Task 2).</li>
              <li><span class="chk"></span> 3. Blank 2-column listening pad &amp; pen ready.</li>
              <li><span class="chk"></span> 4. Classmates' names jotted left-to-right.</li>
              <li><span class="chk"></span> 5. Watch or silent timer ready to pace 5 mins.</li>
            </ul>
          </div>
          <div class="slc-card green">
            <strong>Items 6&ndash;10 &bull; Tech &amp; Delivery</strong>
            <ul class="slc-checklist">
              <li><span class="chk"></span> 6. Webcam eye-level &amp; mic tested (if online).</li>
              <li><span class="chk"></span> 7. Front lighting clear; phone on silent.</li>
              <li><span class="chk"></span> 8. Slides short (under 15 words per slide).</li>
              <li><span class="chk"></span> 9. Ready to invite Q&amp;A yourself at 5:00.</li>
              <li><span class="chk"></span> 10. 2 probing questions &amp; 1 compromise planned.</li>
            </ul>
          </div>
        </div>
        <div class="slc-card red">
          <strong>Quick Fixes Under Exam Pressure</strong>
          <ul>
            <li><strong>Mind goes blank?</strong> Pause for 2 calm seconds, smile, glance at your yellow highlighted cue card.</li>
            <li><strong>Tough Q&amp;A curveball?</strong> Be honest and practical: <em>"I don't have that exact figure to hand, though our policy aim is..."</em></li>
            <li><strong>Peer talks too long?</strong> Wait for a breath pause and use a polite <code>L2.10</code> bridge back to the task.</li>
          </ul>
        </div>
        """
        + K.golden_rule("Speak clearly, never read a word-for-word script, back views with real facts, track talks in 2 columns, ask probing questions by name, and guide the group to agreement!", title="Subi's 6-Part Pass Formula")
    )

    p_gloss = add_p(
        "Reference", "SLC Glossary (A&ndash;Z) &amp; Subject Index", "Reference &bull; Glossary &amp; Index",
        K.page_title("SLC Glossary (A&ndash;Z) &amp; Quick Subject Index", kicker="Look Up Terms &amp; Pages", badge="IDX")
        + f"""
        <div class="slc-grid-2">
          <div>
            <div class="slc-h3">Plain English Glossary</div>
            <div style="font-size:8.6pt; line-height:1.4;">
              <p style="margin:0 0 2mm 0;"><strong>Active Listening:</strong> Focusing fully on a speaker and jotting key facts so you can reply accurately.</p>
              <p style="margin:0 0 2mm 0;"><strong>Assessor Record Sheet:</strong> Exam board form logging timed spoken quotes against each outcome.</p>
              <p style="margin:0 0 2mm 0;"><strong>Consensus:</strong> A shared agreement or fair compromise reached by the whole group.</p>
              <p style="margin:0 0 2mm 0;"><strong>Cue Cards:</strong> Small hand-held prompt cards using short bullet points (never full paragraphs).</p>
              <p style="margin:0 0 2mm 0;"><strong>Interjection:</strong> Joining a chat politely during a pause (<code>E3.7</code>, <code>L1.8</code>, <code>L2.10</code>).</p>
              <p style="margin:0 0 2mm 0;"><strong>IQA / EQA:</strong> Centre checks (Internal Quality Assurance) and exam board checks (External Quality Assurance) of marked recordings.</p>
              <p style="margin:0 0 2mm 0;"><strong>Line of Argument:</strong> The logical chain of reasons and proof a speaker builds (<code>L2.2</code>).</p>
              <p style="margin:0 0 2mm 0;"><strong>Probing Question:</strong> A detailed open question checking costs, rules, or exceptions (<code>L2.4</code>).</p>
              <p style="margin:0 0 2mm 0;"><strong>Redirect:</strong> Steering wandering group chat politely back onto the task (<code>L2.10</code>).</p>
              <p style="margin:0;"><strong>Register:</strong> Choosing formal or everyday wording to match your listeners (<code>L1.7</code>, <code>L2.7</code>).</p>
            </div>
          </div>
          <div>
            <div class="slc-h3">Quick Subject Index</div>
            <table class="slc-table">
              <thead><tr><th>Topic / Sheet</th><th style="width:26%;">Page(s)</th></tr></thead>
              <tbody>
                <tr><td>Assessor Record Sheet (Worked &amp; Blank)</td><td>{p_record_decon}&ndash;{p_record_ex}, {p_assessor_blank}</td></tr>
                <tr><td>Cue-Card Guide &amp; Blank Cards 1&ndash;5</td><td>{p_cue_ex}&ndash;{p_cue_45}</td></tr>
                <tr><td>DfE Criteria (E3.1&ndash;L1.8)</td><td>{p_e3l1_std}</td></tr>
                <tr><td>DfE Criteria (L2.1&ndash;L2.10)</td><td>{p_l2_std}</td></tr>
                <tr><td>Entry 3 Walkthroughs &amp; Mini Mocks</td><td>{p_e3_listen}&ndash;{p_e3_mock2}</td></tr>
                <tr><td>Level 1 Walkthroughs &amp; Practice Pack</td><td>{p_l1_t1}&ndash;{p_l1_audit}</td></tr>
                <tr><td>Level 2 Task 1 Presentation &amp; Q&amp;A</td><td>{p_l2_t1}&ndash;{p_l2_q}</td></tr>
                <tr><td>Level 2 Task 2 Discussion &amp; Transcript</td><td>{p_l2_t2}&ndash;{p_l2_redir}</td></tr>
                <tr><td>Multi-Board Rules (Edexcel &amp; Open Awards)</td><td>{p_matrix}</td></tr>
                <tr><td>Online Webcam &amp; Screen-Share Protocol</td><td>{p_online}</td></tr>
                <tr><td>Pre-Discussion Research Sheet</td><td>{p_l2_res}, {p_res_blank}</td></tr>
                <tr><td>Spoken Phrase Bank (18 Stems)</td><td>{p_stems}</td></tr>
                <tr><td>2-Column Active Listening Grid</td><td>{p_grid_ex}&ndash;{p_grid_blank}</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        """
    )

    p_pledge = add_p(
        "Reference", "Candidate Exam-Day Pledge &amp; Sign-Off", "Readiness &bull; Exam Pledge",
        K.page_title("Candidate Exam-Day Pledge &amp; Tutor Sign-Off", kicker="Final Check Before Sitting", badge="END")
        + "<p class='slc-lead'>Read your five commitments carefully with Tutor Subi or your assessor before your Speaking, Listening &amp; Communicating assessment.</p>"
        + K.box_html(
            "<ol style='margin:0; padding-left:5mm; font-size:9.8pt; line-height:1.52;'>"
            "<li><strong>Bullet Prompts Only:</strong> I will speak naturally from numbered cue cards and never read a script word-for-word.</li>"
            "<li><strong>Independent Q&amp;A Handover:</strong> When my talk ends, I will thank listeners and invite questions myself without waiting for tutor prompts.</li>"
            "<li><strong>2-Column Listening Notes:</strong> I will track peers' key figures and ask specific follow-up questions using their names.</li>"
            "<li><strong>Evidence-Backed Views:</strong> I will back opinions with real stats, rules, or workplace examples and hand in my Task 2 notes beforehand.</li>"
            "<li><strong>Calm Group Leadership:</strong> I will listen patiently, join in politely, offer compromises, and help keep discussion focused.</li>"
            "</ol>",
            title="My 5 SLC Exam Commitments",
        )
        + K.fill_lines("My Target Level, Exam Date &amp; Personal Reminders", gap_mm=8.5, min_mm=78)
        + """
        <div class="slc-memo" style="margin-top:auto;">
          <div class="slc-grid-2" style="margin:0; gap:4mm; font-size:9.5pt;">
            <div><strong>Candidate Signature:</strong> __________________________</div>
            <div><strong>Lead Tutor / Assessor:</strong> Subi &nbsp; ________________</div>
          </div>
        </div>
        """
    )

    # Build 2-column TOC sections dynamically from recorded page numbers
    grouped: dict[str, list[tuple[str, str, str]]] = {}
    for idx, (part, toc_label, _, _) in enumerate(content_pages, start=3):
        grouped.setdefault(part, []).append((f"p.{idx}", toc_label, str(idx)))

    left_secs = [(p, grouped[p]) for p in ("Foundations", "Entry 3", "Level 1") if p in grouped]
    right_secs = [(p, grouped[p]) for p in ("Level 2", "Toolkit", "Reference") if p in grouped]

    toc_page = K.standard_toc_page(
        "Functional Skills English: Speaking, Listening &amp; Communicating",
        "Entry 3 &bull; Level 1 &bull; Level 2",
        "Complete Multi-Board Exam Manual, Annotated Spoken Models &amp; Printable Toolkit",
        left_secs,
        BOOK,
        page_no=2,
        cols=2,
        right_sections=right_secs,
        footer_note="Lead Tutor: Subi &bull; Pearson Edexcel &amp; Open Awards Aligned",
    )

    pages: list[str] = [K.front_cover(front_cov), toc_page]
    for idx, (_, _, hdr_sub, body_html) in enumerate(content_pages, start=3):
        pages.append(K.page(body_html, header=(HDR_BOOK, hdr_sub), footer=BOOK, page_no=idx))

    # Enforce duplex even total page count (including back cover)
    if (len(pages) + 1) % 2 != 0:
        next_no = 3 + len(content_pages)
        pages.append(
            K.page(
                K.page_title("Personal Rehearsal Notes &amp; Cue Drafts", kicker="Extra Preparation Space", badge="NT")
                + K.fill_lines("Practice Talk Outlines, Peer Questions &amp; Tutor Feedback", gap_mm=8.5, min_mm=210),
                header=(HDR_BOOK, "Rehearsal Notes"),
                footer=BOOK,
                page_no=next_no,
            )
        )

    pages.append(K.back_cover(back_cov))

    out_pdf = DOWNLOADS / "MasterFunctionalSkills_English_SLC_Mastery_Guide.pdf"
    res = K.render_pdf(
        pages,
        out_pdf,
        theme=cover_theme,
        entry3=False,
        title="Master Functional Skills - English SLC Mastery Guide",
        extra_css=EXTRA_CSS,
    )
    print(f"Rendered: {res['pdf']} ({len(pages)} pages) | Overflows: {res.get('overflow', [])}")
    return Path(res["pdf"])


if __name__ == "__main__":
    build_slc_book()
