#!/usr/bin/env python3
"""
verify_all_20_books.py
======================
Unified quality, sync, typography, and curriculum-hygiene gate for all 20 active
Master Functional Skills A4 publications plus shop.html store parity.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

import pymupdf as fitz

PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
DOWNLOADS_DIR = PROJECT_DIR / "assets" / "downloads"
FULL_DIR = Path("/data/mfs-full-books")
DOCS_DIR = Path("/home/subi/Documents")
SHOP_HTML = PROJECT_DIR / "shop.html"

ACTIVE_20_BOOKS = [
    "MasterFunctionalSkills_Maths_Entry_Level_3_Core_Guide.pdf",
    "MasterFunctionalSkills_Maths_Level_1_Core_Guide.pdf",
    "MasterFunctionalSkills_Maths_Level_1_Companion_Workbook.pdf",
    "MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf",
    "MasterFunctionalSkills_Maths_Level_2_Companion_Workbook.pdf",
    "MasterFunctionalSkills_English_Entry_3_Core_Guide.pdf",
    "MasterFunctionalSkills_English_Writing_Level_1_Core_Guide.pdf",
    "MasterFunctionalSkills_English_Writing_Level_1_Companion_Workbook.pdf",
    "MasterFunctionalSkills_English_Writing_Level_2_Core_Guide.pdf",
    "MasterFunctionalSkills_English_Writing_Level_2_Companion_Workbook.pdf",
    "MasterFunctionalSkills_English_Reading_Level_1_Core_Guide.pdf",
    "MasterFunctionalSkills_English_Reading_Level_2_Core_Guide.pdf",
    "MasterFunctionalSkills_English_SLC_Mastery_Guide.pdf",
    "MasterFunctionalSkills_SPaG_Entry_Level_3_Mastery.pdf",
    "MasterFunctionalSkills_SPaG_Level_1_Mastery.pdf",
    "MasterFunctionalSkills_SPaG_Level_2_Mastery.pdf",
    "MasterFunctionalSkills_Digital_Skills_Handbook.pdf",
    "MasterFunctionalSkills_BKSB_Remediation_Workbook.pdf",
    "MasterFunctionalSkills_Mock_Pack_Maths_L2.pdf",
    "MasterFunctionalSkills_Mock_Pack_English_L2.pdf",
]

BANNED_PATTERNS = [
    ("Abdul reference", re.compile(r"\bAbdul\b", re.IGNORECASE)),
    ("Tutor Priya reference", re.compile(r"(?:\b(?:Tutor|Lead\s+Tutor|Instructor|Examiner|Assessor)\b[^\n]{0,20}\bPriya\b|\bPriya\s*[:]\s)", re.IGNORECASE)),
    ("NHS leak", re.compile(r"\bNHS\b")),
    ("Oxford Health leak", re.compile(r"Oxford Health", re.IGNORECASE)),
    ("Ofqual mention", re.compile(r"\bOfqual\b", re.IGNORECASE)),
    ("DarkNight Publishing leak", re.compile(r"DarkNight Publishing", re.IGNORECASE)),
    ("Raymond Murphy leak", re.compile(r"Raymond Murphy", re.IGNORECASE)),
    ("Annexe D leak", re.compile(r"Annexe D", re.IGNORECASE)),
    ("Fake ISBN 978-1-912345", re.compile(r"978-1-912345")),
    ("Fake ISBN 978-1-916844", re.compile(r"978-1-916844")),
    ("Duplicate Writing Writing", re.compile(r"Writing Writing", re.IGNORECASE)),
    ("Jargon: Diagnostic Autopsy", re.compile(r"Diagnostic Autopsy", re.IGNORECASE)),
    ("Raw HTML tag", re.compile(r"</?(?:div|span|table|tr|td|th|strong|ul|ol|li)\b[^>]*>", re.IGNORECASE)),
    ("Raw HTML entity", re.compile(r"&(?:amp|bull|pound|ndash|mdash|rsquo|lsquo|ldquo|rdquo|times|divide|nbsp);")),
]

FALLBACK_FONT_RE = re.compile(r"(?:Liberation|DejaVu|NotoSans)", re.IGNORECASE)
TOFU_RE = re.compile(r"\ufffd")
PROSE_ALPHA_RE = re.compile(r"[A-Za-z]{12,}")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_book(filename: str) -> list[str]:
    issues: list[str] = []
    full_path = FULL_DIR / filename
    docs_path = DOCS_DIR / filename
    sample_path = DOWNLOADS_DIR / filename.replace(".pdf", "_Sample.pdf")
    dl_full_path = DOWNLOADS_DIR / filename

    if dl_full_path.exists():
        issues.append(f"Full PDF still left in assets/downloads/: {dl_full_path.name}")
    if not full_path.exists():
        issues.append(f"Missing full PDF in /data/mfs-full-books/: {filename}")
        return issues
    if not docs_path.exists():
        issues.append(f"Missing mirror PDF in ~/Documents/: {filename}")
    else:
        if sha256_file(full_path) != sha256_file(docs_path):
            issues.append(f"SHA-256 mismatch between /data/mfs-full-books/ and ~/Documents/ for {filename}")

    if not sample_path.exists():
        issues.append(f"Missing 14p Sample PDF in assets/downloads/: {sample_path.name}")
    else:
        sdoc = fitz.open(sample_path)
        if len(sdoc) != 14:
            issues.append(f"Sample PDF {sample_path.name} has {len(sdoc)} pages (expected 14)")
        else:
            for pi in range(1, 13):
                if "SAMPLE" not in sdoc[pi].get_text("text"):
                    issues.append(f"Sample PDF {sample_path.name} page {pi+1} missing SAMPLE stamp")
                    break
        sdoc.close()

    doc = fitz.open(full_path)
    n_pages = len(doc)
    if n_pages % 2 != 0:
        issues.append(f"Odd page count: {n_pages}")

    fallback_prose: list[str] = []
    for pno, page in enumerate(doc, start=1):
        txt = page.get_text("text")
        if TOFU_RE.search(txt):
            issues.append(f"p.{pno} tofu/replacement glyph found")
        for label, pat in BANNED_PATTERNS:
            m = pat.search(txt)
            if m:
                issues.append(f"p.{pno} {label}: {m.group(0)!r}")
        for b in page.get_text("dict").get("blocks", []):
            for l in b.get("lines", []):
                for s in l.get("spans", []):
                    sfont = s.get("font", "")
                    stext = s.get("text", "")
                    if FALLBACK_FONT_RE.search(sfont) and PROSE_ALPHA_RE.search(stext):
                        fallback_prose.append(f"p.{pno}({sfont}:{stext[:28]!r})")
    doc.close()

    if fallback_prose:
        issues.append(f"Unexpected fallback prose runs: {fallback_prose[:4]}")

    return issues


def verify_shop() -> list[str]:
    issues: list[str] = []
    if not SHOP_HTML.exists():
        return ["Missing shop.html"]
    html = SHOP_HTML.read_text(encoding="utf-8")
    for pat, label in [
        (r"978-1-912345", "Fake ISBN 978-1-912345"),
        (r"Official ISBN", "Official ISBN label"),
        (r"Digital Skills Digital Skills", "Duplicate Digital Skills badge"),
        (r"Free Sample PDF \((?:3|10) pp\)", "Stale 3/10 pp sample label"),
        (r"Free Full PDF \(", "Stale Free Full PDF label"),
    ]:
        if re.search(pat, html):
            issues.append(f"shop.html still contains {label}")

    for m in re.finditer(r'(assets/(?:img/books|downloads)/[^"\'\s]+\.(?:png|pdf))', html):
        rel = m.group(1)
        if not (PROJECT_DIR / rel).exists():
            issues.append(f"shop.html broken local asset link: {rel}")

    return issues


def main() -> int:
    total_issues = 0
    print("=" * 72)
    print("UNIFIED 20-BOOK VERIFICATION REPORT")
    print("=" * 72)

    for fn in ACTIVE_20_BOOKS:
        full_p = FULL_DIR / fn
        pages_str = f"{len(fitz.open(full_p))}pp" if full_p.exists() else "--"
        issues = verify_book(fn)
        status = "PASS" if not issues else "FAIL"
        print(f"[{status}] {fn:64s} ({pages_str})")
        for iss in issues:
            print(f"       -> {iss}")
            total_issues += 1

    shop_issues = verify_shop()
    print("-" * 72)
    print(f"[{'PASS' if not shop_issues else 'FAIL'}] shop.html store & asset parity")
    for iss in shop_issues:
        print(f"       -> {iss}")
        total_issues += 1

    print("=" * 72)
    print(f"TOTAL ISSUES: {total_issues}")
    return 1 if total_issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
