#!/usr/bin/env python3
"""Build freemium SAMPLE revision-card PDFs (first 5 cards per subject/level).

The full printable decks are a paid membership benefit (sold as physical cards /
future app rental). Public downloads are watermarked sample booklets showing the
first 5 cards of each deck, so visitors can see the quality before buying.

Mirrors the book-sample approach in build_sample_book_publications.py.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import generate_overhauled_cards as g  # noqa: E402

DOWNLOADS = os.path.join(HERE, "assets", "downloads")
ARCHIVE = "/data/mfs-full-books"

# Number of free sample cards per deck (user asked for 3-5).
SAMPLE_PER_DECK = 5

SAMPLE_WATERMARK_CSS = """
    .sample-watermark {
      position: fixed;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%) rotate(-28deg);
      font-size: 56px;
      font-weight: 900;
      letter-spacing: 6px;
      color: rgba(13, 20, 40, 0.10);
      border: 6px solid rgba(13, 20, 40, 0.10);
      border-radius: 18px;
      padding: 18px 42px;
      pointer-events: none;
      z-index: 9999;
      white-space: nowrap;
      text-transform: uppercase;
    }
    .sample-banner {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      background: #0f172a;
      color: #ffffff;
      text-align: center;
      font-size: 10px;
      font-weight: 700;
      padding: 5px 10px;
      letter-spacing: 0.5px;
      z-index: 9999;
    }
"""


def stamp_sample(html: str, label: str) -> str:
    """Inject a SAMPLE watermark + banner into a card-set HTML document."""
    style = f"<style>\n{SAMPLE_WATERMARK_CSS}\n  </style>"
    if "</head>" in html:
        html = html.replace("</head>", style + "\n</head>", 1)
    body_marker = "<body>"
    watermark = (
        f'<div class="sample-watermark">Free Sample</div>\n'
        f'<div class="sample-banner">FREE SAMPLE — {label}. '
        "Full deck available with the physical cards / membership. masterfunctionalskills.co.uk</div>"
    )
    if body_marker in html:
        html = html.replace(body_marker, body_marker + "\n" + watermark, 1)
    return html


def build_samples():
    g.apply_tight_viewboxes()

    deck_filters = [
        ("maths_l2", lambda c: c["subject"] == "maths" and c["level"] == "l2", "Maths Level 2"),
        ("maths_l1", lambda c: c["subject"] == "maths" and c["level"] == "l1", "Maths Level 1"),
        ("english_l2", lambda c: c["subject"] == "english" and c["level"] == "l2", "English Level 2"),
        ("english_l1", lambda c: c["subject"] == "english" and c["level"] == "l1", "English Level 1"),
        ("digital_skills", lambda c: c["subject"] == "digital" and c["level"] != "e3", "Digital Skills"),
        ("entry_level_3", lambda c: c["level"] == "e3", "Entry 3"),
    ]

    os.makedirs(DOWNLOADS, exist_ok=True)
    os.makedirs(ARCHIVE, exist_ok=True)

    made = []
    for key, filter_fn, label in deck_filters:
        subset = [c for c in g.OVERHAULED_CARDS if filter_fn(c)]
        if not subset:
            continue
        sample = subset[:SAMPLE_PER_DECK]
        deck_meta = g.DECK_METADATA.get(key)

        a6_html = stamp_sample(
            g.render_a6_individual_html(sample, f"{label} Revision Cards — Free Sample", deck_meta),
            f"{label} — first {len(sample)} cards",
        )
        a4_html = stamp_sample(
            g.render_a4_4up_imposition_html(sample, f"{label} Revision Cards — Free Sample", deck_meta),
            f"{label} — first {len(sample)} cards",
        )

        a6_pdf = os.path.join(DOWNLOADS, f"MasterFunctionalSkills_Revision_Cards_{key}_A6_Sample.pdf")
        a4_pdf = os.path.join(DOWNLOADS, f"MasterFunctionalSkills_Revision_Cards_{key}_Sample.pdf")
        g.compile_pdf(a6_html, a6_pdf)
        g.compile_pdf(a4_html, a4_pdf)
        made.append((a6_pdf, a4_pdf))

    # Also a combined "master" sample (5 cards across a few decks to show breadth)
    combined = []
    for key, filter_fn, _label in deck_filters:
        subset = [c for c in g.OVERHAULED_CARDS if filter_fn(c)]
        combined += subset[:SAMPLE_PER_DECK]
    master_meta = g.DECK_METADATA["all_cards"]
    master_a6 = stamp_sample(
        g.render_a6_individual_html(combined, "Master Functional Skills Revision Cards — Free Sample", master_meta),
        f"all decks — {len(combined)} sample cards",
    )
    master_a4 = stamp_sample(
        g.render_a4_4up_imposition_html(combined, "Master Functional Skills Revision Cards — Free Sample", master_meta),
        f"all decks — {len(combined)} sample cards",
    )
    ma6 = os.path.join(DOWNLOADS, "MasterFunctionalSkills_Visual_Postcard_Cards_A6_Sample.pdf")
    ma4 = os.path.join(DOWNLOADS, "MasterFunctionalSkills_Visual_Postcard_Cards_Sample.pdf")
    g.compile_pdf(master_a6, ma6)
    g.compile_pdf(master_a4, ma4)
    made.append((ma6, ma4))

    print(f"\n✓ Generated {len(made)} sample PDFs (watermarked, first {SAMPLE_PER_DECK} cards per deck).")
    return made


def archive_full_pdfs():
    """Move full-deck printable PDFs out of public downloads into /data archive."""
    full_names = []
    for name in os.listdir(DOWNLOADS):
        if not name.endswith(".pdf"):
            continue
        if "Revision_Cards" in name or "Visual_Postcard" in name:
            if "_Sample.pdf" not in name:
                full_names.append(name)
    moved = 0
    for name in full_names:
        src = os.path.join(DOWNLOADS, name)
        dst = os.path.join(ARCHIVE, name)
        shutil.move(src, dst)
        moved += 1
        print(f"  archived full PDF -> {dst}")
    print(f"✓ Archived {moved} full-deck PDFs to {ARCHIVE} (only samples remain public).")


if __name__ == "__main__":
    build_samples()
    archive_full_pdfs()
