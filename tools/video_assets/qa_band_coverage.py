#!/usr/bin/env python3
"""
Gate: does the walkthrough show every line of the model answer at least once?

For each scene that pastes a model-answer band, collect the band's page rectangle.
For every text line on that page (between the first and last answer line), check
that at least one band contains it completely. Anything outside every band is
invisible in the video, which is what "the answer is cut off" means in practice.

    python3 qa_band_coverage.py <scenes.py> --pdf <model-solutions.pdf> --pages 6,7,10,11

The scene file is parsed for `paper_scene(c, MS, <page>, (<x0>, <y0>, <x1>, <y1>))`.
Only bands whose page matches are considered.
"""
import argparse
import re
import sys

import pymupdf

HAND = ("Kalam", "Caveat")


def all_paper_scenes(path):
    src = open(path, encoding="utf-8").read()
    pat = re.compile(
        r"paper_scene\(\s*c\s*,\s*([A-Z0-9_]+)\s*,\s*(\d+)\s*,\s*"
        r"\(([\d.]+),\s*([\d.]+),\s*([\d.]+),\s*([\d.]+)\)"
        r"([^)]*(?:\([^)]*\)[^)]*)*)\)"
    )
    out = []
    for m in re.finditer(pat, src):
        doc_key = m.group(1)
        page = int(m.group(2))
        rect = tuple(float(m.group(i)) for i in range(3, 7))
        tail = m.group(7) or ""
        is_overview = bool(re.search(r"\ballow_overview\s*=\s*True\b", tail))
        bw = max(1.0, rect[2] - rect[0])
        bh = max(1.0, rect[3] - rect[1])
        scale = min(1320.0 / bw, 868.0 / bh)
        out.append((doc_key, page, rect, scale, is_overview))
    return out


def bands_from_spec(path, doc_key="MS"):
    out = {}
    for dk, page, rect, _, _ in all_paper_scenes(path):
        if dk == doc_key:
            out.setdefault(page, []).append(rect)
    return out


def answer_lines(pdf, page_no):
    doc = pymupdf.open(pdf)
    lines = []
    for b in doc[page_no - 1].get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            txt = "".join(s["text"] for s in l["spans"]).strip()
            fonts = "".join(s.get("font", "") for s in l["spans"])
            if txt and any(h in fonts for h in HAND):
                lines.append((l["bbox"], txt))
    return sorted(lines, key=lambda x: x[0][1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--pages", default="")
    ap.add_argument("--min-scale", type=float, default=2.25)
    a = ap.parse_args()

    scenes = all_paper_scenes(a.spec)
    low_zoom = 0
    print(f"Zoom check (PAPER_DOC_BOX 1320x868, min_scale={a.min_scale:.2f} px/pt):")
    for dk, page, rect, scale, is_overview in scenes:
        bw = rect[2] - rect[0]
        bh = rect[3] - rect[1]
        tag = "OVERVIEW" if is_overview else ("OK" if scale >= a.min_scale else "TOO_SMALL")
        print(f"  {dk} p{page:<2d} ({bw:.0f}x{bh:.0f} pt) -> {scale:.2f} px/pt [{tag}]")
        if not is_overview and scale < a.min_scale:
            low_zoom += 1

    bands = bands_from_spec(a.spec)
    pages = [int(p) for p in a.pages.split(",")] if a.pages else sorted(bands)
    missing_total = 0
    for page in pages:
        lines = answer_lines(a.pdf, page)
        if not lines:
            continue
        pb = bands.get(page, [])
        if not pb:
            print(f"page {page}: {len(lines)} answer lines and NO band - invisible")
            missing_total += len(lines)
            continue
        missing = []
        for bb, txt in lines:
            shown = any(b[1] <= bb[1] + 1 and bb[3] <= b[3] + 1 and b[0] <= bb[0] + 1 and bb[2] <= b[2] + 1
                        for b in pb)
            if not shown:
                missing.append(txt)
        status = "OK" if not missing else "MISSING"
        print(f"page {page}: {len(lines)} answer lines, {len(pb)} band(s) -> {status}")
        for t in missing:
            print(f"    not fully inside any band: {t[:70]!r}")
        missing_total += len(missing)
    ok = (missing_total == 0 and low_zoom == 0)
    if ok:
        print("\nPASS - every answer line is shown and all reading bands meet zoom floor")
    else:
        print(f"\nFAIL - {missing_total} missing line(s), {low_zoom} low-zoom band(s)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
