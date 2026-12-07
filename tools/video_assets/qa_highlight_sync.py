#!/usr/bin/env python3
"""
Gate: does the on-paper highlight appear for its cue and vanish afterwards?

Takes the rendered MP4 and the scene manifest, then for each named cue grabs a
frame mid-cue and a frame one second after the cue, and counts pixels inside the
document card that are *cream during the cue and white afterwards*. A working
spotlight gives a few hundred to a few thousand pixels; a broken one gives ~0
(never appeared) or the same value (never cleared).

    python3 qa_highlight_sync.py <video.mp4> <scenes_manifest.json> [tag,tag,...]

Exit code 1 if any cue fails.
"""
import json
import subprocess
import sys
import tempfile
import os
from PIL import Image

DEFAULT_TAGS = ["p2", "m2", "n2", "t1", "k1", "v1"]


def cue_windows(manifest):
    out, t = {}, 0.0
    for sc in manifest:
        for c in sc.get("chunk_timings", []):
            out[c["tag"]] = (t + c["start"], t + c["end"], sc.get("id"))
        t += sc["duration"]
    return out


def grab(video, at, path):
    subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{at:.2f}", "-i", video,
                    "-frames:v", "1", "-q:v", "2", path, "-y"], check=True)
    return Image.open(path).convert("RGB")


def cream_added(inside, after, xr=(52, 1372), yr=(92, 960), step=2):
    a, b = inside.load(), after.load()
    n = 0
    for y in range(yr[0], yr[1], step):
        for x in range(xr[0], xr[1], step):
            r1, g1, b1 = a[x, y]
            r2, g2, b2 = b[x, y]
            if r2 >= 250 and g2 >= 250 and b2 >= 250 and r1 >= 250 and 226 <= g1 <= 252 and 190 <= b1 <= 240:
                n += 1
    return n


def main(video, manifest_path, tags):
    manifest = json.load(open(manifest_path))
    W = cue_windows(manifest)
    tmp = tempfile.mkdtemp()
    bad = 0
    for tag in tags:
        if tag not in W:
            print(f"  {tag}: not in manifest")
            bad += 1
            continue
        s, e, scene = W[tag]
        on = grab(video, s + (e - s) * 0.6, os.path.join(tmp, f"{tag}_on.jpg"))
        off = grab(video, e + 1.0, os.path.join(tmp, f"{tag}_off.jpg"))
        n = cream_added(on, off)
        ok = n >= 300
        print(f"  {tag:4s} ({scene:12s}) cue {s:6.1f}-{e:6.1f}s  cream px added: {n:5d}  {'OK' if ok else 'FAIL'}")
        if not ok:
            bad += 1
    print("PASS" if not bad else f"{bad} cue(s) failed")
    return 0 if not bad else 1


if __name__ == "__main__":
    tags = sys.argv[3].split(",") if len(sys.argv) > 3 else DEFAULT_TAGS
    sys.exit(main(sys.argv[1], sys.argv[2], tags))
