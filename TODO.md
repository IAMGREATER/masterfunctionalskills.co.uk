# Master Functional Skills (MFS) — Backlog & Improvement Tasks

## ✅ Completed & Live (20 Nov 2026): Interactive Video Comprehension & Concept-Checking Quizzes

> **Status:** **Done & Live** (`assets/data/mfs-video-checks.json`, `assets/js/mfs-video-checks.js`, `assets/css/mfs-video-checks.css`) — deployed across all `161` walkthroughs (`92` Topic/E3/SLC + `69` Mock/Past Papers; `550` total checks), all `245` topic pages, `video-solution.html`, and `mfs-video-modal.js` (`sw.js` `v18`). Zero MP4/VTT edits, `Pause after each question` defaults `OFF`, full Dyslexia Mode & Tint support, `0` Playwright QA failures (`1440×900` & `375×812`).

### Core Architecture & UX Rules
- **Clean MP4s (Zero Re-Rendering):** Never burn quizzes into video files. Drive all questions from lightweight JSON paired with existing `.vtt` chapter timestamps.
- **No Hard-Locked Gates:** Never force mid-video pop-ups without a skip/toggle or lock webpage text below a video (respects mobile native fullscreen players, YouTube embeds, learners revising without audio, and learners jumping straight to one mock question).
- **MFS Dark Blue Styling:** Cards must follow the unified `#0a0f1d` / `#0f172a` gradient theme (`#0284c7` accent bar, `#38bdf8` tags) and maintain full Dyslexia Tint compatibility.

### 1. Revision Topic Videos (Short, 3–6 mins)
- **3-Question "60-Second Concept Check" Card** placed directly beneath the video player.
- Focus on process & traps (no heavy calculation): **Q1 Setup** (e.g. padded zeros `15.00`), **Q2 Process/Order** (e.g. BIDMAS priority), **Q3 Sense-Check / Unit**.
- **"Rewatch This Step" Timestamp Jump:** Wrong answers explain *why* and provide a one-click **`▶ Watch [Sonya/Emma/Subi] explain this step (MM:SS)`** button using `.vtt` cue timestamps.

### 2. Mock Paper Model Solution Walkthroughs (20–40 mins)
- **Per-Question Examiner Trap Checks (`CCQs`)** synced to `.vtt` Question Chapters (`Q1`, `Q2`, `Q3`...) directly beneath the player.
- **Optional Interactive Toggle:** `Pause after each question for a quick check [ON / OFF]` — gently pauses at chapter end (never mid-sentence) and highlights the question's Concept Check with a `Continue to next question →` button.
- **4 Core CCQ Archetypes:**
  1. **Unit & Capacity vs. Volume/Area Traps** (e.g. why `m³` vs `litres` vs `m²` matters on the answer line).
  2. **Forgotten Yes/No Decision Sentences** (explicitly stating *Yes/No* AND comparing the two calculated figures).
  3. **Real-World Rounding Direction** (why `4.2` minibuses/tins rounds UP to `5` instead of down to `4`).
  4. **Reverse Calculation Checks** (identifying valid inverse checks).

---

## ✅ Completed & Live (20 Nov 2026): Level 1 vs Level 2 Curriculum & Resource Separation (Sprint 6)

> **Status:** **Done & Live** — Zero shared worksheets (`0` L1 hub/topic links pointing to non-L1 worksheets), Emerald Green (`#16a34a`) Level 1 vs Amber Gold (`#f59e0b` / `#d97706`) Level 2 differentiation across `252` revision topic pages (`92` L1, `111` L2, `49` E3) and all 4 L1/L2 subject hubs, `mfs-video-modal.{css,js}` wired across all 6 hubs, and all `38` Maths L1 Python tuple leaks + `93` wrong Level 2 `.mfs-pill-l1` tags + `64` stale `LEVEL 1 & LEVEL 2` hero pills resolved cleanly.

### Verified Objectives Achieved
1. **Dedicated Worksheets & Fluency Drills**:
   - L1 and L2 topic guides and hubs point strictly to their tier-calibrated worksheets (`worksheets/*-level-1-*.html` vs Level 2 sheets; `0` cross-tier leaks).
