#!/usr/bin/env python3
"""Content audit for Master Functional Skills PDFs (complements the pixel/layout qa_report).

Usage:  python3 content_audit.py [--strict-reading] BOOK.pdf [BOOK2.pdf ...]
Flags per page / book:
  FILLER      loop/boilerplate phrases ("Part 3 of 8", "Option B is correct", "Ordered list [6m]", TBD/TODO, ...)
  DUP         page text (numbers stripped) near-identical to an earlier page
  DUP_PREFIX  duplicate question prefix ("Q1: Q1.")
  UK_SPELL    US -ize/-yze/skeptic spellings outside intentional distractors
  MOCK_MARKS  mock exam section mark sums or question badge sequencing mismatches
  INDEX_CHECK index page pointer whose target keyword does not appear near the cited page
  THIN        a non-cover, non-writing-frame page with < 45 words of real text
  NO_NUM      a maths question line that contains no digit at all
  REPEAT      the same sentence appears on >= 4 different pages
Exit code 1 if any hard flags (FILLER, DUP, DUP_PREFIX, UK_SPELL, MOCK_MARKS, INDEX_CHECK) are found.
"""
import argparse
import re
import subprocess
import sys
from collections import defaultdict
from difflib import SequenceMatcher

HARD_PREFIXES = ("FILLER", "DUP", "DUP_PREFIX", "UK_SPELL", "MOCK_MARKS", "INDEX_CHECK")

FILLER = [
    r"^(?!.*(?:Assessment|Practice|Checkpoint|Mark Scheme|Criteria|Booklet|Paper)).*\bPart \d+ of \d+\b",
    r"Option [A-D] is (the )?correct",
    r"\bplaceholder\s+(?:text|answer|content|here|solution)\b",
    r"lorem ipsum",
    r"Solve the initial workplace problem",
    r"multi-step calculation involving",
    r"Complete the full contextual scenario",
    r"Multi-step problem assessing core standard",
    r"Extended workplace scenario requiring",
    r"Mental arithmetic or fraction operation in workplace context",
    r"Written long multiplication or division calculation\. Show all working\.$",
    r"Format \d+: Practical Writing Format",
    r"\bTBC\b",
    r"\bTBD\b",
    r"\bTODO\b",
    r"\bFIXME\b",
    r"\bXXX\b",
    r"Ordered list\s*\[\d+m\]",
    r"Answer to question \d+",
    r"Sample answer goes here",
    r"Insert (answer|text|image)",
    r"Award marks for correct (method|answer)\.?$",
    r"See mark scheme",
]

FRAME_HINTS = re.compile(
    r"(write your .*?(answer|response)|candidate response|planning|notes|working|draft|my notes|plan your|lined response|grid)",
    re.I,
)

US_IZE_RX = re.compile(
    r"\b([A-Za-z]*(?:authoriz|sanitiz|capitaliz|prioritiz|decarboniz|utiliz|emphasiz|moderniz|organiz|recogniz|specializ|standardiz|summariz|categoriz|realiz|memoriz|analyz|optimiz|customiz|digitiz|centraliz|finaliz|minimiz|maximiz|formaliz|stabiliz|localiz|visualiz|normaliz|generaliz|personaliz|subsidiz|criticiz|apologiz|characteriz|commercializ|harmoniz|industrializ|itemiz|legaliz|monetiz|neutraliz|penaliz|polariz|privatiz|publiciz|rationaliz|revitaliz|scrutiniz|socializ|symboliz|synchroniz|systematiz|theoriz|traumatiz|urbaniz|verbaliz|victimiz|vocaliz|computeriz|skeptic)[A-Za-z]*)\b",
    re.I,
)

DUP_PREFIX_RX = re.compile(r"\bQ(\d+):\s*Q\1[.:]|\bQuestion\s+(\d+):\s*Question\s+\2\b")


def pages_text(pdf):
    n = int(
        re.search(
            r"Pages:\s+(\d+)",
            subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout,
        ).group(1)
    )
    out = []
    for i in range(1, n + 1):
        t = subprocess.run(
            ["pdftotext", "-layout", "-f", str(i), "-l", str(i), pdf, "-"],
            capture_output=True,
            text=True,
        ).stdout
        out.append(t)
    return out


