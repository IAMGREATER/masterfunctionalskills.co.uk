# strip_watermark.py — remove publisher watermarks from exam pages

Some source papers and model-solution pages carry a pale grey diagonal publisher
watermark (NCFE prints "Parker"; some others print "PRA"). It shows through in
every video frame, which looks amateurish and gives away that the page is a copy.

The watermark and the ruled writing lines are the same grey, so a colour threshold
alone cannot separate them. They differ in **thickness**:

| | thickness |
|---|---|
| ruled writing line | 1–3 px tall |
| watermark stroke | 15–40 px thick |

So: walk each column, find vertical runs of "light grey", and whiten any run taller
than 6 px. Lines survive; the watermark disappears. Tested on
`NCFE_Functional_Skills_English_Level_2_Writing_Practice_Paper_Model_Solutions.pdf`
page 6 at 200 dpi — watermark fully removed, rules and handwriting untouched.

## Use

```python
from PIL import Image
from strip_watermark import strip_watermark

page = Image.open("page6.png").convert("RGB")
clean = strip_watermark(page)          # returns a new image
```

Tuning: `lo` / `hi` set what counts as light grey (default 150–240), `col_run` is the
thickness threshold (default 6 px). Raise `col_run` if a very thick ruled line is
being eaten; lower it if a thin part of the watermark survives.

## Where it plugs in

The mock walkthrough engine renders paper bands with `pdftoppm` (or `pymupdf`); run
the band through `strip_watermark` before pasting it onto the board. It is cheap
(~0.2 s for a 1650×1650 band) and idempotent.
