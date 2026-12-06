# Paper Manifests — one data file per exam paper

A **manifest** describes a real exam paper exactly as it is printed: its board furniture,
its sections, how many questions, what each is called, how many marks, where the answer
space sits, and how long a walkthrough should spend on each question.

The video is then *rendered from the manifest*. Nothing about the paper's layout is
hard-coded in the video engine, so a City & Guilds paper cannot accidentally be drawn with
Edexcel's `Section A` chip, 4 questions or 25-minute card.

## Why this exists

Boards format the same qualification differently:

| | Edexcel L2 Maths | City & Guilds L2 Maths | AQA L1 Maths | NOCN L2 Maths |
|---|---|---|---|---|
| Section words | `Section A (Non-Calculator)` | `SECTION 2 – CALCULATOR PERMITTED` | `Paper 1` | `Part B` |
| Question labels | `4` | `Q8` | `0 8` (two boxes) | `Question 11` |
| Questions in the section | 4 (Sec A) / 12 (Sec B) | 15 (Sec 2) | varies | ~20 (whole paper) |
| Answer space | boxed grid | ruled lines | table cells | ruled block |
| Timing on the cover | `Time: 25 minutes` | `Duration: 1 hour 20 minutes` | per paper | per paper |

Those differences are exam technique. A learner who has only ever seen Edexcel's furniture
is lost on a C&G page.

## Schema

```jsonc
{
  "id": "city-and-guilds-maths-l2-sample1-section-2",
  "board": "City & Guilds",
  "subject": "maths",
  "level": 2,
  "series": "Sample Paper 1",
  "section": "SECTION 2 - Calculator Permitted",
  "source": "original board PDF",            // or "MFS re-creation"
  "source_pdf": "assets/downloads/...pdf",
  "duration_min": 80,
  "total_marks": 45,
  "status": "draft",                         // draft | ready
  "questions": [
    {
      "label": "Q1",                         // exactly as printed
      "page": 3,                             // PDF page number
      "marks": 1,
      "question_box": [x, y, w, h],          // where the question runs, at render scale
      "answer_box":   [x, y, w, h],          // the learner's writing area
      "time_budget_sec": 60
    }
  ]
}
```

`status: "draft"` allows missing boxes while a paper is being mapped.
`status: "ready"` requires them, because the renderer must know where it may and may not draw.

## Gates (`python3 validate.py <manifest>`)

Hard failures:

1. Required fields present, right types.
2. `sum(marks) == total_marks`.
3. Question labels are unique and appear in printed order.
4. `time_budget_sec > 0` for every question and `sum(time_budget) ≈ duration_min × 60` (±10%).
5. `section` matches the board's own wording (a C&G paper must not say "Section A").
6. `status: ready` ⇒ every question has `page`, `question_box` and `answer_box`, boxes are
   4 positive integers, inside the render canvas, and `answer_box` does not overlap
   `question_box`.

Warnings:

- `status: draft` with missing boxes or pages.
- A question with an implausible mark count (0 or > 10).
- `sum(marks)` passing by luck when individual marks look like first-part-only values.

## Findings so far

- `city-and-guilds-maths-l2-sample1-section-2`: 15 questions, 45 marks — matches the cover.
- `edexcel-maths-l2-past-paper-10-section-a`: 4 questions, 16 marks.
- NCFE maths uses **part labels** (`Q3(d)`), so labels must carry the part, not just `Q3`.
- AQA prints question numbers as `0 8`, so `label` must be stored exactly as printed.

## Adding a paper

1. `pdftotext -layout` the QP; pull `Qn` headings, pages and `(n marks)`.
2. Fill `questions`; check `sum(marks)` against the cover.
3. Set `time_budget_sec` proportional to marks, then nudge for reading load.
4. Run `validate.py`; then eyeball two pages to confirm the boxes.
5. Flip `status` to `ready` when the boxes are in.