def norm(t):
    t = re.sub(r"\d+", "#", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def check_maths_mocks(pdf_lower, txt, flags):
    """Verify mock paper mark totals & badge numbers in Maths Core Guides & Mock Pack Maths L2."""
    is_mock_pack = "mock_pack_maths_l2" in pdf_lower
    is_l2_core = "maths_level_2_core_guide" in pdf_lower
    is_l1_core = "maths_level_1_core_guide" in pdf_lower
    is_e3_core = "maths_entry_level_3_core_guide" in pdf_lower
    if not (is_mock_pack or is_l2_core or is_l1_core or is_e3_core):
        return

    if is_mock_pack:
        exp_a, exp_b = 16, 48
        paper_rx = re.compile(r"Mock Paper\s+(\d+)\s+•\s+Section\s+([AB])", re.I)
    elif is_l2_core:
        exp_a, exp_b = 16, 48
        paper_rx = re.compile(r"Mock Exam\s+(\d+)\s+•\s+Section\s+([AB])", re.I)
    elif is_l1_core:
        exp_a, exp_b = 14, 42
        paper_rx = re.compile(r"Mock Exam\s+(\d+)\s+•\s+Section\s+([AB])", re.I)
    else:
        exp_a, exp_b = 12, 24
        paper_rx = re.compile(r"Mock Exam\s+(\d+)\s+•\s+Section\s+([AB])", re.I)

    sums = defaultdict(lambda: {"A": 0, "B": 0, "pages": []})
    for pno, page in enumerate(txt, 1):
        # Match actual exam pages (skip Reference/Solution pages)
        if re.search(r"REFERENCE SECTION|MODEL SOLUTIONS|MARK SCHEMES", page, re.I):
            continue
        m = paper_rx.search(page)
        if not m:
            continue
        p_id = int(m.group(1))
        sec = m.group(2).upper()
        sums[p_id]["pages"].append(pno)
        # Sum question marks `(N mark)` / `(N marks)` / `[N Marks]` on this page
        for qm in re.finditer(r"\((\d+)\s+marks?\)", page, re.I):
            sums[p_id][sec] += int(qm.group(1))
        # Check badge number vs Question N number: e.g. ` 6   Question 7:`
        for bm in re.finditer(r"^\s*(\d+)\s+Question\s+(\d+)\s*:", page, re.M):
            b_num, q_num = int(bm.group(1)), int(bm.group(2))
            if b_num != q_num:
                flags[pno].append(
                    f"MOCK_MARKS: badge {b_num} != Question {q_num} (Paper {p_id} Sec {sec})"
                )

    for p_id, d in sorted(sums.items()):
        pno = d["pages"][0] if d["pages"] else 1
        if d["A"] != exp_a or d["B"] != exp_b:
            flags[pno].append(
                f"MOCK_MARKS: Mock {p_id} sums Sec A={d['A']} (expected {exp_a}), Sec B={d['B']} (expected {exp_b})"
            )


def check_english_mocks(pdf_lower, txt, flags, strict_reading=False):
    """Verify Writing Task marks & Reading paper marks in Mock_Pack_English_L2 and Reading Core Guides."""
    if "mock_pack_english_l2" in pdf_lower:
        writing_totals = defaultdict(lambda: [0, 0])
        reading_totals = defaultdict(int)
        reading_pages = {}
        writing_pages = {}
        for pno, page in enumerate(txt, 1):
            if re.search(r"MARK SCHEMES|MODEL ANSWERS|EXEMPLAR", page, re.I):
                continue
            rm = re.search(r"Mock Paper\s+(\d+)\s+•\s+Reading Questions", page)
            if rm:
                mp = int(rm.group(1))
                reading_pages.setdefault(mp, pno)
                for mk in re.finditer(r"\[(\d+)\s+Marks?\]", page, re.I):
                    reading_totals[mp] += int(mk.group(1))
            wm = re.search(r"Mock Paper\s+(\d+)\s+•\s+Writing Task\s+([12])\b(?!.*Continuation)", page)
            if wm:
                mp = int(wm.group(1))
                t_idx = int(wm.group(2)) - 1
                writing_pages.setdefault(mp, pno)
                tm = re.search(r"Target Marks:\s*(\d+)\s*Marks", page)
                if tm:
                    writing_totals[mp][t_idx] = int(tm.group(1))
        for mp, (t1, t2) in sorted(writing_totals.items()):
            if t1 != 21 or t2 != 15:
                flags[writing_pages[mp]].append(
                    f"MOCK_MARKS: English Mock {mp} Writing Task1={t1} (exp 21), Task2={t2} (exp 15)"
                )
        for mp, rtot in sorted(reading_totals.items()):
            if rtot != 35:
                tag = "MOCK_MARKS" if strict_reading else "READING_MARKS_WARN"
                flags[reading_pages[mp]].append(
                    f"{tag}: English Mock {mp} Reading={rtot} (exp 35)"
                )

    elif "english_reading_level_1" in pdf_lower or "english_reading_level_2" in pdf_lower:
        exp_r = 30 if "level_1" in pdf_lower else 35
        reading_totals = defaultdict(int)
        reading_pages = {}
        for pno, page in enumerate(txt, 1):
            if re.search(r"MARK SCHEME|SOLUTION|EXEMPLAR|RUBRIC", page, re.I):
                continue
            mm = re.search(r"Mock\s+([12])\s+•", page)
            if mm and "Official Reading Mock Examination" not in page:
                mp = int(mm.group(1))
                reading_pages.setdefault(mp, pno)
                for mk in re.finditer(r"\((\d+)\s+marks?\)", page, re.I):
                    reading_totals[mp] += int(mk.group(1))
        for mp, rtot in sorted(reading_totals.items()):
            if rtot != exp_r:
                tag = "MOCK_MARKS" if strict_reading else "READING_MARKS_WARN"
                flags[reading_pages[mp]].append(
                    f"{tag}: Reading Mock {mp} total={rtot} (exp {exp_r})"
                )


def check_index_pages(txt, flags):
    """Verify Index page numbers match actual topic/content pages."""
    stop = {"and", "the", "for", "with", "of", "in", "on", "to", "from", "all", "by", "data", "guide", "unit", "part"}
    for pno, page in enumerate(txt, 1):
        if "TOPIC INDEX" not in page.upper() and "SUBJECT & GRAMMAR INDEX" not in page.upper():
            continue
        # Parse `Label ..... 123` pairs across columns (avoid matching hyphenated numbers like 24-Hour or footers)
        body_lines = [l for l in page.splitlines() if "masterfunctionalskills.co.uk" not in l.lower()]
        for line in body_lines:
            for m in re.finditer(r"([A-Za-z][A-Za-z0-9 &,/()'-]{3,42}?)[ \t]{2,}(?:p\.?\s*)?(\d{1,3})(?![-\w])", line):
                term = m.group(1).strip()
                target_p = int(m.group(2))
                if target_p < 1 or target_p > len(txt):
                    flags[pno].append(f"INDEX_CHECK: '{term}' points to out-of-range p.{target_p}")
                    continue
                kws = [w.lower() for w in re.findall(r"[A-Za-z]{4,}", term) if w.lower() not in stop]
                if not kws:
                    continue
                window = "\n".join(txt[max(0, target_p - 2) : min(len(txt), target_p + 2)]).lower()
                if not any(kw[:5] in window for kw in kws):
                    flags[pno].append(
                        f"INDEX_CHECK: '{term}' -> p.{target_p} (none of {kws} found near p.{target_p})"
                    )


def audit(pdf, strict_reading=False):
    txt = pages_text(pdf)
    n = len(txt)
    flags = defaultdict(list)
    seen = []
    sent_pages = defaultdict(set)
    pdf_lower = pdf.lower()

    for i, t in enumerate(txt, 1):
        if i in (1, 2, n):
            continue
        body_lines = [l for l in t.splitlines() if l.strip()]
        body = "\n".join(body_lines[1:-1]) if len(body_lines) > 2 else t  # drop running head/foot
        for pat in FILLER:
            for l in body.splitlines():
                if re.search(pat, l.strip(), re.I):
                    flags[i].append(f"FILLER: {l.strip()[:110]}")
        for l in body.splitlines():
            if DUP_PREFIX_RX.search(l):
                flags[i].append(f"DUP_PREFIX: {l.strip()[:110]}")
            for um in US_IZE_RX.finditer(l):
                w = um.group(1)
                if w.lower() == "practize":
                    continue
                flags[i].append(f"UK_SPELL: '{w}' in '{l.strip()[:90]}'")

        words = re.findall(r"[A-Za-z']{2,}", body)
        if len(words) < 45 and not FRAME_HINTS.search(body):
            flags[i].append(f"THIN: only {len(words)} words")
        nb = norm(body)
        if len(nb) > 200:
            for j, prev in seen:
                if (
                    abs(len(prev) - len(nb)) < 0.1 * len(nb)
                    and SequenceMatcher(None, prev, nb).quick_ratio() > 0.95
                    and SequenceMatcher(None, prev, nb).ratio() > 0.93
                ):
                    flags[i].append(f"DUP: ~same as page {j}")
                    break
            seen.append((i, nb))
        for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", body)):
            s = s.strip()
            if len(s) > 60:
                sent_pages[norm(s)].add(i)
        if "maths" in pdf_lower or "mock_pack_maths" in pdf_lower:
            for l in body.splitlines():
                m = re.match(r"\s*(Q(uestion)?\s*\d+[a-z]?[.:)]|\d+[a-z]?[.)])\s+(.{25,})", l)
                if m and not re.search(r"\d", m.group(3)) and "?" in l:
                    flags[i].append(f"NO_NUM: {l.strip()[:100]}")

    for s, ps in sent_pages.items():
        if len(ps) >= 4:
            flags[min(ps)].append(f"REPEAT x{len(ps)} pages {sorted(ps)[:8]}: {s[:90]}")

    check_maths_mocks(pdf_lower, txt, flags)
    check_english_mocks(pdf_lower, txt, flags, strict_reading=strict_reading)
    check_index_pages(txt, flags)
    return n, flags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict-reading", action="store_true", help="Treat Reading mock mark mismatches as hard errors")
    ap.add_argument("pdfs", nargs="+")
    args = ap.parse_args()

    bad = False
    for pdf in args.pdfs:
        n, flags = audit(pdf, strict_reading=args.strict_reading)
        hard = sum(1 for v in flags.values() for f in v if f.startswith(HARD_PREFIXES))
        soft = sum(1 for v in flags.values() for f in v if not f.startswith(HARD_PREFIXES))
        print(f"\n=== {pdf}  ({n} pages)  hard={hard} soft={soft}")
        for p in sorted(flags):
            for f in flags[p]:
                print(f"  p{p}: {f}")
        bad |= hard > 0
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
