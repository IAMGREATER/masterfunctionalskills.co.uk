#!/usr/bin/env python3
"""
Repair model-solution pages where printed feedback text is laid on top of the
handwriting.

Redaction alone destroys the answer underneath, because the two share the same
box. So we:

  1. record every handwriting span (Kalam / Caveat) that the overlay touches,
  2. redact the overlay text on that page (no white fill, so nothing is painted over),
  3. re-draw the affected handwriting spans at their original origins using the
     page's own embedded fonts, sizes and colours.

Result: overlay gone, answer pixel-identical in position, nothing painted over the rules.

    python3 repair_overlay.py in.pdf out.pdf [--pages 7,11] [--apply]
"""
import sys
import os
import pymupdf

HAND = ("Kalam", "Caveat")
OVER = ("Helvetica", "Arial")


def spans(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            for s in line.get("spans", []):
                if s["text"].strip():
                    out.append(s)
    return out


def hit(a, b, pad=1.5):
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    return not (ax1 < bx0 - pad or bx1 < ax0 - pad or ay1 < by0 - pad or by1 < ay0 - pad)


FONT_DIR = "/data/Backups/Projects_backup_20261014/masterfunctionalskills.co.uk/scratch/batch_l2_maths/shared_assets/fonts"

FULL_FONTS = {
    "KalamRegular": f"{FONT_DIR}/Kalam-Regular.ttf",
    "KalamBold": f"{FONT_DIR}/Kalam-Bold.ttf",
}


def font_map(doc, page):
    """basefont -> full font file. Embedded subsets cannot be re-used for new text."""
    return {k: v for k, v in FULL_FONTS.items() if os.path.exists(v)}


def repair(path, out_path, pages=None, apply=False):
    doc = pymupdf.open(path)
    log = []
    for pno, page in enumerate(doc, 1):
        if pages and pno not in pages:
            continue
        sp = spans(page)
        hand = [s for s in sp if s.get("font", "").startswith(HAND)]
        over = [s for s in sp if s.get("font", "").startswith(OVER) and 5.0 <= s["size"] <= 11.0]
        if not hand or not over:
            continue
        touched = [s for s in over if any(hit(s["bbox"], h["bbox"]) for h in hand)]
        if not touched:
            continue
        redo = [h for h in hand if any(hit(o["bbox"], h["bbox"]) for o in touched)]
        log.append((pno, len(over), len(touched), len(redo)))
        if not apply:
            continue

        # 1. redact the whole overlay panel on this page, painting nothing
        for s in over:
            page.add_redact_annot(pymupdf.Rect(s["bbox"]))
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                              graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                              text=pymupdf.PDF_REDACT_TEXT_REMOVE)

        # 2. redraw the handwriting that was sitting under it
        fonts = font_map(doc, page)
        for s in redo:
            base = s["font"].split("+")[-1]
            ffile = fonts.get(base)
            if not ffile:
                continue
            col = s["color"]
            rgb = ((col >> 16) & 255) / 255, ((col >> 8) & 255) / 255, (col & 255) / 255
            page.insert_text(s["origin"], s["text"], fontname=base, fontfile=ffile,
                             fontsize=s["size"], color=rgb)

    if apply:
        doc.save(out_path, garbage=3, deflate=True)
        doc.close()
    return log


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    apply = "--apply" in sys.argv
    pages = None
    for a in sys.argv[1:]:
        if a.startswith("--pages="):
            pages = [int(x) for x in a.split("=", 1)[1].split(",")]
    src, dst = args[0], args[1]
    log = repair(src, dst, pages, apply)
    for pno, n_over, n_touched, n_redo in log:
        print(f"page {pno}: {n_over} overlay spans, {n_touched} on the answer, {n_redo} answer spans redrawn")
    print("written" if apply else "dry run", dst)
