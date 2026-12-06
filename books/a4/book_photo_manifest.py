"""
books/a4/book_photo_manifest.py
=============================================================================
Loads books/a4/book_photo_manifest.json and provides exclusive per-book photo
dictionaries/lists with runtime uniqueness validation across all 19 books.
=============================================================================
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent.parent
MANIFEST_PATH = HERE / "book_photo_manifest.json"
PHOTO_DIR = PROJECT_DIR / "assets" / "img" / "book_photos"


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def get_book_photos(book_key: str):
    data = load_manifest()
    if book_key not in data:
        raise KeyError(f"Book key '{book_key}' missing from {MANIFEST_PATH}")
    return data[book_key]


def verify_manifest_on_disk() -> int:
    data = load_manifest()

    def _flat(v):
        if isinstance(v, list):
            return list(v)
        if isinstance(v, dict):
            out = []
            for sv in v.values():
                out.extend(_flat(sv))
            return out
        return [str(v)]

    seen = {}
    total = 0
    for bname, val in data.items():
        paths = _flat(val)
        assert len(paths) == len(set(paths)), f"Intra-book duplicate in {bname}"
        for rel in paths:
            assert rel not in seen, f"Cross-book duplicate {rel} in {bname} & {seen[rel]}"
            seen[rel] = bname
            p = PHOTO_DIR / rel
            assert p.exists() and p.stat().st_size > 5000, f"Missing/corrupt book photo: {p}"
            total += 1
    assert total == 731, f"Expected 731 manifest photos, found {total}"
    return total
