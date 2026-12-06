#!/usr/bin/env python3
"""
Remove stray overlay text that is printed on top of the handwriting in an MFS
model-solution PDF.

Some model solutions were built on a marked-up base page, so a feedback line
("Clearly addresses staff, visitor & local impacts…", "Zero spelling errors…")
sits across the answer itself. The handwriting is set in Kalam / Caveat; the
overlay is Helvetica. This tool redacts only the Helvetica spans that overlap a
handwriting span, leaving the assessment panel and the rest of the page alone.

    python3 purge_overlap_text.py in.pdf [--out out.pdf] [--apply]

Without --apply it reports what it would remove.
"""
import sys
import shutil
import pymupdf

HAND_FONTS = ("Kalam", "Caveat")
WHOLE_PANEL = "--whole-panel" in sys.argv
OVERLAY_FONTS = ("Helvetica", "Arial")


def spans(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            for s in line.get("spans", []):
                if s["text"].strip():
                    out.append(s)
    return out


def overlap(a, b, pad=2.0):
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    return not (ax1 < bx0 - pad or bx1 < ax0 - pad or ay1 < by0 - pad or by1 < ay0 - pad)


def process(path, out_path, apply=False):
    doc = pymupdf.open(path)
    report = []
    for pno, page in enumerate(doc, 1):
        sp = spans(page)
        hand = [s["bbox"] for s in sp if s.get("font", "").startswith(HAND_FONTS)]
        if not hand:
            continue
        kills = []
        overlays = [s for s in sp if s.get("font", "").startswith(OVERLAY_FONTS)
                    and 5.0 <= s["size"] <= 11.0]
        touched = [s for s in overlays if any(overlap(s["bbox"], h) for h in hand)]
        if touched and WHOLE_PANEL:
            # the panel physically sits on the answer, so take the whole panel
            kills = overlays
        else:
            kills = touched
        for s in kills:
            report.append((pno, round(s["size"], 1), font_of(s), s["text"][:70]))
            if apply:
                page.add_redact_annot(pymupdf.Rect(s["bbox"]), fill=(1, 1, 1))
        if apply and kills:
            page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                                  graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                                  text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    if apply:
        doc.save(out_path, garbage=3, deflate=True)
        doc.close()
    return report


def font_of(s):
    return s.get("font", "")[:18]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    apply = "--apply" in sys.argv
    src = args[0]
    dst = args[1] if len(args) > 1 else src.replace(".pdf", " CLEAN.pdf")
    if apply:
        backup = src.replace(".pdf", " ORIGINAL.pdf")
        shutil.copy2(src, backup)
        print("backup ->", backup)
    rep = process(src, dst, apply=apply)
    print(f"{len(rep)} overlay span(s) found")
    for r in rep:
        print("   page %d  %.1fpt  %-18s %r" % r)
    if apply:
        print("wrote", dst)