2. **Visual Level Differentiation**:
   - Applied Emerald Green `.badge-pill-l1` / `.hero-level-badge-l1` / `.topic-tier-pill.tier-l1` (`#16a34a` / `#dcfce7`) for Level 1 vs Amber Gold `.badge-pill-l2` / `.hero-level-badge-l2` / `.topic-tier-pill.tier-l2` (`#f59e0b` / `#fef3c7`) for Level 2 and Teal `.badge-pill-e3` (`#0d9488`) for Entry Level 3, plus `data-level` hero accent borders.
   - Added row-level Tier pills (`38/38` Maths L1, `44/44` Maths L2, `33/33` English L1, `46/46` English L2) and updated hub curriculum counts (`38` Maths L1, `44` Maths L2, `46` English L2).
3. **100% Maths Visual Board Coverage & Tier-Calibrated Worked Models**:
   - Removed stale `Level 1` footer pills from `26` true Level 2-only Maths pages and fixed all `38` Maths L1 tutor tip tuple leaks (`.mfs-l1-tutor-tip` with verified avatars).

---

## ✅ Completed & Live (20 Nov 2026): Master Site Uniform Design Language System (Sprint 6)

> **Status:** **Done & Live** (`assets/css/mfs-revision.css?v=20261120v10`, `assets/css/mfs-theme.css?v=20261120v10`, `sw.js` `v19`) — Standardized typography tokens, role-based Emerald/Amber/Navy/Teal palette, `100%` visual Maths master board coverage (`41/41` Maths L2, `38/38` Maths L1, `24/24` Maths E3), `107` Maths L1 worked-model step boards (`.mfs-step-calc-board`), and `50` pastel Core Skill cards with full Dyslexia Mode/Tint compatibility and `0` Playwright QA failures (`1440×900` & `375×812`).

### Verified Objectives Achieved
1. **Standardized Font Scales & Role-Based Tokens**:
   - Defined `:root` tokens (`--mfs-fs-calc: 1.28rem`, `--mfs-fs-heading: 1.25rem`, `--mfs-fs-body: 1.04rem`, `--mfs-fs-pill: 0.92rem`), Teal `.mark-scheme-tag` badges (`#0f766e` on `#f0fdfa`), Emerald Level 1 / final-answer chips, and Amber Gold Level 2 / caution accents.
2. **Component Layout & Responsive Master Boards**:
   - Built `42` bespoke high-contrast `.math-visual-card` / `.math-master-table` / `.mfs-pastel-grid` boards (`16` Maths L2 + `26` Maths L1 via `scripts/build_maths_visual_boards.py`), wrapped inside `.math-master-table-wrap` for clean mobile scrolling (`0px` horizontal overflow).
3. **Dyslexia-Friendly & Eye-Catching Visual Standard (100% Maths Rollout)**:
   - Upgraded `107` Maths L1 `.model-step-col-desc` calculation boxes and `50` Core Skill boxes into spacious pastel containers (`#f0fdf4`, `#f0f9ff`, `#fefce8`, `#f0fdfa`) with `tabular-nums`, generous `line-height: 1.85` under `data-dyslexia="true"`, and zero broken internal anchors.

---

## 📌 Known Gaps & Pending Items

- [x] **TQUK Maths Level 2 — `Past Paper 4`** — RESOLVED: not a gap. TQUK Maths L2 has no "Past Paper 4"; the series runs 1, 2, 3, 5, 6, 7, 8, 9 (skips 4), confirmed against Pass Functional Skills' own TQUK L2 list which also skips 4. L1 has the full 1–9, but L2 genuinely omits 4. No blank paper or model solution is required.
- [ ] **Open Awards English L2 — blank question papers for Exam 3 (FSR202P), Exam 4 (FSR206P), Writing 3 (FSW203), Writing 4 (FSW204).** Centre-only practice assessments (not publicly downloadable). Verified state: MFS has the **model solutions** (Reading/Writing Exam 1, 3, 4 + SAM) and **mark schemes** (Practice-Assessment 1, 3, 4), but the blank QPs for Exam 3/4 are centre-only. **Action (external):** obtain via Open Awards centre approval (XAMS) or Pass Functional Skills once available. No Exam 2 / Writing 2 exists for OA English L2 (series is 1, 3, 4).

---

## ✅ Model Solutions Review — Fixes Applied (6 Dec 2026)

