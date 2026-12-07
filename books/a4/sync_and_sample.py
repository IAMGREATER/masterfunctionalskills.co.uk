#!/usr/bin/env python3
"""
Sync rebuilt MFS A4 full PDFs to /data/mfs-full-books/ and ~/Documents/ (matching SHA-256),
remove full paid PDFs from assets/downloads/, and generate clean 14-page SAMPLE-watermarked
preview PDFs in assets/downloads/ (pages 1-13 + back cover).
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

import pymupdf as fitz

PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
DOWNLOADS_DIR = PROJECT_DIR / "assets" / "downloads"
FULL_DIR = Path("/data/mfs-full-books")
DOCS_DIR = Path("/home/subi/Documents")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def make_14p_sample(full_pdf: Path, sample_pdf: Path) -> None:
    src = fitz.open(full_pdf)
    n = len(src)
    out = fitz.open()
    keep = list(range(min(13, max(0, n - 1))))
    if n >= 1:
        keep.append(n - 1)
    for idx in keep:
        out.insert_pdf(src, from_page=idx, to_page=idx)

    # Stamp light semi-transparent diagonal SAMPLE on interior preview pages (skip front & back covers)
    for pi in range(1, len(out) - 1):
        pg = out[pi]
        r = pg.rect
        cx, cy = r.width / 2.0, r.height / 2.0
        # Build a clean 1-page transparent vector stamp via TextWriter for alpha support
        tw = fitz.TextWriter(r)
        tw.append(fitz.Point(cx - 175, cy + 28), "SAMPLE", fontsize=88)
        tw.write_text(
            pg,
            morph=(fitz.Point(cx, cy), fitz.Matrix(35)),
            color=(0.35, 0.38, 0.45),
            opacity=0.14,
            overlay=True,
        )

    tmp = sample_pdf.with_suffix(".tmp.pdf")
    out.save(tmp, garbage=3, deflate=True)
    out.close()
    src.close()
    tmp.replace(sample_pdf)


def sync_book(filename: str) -> None:
    FULL_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    DOWNLOADS_DIR.mkdir(parents=True, exist_ok=True)

    dl_full = DOWNLOADS_DIR / filename
    archive_full = FULL_DIR / filename
    docs_full = DOCS_DIR / filename

    if dl_full.exists():
        shutil.move(str(dl_full), str(archive_full))
    if not archive_full.exists():
        raise FileNotFoundError(f"Missing full PDF: {archive_full}")

    shutil.copy2(archive_full, docs_full)
    h1 = sha256_file(archive_full)
    h2 = sha256_file(docs_full)
    if h1 != h2:
        raise RuntimeError(f"SHA-256 mismatch for {filename}: {h1} != {h2}")

    sample_name = filename.replace(".pdf", "_Sample.pdf")
    sample_path = DOWNLOADS_DIR / sample_name
    make_14p_sample(archive_full, sample_path)
    print(f"[SYNC OK] {filename} | sha256={h1[:12]} | sample={sample_path.name} (14 pp)")


if __name__ == "__main__":
    names = sys.argv[1:]
    if not names:
        raise SystemExit("Usage: sync_and_sample.py <Book1.pdf> [<Book2.pdf> ...]")
    for n in names:
        sync_book(n)
