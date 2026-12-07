#!/usr/bin/env python3
"""
Automated QA verification suite for the 5 Master Functional Skills Mathematics PDFs.
Checks page counts (even/duplex), embedded fonts via pdffonts, banned/jargon terms,
level-specific curriculum leaks, and mock/practice paper mark totals via pdftotext.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

DOWNLOADS_DIR = Path("/home/subi/Nextcloud/Projects/masterfunctionalskills.co.uk/assets/downloads")
BUILD_HTML_DIR = DOWNLOADS_DIR / "build"

BOOKS = [
    ("L2_CORE", "MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf"),
    ("L2_WB", "MasterFunctionalSkills_Maths_Level_2_Companion_Workbook.pdf"),
    ("L1_CORE", "MasterFunctionalSkills_Maths_Level_1_Core_Guide.pdf"),
    ("L1_WB", "MasterFunctionalSkills_Maths_Level_1_Companion_Workbook.pdf"),
    ("E3_CORE", "MasterFunctionalSkills_Maths_Entry_Level_3_Core_Guide.pdf"),
]

FORBIDDEN_FONTS = [
    "LiberationSerif",
    "NimbusSansNarrow",
    "Times-Roman",
    "TimesNewRoman",
    "DejaVuSerif",
]

GLOBAL_BANNED = [
    (r"\bOfqual\b", "Ofqual claim"),
    (r"978-1-912345", "Dummy ISBN barcode"),
    (r"\bExaminer Golden Rule\b", "Examiner Golden Rule jargon"),
    (r"\bExaminer Traps\b", "Examiner Traps jargon"),
    (r"\bCandidate Assessment Frame\b", "Candidate Assessment Frame jargon"),
    (r"\bSynoptic\b", "Synoptic jargon"),
    (r"\bStatutory\b", "Statutory jargon"),
    (r"\bOrthographic\b", "Orthographic jargon"),
    (r"\bBenchmark\b", "Benchmark jargon"),
    (r"\bCompetenc(y|ies)\b", "Competency jargon"),
    (r"\bMethodology\b", "Methodology jargon"),
    (r"\bFormulae\b", "Formulae jargon"),
    (r"Practice question applying", "Generic placeholder question"),
    (r"\bVocational\b", "Vocational jargon"),
    (r"\bmeniscus\b", "Off-syllabus meniscus"),
    (r"\bMastered\b", "Mastered jargon"),
    (r"\bEndorsement\b", "Endorsement jargon"),
    (r"Tutor Diagnostic Action Plan", "Tutor Diagnostic Action Plan jargon"),
    (r"\bBlueprint\b", "Blueprint jargon"),
    (r"P\s*\(\s*A\s*\|\s*B\s*\)", "Conditional probability P(A|B)"),
    (r"\bAbdul\b", "Forbidden tutor name Abdul (must strictly use Subi)"),
]

CASE_SENSITIVE_BANNED = [
    (r"1\s*M³", "Uppercase 1 M³ typo"),
    (r"C\s*=\s*[ΠP]\s*(×\s*)?D", "Uppercase Pi typo C = ΠD"),
]

LEVEL_BANNED = {
    "E3": [
        (r"\bPerimeter\b", "E3 syllabus leak: Perimeter"),
        (r"\bEquilateral\b", "E3 syllabus leak: Equilateral"),
        (r"\bIsosceles\b", "E3 syllabus leak: Isosceles"),
        (r"\bScalene\b", "E3 syllabus leak: Scalene"),
        (r"\bHexagon\b", "E3 syllabus leak: Hexagon"),
        (r"10%\s*discount", "E3 syllabus leak: 10% discount"),
        (r"\bProbability\b", "E3 syllabus leak: Probability"),
        (r"\bunlikely\b", "E3 syllabus leak: unlikely"),
        (r"\bcertain\b", "E3 syllabus leak: certain"),
    ],
    "L1": [
        (r"miles\s+(to|into|in)\s+km|km\s+(to|into|in)\s+miles|kilometres?\s+(to|in)\s+miles|miles?\s+(to|in)\s+kilometres?", "L1 syllabus leak: imperial/metric miles conversion"),
        (r"inverse proportion", "L1 syllabus leak: inverse proportion"),
        (r"compound interest", "L1 syllabus leak: compound interest"),
        (r"sample space", "L1 syllabus leak: sample space"),
        (r"conversion graph", "L1 syllabus leak: conversion graph"),
        (r"\bModal\b", "L1 syllabus leak: Modal"),
        (r"\bMode\b", "L1 syllabus leak: Mode"),
        (r"\bMedian\b", "L1 syllabus leak: Median"),
        (r"\bInterquartile\b", "L1 syllabus leak: Interquartile"),
    ],
    "L2": [
        (r"\bPythagoras\b", "L2 syllabus leak: Pythagoras"),
        (r"Upper[- ]?bound|upper boundary", "L2 syllabus leak: Upper bound"),
        (r"Lower[- ]?bound|lower boundary", "L2 syllabus leak: Lower bound"),
        (r"\bInterquartile\b", "L2 syllabus leak: Interquartile"),
        (r"Back bearing", "L2 syllabus leak: Back bearing"),
        (r"Pressure\s*=\s*Force", "L2 syllabus leak: Pressure = Force"),
        (r"Exterior angle", "L2 syllabus leak: Exterior angle"),
        (r"Alternate angles", "L2 syllabus leak: Alternate angles"),
        (r"Corresponding angles", "L2 syllabus leak: Corresponding angles"),
        (r"Co-interior", "L2 syllabus leak: Co-interior"),
    ],
}


def run_cmd(cmd: list[str]) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return res.stdout


def check_pdf(code: str, filename: str, base_dir: Path) -> list[str]:
    pdf_path = base_dir / filename
    errors: list[str] = []
    if not pdf_path.exists():
        return [f"[{code}] Missing PDF: {pdf_path}"]

    info = run_cmd(["pdfinfo", str(pdf_path)])
    m_pages = re.search(r"Pages:\s+(\d+)", info)
    n_pages = int(m_pages.group(1)) if m_pages else 0
    if n_pages == 0 or n_pages % 2 != 0:
        errors.append(f"[{code}] Page count {n_pages} is missing or not even (duplex check)")

    fonts_out = run_cmd(["pdffonts", str(pdf_path)])
    for bf in FORBIDDEN_FONTS:
        if bf.lower() in fonts_out.lower():
            errors.append(f"[{code}] Forbidden fallback font detected: {bf}")

    raw_text = run_cmd(["pdftotext", str(pdf_path), "-"])
    pages_text = raw_text.split("\x0c")

    level = code.split("_")[0]
    patterns = GLOBAL_BANNED + LEVEL_BANNED[level]

    for p_idx, p_txt in enumerate(pages_text, start=1):
        for pat, desc in patterns:
            for match in re.finditer(pat, p_txt, flags=re.IGNORECASE):
                start = max(0, match.start() - 45)
                end = min(len(p_txt), match.end() + 45)
                snippet = " ".join(p_txt[start:end].split())
                errors.append(f"[{code} p.{p_idx}] {desc} -> '...{snippet}...'")
        for pat, desc in CASE_SENSITIVE_BANNED:
            for match in re.finditer(pat, p_txt):
                start = max(0, match.start() - 45)
                end = min(len(p_txt), match.end() + 45)
                snippet = " ".join(p_txt[start:end].split())
                errors.append(f"[{code} p.{p_idx}] {desc} -> '...{snippet}...'")

    # Verify Mock / Paper section mark sums where present
    if code == "E3_CORE":
        for m_num in (1, 2):
            sec_a_marks = 0
            sec_b_marks = 0
            for p_idx, p_txt in enumerate(pages_text, start=1):
                low = p_txt.lower()
                if f"mock {m_num} • section a" in low or f"mock exam {m_num} • section a" in low:
                    sec_a_marks += sum(int(x) for x in re.findall(r"\((\d+)\s*marks?\)", p_txt))
                elif f"mock {m_num} • section b" in low or f"mock exam {m_num} • section b" in low:
                    sec_b_marks += sum(int(x) for x in re.findall(r"\((\d+)\s*marks?\)", p_txt))
            if sec_a_marks != 12 or sec_b_marks != 24:
                errors.append(f"[{code}] Mock {m_num} marks mismatch: Sec A={sec_a_marks} (exp 12), Sec B={sec_b_marks} (exp 24)")
            else:
                print(f"  [OK] {code} Mock {m_num}: Sec A={sec_a_marks}, Sec B={sec_b_marks}, Total=36")
    elif code == "L1_CORE":
        for m_num in (1, 2):
            sec_a_marks = 0
            sec_b_marks = 0
            for p_txt in pages_text:
                low = p_txt.lower()
                if f"mock exam {m_num} • section a" in low or f"mock {m_num} • section a" in low:
                    sec_a_marks += sum(int(x) for x in re.findall(r"\((\d+)\s*marks?\)", p_txt))
                elif f"mock exam {m_num} • section b" in low or f"mock {m_num} • section b" in low:
                    sec_b_marks += sum(int(x) for x in re.findall(r"\((\d+)\s*marks?\)", p_txt))
            if sec_a_marks != 14 or sec_b_marks != 42:
                errors.append(f"[{code}] Mock {m_num} marks mismatch: Sec A={sec_a_marks} (exp 14), Sec B={sec_b_marks} (exp 42)")
            else:
                print(f"  [OK] {code} Mock {m_num}: Sec A={sec_a_marks}, Sec B={sec_b_marks}, Total=56")
    elif code == "L2_CORE":
        for m_num in (1, 2):
            sec_a_marks = 0
            sec_b_marks = 0
            for p_txt in pages_text:
                low = p_txt.lower()
                if (
                    f"practice exam {m_num} • section a" in low
                    or f"mock exam {m_num} • section a" in low
                    or f"mock {m_num} • section a" in low
                ):
                    sec_a_marks += sum(int(x) for x in re.findall(r"\((\d+)\s*marks?\)", p_txt))
                elif (
                    f"practice exam {m_num} • section b" in low
                    or f"mock exam {m_num} • section b" in low
                    or f"mock {m_num} • section b" in low
                ):
                    sec_b_marks += sum(int(x) for x in re.findall(r"\((\d+)\s*marks?\)", p_txt))
            if sec_a_marks != 16 or sec_b_marks != 48:
                errors.append(f"[{code}] Mock {m_num} marks mismatch: Sec A={sec_a_marks} (exp 16), Sec B={sec_b_marks} (exp 48)")
            else:
                print(f"  [OK] {code} Mock {m_num}: Sec A={sec_a_marks}, Sec B={sec_b_marks}, Total=64")

    print(f"Checked {filename}: {n_pages} pages, errors={len(errors)}")
    return errors


def check_bottom_gaps(code: str, filename: str, max_gap_mm: float = 5.0) -> list[str]:
    """Verify via headless Chromium that question/drill/workspace pages stretch to footer (<= 5mm gap)."""
    html_path = BUILD_HTML_DIR / (Path(filename).stem + ".html")
    if not html_path.exists():
        return [f"[{code}] Missing compiled HTML for layout gap check: {html_path}"]

    js = """<script>
