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


def bands_from_spec(path, doc_key="MS"):
    pat = re.compile(r"paper_scene\(c,\s*%s,\s*(\d+),\s*\(([\d.]+),\s*([\d.]+),\s*([\d.]+),\s*([\d.]+)\)" % doc_key)
    out = {}
    for m in re.finditer(pat, open(path, encoding="utf-8").read()):
        page = int(m.group(1))
        out.setdefault(page, []).append(tuple(float(m.group(i)) for i in range(2, 6)))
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
    a = ap.parse_args()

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
    print("\nPASS - every answer line is shown" if not missing_total else f"\nFAIL - {missing_total} line(s) never fully visible")
    return 0 if not missing_total else 1


if __name__ == "__main__":
    sys.exit(main())
