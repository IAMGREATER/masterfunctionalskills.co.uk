#!/usr/bin/env python3
"""
Remove a pale grey diagonal publisher watermark from an exam page while keeping the
ruled writing lines.

The watermark and the rules are usually the same grey, so a colour threshold cannot
separate them. They differ in thickness: a ruled line is 1-3 px tall, a watermark
stroke is 15-40 px thick. So we walk each column, measure the vertical run of
"light grey", and whiten runs taller than `col_run`.

    python3 strip_watermark.py in.png out.png [--col-run 6]

In code:

    from strip_watermark import strip_watermark
    clean = strip_watermark(page_image)
"""
import sys


def strip_watermark(im, lo=150, hi=240, col_run=6, tol=8):
    im = im.convert("RGB")
    w, h = im.size
    px = im.load()
    out = im.copy()
    op = out.load()
    removed = 0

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
                removed += (y - y0)
    return out, removed


if __name__ == "__main__":
    from PIL import Image
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    col_run = 6
    for a in sys.argv[1:]:
        if a.startswith("--col-run"):
            col_run = int(a.split("=", 1)[1] if "=" in a else sys.argv[sys.argv.index(a) + 1])
    if len(args) < 2:
        sys.exit(__doc__)
    src, dst = args[0], args[1]
    clean, n = strip_watermark(Image.open(src), col_run=col_run)
    clean.save(dst)
    print(f"{src} -> {dst}  ({n} px whitened)")