window.addEventListener("load", function() {
  var res = [];
  document.querySelectorAll(".page").forEach(function(p, idx) {
    var body = p.querySelector(".body");
    if (!body) return;
    var hasQ = !!(body.querySelector(".mv-drill-wrap, .qstack, .wbox, .fgrid, .flines, .fnotes"));
    if (!hasQ) return;
    var br = body.getBoundingClientRect();
    var kids = Array.from(body.children).filter(function(k){ return k.getBoundingClientRect().height > 0; });
    if (!kids.length) return;
    var last = kids[kids.length - 1];
    var gapMm = (br.bottom - last.getBoundingClientRect().bottom) / 3.7795;
    if (gapMm > MAX_GAP) {
      res.push({page: idx + 1, gap_mm: Math.round(gapMm * 10) / 10});
    }
  });
  var pre = document.createElement("pre");
  pre.id = "gapout";
  pre.textContent = JSON.stringify(res);
  document.body.appendChild(pre);
});
</script>""".replace("MAX_GAP", str(max_gap_mm))

    raw = html_path.read_text(encoding="utf-8")
    tmp_path = Path(tempfile.mktemp(suffix=".html"))
    try:
        tmp_path.write_text(raw.replace("</body>", js + "</body>"), encoding="utf-8")
        proc = subprocess.run(
            ["chromium", "--headless=new", "--disable-gpu", "--no-sandbox", "--virtual-time-budget=5000", "--dump-dom", tmp_path.as_uri()],
            capture_output=True, text=True, check=True,
        )
    finally:
        if tmp_path.exists():
            tmp_path.unlink()

    m = re.search(r'<pre id="gapout">(.*?)</pre>', proc.stdout, re.S)
    if not m:
        return [f"[{code}] Failed to read bottom-gap DOM metrics from {html_path.name}"]
    gaps = json.loads(m.group(1))
    errs = [
        f"[{code} p.{g['page']}] Unused bottom space {g['gap_mm']}mm exceeds {max_gap_mm}mm stretch limit"
        for g in gaps
    ]
    print(f"  [OK] {code} bottom-stretch check: {len(gaps)} pages > {max_gap_mm}mm")
    return errs


def main() -> int:
    base_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else DOWNLOADS_DIR
    print(f"Verifying 5 Maths PDFs in: {base_dir}")
    all_errors: list[str] = []
    for code, fname in BOOKS:
        all_errors.extend(check_pdf(code, fname, base_dir))
        all_errors.extend(check_bottom_gaps(code, fname))

    print("\n" + "=" * 70)
    if all_errors:
        print(f"VERIFICATION FAILED: {len(all_errors)} issue(s) found:")
        for e in all_errors:
            print("  -", e)
        return 1
    print("VERIFICATION PASSED: 0 issues across all 5 books!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
