#!/usr/bin/env python3
"""Prototype ONE frame of the rebuilt NCFE L2 Writing walkthrough (paper-first standard)."""
import subprocess, sys, os
sys.path.insert(0, "/data/mfs_v2")
import mfs_board_engine as be
from PIL import Image

REPO = "/home/subi/Nextcloud/Projects/masterfunctionalskills.co.uk"
MS = f"{REPO}/assets/downloads/past-papers/ncfe/english/l2/NCFE_Functional_Skills_English_Level_2_Writing_Practice_Paper_Model_Solutions.pdf"
OUT = "/tmp/opencode/proto_frame.png"

# ---- rasterise a band of a PDF page (points) and return a PIL image ----
def pdf_band(pdf, page_no, band_pts, dpi=200):
    scale = dpi / 72.0
    x0, y0, x1, y1 = [int(v * scale) for v in band_pts]
    tmp = "/tmp/opencode/_band"
    subprocess.run(["pdftoppm", "-f", str(page_no), "-l", str(page_no), "-r", str(dpi),
                    "-png", "-singlefile", pdf, tmp], check=True)
    im = Image.open(tmp + ".png").convert("RGB")
    return strip_watermark(im.crop((x0, y0, x1, y1)))


def strip_watermark(im, lo=150, hi=240, col_run=6, tol=8):
    """Remove a light-grey diagonal publisher watermark, keep 1-3 px ruled lines."""
    px = im.load()
    w, h = im.size
    out = im.copy()
    op = out.load()
    def grey(p):
        r, g, b = p
        return abs(r - g) <= tol and abs(g - b) <= tol and lo <= r <= hi
    for x in range(w):
        y = 0
        while y < h:
            if not grey(px[x, y]):
                y += 1
                continue
            y0 = y
            while y < h and grey(px[x, y]):
                y += 1
            if (y - y0) > col_run:
                for yy in range(y0, y):
                    op[x, yy] = (255, 255, 255)
    return out

def card_shadow(c, box, radius=18):
    c.d.rounded_rectangle(box, radius=radius, fill=be.WHITE, outline=be.CARD_LINE, width=3)

c = be.Canvas()
be.HEADER_LABEL = "NCFE L2 Writing · Practice"
be.header(c, "Activity 1 · Report: Title, To/From/Date & Introduction")
be.board(c)

# --- real model-answer page band on the left ---
band = pdf_band(MS, 6, (40, 60, 560, 560))
bx0, by0, bx1, by1 = 90, 118, 830, 950
card_shadow(c, (bx0 - 14, by0 - 14, bx1 + 14, by1 + 14))
mh = by1 - by0
w = int(band.width * (mh / band.height))
if w > (bx1 - bx0):
    w = bx1 - bx0
    h = int(band.height * (w / band.width))
    y = by0 + (mh - h) // 2
    c.img.paste(band.resize((w, h), Image.LANCZOS), (bx0, y))
else:
    x = (bx0 + bx1) // 2 - w // 2
    c.img.paste(band.resize((w, mh), Image.LANCZOS), (x, by0))

# --- three tight callouts on the right (no empty box) ---
rows = [
    ("1 · Neutral title", "No 'Hello' or 'Dear Sir'. A title that says what the report is about.", be.BLUE_A),
    ("2 · To / From / Date", "Written like a memo, so the reader knows who it is for and when.", be.GOLD_T),
    ("3 · Semicolon", "It joins two related ideas: the staff numbers, then the shortage.", be.EMERALD),
]
x0, y0, x1 = 880, 150, 1840
for i, (head, body, col) in enumerate(rows):
    top = y0 + i * 250
    c.d.rounded_rectangle([x0, top, x1, top + 210], radius=16, fill=be.WHITE, outline=be.CARD_LINE, width=3)
    c.d.rounded_rectangle([x0, top, x0 + 12, top + 210], radius=6, fill=col)
    c.text((x0 + 44, top + 44), head, 34, "Bold", col, "board", raw=True)
    words = body.split()
    line, lines = "", []
    for wd in words:
        t = (line + " " + wd).strip()
        if c.tw(t, 28, "Regular", raw=True) > (x1 - x0 - 90):
            lines.append(line); line = wd
        else:
            line = t
    lines.append(line)
    yy = top + 100
    for ln in lines[:3]:
        c.text((x0 + 44, yy), ln, 28, "Regular", be.NAVY, "board", raw=True)
        yy += 40

# --- caption bar ---
cap = "A report opens with a neutral title, a To/From/Date line, then Section 1."
c.d.rectangle([0, 996, be.W, be.H], fill=be.HEAD_BG)
c.d.line([0, 996, be.W, 996], fill="#1e3a8a", width=2)
c.text((48, 1024), cap, 24, "Regular", be.WHITE, "caption", raw=True)

c.img.save(OUT)
print("wrote", OUT)
