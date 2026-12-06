#!/usr/bin/env python3
"""
build_sample_book_publications.py
Compiles comprehensive multi-page sample booklets (PDF) for:
- Maths Level 2 Core Study Guide
- Maths Level 1 Core Study Guide
- Essential Digital Skills (EDSQ) Practical Study Handbook
- BKSB / OneAdvanced Diagnostic Remediation Workbook
Using direct Chromium headless printing.
"""

import os
import subprocess

PROJECT_DIR = "/home/subi/Nextcloud/Projects/masterfunctionalskills.co.uk"
DOWNLOADS_DIR = os.path.join(PROJECT_DIR, "assets", "downloads")
BOOKS_IMG_DIR = os.path.join(PROJECT_DIR, "assets", "img", "books")
SCRATCH_DIR = os.path.join(PROJECT_DIR, "scratch", "book_samples")
os.makedirs(DOWNLOADS_DIR, exist_ok=True)
os.makedirs(SCRATCH_DIR, exist_ok=True)

SAMPLE_CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800;900&family=Open+Sans:ital,wght@0,400;0,600;0,700;1,400&family=Oswald:wght@600;700&display=swap');
  @page {
    size: A4 portrait;
    margin: 0;
  }
  * {
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  body {
    margin: 0;
    padding: 0;
    font-family: 'Open Sans', Arial, sans-serif;
    color: #1e293b;
    background: #ffffff;
    font-size: 9.5pt;
    line-height: 1.5;
  }
  .page {
    width: 210mm;
    height: 297mm;
    page-break-after: always;
    break-after: page;
    position: relative;
    padding: 16mm 20mm 16mm 20mm;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }
  .cover-full-page {
    padding: 0 !important;
  }
  .cover-full-img {
    width: 210mm;
    height: 297mm;
    display: block;
    object-fit: cover;
  }
  .page-header {
    border-bottom: 2px solid var(--theme-color, #002855);
    padding-bottom: 8px;
    margin-bottom: 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .page-header-title {
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 8.5pt;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: var(--theme-color, #002855);
  }
  .page-header-strand {
    font-size: 8pt;
    font-weight: 700;
    color: #64748b;
  }
  .page-footer {
    position: absolute;
    bottom: 10mm;
    left: 20mm;
    right: 20mm;
    border-top: 1px solid #e2e8f0;
    padding-top: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 7.8pt;
    color: #64748b;
  }
  .page-num {
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    color: var(--theme-color, #002855);
  }
  h2 {
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    color: var(--theme-color, #002855);
    font-size: 15pt;
    margin: 0 0 10px 0;
  }
  h3 {
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
    color: #0f172a;
    font-size: 11pt;
    margin: 14px 0 6px 0;
  }
  .box-info {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 4px solid var(--theme-color, #002855);
    padding: 12px 14px;
    border-radius: 6px;
    margin: 12px 0;
  }
  .box-trap {
    background: #fef2f2;
    border: 1px solid #fecaca;
    border-left: 4px solid #ef4444;
    padding: 12px 14px;
    border-radius: 6px;
    margin: 12px 0;
    color: #991b1b;
  }
  .box-model {
    background: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-left: 4px solid #10b981;
    padding: 12px 14px;
    border-radius: 6px;
    margin: 12px 0;
  }
  .math-step {
    display: flex;
    justify-content: space-between;
    padding: 4px 0;
    border-bottom: 1px dashed #e2e8f0;
    font-size: 9.2pt;
  }
  .math-step strong {
    color: var(--theme-color, #002855);
  }
  .mark-badge {
    background: #002855;
    color: #ffffff;
    padding: 2px 7px;
    border-radius: 4px;
    font-family: 'Montserrat', sans-serif;
    font-weight: 800;
    font-size: 7.5pt;
  }
  table.content-table {
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0;
    font-size: 8.8pt;
  }
  table.content-table th, table.content-table td {
    padding: 8px 10px;
    border: 1px solid #e2e8f0;
    text-align: left;
  }
  table.content-table th {
    background: var(--theme-color, #002855);
    color: #ffffff;
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
  }
  table.content-table tr:nth-child(even) {
    background: #f8fafc;
  }
</style>
"""

def generate_maths_l2_sample():
    """Extract a 10-page sample from the freshly-built Core Guide PDF.

    Pages: front cover, contents, spec tracker, Topic 1 (Learn + Worked
    Model + Practice), a Strand Checkpoint, a Mock, the Solutions section,
    and the back cover. Run build_maths_suite_a4.py first so the sample
    always reflects the current book.
    """
    book_pdf = os.path.join(DOWNLOADS_DIR, "MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf")
    sample_pdf = os.path.join(DOWNLOADS_DIR, "MasterFunctionalSkills_Maths_Level_2_Core_Guide_Sample.pdf")
    pages = "1,2,3,5,6,8,133,145,161,170"
    cmd = ["/usr/bin/qpdf", "--empty", "--pages", book_pdf, pages, "--", sample_pdf]
    subprocess.run(cmd, check=True)
    print("Generated:", sample_pdf)


def generate_maths_l1_sample():
    front_img = os.path.join(BOOKS_IMG_DIR, "maths_l1_core_cover_page-1.png")
    back_img = os.path.join(BOOKS_IMG_DIR, "maths_l1_core_cover_page-2.png")
    
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Maths Level 1 Core Study Guide - Sample</title>
{SAMPLE_CSS}
<style>
  :root {{ --theme-color: #0c4e45; --accent: #facc15; }}
</style>
</head>
<body>

<!-- PAGE 1: FRONT COVER -->
<div class="page cover-full-page">
  <img src="file://{front_img}" class="cover-full-img">
</div>

<!-- PAGE 2: METRIC CONVERSIONS & TIME -->
<div class="page">
  <div class="page-header">
    <div class="page-header-title">Master Functional Skills &bull; Maths Level 1</div>
    <div class="page-header-strand">Measures &bull; Metric Conversions</div>
  </div>
  <h2>Visual Metric Unit Conversion Ladder</h2>
  <p>In Level 1 exams, converting between millimetres, centimetres, metres, and kilometres is essential for perimeter and tiling questions. Use our conversion ladder:</p>

  <div class="box-model" style="border-left-color:#0c4e45; background:#f0fdfa;">
    <h3 style="margin-top:0; color:#0c4e45;">Length Conversion Rules:</h3>
    <ul style="line-height:1.8; font-size:10pt;">
      <li><strong>Millimetres to Centimetres:</strong> Divide by 10 (e.g. 50 mm &divide; 10 = 5 cm)</li>
      <li><strong>Centimetres to Metres:</strong> Divide by 100 (e.g. 350 cm &divide; 100 = 3.5 m)</li>
      <li><strong>Metres to Kilometres:</strong> Divide by 1,000 (e.g. 2,400 m &divide; 1,000 = 2.4 km)</li>
    </ul>
  </div>

  <div class="box-info" style="border-left-color:#0c4e45;">
    <strong>Example Exam Prompt (3 Marks):</strong><br>
    A builder needs 4 pieces of timber, each 75 cm long. Timber is sold in 1-metre lengths.<br>
    <em>How many 1-metre lengths must the builder buy? Show your working.</em><br><br>
    <strong>Stepped Solution:</strong><br>
    Total length needed = 4 &times; 75 cm = 300 cm.<br>
    Convert cm to metres = 300 &divide; 100 = 3 metres.<br>
    <strong>Answer: 3 lengths of timber.</strong>
  </div>

  <div class="page-footer">
    <div>Functional Skills Maths Level 1 &bull; Core Study &amp; Revision Guide</div>
    <div class="page-num">Page 28</div>
  </div>
</div>

<!-- PAGE 3: BACK COVER -->
<div class="page cover-full-page">
  <img src="file://{back_img}" class="cover-full-img">
</div>

</body>
</html>
"""
    html_path = os.path.join(SCRATCH_DIR, "maths_l1_sample.html")
    pdf_path = os.path.join(DOWNLOADS_DIR, "MasterFunctionalSkills_Maths_Level_1_Core_Guide_Sample.pdf")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    cmd = [
        "/usr/lib/chromium/chromium",
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--user-data-dir=/tmp/chr_sample_m1",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    subprocess.run(cmd, check=True)
    print("Generated:", pdf_path)

def generate_digital_sample():
    front_img = os.path.join(BOOKS_IMG_DIR, "digital_skills_cover_page-1.png")
    back_img = os.path.join(BOOKS_IMG_DIR, "digital_skills_cover_page-2.png")
    
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Essential Digital Skills Handbook - Sample</title>
{SAMPLE_CSS}
<style>
  :root {{ --theme-color: #0f172a; --accent: #06b6d4; }}
</style>
</head>
<body>

<!-- PAGE 1: FRONT COVER -->
<div class="page cover-full-page">
  <img src="file://{front_img}" class="cover-full-img">
</div>

<!-- PAGE 2: SKILL AREA 5 SAFE & SECURE ONLINE -->
<div class="page">
  <div class="page-header">
    <div class="page-header-title">National Digital Standards &bull; Level 1</div>
    <div class="page-header-strand">Skill Area 5: Being Safe &amp; Responsible Online</div>
  </div>
  <h2>Phishing Detection &amp; Online Safety Protocols</h2>
  <p>Skill Area 5 requires learners to identify suspicious communications, protect personal information, and demonstrate secure password protocols.</p>

  <div class="box-info" style="border-left-color:#06b6d4;">
    <h3 style="margin-top:0; color:#0f172a;">The 4 Red Flags of a Phishing Email:</h3>
    <ul style="line-height:1.7;">
      <li><strong>Mismatched Sender Address:</strong> The display name says "Your Bank", but the actual domain is `@secure-update-notice.xyz`.</li>
      <li><strong>Artificial Urgency:</strong> Demands immediate action: "Account will be suspended within 24 hours".</li>
      <li><strong>Generic Greeting:</strong> Uses "Dear Customer" instead of your actual registered name.</li>
      <li><strong>Suspicious Links:</strong> Hovering reveals a destination URL completely unrelated to the authentic organization.</li>
    </ul>
  </div>

  <div class="box-model" style="border-left-color:#10b981;">
    <h3 style="margin-top:0; color:#10b981;">Safe Response Procedure:</h3>
    <ol style="line-height:1.7;">
      <li>Never click direct links or open unverified attachments.</li>
      <li>Flag and report the email to your workplace IT administrator or spam filter.</li>
      <li>If in doubt, navigate to the organization's official website independently via browser bookmark.</li>
    </ol>
  </div>

  <div class="page-footer">
    <div>Essential Digital Skills (EDSQ) &bull; Practical Study Handbook</div>
    <div class="page-num">Page 48</div>
  </div>
</div>

<!-- PAGE 3: BACK COVER -->
<div class="page cover-full-page">
  <img src="file://{back_img}" class="cover-full-img">
</div>

</body>
</html>
"""
    html_path = os.path.join(SCRATCH_DIR, "digital_sample.html")
    pdf_path = os.path.join(DOWNLOADS_DIR, "MasterFunctionalSkills_Digital_Skills_Handbook_Sample.pdf")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    cmd = [
        "/usr/lib/chromium/chromium",
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--user-data-dir=/tmp/chr_sample_dig",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    subprocess.run(cmd, check=True)
    print("Generated:", pdf_path)

def generate_bksb_sample():
    front_img = os.path.join(BOOKS_IMG_DIR, "bksb_remediation_cover_page-1.png")
    back_img = os.path.join(BOOKS_IMG_DIR, "bksb_remediation_cover_page-2.png")
    
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>BKSB Remediation Workbook - Sample</title>
{SAMPLE_CSS}
<style>
  :root {{ --theme-color: #1e3a8a; --accent: #f59e0b; }}
</style>
</head>
<body>

<!-- PAGE 1: FRONT COVER -->
<div class="page cover-full-page">
  <img src="file://{front_img}" class="cover-full-img">
</div>

<!-- PAGE 2: TWO-STAGE GAP REMEDIATION -->
<div class="page">
  <div class="page-header">
    <div class="page-header-title">BKSB / OneAdvanced Remediation Bridge</div>
    <div class="page-header-strand">Two-Stage Method &bull; Ratio &amp; Proportion</div>
  </div>
  <h2>The Two-Stage Diagnostic Remediation Routine</h2>
  <p>When an online diagnostic test flags a gap, passive reading rarely leads to retention. Our Two-Stage method forces active cognitive recall before revealing tutor solutions:</p>

  <div class="box-info" style="border-left-color:#f59e0b;">
    <h3 style="margin-top:0; color:#1e3a8a;">Stage 1: Independent Retry Challenge</h3>
    <p>A chemist mixes two cleaning liquids, Solution A and Solution B, in the ratio <strong>3 : 5</strong>. The total mixture has a volume of <strong>960 ml</strong>.<br>
    <em>Calculate the volume of Solution B in the mixture.</em></p>
    <div style="height:45px; border:1px dashed #cbd5e1; border-radius:4px; padding:8px; color:#94a3b8;">
      Learner Working Box (Attempt before checking Stage 2)...
    </div>
  </div>

  <div class="box-model" style="border-left-color:#10b981;">
    <h3 style="margin-top:0; color:#10b981;">Stage 2: Tutor Stepped Model &amp; Diagnostic Proof</h3>
    <ul style="line-height:1.7;">
      <li><strong>Step 1: Add ratio parts together:</strong> 3 + 5 = <strong>8 total parts</strong>.</li>
      <li><strong>Step 2: Find value of one part:</strong> 960 ml &divide; 8 = <strong>120 ml per part</strong>.</li>
      <li><strong>Step 3: Multiply by required share:</strong> Solution B has 5 parts &rarr; 5 &times; 120 ml = <strong>600 ml</strong>.</li>
      <li><strong>Verification Check:</strong> Solution A = 3 &times; 120 = 360 ml. 360 + 600 = 960 ml &check;.</li>
    </ul>
  </div>

  <div class="page-footer">
    <div>BKSB / OneAdvanced Remediation Workbook &bull; Levels 1 &amp; 2</div>
    <div class="page-num">Page 14</div>
  </div>
</div>

<!-- PAGE 3: BACK COVER -->
<div class="page cover-full-page">
  <img src="file://{back_img}" class="cover-full-img">
</div>

</body>
</html>
"""
    html_path = os.path.join(SCRATCH_DIR, "bksb_sample.html")
    pdf_path = os.path.join(DOWNLOADS_DIR, "MasterFunctionalSkills_BKSB_Remediation_Workbook_Sample.pdf")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    cmd = [
        "/usr/lib/chromium/chromium",
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--user-data-dir=/tmp/chr_sample_bksb",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    subprocess.run(cmd, check=True)
    print("Generated:", pdf_path)

def main():
    print("=== Compiling Sample Book Publications ===")
    generate_maths_l2_sample()
    generate_maths_l1_sample()
    generate_digital_sample()
    generate_bksb_sample()
    print("All sample book publications generated successfully!")

if __name__ == "__main__":
    main()
