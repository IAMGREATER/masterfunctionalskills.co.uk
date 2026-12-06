#!/usr/bin/env python3
"""
Build a draft paper manifest from a question paper PDF.

    python3 build_manifest.py --pdf QP.pdf --mode edexcel \
        --board Edexcel --subject maths --level 2 --series "Past Paper 10" \
        --section "Section A (Non-Calculator)" --exam-duration 25 --video-duration 808 \
        --total-marks 16 --id edexcel-maths-l2-past-paper-10-section-a \
        --out manifests/edexcel-maths-l2-past-paper-10-section-a.json

Modes
  edexcel : per-question totals, lines like "(Total for Question 3 is 4 marks)"
  blocks  : "Qn" blocks with "(n marks)" lines (City & Guilds style)

The manifest is written with status "draft": marks, pages and timings are filled in,
boxes are left for the box-picker, and validate.py will pass with warnings.
"""
import argparse
import json
import re
import subprocess
import sys

AVG_READING_WEIGHT = 1.5  # extra "marks" of credit per question so short questions still get time


def pdf_text(path):
    return subprocess.run(["pdftotext", "-layout", path, "-"],
                          capture_output=True, text=True).stdout


def page_of(pages, needle_re, start=0):
    for i, p in enumerate(pages, 1):
        if re.search(needle_re, p, re.M):
            return i
    return None


def parse_edexcel(text, pages):
    qs = []
    for m in re.finditer(r"\(Total for Question (\d{1,2}) is (\d{1,2}) marks?\)", text):
        label = f"Q{int(m.group(1))}"
        marks = int(m.group(2))
        page = page_of(pages, rf"^\s*{int(m.group(1))}\s*$")
        qs.append({"label": label, "page": page, "marks": marks})
    return qs


def parse_blocks(text, pages):
    parts = re.split(r"(?m)^\s*(Q\d{1,2})\b", text)
    qs, cur = [], None
    for chunk in parts:
        if re.fullmatch(r"Q\d{1,2}", chunk or ""):
            cur = chunk
            continue
        if cur and chunk:
            marks = re.findall(r"\((\d+)\s*marks?\)", chunk)
            if marks:
                qs.append({"label": cur, "page": page_of(pages, rf"^\s*{cur}\b"), "marks": int(marks[0])})
                cur = None
    return qs


def distribute(qs, video_duration_sec):
    weights = [AVG_READING_WEIGHT + q["marks"] for q in qs]
    pool = video_duration_sec * 0.93  # leave room for intro and summary
    total_w = sum(weights)
    for q, w in zip(qs, weights):
        q["time_budget_sec"] = round(pool * w / total_w)
    # fix rounding drift on the last question
    drift = round(pool) - sum(q["time_budget_sec"] for q in qs)
    qs[-1]["time_budget_sec"] += drift


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--mode", choices=["edexcel", "blocks"], default="edexcel")
    ap.add_argument("--board", required=True)
    ap.add_argument("--subject", required=True)
    ap.add_argument("--level", type=int, required=True)
    ap.add_argument("--series", required=True)
    ap.add_argument("--section", required=True)
    ap.add_argument("--source", default="original board PDF")
    ap.add_argument("--exam-duration", type=int, required=True, help="minutes printed on the cover")
    ap.add_argument("--video-duration", type=int, required=True, help="target walkthrough length, seconds")
    ap.add_argument("--total-marks", type=int, required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--pages", default="", help="restrict to a page range, e.g. 3-9")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    text = pdf_text(a.pdf)
    pages = text.split("\f")
    page_offset = 0
    if a.pages:
        lo, _, hi = a.pages.partition("-")
        lo, hi = int(lo), int(hi or lo)
        pages = pages[lo-1:hi]
        text = "\f".join(pages)
        page_offset = lo - 1
    qs = parse_edexcel(text, pages) if a.mode == "edexcel" else parse_blocks(text, pages)
    for q in qs:
        if q["page"]:
            q["page"] += page_offset

    if not qs:
        sys.exit(f"no questions found in {a.pdf} using mode '{a.mode}'")

    total = sum(q["marks"] for q in qs)
    if total != a.total_marks:
        sys.exit(f"parsed {len(qs)} questions worth {total} marks, but --total-marks is {a.total_marks}. "
                 f"Fix the parse before writing the manifest.")

    distribute(qs, a.video_duration)
    manifest = {
        "id": a.id,
        "board": a.board,
        "subject": a.subject,
        "level": a.level,
        "series": a.series,
        "section": a.section,
        "source": a.source,
        "source_pdf": a.pdf[a.pdf.find("assets/"):] if "assets/" in a.pdf else a.pdf,
        "exam_duration_min": a.exam_duration,
        "video_duration_sec": a.video_duration,
        "total_marks": a.total_marks,
        "status": "draft",
        "questions": [{"label": q["label"], "page": q["page"], "marks": q["marks"],
                       "question_box": None, "answer_box": None,
                       "time_budget_sec": q["time_budget_sec"]} for q in qs],
    }
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")
    print(f"wrote {a.out}: {len(qs)} questions, {total} marks, "
          f"{sum(q['time_budget_sec'] for q in qs)}s of question time in a {a.video_duration}s video")


if __name__ == "__main__":
    main()
