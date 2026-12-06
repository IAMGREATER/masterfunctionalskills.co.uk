#!/usr/bin/env python3
"""
Validate an MFS paper manifest.

    python3 validate.py manifests/city-and-guilds-maths-l2-sample1-section-2.json
    python3 validate.py --all

Exit code 1 if any hard failure. Warnings do not fail the build.
Designed to be run as a gate before a walkthrough is rendered.
"""
import json
import sys
import glob
import os

CANVAS = (1920, 1080)  # render size the boxes are expressed in

BOARD_SECTION_WORDS = {
    "Edexcel": ["Section A", "Section B"],
    "City & Guilds": ["SECTION 1", "SECTION 2", "Section 1", "Section 2"],
    "AQA": ["Paper 1", "Paper 2"],
    "NCFE": ["Section A", "Section B"],
    "NOCN": ["Part A", "Part B", "Complete Paper"],
    "TQUK": ["Section A", "Section B"],
    "Open Awards": ["Section A", "Section B", "Task A", "Task B"],
}

REQUIRED = ["id", "board", "subject", "level", "series", "section", "source",
            "exam_duration_min", "video_duration_sec", "total_marks", "status", "questions"]


def fail(errors, msg):
    errors.append(msg)


def warn(warnings, msg):
    warnings.append(msg)


def box_ok(b):
    if not (isinstance(b, list) and len(b) == 4):
        return False
    if not all(isinstance(v, (int, float)) for v in b):
        return False
    x, y, w, h = b
    if w <= 0 or h <= 0 or x < 0 or y < 0:
        return False
    return x + w <= CANVAS[0] and y + h <= CANVAS[1]


def overlaps(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return not (ax + aw <= bx or bx + bw <= ax or ay + ah <= by or by + bh <= ay)


def validate(path):
    errors, warnings = [], []
    try:
        m = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        return [f"cannot read {path}: {e}"], []

    for k in REQUIRED:
        if k not in m:
            fail(errors, f"missing field '{k}'")

    if errors:
        return errors, warnings

    if m["status"] not in ("draft", "ready"):
        fail(errors, f"status must be draft|ready, got {m['status']!r}")

    section = str(m["section"])
    allowed = BOARD_SECTION_WORDS.get(m["board"])
    if allowed is None:
        warn(warnings, f"unknown board {m['board']!r} - add its section wording to BOARD_SECTION_WORDS")
    elif not any(w.lower() in section.lower() for w in allowed):
        fail(errors, f"section {section!r} does not use {m['board']} wording "
                     f"(expected one of {allowed})")

    qs = m["questions"]
    if not isinstance(qs, list) or not qs:
        fail(errors, "questions must be a non-empty list")
        return errors, warnings

    labels, total, budget = [], 0, 0
    for i, q in enumerate(qs, 1):
        where = f"question {i} ({q.get('label', '?')})"
        for k in ("label", "marks", "time_budget_sec"):
            if k not in q:
                fail(errors, f"{where}: missing '{k}'")
        if "label" in q:
            if q["label"] in labels:
                fail(errors, f"{where}: duplicate label")
            labels.append(q["label"])
        marks = q.get("marks", 0)
        if not isinstance(marks, int) or marks < 0:
            fail(errors, f"{where}: marks must be a non-negative int")
        elif marks == 0:
            warn(warnings, f"{where}: 0 marks")
        elif marks > 10:
            warn(warnings, f"{where}: {marks} marks is unusual for Functional Skills - check the paper")
        total += marks if isinstance(marks, int) else 0
        tb = q.get("time_budget_sec", 0)
        if not isinstance(tb, (int, float)) or tb <= 0:
            fail(errors, f"{where}: time_budget_sec must be > 0")
        else:
            budget += tb

        needs_boxes = m["status"] == "ready"
        for k in ("page", "question_box", "answer_box"):
            if k not in q or q[k] is None:
                (fail if needs_boxes else warn)(errors if needs_boxes else warnings,
                                                f"{where}: '{k}' not set")
        if q.get("question_box") is not None and not box_ok(q["question_box"]):
            fail(errors, f"{where}: question_box must be [x,y,w,h] inside {CANVAS}")
        if q.get("answer_box") is not None and not box_ok(q["answer_box"]):
            fail(errors, f"{where}: answer_box must be [x,y,w,h] inside {CANVAS}")
        if q.get("question_box") and q.get("answer_box") and box_ok(q["question_box"]) and box_ok(q["answer_box"]):
            if overlaps(q["question_box"], q["answer_box"]):
                fail(errors, f"{where}: answer_box overlaps question_box (ink would land on the learner's space)")

    if total != m["total_marks"]:
        fail(errors, f"sum(marks) = {total} but total_marks = {m['total_marks']}")

    expected = m["video_duration_sec"]
    if expected and abs(budget - expected) > expected * 0.10:
        fail(errors, f"sum(time_budget_sec) = {budget:.0f}s but video_duration_sec = {expected}s "
                     f"(> 10% out)")

    if len(qs) == 1 and m["total_marks"] > 10:
        warn(warnings, "single question for a multi-mark paper - is it a 'complete paper' manifest?")

    return errors, warnings


def main(argv):
    files = argv[1:]
    if not files or files == ["--all"]:
        files = sorted(glob.glob(os.path.join(os.path.dirname(__file__), "manifests", "*.json")))
    bad = 0
    for f in files:
        errors, warnings = validate(f)
        name = os.path.basename(f)
        if errors:
            bad += 1
            print(f"FAIL  {name}")
            for e in errors[:12]:
                print(f"        - {e}")
        else:
            print(f"PASS  {name}")
        for w in warnings[:8]:
            print(f"        ~ {w}")
        if len(warnings) > 8:
            print(f"        ~ ... {len(warnings)-8} more warnings")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
