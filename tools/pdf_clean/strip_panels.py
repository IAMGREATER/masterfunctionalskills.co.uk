#!/usr/bin/env python3
"""
Remove an orphaned assessment panel (vector art only) from a model-solution page.

After the panel's text is removed, its blue header bar and white boxes remain as
line art and can sit on top of the last lines of the answer. This strips line art
inside a region while keeping every text character.

    python3 strip_panels.py in.pdf out.pdf --pages=7:480-720,11:380-600 [--apply]
"""
import sys
import pymupdf


def main(path, out_path, regions, apply=False):
    doc = pymupdf.open(path)
    for pno, (y0, y1) in regions.items():
        page = doc[pno - 1]
        rect = pymupdf.Rect(58, y0, 548, y1)
        page.add_redact_annot(rect)
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                              graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,
                              text=pymupdf.PDF_REDACT_TEXT_NONE)
        print(f"page {pno}: cleared line art in y {y0}-{y1}")
    if apply:
        doc.save(out_path, garbage=3, deflate=True)
        print("wrote", out_path)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    apply = "--apply" in sys.argv
    regions = {}
    for a in sys.argv[1:]:
        if a.startswith("--pages="):
            for chunk in a.split("=", 1)[1].split(","):
                pno, rng = chunk.split(":")
                y0, y1 = rng.split("-")
                regions[int(pno)] = (float(y0), float(y1))
    main(args[0], args[1], regions, apply)