### Done this pass (verified)
- **AQA Maths L1 June 2018 Q2(d)** — removed stray `[0 marks]` tag inside the 5-mark scale-drawing answer (`See scale drawing opposite (page 11)`). The correct `[5 marks]` tag remains.
- **AQA Maths L2 Jan 2020 Paper 1 Q6(a)** — relabelled generic mark tags to the official AQA mark-scheme codes: `[3 marks]` → `[B1] [B1] [M1]` (plot points / line of best fit / vertical line at x=4) and `[2 marks]` → `[A1ft] [B1]` (reading / units). Total 5 marks now evidenced per the 8362/1 mark scheme.
  - Backups saved to `.mfs_fixes_backup/`.

### Open — English model-solution quality (systemic, needs regeneration)
- **77 Writing model PDFs** (AQA 25, Edexcel ~, C&G 9, NCFE 14, NOCN 2, Open Awards 8, TQUK 19) all print MFS-invented criteria (`Composition, Format & Word Count`, `SPaG Accuracy`) instead of the real board mark grids, and every model scores 100% (no partial-credit / mid-band models).
- **✅ C&G marked exemplars (21 files) DONE:** re-authored so Good/Borderline/Fail are genuinely different quality (not copy-paste clones), each states its mark (Good 47/54, Borderline 31/54, Fail 16/54), and each carries a specific examiner commentary. All original MFS wording.
- **Remediation:** map each board's real writing mark scheme (Edexcel Grid A/B, AQA/C&G/NCFE/TQUK/OA/NOCN equivalents) and regenerate the `EXAMINER ASSESSMENT` blocks with genuine descriptors + at least one partial-credit model per paper set.
  - **Mark-scheme map written:** `docs/english-writing-mark-schemes.md` (AQA L1 + L2 complete; Edexcel Grid A/B structure noted; other boards to follow).
  - **✅ Full English writing rollout DONE (all 120 writing PDFs, 7 boards):** invented criteria replaced with real scheme names.
    - **AQA (25)** + **Edexcel (43)**: `Composition (band X-Y)` / `SPaG (band A-B)` — these boards are level-of-response band-based, so the band reference is included.
    - **C&G (9) · NCFE (14) · TQUK (19) · Open Awards (8) · NOCN (2)**: `Composition` / `SPaG` — these boards are criterion-referenced (or hybrid), so no single band applies; the mark tags preserve the exact split (e.g. 15/12, 11/9, 18/12).
    - Word count folded into the "format & structure" bullet. Verified 0 leftover invented headings across all boards.

### ✅ Model-solutions index table — audited (6 Dec 2026)
- Audited all 36 past-papers HTML pages (2,789 local PDF links): **0 broken links**, every Question Paper / Mark Scheme / Model Solution / mock link resolves. Tables are accurate; the only remaining gap is the OA English L2 Exam 3/4 blank papers above (centre-only).

### ✅ Partial-credit (mid-band) models — DONE (all 111 writing PDFs)
- Every writing model-solution PDF now carries a **"Mid-band Example"** page (partial-credit response + stated mark + a "why this loses marks" note), inserted before the store promo.
- Coverage: AQA 25, Edexcel 43, NCFE 14, TQUK 19, Open Awards 8, NOCN 2 = **111** (C&G is covered by its Good/Borderline/Fail exemplars). Verified 0 missing, 0 overflow.

---

## ✅ DONE (6 Dec 2026) — handed-back maths fixes + production-leak cleanup

> Picked up after the other tab handed these back. The other tab's reinsertion lost the `÷`/`×` glyphs; resolved by reinserting with the real Kalam/Caveat TTF fonts (which contain those glyphs).

- **Edexcel L2 Practice Paper 1 Q10(b)** — mean `48 ÷ 15 = 3.2` → `52 ÷ 15 = 3.47` ✅
- **Edexcel L2 Practice Paper 3 Q5** — mislabelled "2 Roof slopes = 1.3824" → "Base + Roof = 1.3824 m² (given)" (mark scheme confirms total 3.558, "No") ✅
- **Edexcel L2 Practice Paper 3 Q12(c)** — `£415` → `£437` (3 occurrences) ✅
- **AQA L2 June 2022 Paper 2 Q7(b)** — answer-box `[4 marks]` → `[6 marks]` (after "3149") ✅
- **Production-leak cleanup** — stripped "Built from Empty Question Paper", "Clean Empty-QP Rebuild (Zero Collisions Verified)", "Verified 0 Collisions & 0 Margin Overflows", "(Overflow-Safe Layout)" from 32 PDFs (21 C&G exemplars + 11 Open Awards) ✅
