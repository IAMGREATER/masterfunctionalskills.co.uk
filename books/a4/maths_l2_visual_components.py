# -*- coding: utf-8 -*-
"""
books/a4/maths_l2_visual_components.py
=============================================================================
Website-style Visual Mathematics Print CSS and reusable HTML/SVG components
ported from assets/css/mfs-revision.css for
MasterFunctionalSkills_Maths_Level_2_Core_Guide.pdf.

Design system:
- Generous readable "No-Squinting" print fonts (10pt-11.2pt prose, 14-17pt
  bold tabular figures, 0 font sizes below 8.5pt).
- Multi-colour visual hierarchy matching the website Maths Revision pages:
  Sky/Navy (#0284c7 / #0369a1 / #0f172a / #e0f2fe)
  Emerald  (#15803d / #16a34a / #dcfce7)
  Amber    (#d97706 / #92400e / #fef08a / #fffbeb)
  Purple   (#7e22ce / #9333ea / #faf5ff)
  Crimson  (#dc2626 / #fee2e2)
=============================================================================
"""

import html as _html
import math

VISUAL_MATHS_CSS = r"""
/* ---------- Concept Hero + Method Blueprint ---------- */
.mv-concept-grid {
  display: grid;
  grid-template-columns: 0.92fr 1.25fr;
  gap: 3.6mm;
  align-items: stretch;
  margin-bottom: 3.2mm;
}
.mv-photo-card {
  background: #ffffff;
  border: 2px solid #0284c7;
  border-radius: 10px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 2px 8px rgba(2, 132, 199, 0.10);
}
.mv-photo-wrap {
  width: 100%;
  flex: 1 1 auto;
  min-height: 44mm;
  max-height: 56mm;
  overflow: hidden;
  background: #0f172a;
}
.mv-photo-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 10%;
  display: block;
}
.mv-photo-cap {
  padding: 1.8mm 2.6mm;
  background: #e0f2fe;
  border-top: 1.5px solid #bae6fd;
  font-size: 9pt;
  font-weight: 700;
  color: #0369a1;
  line-height: 1.25;
  text-align: center;
}
.mv-concept-card {
  background: #f8fafc;
  border: 2px solid #bae6fd;
  border-left: 5px solid #0284c7;
  border-radius: 10px;
  padding: 3.2mm 4mm;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.mv-concept-kicker {
  font-size: 8.6pt;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: #0284c7;
  margin-bottom: 1.2mm;
}
.mv-concept-body {
  font-size: 10.6pt;
  line-height: 1.42;
  color: #0f172a;
}
.mv-concept-body p { margin: 0 0 2mm 0; }
.mv-concept-body p:last-child { margin-bottom: 0; }

/* ---------- Method Blueprint Banner ---------- */
.mv-blueprint {
  background: #ffffff;
  border: 2px solid #cbd5e1;
  border-radius: 11px;
  padding: 3.2mm 3.8mm;
  margin-bottom: 3.2mm;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
}
.mv-blueprint.sky    { border-color: #7dd3fc; background: #f8fcff; }
.mv-blueprint.emerald{ border-color: #86efac; background: #f6fef9; }
.mv-blueprint.amber  { border-color: #fcd34d; background: #fffdf5; }
.mv-blueprint.purple { border-color: #d8b4fe; background: #fdfaff; }
.mv-blueprint-hdr {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 3mm;
  padding-bottom: 2mm;
  margin-bottom: 2.5mm;
  border-bottom: 2px solid #e0f2fe;
}
.mv-blueprint.emerald .mv-blueprint-hdr { border-bottom-color: #bbf7d0; }
.mv-blueprint.amber   .mv-blueprint-hdr { border-bottom-color: #fde68a; }
.mv-blueprint.purple  .mv-blueprint-hdr { border-bottom-color: #e9d5ff; }
.mv-blueprint-title {
  font-size: 11.4pt;
  font-weight: 800;
  color: #0f172a;
}
.mv-pill {
  display: inline-block;
  padding: 0.8mm 2.8mm;
  border-radius: 999px;
  font-size: 8.6pt;
  font-weight: 800;
  letter-spacing: 0.4px;
  background: #e0f2fe;
  color: #0369a1;
  white-space: nowrap;
}
.mv-pill.emerald { background: #dcfce7; color: #15803d; }
.mv-pill.amber   { background: #fef3c7; color: #92400e; }
.mv-pill.purple  { background: #f3e8ff; color: #7e22ce; }
.mv-pill.crimson { background: #fee2e2; color: #b91c1c; }

/* ---------- Flagship Worked Exam Model Card ---------- */
.mv-card {
  background: #ffffff;
  border: 2px solid #bae6fd;
  border-radius: 12px;
  padding: 3.2mm 3.8mm;
  margin-bottom: 3.2mm;
  box-shadow: 0 3px 10px rgba(2, 132, 199, 0.07);
}
.mv-card.emerald { border-color: #86efac; }
.mv-card.amber   { border-color: #fcd34d; }
.mv-card.purple  { border-color: #d8b4fe; }
.mv-card-hdr {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 3mm;
  padding-bottom: 2mm;
  margin-bottom: 2.2mm;
  border-bottom: 2px solid #e0f2fe;
}
.mv-card.emerald .mv-card-hdr { border-bottom-color: #dcfce7; }
.mv-card.amber   .mv-card-hdr { border-bottom-color: #fef3c7; }
.mv-card.purple  .mv-card-hdr { border-bottom-color: #f3e8ff; }
.mv-card-title {
  font-size: 11.4pt;
  font-weight: 800;
  color: #0369a1;
  display: flex;
  align-items: center;
  gap: 2mm;
}
.mv-card.emerald .mv-card-title { color: #15803d; }
.mv-card.amber   .mv-card-title { color: #b45309; }
.mv-card.purple  .mv-card-title { color: #7e22ce; }
.mv-badge {
  background: #e0f2fe;
  color: #0369a1;
  font-size: 8.6pt;
  font-weight: 800;
  padding: 0.8mm 2.8mm;
  border-radius: 999px;
  letter-spacing: 0.2px;
  white-space: nowrap;
}
.mv-card.emerald .mv-badge { background: #dcfce7; color: #15803d; }
.mv-card.amber   .mv-badge { background: #fef3c7; color: #92400e; }
.mv-card.purple  .mv-badge { background: #f3e8ff; color: #7e22ce; }

.mv-question {
  background: #f1f5f9;
  border-left: 4px solid #0284c7;
  border-radius: 6px;
  padding: 2.2mm 3mm;
  font-size: 10.2pt;
  font-weight: 600;
  color: #0f172a;
  line-height: 1.36;
  margin-bottom: 2.6mm;
}
.mv-card.emerald .mv-question { border-left-color: #16a34a; background: #f0fdf4; }
.mv-card.amber   .mv-question { border-left-color: #d97706; background: #fffbeb; }
.mv-card.purple  .mv-question { border-left-color: #9333ea; background: #faf5ff; }

.mv-two-col {
  display: grid;
  grid-template-columns: minmax(0, 0.96fr) minmax(0, 1.04fr);
  gap: 3.2mm;
  align-items: stretch;
}
.mv-stack {
  display: flex;
  flex-direction: column;
  gap: 2.6mm;
}
.mv-visual-pane {
  display: flex;
  flex-direction: column;
  justify-content: center;
}

/* ---------- Vertical Column Arithmetic Board (.mv-col-board) ---------- */
.mv-col-board {
  background: #f8fafc;
  border: 2px solid #cbd5e1;
  border-radius: 10px;
  padding: 2.8mm 3.4mm;
  font-variant-numeric: tabular-nums;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.mv-board-note {
  font-size: 8.8pt;
  font-weight: 700;
  color: #0369a1;
  letter-spacing: 0.4px;
  margin-bottom: 1.4mm;
}
.mv-pv-row {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 1.4mm;
  font-size: 8.8pt;
  font-weight: 800;
  color: #64748b;
  padding-bottom: 1.2mm;
  border-bottom: 1.8px solid #e2e8f0;
  margin-bottom: 1.4mm;
}
.mv-pv-cell {
  width: 6.4mm;
  text-align: center;
}
.mv-pv-dot {
  width: 3mm;
  text-align: center;
  color: #ef4444;
  font-weight: 900;
}
.mv-borrow-row {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 1.4mm;
  font-size: 10pt;
  font-weight: 900;
  color: #dc2626;
  margin-bottom: 0.4mm;
}
.mv-borrow-cell {
  width: 6.4mm;
  text-align: center;
}
.mv-calc-row {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 1.4mm;
  font-size: 15.5pt;
  font-weight: 800;
  color: #0f172a;
  line-height: 1.32;
}
.mv-calc-cell {
  width: 6.4mm;
  text-align: center;
}
.mv-calc-cell.mv-symbol {
  color: #0284c7;
  font-weight: 900;
}
.mv-calc-cell.mv-unit {
  color: #64748b;
  font-size: 13pt;
  width: 7mm;
}
.mv-calc-cell.mv-dot {
  width: 3mm;
  color: #ef4444;
  font-weight: 900;
}
.mv-calc-cell.mv-pad-zero {
  color: #15803d;
  background: #dcfce7;
  border: 1.2px dashed #4ade80;
  border-radius: 4px;
}
.mv-slashed {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: #94a3b8;
}
.mv-slashed::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 1.25em;
  height: 2.2px;
  background-color: #dc2626;
  transform: translate(-50%, -50%) rotate(-45deg);
  border-radius: 2px;
}
.mv-divider {
  border: none;
  height: 2.2px;
  background: #0f172a;
  margin: 1.2mm 0;
  border-radius: 2px;
}
.mv-carries-row {
  display: flex;
  justify-content: flex-end;
  gap: 1.4mm;
  font-size: 10pt;
  font-weight: 900;
  color: #dc2626;
  margin-top: 0.4mm;
}
.mv-calc-row.mv-result {
  font-size: 16.5pt;
  font-weight: 900;
  color: #15803d;
}
.mv-calc-row.mv-result .mv-calc-cell.mv-dot { color: #ef4444; }
.mv-double-divider {
  border: none;
  border-top: 2.2px solid #0f172a;
  border-bottom: 2.2px solid #0f172a;
  height: 4px;
  margin: 1.2mm 0 0.4mm;
}

/* ---------- Numbered Step Cards beside/below visuals ---------- */
.mv-steps {
  display: flex;
  flex-direction: column;
  gap: 1.8mm;
  justify-content: center;
}
.mv-step-item {
  background: #f8fafc;
  border: 1.5px solid #cbd5e1;
  border-left: 4px solid #0284c7;
  border-radius: 8px;
  padding: 1.8mm 2.6mm;
  display: flex;
  gap: 2.2mm;
  align-items: flex-start;
  font-size: 10pt;
  line-height: 1.36;
  color: #0f172a;
}
.mv-step-item.emerald { border-left-color: #16a34a; background: #f0fdf4; border-color: #bbf7d0; }
.mv-step-item.amber   { border-left-color: #d97706; background: #fffbeb; border-color: #fde68a; }
.mv-step-item.purple  { border-left-color: #9333ea; background: #faf5ff; border-color: #e9d5ff; }
.mv-step-num {
  flex: 0 0 auto;
  width: 5.5mm;
  height: 5.5mm;
  border-radius: 50%;
  background: #0284c7;
  color: #ffffff;
  font-size: 9.2pt;
  font-weight: 800;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  margin-top: 0.2mm;
}
.mv-step-item.emerald .mv-step-num { background: #16a34a; }
.mv-step-item.amber   .mv-step-num { background: #d97706; }
.mv-step-item.purple  .mv-step-num { background: #9333ea; }

/* ---------- Final Answer & Reverse Check Banner ---------- */
.mv-ans-banner {
  margin-top: 2.2mm;
  padding: 2mm 3mm;
  background: #dcfce7;
  border: 1.8px solid #16a34a;
  border-radius: 8px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 2mm;
  font-size: 10.2pt;
  font-weight: 800;
  color: #14532d;
}
.mv-check-tag {
  font-size: 9.2pt;
  font-weight: 700;
  background: #ffffff;
  color: #15803d;
  border: 1.2px solid #86efac;
  border-radius: 6px;
  padding: 0.7mm 2.2mm;
}

/* ---------- Bar Model Component ---------- */
.mv-bar-wrap {
  background: #ffffff;
  border: 1.8px solid #cbd5e1;
  border-radius: 10px;
  padding: 2.4mm 3mm;
}
.mv-bar-total {
  text-align: center;
  font-size: 9.8pt;
  font-weight: 800;
  color: #0f172a;
  margin-bottom: 1.2mm;
}
.mv-bar-model {
  display: flex;
  width: 100%;
  border: 2px solid #0f172a;
  border-radius: 7px;
  overflow: hidden;
  background: #f8fafc;
}
.mv-bar-cell {
  flex: 1;
  padding: 2.6mm 1.2mm;
  text-align: center;
  font-weight: 800;
  font-size: 10.2pt;
  border-right: 1.5px solid #cbd5e1;
  background: #f1f5f9;
  color: #334155;
}
.mv-bar-cell:last-child { border-right: none; }
.mv-bar-cell.sky     { background: #0284c7; color: #ffffff; border-right-color: #7dd3fc; }
.mv-bar-cell.emerald { background: #15803d; color: #ffffff; border-right-color: #86efac; }
.mv-bar-cell.amber   { background: #d97706; color: #ffffff; border-right-color: #fcd34d; }
.mv-bar-cell.purple  { background: #7e22ce; color: #ffffff; border-right-color: #d8b4fe; }
.mv-bar-cell.rose    { background: #e11d48; color: #ffffff; border-right-color: #fda4af; }
.mv-bar-legend {
  margin-top: 1.6mm;
  font-size: 9.2pt;
  font-weight: 700;
  color: #334155;
  text-align: center;
}

/* ---------- BIDMAS Ladder & Step-Down Evaluation Board ---------- */
.mv-bidmas-ladder {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2.4mm;
}
.mv-bidmas-tier {
  display: grid;
  grid-template-columns: 16mm 1fr;
  border-radius: 9px;
  overflow: hidden;
  border: 1.8px solid #cbd5e1;
  background: #ffffff;
}
.mv-bidmas-badge {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 2mm 1mm;
  color: #ffffff;
  font-weight: 900;
  text-align: center;
}
.mv-bidmas-letter { font-size: 15pt; line-height: 1; }
.mv-bidmas-order  { font-size: 8.6pt; font-weight: 700; margin-top: 0.6mm; }
.mv-bidmas-body   { padding: 2mm 2.6mm; font-size: 9.6pt; line-height: 1.32; color: #334155; }
.mv-bidmas-body strong { display: block; font-size: 10.4pt; margin-bottom: 0.5mm; }
.tier-b  { border-color: #38bdf8; } .tier-b  .mv-bidmas-badge { background: #0284c7; } .tier-b  .mv-bidmas-body strong { color: #0369a1; }
.tier-i  { border-color: #c084fc; } .tier-i  .mv-bidmas-badge { background: #9333ea; } .tier-i  .mv-bidmas-body strong { color: #7e22ce; }
.tier-dm { border-color: #4ade80; } .tier-dm .mv-bidmas-badge { background: #16a34a; } .tier-dm .mv-bidmas-body strong { color: #15803d; }
.tier-as { border-color: #fb923c; } .tier-as .mv-bidmas-badge { background: #ea580c; } .tier-as .mv-bidmas-body strong { color: #c2410c; }

.mv-stepdown-board {
  background: #ffffff;
  border: 1.8px solid #cbd5e1;
  border-radius: 10px;
  padding: 2.6mm 3mm;
}
.mv-stepdown-line {
  display: flex;
  align-items: center;
  gap: 2.2mm;
  padding: 1.6mm 2.4mm;
  border-radius: 7px;
  background: #f8fafc;
  font-size: 12pt;
  font-weight: 800;
  color: #0f172a;
  font-variant-numeric: tabular-nums;
}
.mv-stepdown-tag {
  font-size: 8.6pt;
  font-weight: 800;
  text-transform: uppercase;
  padding: 0.7mm 2mm;
  border-radius: 5px;
  color: #ffffff;
  white-space: nowrap;
}
.tag-b { background: #0284c7; }
.tag-i { background: #9333ea; }
.tag-m { background: #16a34a; }
.tag-d { background: #0d9488; }
.tag-a { background: #ea580c; }
.tag-s { background: #dc2626; }
.tag-ans { background: #15803d; }
.mv-target {
  background: #fef08a;
  border: 1.8px solid #eab308;
  padding: 0.3mm 1.8mm;
  border-radius: 5px;
  color: #854d0e;
  font-weight: 900;
}
.mv-stepdown-arrow {
  font-size: 11pt;
  font-weight: 900;
  color: #64748b;
  padding-left: 12mm;
  line-height: 1.05;
}

/* ---------- Stacked Fractions ---------- */
.mv-frac {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  vertical-align: middle;
  font-weight: 800;
  margin: 0 1mm;
  font-variant-numeric: tabular-nums;
}
.mv-frac-num {
  padding: 0 1.6mm 0.4mm;
  border-bottom: 2px solid #0f172a;
  line-height: 1.05;
  color: #0369a1;
}
.mv-frac-den {
  padding: 0.4mm 1.6mm 0;
  line-height: 1.05;
  color: #7e22ce;
}
.mv-frac-row {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  gap: 2mm;
  padding: 2.2mm 2.8mm;
  background: #f8fafc;
  border: 1.8px solid #bae6fd;
  border-radius: 9px;
  font-size: 13pt;
  font-weight: 800;
  color: #0f172a;
}

/* ---------- Flow Pills & Cheat Cards ---------- */
.mv-flow {
  display: flex;
  align-items: stretch;
  justify-content: center;
  flex-wrap: wrap;
  gap: 1.8mm;
  margin: 1mm 0;
}
.mv-flow-pill {
  flex: 1 1 20mm;
  min-width: 20mm;
  border-radius: 8px;
  padding: 1.8mm 2.2mm;
  text-align: center;
  border: 1.8px solid #bae6fd;
  background: #e0f2fe;
  color: #0f172a;
}
.mv-flow-pill.emerald { border-color: #86efac; background: #dcfce7; }
.mv-flow-pill.amber   { border-color: #fcd34d; background: #fef3c7; }
.mv-flow-pill.purple  { border-color: #d8b4fe; background: #f3e8ff; }
.mv-flow-pill.crimson { border-color: #fca5a5; background: #fee2e2; }
.mv-flow-pill.navy    { border-color: #1e293b; background: #0f172a; color: #ffffff; }
.mv-flow-top {
  font-size: 8.6pt;
  font-weight: 800;
  letter-spacing: 0.3px;
  opacity: 0.85;
  margin-bottom: 0.6mm;
}
.mv-flow-val {
  font-size: 12pt;
  font-weight: 900;
  font-variant-numeric: tabular-nums;
}
.mv-flow-arrow {
  display: flex;
  align-items: center;
  font-size: 13pt;
  font-weight: 900;
  color: #0284c7;
}

.mv-cheat-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2.4mm;
}
.mv-cheat-grid.cols2 { grid-template-columns: repeat(2, 1fr); }
.mv-cheat-card {
  border-radius: 9px;
  padding: 2.2mm 2.8mm;
  border: 1.8px solid #bae6fd;
  background: #f0f9ff;
}
.mv-cheat-card.emerald { border-color: #86efac; background: #f0fdf4; }
.mv-cheat-card.amber   { border-color: #fcd34d; background: #fffbeb; }
.mv-cheat-card.purple  { border-color: #d8b4fe; background: #faf5ff; }
.mv-cheat-card.crimson { border-color: #fca5a5; background: #fef2f2; }
.mv-cheat-title {
  font-size: 9.8pt;
  font-weight: 800;
  color: #0369a1;
  margin-bottom: 1mm;
}
.mv-cheat-card.emerald .mv-cheat-title { color: #15803d; }
.mv-cheat-card.amber   .mv-cheat-title { color: #b45309; }
.mv-cheat-card.purple  .mv-cheat-title { color: #7e22ce; }
.mv-cheat-card.crimson .mv-cheat-title { color: #b91c1c; }
.mv-cheat-body {
  font-size: 9.6pt;
  line-height: 1.34;
  color: #1e293b;
}

/* ---------- Data Tables ---------- */
.mv-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  border: 1.8px solid #94a3b8;
  border-radius: 8px;
  overflow: hidden;
  font-size: 9.6pt;
  font-variant-numeric: tabular-nums;
  background: #ffffff;
}
.mv-table th {
  background: #0f172a;
  color: #ffffff;
  padding: 1.6mm 2.2mm;
  text-align: center;
  font-weight: 800;
  border-right: 1px solid #334155;
}
.mv-table th:last-child { border-right: none; }
.mv-table td {
  padding: 1.5mm 2.2mm;
  text-align: center;
  border-top: 1px solid #e2e8f0;
  border-right: 1px solid #e2e8f0;
  font-weight: 600;
  color: #0f172a;
}
.mv-table td:last-child { border-right: none; }
.mv-table tr:nth-child(even) td { background: #f8fafc; }
.mv-table td.hl-sky     { background: #e0f2fe !important; color: #0369a1; font-weight: 800; }
.mv-table td.hl-emerald { background: #dcfce7 !important; color: #15803d; font-weight: 800; }
.mv-table td.hl-amber   { background: #fef3c7 !important; color: #92400e; font-weight: 800; }
.mv-table td.hl-purple  { background: #f3e8ff !important; color: #7e22ce; font-weight: 800; }
.mv-table tr.mv-tfoot td {
  background: #eff6ff !important;
  border-top: 2px solid #0284c7;
  font-weight: 900;
  color: #0f172a;
}

/* ---------- SVG Wrapper ---------- */
.mv-svg-box {
  background: #ffffff;
  border: 1.8px solid #cbd5e1;
  border-radius: 10px;
  padding: 2mm 2.4mm;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.mv-svg-cap {
  font-size: 8.8pt;
  font-weight: 700;
  color: #475569;
  margin-top: 1mm;
  text-align: center;
}

/* ---------- Right vs Wrong Trap Box ---------- */
.mv-trap-pair {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2.6mm;
}
.mv-trap-bad {
  background: #fef2f2;
  border: 1.8px solid #f87171;
  border-radius: 9px;
  padding: 2.2mm 2.8mm;
  font-size: 9.8pt;
  line-height: 1.36;
  color: #7f1d1d;
}
.mv-trap-good {
  background: #f0fdf4;
  border: 1.8px solid #4ade80;
  border-radius: 9px;
  padding: 2.2mm 2.8mm;
  font-size: 9.8pt;
  line-height: 1.36;
  color: #14532d;
}
.mv-trap-hdr {
  font-size: 9.4pt;
  font-weight: 900;
  margin-bottom: 1mm;
}

/* ---------- Quick Reminder Strip (Companion Workbooks) ---------- */
.mv-quick-strip {
  background: #f8fafc;
  border: 1.8px solid #bae6fd;
  border-left: 5px solid #0284c7;
  border-radius: 10px;
  padding: 2mm 3mm;
}
.mv-quick-hdr {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.4mm;
  font-size: 9.8pt;
  font-weight: 900;
  color: #0f172a;
}
.mv-quick-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 1.8mm;
}
.mv-quick-pill {
  flex: 1 1 0;
  min-width: 38mm;
  background: #ffffff;
  border: 1.4px solid #cbd5e1;
  border-radius: 7px;
  padding: 1.3mm 2.2mm;
  font-size: 9.4pt;
  line-height: 1.32;
  color: #1e293b;
}
.mv-quick-pill.sky { background: #f0f9ff; border-color: #7dd3fc; }
.mv-quick-pill.emerald { background: #f0fdf4; border-color: #86efac; }
.mv-quick-pill.amber { background: #fffbeb; border-color: #fcd34d; }
.mv-quick-pill.purple { background: #faf5ff; border-color: #d8b4fe; }
.mv-quick-pill .qt {
  display: block;
  font-size: 8.6pt;
  font-weight: 900;
  color: #0369a1;
  margin-bottom: 0.4mm;
}
.mv-quick-pill.emerald .qt { color: #15803d; }
.mv-quick-pill.amber .qt { color: #b45309; }
.mv-quick-pill.purple .qt { color: #7e22ce; }

/* ---------- Fluency Drill Grid (No Answer: line, Full Grid) ---------- */
.mv-drill-wrap {
  background: #ffffff;
  border: 1.8px solid #cbd5e1;
  border-radius: 11px;
  overflow: hidden;
}
.mv-drill-wrap.t-sky { border-color: #7dd3fc; }
.mv-drill-wrap.t-emerald { border-color: #6ee7b7; }
.mv-drill-wrap.t-amber { border-color: #fcd34d; }
.mv-drill-wrap.t-purple { border-color: #d8b4fe; }
.mv-drill-hdr {
  padding: 1.8mm 3mm;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #f0f9ff;
  border-bottom: 1.4px solid #bae6fd;
  font-size: 10pt;
  font-weight: 900;
  color: #0f172a;
}
.mv-drill-wrap.t-emerald .mv-drill-hdr { background: #ecfdf5; border-bottom-color: #a7f3d0; }
.mv-drill-wrap.t-amber .mv-drill-hdr { background: #fffbeb; border-bottom-color: #fde68a; }
.mv-drill-wrap.t-purple .mv-drill-hdr { background: #faf5ff; border-bottom-color: #e9d5ff; }
.mv-drill-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2.2mm;
  padding: 2.2mm 2.6mm;
}
.mv-drill-grid.c3 { grid-template-columns: 1fr 1fr 1fr; }
.mv-drill-grid.c1 { grid-template-columns: 1fr; }
.mv-drill-card {
  border: 1.4px solid #cbd5e1;
  border-radius: 8px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  background: #ffffff;
}
.mv-drill-q {
  padding: 1.4mm 2.2mm;
  background: #f8fafc;
  border-bottom: 1px solid #cbd5e1;
  font-size: 9.8pt;
  font-weight: 700;
  line-height: 1.32;
  color: #0f172a;
  display: flex;
  align-items: baseline;
  gap: 1.6mm;
}
.mv-drill-num {
  display: inline-block;
  min-width: 5.5mm;
  padding: 0.2mm 1.2mm;
  border-radius: 4px;
  background: #0284c7;
  color: #ffffff;
  font-size: 8.6pt;
  font-weight: 900;
  text-align: center;
  flex-shrink: 0;
}
.mv-drill-wrap.t-emerald .mv-drill-num { background: #059669; }
.mv-drill-wrap.t-amber .mv-drill-num { background: #d97706; }
.mv-drill-wrap.t-purple .mv-drill-num { background: #7e22ce; }
.body > .mv-drill-wrap.fill,
.mv-drill-wrap.fill {
  display: flex;
  flex-direction: column;
  flex: 1 1 auto;
  min-height: 22mm;
}
.mv-drill-wrap.fill .mv-drill-grid {
  flex: 1 1 auto;
  min-height: 0;
  grid-auto-rows: minmax(min-content, 1fr);
  align-content: stretch;
}
.mv-drill-wrap.fill .mv-drill-card {
  height: 100%;
  min-height: 0;
}
.mv-drill-wa {
  flex: 1 1 auto;
  width: 100%;
  background-color: #ffffff;
  background-image:
    linear-gradient(to right, #e2e8f0 0.65px, transparent 0.65px),
    linear-gradient(to bottom, #e2e8f0 0.65px, transparent 0.65px);
  background-size: 5mm 5mm;
}
"""


def _photo_uri(rel_path: str) -> str:
    from pathlib import Path
    import a4_kit as K
    p = K.PHOTO_DIR / rel_path
    if not p.exists():
        raise FileNotFoundError(f"Missing photo: {p}")
    return p.resolve().as_uri()


def concept_banner(photo_rel: str, caption: str, concept_html: str, kicker: str = "PLAIN-ENGLISH CONCEPT") -> str:
    """Pairs the context photo cleanly beside a spacious plain-English concept explanation."""
    uri = _photo_uri(photo_rel)
    return (
        f'<div class="mv-concept-grid">'
        f'  <div class="mv-photo-card">'
        f'    <div class="mv-photo-wrap"><img src="{uri}" alt=""/></div>'
        f'    <div class="mv-photo-cap">{caption}</div>'
        f'  </div>'
        f'  <div class="mv-concept-card">'
        f'    <div class="mv-concept-kicker">{kicker}</div>'
        f'    <div class="mv-concept-body">{concept_html}</div>'
        f'  </div>'
        f'</div>'
    )


def method_blueprint(title: str, badge: str, body_html: str, tone: str = "sky") -> str:
    """Website-style visual method blueprint card showing formulas, rules, or visual models."""
    pill_cls = f" {tone}" if tone != "sky" else ""
    return (
        f'<div class="mv-blueprint {tone}">'
        f'  <div class="mv-blueprint-hdr">'
        f'    <div class="mv-blueprint-title">{title}</div>'
        f'    <span class="mv-pill{pill_cls}">{badge}</span>'
        f'  </div>'
        f'  <div>{body_html}</div>'
        f'</div>'
    )


def col_board(
    headers: list[str],
    rows: list[dict],
    answer_row: dict | None = None,
    carries: list[str] | None = None,
    borrows: list[str] | None = None,
    dot_after: int | None = None,
    note: str = "",
) -> str:
    """Website .math-col-board vertical place-value alignment grid.

    rows: list of dicts:
      - op: "", "+", "-", "x" (prefix column cell)
      - cells: list[str|dict] matching len(headers); dict can have {"val": "8", "slashed": True, "pad": True, "unit": True}
    """
    def _render_cells(cells, op_sym="", is_hdr=False):
        out = []
        op_cls = "mv-pv-cell" if is_hdr else "mv-calc-cell mv-symbol"
        out.append(f'<div class="{op_cls}">{op_sym}</div>')
        for idx, c in enumerate(cells):
            if dot_after is not None and idx == dot_after:
                dot_cls = "mv-pv-dot" if is_hdr else "mv-calc-cell mv-dot"
                out.append(f'<div class="{dot_cls}">.</div>')
            if is_hdr:
                out.append(f'<div class="mv-pv-cell">{c}</div>')
                continue
            if isinstance(c, dict):
                val = c.get("val", "")
                if c.get("slashed"):
                    out.append(f'<div class="mv-calc-cell"><span class="mv-slashed">{val}</span></div>')
                elif c.get("pad"):
                    out.append(f'<div class="mv-calc-cell mv-pad-zero">{val}</div>')
                elif c.get("unit"):
                    out.append(f'<div class="mv-calc-cell mv-unit">{val}</div>')
                else:
                    out.append(f'<div class="mv-calc-cell">{val}</div>')
            else:
                out.append(f'<div class="mv-calc-cell">{c}</div>')
        return "".join(out)

    def _render_annot(items, row_cls, cell_cls):
        out = [f'<div class="{cell_cls}"></div>']
        for idx, val in enumerate(items):
            if dot_after is not None and idx == dot_after:
                out.append('<div class="mv-pv-dot"></div>')
            out.append(f'<div class="{cell_cls}">{val}</div>')
        return f'<div class="{row_cls}">{"".join(out)}</div>'

    parts = ['<div class="mv-col-board">']
    if note:
        parts.append(f'<div class="mv-board-note">{note}</div>')
    parts.append(f'<div class="mv-pv-row">{_render_cells(headers, "", is_hdr=True)}</div>')
    if borrows:
        parts.append(_render_annot(borrows, "mv-borrow-row", "mv-borrow-cell"))
    for r in rows:
        parts.append(f'<div class="mv-calc-row">{_render_cells(r["cells"], r.get("op", ""))}</div>')
    if answer_row is not None:
        parts.append('<hr class="mv-divider"/>')
        parts.append(f'<div class="mv-calc-row mv-result">{_render_cells(answer_row["cells"], answer_row.get("op", ""))}</div>')
        parts.append('<hr class="mv-double-divider"/>')
    if carries:
        parts.append(_render_annot(carries, "mv-carries-row", "mv-borrow-cell"))
    parts.append('</div>')
    return "".join(parts)


def bar_model(segments: list[tuple[str, str]], total_label: str = "", legend: str = "") -> str:
    """Website colour-coded unit bar model. segments: list of (label, color_cls)."""
    cells = "".join(
        f'<div class="mv-bar-cell {cls}">{lbl}</div>'
        for lbl, cls in segments
    )
    tot = f'<div class="mv-bar-total">{total_label}</div>' if total_label else ""
    leg = f'<div class="mv-bar-legend">{legend}</div>' if legend else ""
    return f'<div class="mv-bar-wrap">{tot}<div class="mv-bar-model">{cells}</div>{leg}</div>'


def bidmas_ladder() -> str:
    """Website 4-tier BIDMAS visual priority ladder."""
    tiers = [
        ("tier-b", "B", "1st", "Brackets", "Always simplify expressions inside brackets first before touching anything outside."),
        ("tier-i", "I", "2nd", "Indices (Powers &amp; Roots)", "Work out squares (5&sup2; = 25), cubes (4&sup3; = 64), and roots (&radic;81 = 9) next."),
        ("tier-dm", "D M", "3rd", "Division &amp; Multiplication", "Equal priority: work strictly left to right as each appears."),
        ("tier-as", "A S", "4th", "Addition &amp; Subtraction", "Equal priority: work left to right last to finish."),
    ]
    cards = "".join(
        f'<div class="mv-bidmas-tier {cls}">'
        f'  <div class="mv-bidmas-badge"><span class="mv-bidmas-letter">{lt}</span><span class="mv-bidmas-order">{ord_s}</span></div>'
        f'  <div class="mv-bidmas-body"><strong>{title}</strong>{desc}</div>'
        f'</div>'
        for cls, lt, ord_s, title, desc in tiers
    )
    return f'<div class="mv-bidmas-ladder">{cards}</div>'


def stepdown_board(lines: list[tuple[str, str, str]]) -> str:
    """Website BIDMAS step-down evaluation board with yellow highlight pills and arrows.
    lines: [(tag_cls, tag_label, expr_html), ...]; expr_html can contain <span class="mv-target">...</span>
    """
    out = ['<div class="mv-stepdown-board">']
    for idx, (tag_cls, tag_lbl, expr_html) in enumerate(lines):
        if idx > 0:
            out.append('<div class="mv-stepdown-arrow">&#8595;</div>')
        out.append(
            f'<div class="mv-stepdown-line">'
            f'  <span class="mv-stepdown-tag {tag_cls}">{tag_lbl}</span>'
            f'  <span>{expr_html}</span>'
            f'</div>'
        )
    out.append('</div>')
    return "".join(out)


def stacked_frac(num: str, den: str, whole: str = "") -> str:
    """Vertical stacked fraction with solid horizontal bar."""
    w_html = f'<span style="margin-right:1mm;font-weight:900;">{whole}</span>' if whole else ""
    return (
        f'{w_html}<span class="mv-frac">'
        f'<span class="mv-frac-num">{num}</span>'
        f'<span class="mv-frac-den">{den}</span>'
        f'</span>'
    )


def frac_equation_board(html_inner: str) -> str:
    return f'<div class="mv-frac-row">{html_inner}</div>'


def flow_boxes(items: list[tuple[str, str, str]], with_arrows: bool = True) -> str:
    """Horizontal colour-coded calculation / multiplier / reverse-percentage flow pills.
    items: [(top_label, big_value, tone), ...]
    """
    out = ['<div class="mv-flow">']
    for idx, (top, val, tone) in enumerate(items):
        if idx > 0 and with_arrows:
            out.append('<div class="mv-flow-arrow">&rarr;</div>')
        t_cls = f" {tone}" if tone else ""
        out.append(
            f'<div class="mv-flow-pill{t_cls}">'
            f'  <div class="mv-flow-top">{top}</div>'
            f'  <div class="mv-flow-val">{val}</div>'
            f'</div>'
        )
    out.append('</div>')
    return "".join(out)


def cheat_grid(cards: list[tuple[str, str, str]], cols: int = 3) -> str:
    """2- or 3-column colour-coded method/formula reference grid."""
    cls = "mv-cheat-grid cols2" if cols == 2 else "mv-cheat-grid"
    inner = "".join(
        f'<div class="mv-cheat-card {tone}">'
        f'  <div class="mv-cheat-title">{title}</div>'
        f'  <div class="mv-cheat-body">{body}</div>'
        f'</div>'
        for title, body, tone in cards
    )
    return f'<div class="{cls}">{inner}</div>'


def trap_pair(bad_title: str, bad_html: str, good_title: str, good_html: str) -> str:
    """Wrong vs Right visual trap pair."""
    return (
        f'<div class="mv-trap-pair">'
        f'  <div class="mv-trap-bad"><div class="mv-trap-hdr">&#10007; {bad_title}</div>{bad_html}</div>'
        f'  <div class="mv-trap-good"><div class="mv-trap-hdr">&#10003; {good_title}</div>{good_html}</div>'
        f'</div>'
    )


def visual_table(
    headers: list[str],
    rows: list[list],
    footer_row: list | None = None,
) -> str:
    """Structured table; cells can be strings or (text, 'hl-sky'|'hl-emerald'|'hl-amber'|'hl-purple')."""
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = []
    for row in rows:
        tds = []
        for c in row:
            if isinstance(c, tuple):
                tds.append(f'<td class="{c[1]}">{c[0]}</td>')
            else:
                tds.append(f"<td>{c}</td>")
        trs.append(f"<tr>{''.join(tds)}</tr>")
    if footer_row:
        ftds = "".join(
            f'<td class="{c[1]}">{c[0]}</td>' if isinstance(c, tuple) else f"<td>{c}</td>"
            for c in footer_row
        )
        trs.append(f'<tr class="mv-tfoot">{ftds}</tr>')
    return f'<table class="mv-table"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table>'


def worked_model_box(
    badge: str,
    title: str,
    question_html: str,
    visual_html: str,
    steps: list[str],
    answer_str: str,
    check_str: str = "",
    tone: str = "sky",
    layout: str = "side",
) -> str:
    """Flagship Website-Style Worked Exam Model card.
    layout: 'side' (visual left, steps right) or 'stack' (visual full-width above steps).
    """
    st_cls = f" {tone}" if tone != "sky" else ""
    steps_html = "".join(
        f'<div class="mv-step-item{st_cls}">'
        f'  <span class="mv-step-num">{idx}</span>'
        f'  <div>{s}</div>'
        f'</div>'
        for idx, s in enumerate(steps, 1)
    )
    body_grid = (
        f'<div class="mv-two-col"><div class="mv-visual-pane">{visual_html}</div><div class="mv-steps">{steps_html}</div></div>'
        if layout == "side"
        else f'<div class="mv-stack"><div>{visual_html}</div><div class="mv-steps">{steps_html}</div></div>'
    )
    chk = f'<span class="mv-check-tag">&#10003; Check: {check_str}</span>' if check_str else ""
    return (
        f'<div class="mv-card {tone}">'
        f'  <div class="mv-card-hdr">'
        f'    <div class="mv-card-title">{title}</div>'
        f'    <span class="mv-badge">{badge}</span>'
        f'  </div>'
        f'  <div class="mv-question">{question_html}</div>'
        f'  {body_grid}'
        f'  <div class="mv-ans-banner"><span>Final Answer: {answer_str}</span>{chk}</div>'
        f'</div>'
    )


# =============================================================================
# Crisp Inline SVG Visual Builders (ViewBox-scaled, readable fonts, 0 clipping)
# =============================================================================

def svg_wrap(svg_inner: str, caption: str = "") -> str:
    cap = f'<div class="mv-svg-cap">{caption}</div>' if caption else ""
    return f'<div class="mv-svg-box">{svg_inner}{cap}</div>'


def number_line_svg(min_v: float, max_v: float, ticks: list[float], markers: list[tuple[float, str, str]], jumps: list[tuple[float, float, str, str]], title: str = "", height_mm: float = 34) -> str:
    """Horizontal number line SVG with zero highlight, auto-sized jump pills, and staggered labels."""
    W, H = 560, 184
    x0, x1 = 46, 514
    y_line = 114

    def _x(v):
        return x0 + (v - min_v) / (max_v - min_v) * (x1 - x0)

    elems = []
    if title:
        elems.append(f'<text x="{W/2}" y="19" text-anchor="middle" font-family="Lexend,sans-serif" font-size="15" font-weight="800" fill="#0f172a">{title}</text>')
    # Axis line
    elems.append(f'<line x1="{x0-12}" y1="{y_line}" x2="{x1+12}" y2="{y_line}" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/>')
    # Ticks
    for tv in ticks:
        tx = _x(tv)
        is_zero = (abs(tv) < 1e-9)
        col = "#dc2626" if is_zero else "#475569"
        elems.append(f'<line x1="{tx:.1f}" y1="{y_line-8}" x2="{tx:.1f}" y2="{y_line+8}" stroke="{col}" stroke-width="{3 if is_zero else 1.8}"/>')
        lbl = f"{tv:g}"
        elems.append(f'<text x="{tx:.1f}" y="{y_line+25}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13.5" font-weight="800" fill="{col}">{lbl}</text>')
    # Jumps
    for idx, (a, b, lbl, col) in enumerate(jumps):
        xa, xb = _x(a), _x(b)
        xm = (xa + xb) / 2
        arc_y = 48 if idx % 2 == 0 else 72
        elems.append(f'<path d="M {xa:.1f} {y_line-8} Q {xm:.1f} {arc_y} {xb:.1f} {y_line-8}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="5,3"/>')
        elems.append(f'<circle cx="{xb:.1f}" cy="{y_line}" r="4.5" fill="{col}"/>')
        pill_w = max(56.0, min(170.0, len(lbl) * 7.8 + 16.0))
        fsize = 11.5 if len(lbl) > 10 else 12.5
        elems.append(f'<rect x="{xm-pill_w/2:.1f}" y="{arc_y-11}" width="{pill_w:.1f}" height="21" rx="5" fill="#fff" stroke="{col}" stroke-width="1.5"/>')
        elems.append(f'<text x="{xm:.1f}" y="{arc_y+3.5}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="{fsize}" font-weight="800" fill="{col}">{lbl}</text>')
    # Markers (auto-stagger close labels vertically so they never collide)
    sorted_m = sorted(markers, key=lambda item: _x(item[0]))
    last_x = -999.0
    row_idx = 0
    for mv, m_lbl, m_col in sorted_m:
        mx = _x(mv)
        if mx - last_x < 120.0:
            row_idx = (row_idx + 1) % 2
        else:
            row_idx = 0
        last_x = mx
        y_lbl = y_line + (43 if row_idx == 0 else 60)
        anc = "middle"
        if mx < 85:
            anc = "start"
        elif mx > W - 85:
            anc = "end"
        elems.append(f'<circle cx="{mx:.1f}" cy="{y_line}" r="5.5" fill="{m_col}" stroke="#fff" stroke-width="1.5"/>')
        if row_idx == 1:
            elems.append(f'<line x1="{mx:.1f}" y1="{y_line+28}" x2="{mx:.1f}" y2="{y_lbl-10}" stroke="{m_col}" stroke-width="1.2" stroke-dasharray="2,2"/>')
        elems.append(f'<text x="{mx:.1f}" y="{y_lbl}" text-anchor="{anc}" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="{m_col}">{m_lbl}</text>')

    svg = f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(elems)}</svg>'
    return svg_wrap(svg)


def formula_triangle_svg(top: str, left: str, right: str, title: str, accent: str = "#0284c7", height_mm: float = 34) -> str:
    """Crisp compound-measure formula triangle (Speed, Density, or Pay Rate)."""
    top_fs = "10.8" if len(top) >= 8 else "12.5"
    svg = (
        f'<svg viewBox="0 0 230 155" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<text x="115" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="{accent}">{title}</text>'
        f'<polygon points="115,24 8,145 222,145" fill="#f8fafc" stroke="{accent}" stroke-width="3" stroke-linejoin="round"/>'
        f'<line x1="61" y1="85" x2="169" y2="85" stroke="#0f172a" stroke-width="2.5"/>'
        f'<line x1="115" y1="85" x2="115" y2="145" stroke="#0f172a" stroke-width="2.5"/>'
        f'<text x="115" y="74" text-anchor="middle" font-family="Lexend,sans-serif" font-size="{top_fs}" font-weight="900" fill="#0f172a">{top}</text>'
        f'<text x="71" y="124" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="{accent}">{left}</text>'
        f'<text x="159" y="124" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#15803d">{right}</text>'
        f'<circle cx="115" cy="117" r="7.5" fill="#fef3c7" stroke="#d97706" stroke-width="1.2"/>'
        f'<text x="115" y="121" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="900" fill="#b45309">&times;</text>'
        f'</svg>'
    )
    return svg_wrap(svg)


def l_shape_svg(outer_w: str, outer_h: str, top_w: str, right_cut_h: str, miss_h: str, miss_w: str, split_mode: bool = False, height_mm: float = 38) -> str:
    """Crisp L-shape perimeter/area diagram highlighting missing side lengths or A/B split."""
    split_line = '<line x1="158" y1="82" x2="158" y2="145" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,4"/>' if split_mode else ""
    ab_labels = (
        '<text x="102" y="92" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13" font-weight="900" fill="#0369a1">Shape A</text>'
        '<text x="208" y="114" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13" font-weight="900" fill="#15803d">Shape B</text>'
    ) if split_mode else ""
    svg = (
        f'<svg viewBox="0 0 320 185" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<polygon points="50,30 158,30 158,82 260,82 260,145 50,145" fill="#e0f2fe" stroke="#0284c7" stroke-width="3" stroke-linejoin="round"/>'
        f'{split_line}{ab_labels}'
        f'<text x="104" y="21" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#0f172a">{top_w}</text>'
        f'<text x="38" y="92" text-anchor="end" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#0f172a">{outer_h}</text>'
        f'<text x="155" y="168" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#0f172a">{outer_w}</text>'
        f'<text x="268" y="117" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#0f172a">{right_cut_h}</text>'
        f'<text x="166" y="58" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#dc2626">{miss_h}</text>'
        f'<text x="210" y="74" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#15803d">{miss_w}</text>'
        f'</svg>'
    )
    return svg_wrap(svg)


def circle_svg(diam_lbl: str, rad_lbl: str, semi: bool = False, title: str = "", height_mm: float = 36) -> str:
    """Circle or Semicircle SVG with colour-coded diameter & radius lines."""
    if not semi:
        svg = (
            f'<svg viewBox="0 0 280 155" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
            f'<text x="140" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#0369a1">{title}</text>'
            f'<circle cx="140" cy="84" r="52" fill="#dbeafe" stroke="#0284c7" stroke-width="3.2"/>'
            f'<line x1="88" y1="84" x2="192" y2="84" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="5,3"/>'
            f'<line x1="140" y1="84" x2="177" y2="47" stroke="#dc2626" stroke-width="2.8"/>'
            f'<circle cx="140" cy="84" r="4" fill="#0f172a"/>'
            f'<text x="140" y="150" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#0f766e">{diam_lbl}</text>'
            f'<text x="198" y="48" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{rad_lbl}</text>'
            f'</svg>'
        )
    else:
        svg = (
            f'<svg viewBox="0 0 280 145" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
            f'<text x="140" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#15803d">{title}</text>'
            f'<path d="M 70 105 A 70 70 0 0 1 210 105" fill="#dcfce7" stroke="#0284c7" stroke-width="3.4"/>'
            f'<line x1="70" y1="105" x2="210" y2="105" stroke="#dc2626" stroke-width="3.2"/>'
            f'<line x1="140" y1="105" x2="140" y2="35" stroke="#7e22ce" stroke-width="2.2" stroke-dasharray="4,3"/>'
            f'<circle cx="140" cy="105" r="4" fill="#0f172a"/>'
            f'<text x="140" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{diam_lbl}</text>'
            f'<text x="133" y="78" text-anchor="end" font-family="Lexend,sans-serif" font-size="11.2" font-weight="800" fill="#7e22ce">{rad_lbl}</text>'
            f'</svg>'
        )
    return svg_wrap(svg)


def triangle_parallelogram_svg(shape: str, base_lbl: str, height_lbl: str, slant_lbl: str = "", height_mm: float = 36) -> str:
    """Triangle or Parallelogram with dashed 90-deg perpendicular height vs slant trap."""
    if shape == "triangle":
        slant_t = f'<text x="205" y="75" font-family="Lexend,sans-serif" font-size="11" font-weight="700" fill="#94a3b8">{slant_lbl}</text>' if slant_lbl else ""
        svg = (
            f'<svg viewBox="0 0 290 155" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
            f'<polygon points="45,126 245,126 145,26" fill="#e0f2fe" stroke="#0284c7" stroke-width="3" stroke-linejoin="round"/>'
            f'<line x1="145" y1="26" x2="145" y2="126" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,3"/>'
            f'<rect x="145" y="114" width="12" height="12" fill="none" stroke="#dc2626" stroke-width="1.8"/>'
            f'<text x="145" y="146" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">{base_lbl}</text>'
            f'<rect x="92" y="71" width="50" height="16" rx="4" fill="#ffffff" fill-opacity="0.9"/>'
            f'<text x="140" y="83" text-anchor="end" font-family="Lexend,sans-serif" font-size="11.2" font-weight="800" fill="#dc2626">{height_lbl}</text>'
            f'{slant_t}'
            f'</svg>'
        )
    else:
        slant_t = f'<text x="36" y="72" text-anchor="end" font-family="Lexend,sans-serif" font-size="11" font-weight="700" fill="#94a3b8">{slant_lbl}</text>' if slant_lbl else ""
        svg = (
            f'<svg viewBox="0 0 290 155" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
            f'<polygon points="36,126 196,126 246,32 86,32" fill="#dcfce7" stroke="#15803d" stroke-width="3" stroke-linejoin="round"/>'
            f'<line x1="86" y1="32" x2="86" y2="126" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,3"/>'
            f'<rect x="86" y="114" width="12" height="12" fill="none" stroke="#dc2626" stroke-width="1.8"/>'
            f'<text x="116" y="146" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">{base_lbl}</text>'
            f'<text x="94" y="84" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{height_lbl}</text>'
            f'{slant_t}'
            f'</svg>'
        )
    return svg_wrap(svg)


def trapezium_svg(a_lbl: str, b_lbl: str, h_lbl: str, height_mm: float = 36) -> str:
    svg = (
        f'<svg viewBox="0 0 290 155" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<polygon points="40,124 250,124 210,36 80,36" fill="#fef3c7" stroke="#d97706" stroke-width="3" stroke-linejoin="round"/>'
        f'<line x1="80" y1="36" x2="80" y2="124" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,3"/>'
        f'<rect x="80" y="112" width="12" height="12" fill="none" stroke="#dc2626" stroke-width="1.8"/>'
        f'<text x="145" y="24" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#0369a1">{a_lbl}</text>'
        f'<text x="145" y="144" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#0369a1">{b_lbl}</text>'
        f'<text x="88" y="84" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{h_lbl}</text>'
        f'</svg>'
    )
    return svg_wrap(svg)


def solid_svg(shape: str, labels: dict, height_mm: float = 38) -> str:
    """3D Cuboid or Cylinder wireframe with colour dimension labels."""
    if shape == "cylinder":
        svg = (
            f'<svg viewBox="0 0 260 165" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M 65 44 L 65 128 A 55 16 0 0 0 175 128 L 175 44" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.6"/>'
            f'<ellipse cx="120" cy="44" rx="55" ry="16" fill="#bae6fd" stroke="#0284c7" stroke-width="2.6"/>'
            f'<path d="M 65 128 A 55 16 0 0 1 175 128" fill="none" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4,3"/>'
            f'<line x1="120" y1="44" x2="175" y2="44" stroke="#dc2626" stroke-width="2.4"/>'
            f'<circle cx="120" cy="44" r="3.5" fill="#0f172a"/>'
            f'<text x="148" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{labels.get("r", "r")}</text>'
            f'<text x="184" y="92" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#15803d">{labels.get("h", "h")}</text>'
            f'<text x="120" y="158" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="700" fill="#475569">{labels.get("sub", "")}</text>'
            f'</svg>'
        )
    else:
        svg = (
            f'<svg viewBox="0 0 280 165" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
            f'<polygon points="40,56 175,56 175,132 40,132" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>'
            f'<polygon points="40,56 90,28 225,28 175,56" fill="#bae6fd" stroke="#0284c7" stroke-width="2.5"/>'
            f'<polygon points="175,56 225,28 225,104 175,132" fill="#7dd3fc" stroke="#0284c7" stroke-width="2.5"/>'
            f'<text x="108" y="150" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#0369a1">{labels.get("l", "l")}</text>'
            f'<text x="208" y="128" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#7e22ce">{labels.get("w", "w")}</text>'
            f'<text x="232" y="72" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{labels.get("h", "h")}</text>'
            f'</svg>'
        )
    return svg_wrap(svg)


def bearing_compass_svg(angle_deg: float, label: str, back_label: str = "", height_mm: float = 38) -> str:
    """Clockwise 3-figure bearing diagram from North."""
    cx, cy, r = 110, 92, 54
    rad = math.radians(angle_deg - 90)
    tx, ty = cx + r * math.cos(rad), cy + r * math.sin(rad)
    arc_r = 26
    ax, ay = cx + arc_r * math.cos(rad), cy + arc_r * math.sin(rad)
    large_arc = 1 if angle_deg > 180 else 0
    svg = (
        f'<svg viewBox="0 0 260 170" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-66}" stroke="#0f172a" stroke-width="2.5"/>'
        f'<text x="{cx}" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13" font-weight="900" fill="#0f172a">N (000&deg;)</text>'
        f'<path d="M {cx} {cy-arc_r} A {arc_r} {arc_r} 0 {large_arc} 1 {ax:.1f} {ay:.1f}" fill="none" stroke="#dc2626" stroke-width="2.6"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#0284c7" stroke-width="3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#0f172a"/>'
        f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4.5" fill="#0284c7"/>'
        f'<text x="172" y="76" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#dc2626">{label}</text>'
        + (f'<text x="172" y="100" font-family="Lexend,sans-serif" font-size="11" font-weight="700" fill="#15803d">{back_label}</text>' if back_label else "")
        + '</svg>'
    )
    return svg_wrap(svg)


def pie_chart_svg(slices: list[tuple[str, float, str]], size_mm: float = 38) -> str:
    """Accurate colour SVG Pie Chart with angle labels. slices: [(label, deg, hex), ...]"""
    cx, cy, r = 100, 92, 68
    start = -90.0
    paths = []
    legends = []
    ly = 36
    for lbl, deg, col in slices:
        end = start + deg
        a1, a2 = math.radians(start), math.radians(end)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        large = 1 if deg > 180 else 0
        paths.append(
            f'<path d="M {cx} {cy} L {x1:.1f} {y1:.1f} A {r} {r} 0 {large} 1 {x2:.1f} {y2:.1f} Z" '
            f'fill="{col}" stroke="#ffffff" stroke-width="2.2"/>'
        )
        amid = math.radians(start + deg / 2)
        lx, ly_t = cx + (r * 0.62) * math.cos(amid), cy + (r * 0.62) * math.sin(amid)
        slice_txt = "?&deg;" if "?" in lbl else f"{deg:g}&deg;"
        paths.append(
            f'<text x="{lx:.1f}" y="{ly_t+4:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" '
            f'font-size="10.5" font-weight="900" fill="#ffffff">{slice_txt}</text>'
        )
        leg_txt = lbl if ("?" in lbl or "&deg;" in lbl or "\u00b0" in lbl) else f"{lbl} ({deg:g}&deg;)"
        legends.append(
            f'<rect x="192" y="{ly-10}" width="12" height="12" rx="3" fill="{col}"/>'
            f'<text x="210" y="{ly}" font-family="Lexend,sans-serif" font-size="11" font-weight="700" fill="#0f172a">{leg_txt}</text>'
        )
        ly += 24
        start = end
    svg = f'<svg viewBox="0 0 340 180" style="width:100%;height:{size_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(paths)}{"".join(legends)}</svg>'
    return svg_wrap(svg)


def scatter_svg(x_lbl: str, y_lbl: str, points: list[tuple[float, float]], line: tuple[tuple[float, float], tuple[float, float]], read: tuple[float, float] | None = None, outlier: tuple[float, float] | None = None, height_mm: float = 42, x_ticks: list[str] | None = None, y_ticks: list[str] | None = None) -> str:
    """Annotated scatter graph SVG with Line of Best Fit, optional axis tick numbers, read-off & outlier."""
    W, H = 345, 200
    ox, oy, pw, ph = 54, 150, 258, 126  # 0..10 normalised plot box
    def _px(x, y):
        return ox + (x / 10.0) * pw, oy - (y / 10.0) * ph

    el = [
        # Grid
        "".join(f'<line x1="{ox + i*pw/5:.1f}" y1="{oy-ph}" x2="{ox + i*pw/5:.1f}" y2="{oy}" stroke="#e2e8f0" stroke-width="1"/>' for i in range(1, 6)),
        "".join(f'<line x1="{ox}" y1="{oy - i*ph/5:.1f}" x2="{ox+pw}" y2="{oy - i*ph/5:.1f}" stroke="#e2e8f0" stroke-width="1"/>' for i in range(1, 6)),
        f'<line x1="{ox}" y1="{oy}" x2="{ox+pw+8}" y2="{oy}" stroke="#0f172a" stroke-width="2.2"/>',
        f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy-ph-8}" stroke="#0f172a" stroke-width="2.2"/>',
        f'<text x="{ox+pw/2}" y="{H-6}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0f172a">{x_lbl}</text>',
        f'<text x="14" y="{oy-ph/2}" text-anchor="middle" transform="rotate(-90 14 {oy-ph/2})" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0f172a">{y_lbl}</text>',
    ]
    if x_ticks:
        for i, xt in enumerate(x_ticks):
            tx = ox + i * (pw / max(1, len(x_ticks) - 1))
            el.append(f'<text x="{tx:.1f}" y="{oy+14}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="700" fill="#475569">{xt}</text>')
    if y_ticks:
        for i, yt in enumerate(y_ticks):
            ty = oy - i * (ph / max(1, len(y_ticks) - 1))
            el.append(f'<text x="{ox-6}" y="{ty+3.5:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="9.5" font-weight="700" fill="#475569">{yt}</text>')
    (lx1, ly1), (lx2, ly2) = line
    p1x, p1y = _px(lx1, ly1)
    p2x, p2y = _px(lx2, ly2)
    el.append(f'<line x1="{p1x:.1f}" y1="{p1y:.1f}" x2="{p2x:.1f}" y2="{p2y:.1f}" stroke="#16a34a" stroke-width="2.6"/>')
    if read:
        rx, ry = _px(read[0], read[1])
        el.append(f'<line x1="{rx:.1f}" y1="{oy}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>')
        el.append(f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{ox}" y2="{ry:.1f}" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>')
        el.append(f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="4.5" fill="#dc2626"/>')
    for x, y in points:
        px, py = _px(x, y)
        el.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="#0284c7" stroke="#fff" stroke-width="1"/>')
    if outlier:
        opx, opy = _px(outlier[0], outlier[1])
        el.append(f'<circle cx="{opx:.1f}" cy="{opy:.1f}" r="4.5" fill="#dc2626"/>')
        el.append(f'<circle cx="{opx:.1f}" cy="{opy:.1f}" r="10" fill="none" stroke="#dc2626" stroke-width="2" stroke-dasharray="3,2"/>')
        el.append(f'<text x="{opx+12:.1f}" y="{opy+4:.1f}" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#dc2626">Outlier</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def prob_scale_svg(markers: list[tuple[float, str, str]], height_mm: float = 28) -> str:
    """0 to 1 probability scale bar with benchmark labels and markers."""
    W, H = 560, 120
    x0, x1, y = 44, 516, 62
    def _x(p): return x0 + p * (x1 - x0)
    el = [
        f'<defs><linearGradient id="pg" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#fee2e2"/><stop offset="50%" stop-color="#fef3c7"/><stop offset="100%" stop-color="#dcfce7"/></linearGradient></defs>',
        f'<rect x="{x0}" y="{y-8}" width="{x1-x0}" height="16" rx="8" fill="url(#pg)" stroke="#0f172a" stroke-width="2"/>',
    ]
    for pv, pl in [(0, "0 (Impossible)"), (0.25, "0.25"), (0.5, "0.5 (Evens)"), (0.75, "0.75"), (1, "1 (Certain)")]:
        tx = _x(pv)
        el.append(f'<line x1="{tx:.1f}" y1="{y-12}" x2="{tx:.1f}" y2="{y+12}" stroke="#0f172a" stroke-width="2"/>')
        el.append(f'<text x="{tx:.1f}" y="{y+30}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13.5" font-weight="800" fill="#334155">{pl}</text>')
    for pv, mlbl, mcol in markers:
        mx = _x(pv)
        el.append(f'<circle cx="{mx:.1f}" cy="{y}" r="6" fill="{mcol}" stroke="#fff" stroke-width="1.8"/>')
        el.append(f'<line x1="{mx:.1f}" y1="{y-8}" x2="{mx:.1f}" y2="26" stroke="{mcol}" stroke-width="2"/>')
        el.append(f'<text x="{mx:.1f}" y="20" text-anchor="middle" font-family="Lexend,sans-serif" font-size="14" font-weight="900" fill="{mcol}">{mlbl}</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def prob_tree_svg(
    s1_lbl: str,
    s2_lbl: str,
    b1_top: tuple[str, str],
    b1_bot: tuple[str, str],
    b2_top_top: tuple[str, str],
    b2_top_bot: tuple[str, str],
    b2_bot_top: tuple[str, str],
    b2_bot_bot: tuple[str, str],
    outcomes: list[tuple[str, str, str]],
    height_mm: float = 48,
) -> str:
    """Full labelled 2-stage probability tree diagram with 4 end outcomes.
    outcomes: [(pair_label, product_expr, color_hex), ...] for all 4 leaf nodes top->bottom
    """
    el = [
        f'<text x="95" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#0369a1">{s1_lbl}</text>',
        f'<text x="245" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#7e22ce">{s2_lbl}</text>',
        '<text x="395" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#15803d">Combined Outcome</text>',
        # Stage 1 lines
        '<line x1="26" y1="115" x2="145" y2="62" stroke="#0284c7" stroke-width="2.6"/>',
        '<line x1="26" y1="115" x2="145" y2="168" stroke="#dc2626" stroke-width="2.6"/>',
        '<circle cx="26" cy="115" r="4.5" fill="#0f172a"/>',
        f'<text x="82" y="76" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0369a1">{b1_top[0]}</text>',
        f'<text x="94" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0284c7">{b1_top[1]}</text>',
        f'<text x="82" y="160" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#b91c1c">{b1_bot[0]}</text>',
        f'<text x="94" y="136" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#dc2626">{b1_bot[1]}</text>',
        # Stage 2 top lines
        '<line x1="145" y1="62" x2="290" y2="38" stroke="#16a34a" stroke-width="2.4"/>',
        '<line x1="145" y1="62" x2="290" y2="88" stroke="#d97706" stroke-width="2.4"/>',
        '<circle cx="145" cy="62" r="4" fill="#0284c7"/>',
        f'<text x="215" y="42" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#15803d">{b2_top_top[0]} ({b2_top_top[1]})</text>',
        f'<text x="215" y="92" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#b45309">{b2_top_bot[0]} ({b2_top_bot[1]})</text>',
        # Stage 2 bottom lines
        '<line x1="145" y1="168" x2="290" y2="142" stroke="#16a34a" stroke-width="2.4"/>',
        '<line x1="145" y1="168" x2="290" y2="192" stroke="#dc2626" stroke-width="2.4"/>',
        '<circle cx="145" cy="168" r="4" fill="#dc2626"/>',
        f'<text x="215" y="144" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#15803d">{b2_bot_top[0]} ({b2_bot_top[1]})</text>',
        f'<text x="215" y="196" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#b91c1c">{b2_bot_bot[0]} ({b2_bot_bot[1]})</text>',
    ]
    ys = [38, 88, 142, 192]
    for y, (pair_l, prod_e, col) in zip(ys, outcomes):
        el.append(f'<circle cx="290" cy="{y}" r="4" fill="{col}"/>')
        el.append(f'<text x="302" y="{y+4}" font-family="Lexend,sans-serif" font-size="10.8" font-weight="800" fill="{col}">{pair_l}: {prod_e}</text>')
    svg = f'<svg viewBox="0 0 510 212" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def quick_reminder_strip(title: str, pills: list[tuple[str, str, str]], badge: str = "QUICK REMINDER") -> str:
    """Compact 1-row visual formula & method reminder bar for practice-first workbooks.
    pills: list of (pill_title, pill_body_html, tone) where tone in {'sky','emerald','amber','purple'}.
    """
    items = []
    for p_title, p_body, tone in pills:
        t_cls = tone if tone in ("sky", "emerald", "amber", "purple") else "sky"
        items.append(f'<div class="mv-quick-pill {t_cls}"><span class="qt">{p_title}</span>{p_body}</div>')
    return (
        f'<div class="mv-quick-strip">'
        f'<div class="mv-quick-hdr"><span>{title}</span><span class="mv-badge sky">{badge}</span></div>'
        f'<div class="mv-quick-pills">{"".join(items)}</div>'
        f'</div>'
    )


def fluency_drill_grid(
    title: str,
    badge: str,
    drills: list[tuple[str, str]],
    cols: int = 2,
    box_h_mm: float = 17.0,
    tone: str = "sky",
    fill: bool = True,
) -> str:
    """High-volume fluency drill grid with 5mm squared workspace per card and NO Answer: line.
    drills: list of (num_label, prompt_html).
    """
    t_cls = tone if tone in ("sky", "emerald", "amber", "purple") else "sky"
    c_cls = f" c{cols}" if cols in (1, 3) else ""
    f_cls = " fill" if fill else ""
    cards = []
    for num_lbl, prompt_html in drills:
        cards.append(
            f'<div class="mv-drill-card">'
            f'<div class="mv-drill-q"><span class="mv-drill-num">{num_lbl}</span><span>{prompt_html}</span></div>'
            f'<div class="mv-drill-wa" style="min-height:{box_h_mm}mm;"></div>'
            f'</div>'
        )
    return (
        f'<div class="mv-drill-wrap t-{t_cls}{f_cls}">'
        f'<div class="mv-drill-hdr"><span>{title}</span><span class="mv-badge {t_cls}">{badge}</span></div>'
        f'<div class="mv-drill-grid{c_cls}">{"".join(cards)}</div>'
        f'</div>'
    )


def clock_svg(
    hour: int,
    minute: int,
    label: str = "",
    digital_str: str = "",
    height_mm: float = 36,
) -> str:
    """Analogue clock SVG with clear hour/minute hands and optional digital time badge."""
    import math
    cx, cy, r = 90.0, 90.0, 72.0
    el = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f8fafc" stroke="#0284c7" stroke-width="3.2"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r-6}" fill="none" stroke="#e2e8f0" stroke-width="1"/>',
    ]
    for m in range(60):
        ang = math.radians(m * 6 - 90)
        is_hr = (m % 5 == 0)
        r1 = r - (10 if is_hr else 5)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        x2, y2 = cx + (r - 2) * math.cos(ang), cy + (r - 2) * math.sin(ang)
        sw = "2.2" if is_hr else "1"
        col = "#334155" if is_hr else "#94a3b8"
        el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"/>')
    for h in range(1, 13):
        ang = math.radians(h * 30 - 90)
        tx, ty = cx + (r - 20) * math.cos(ang), cy + (r - 20) * math.sin(ang) + 4
        el.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#0f172a">{h}</text>')
    hr_ang = math.radians(((hour % 12) + minute / 60.0) * 30 - 90)
    min_ang = math.radians(minute * 6 - 90)
    hx, hy = cx + 30 * math.cos(hr_ang), cy + 30 * math.sin(hr_ang)
    mx, my = cx + 41 * math.cos(min_ang), cy + 41 * math.sin(min_ang)
    el.append(f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#0284c7" stroke-width="3.5" stroke-linecap="round"/>')
    el.append(f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#dc2626" stroke-width="4.6" stroke-linecap="round"/>')
    el.append(f'<circle cx="{cx}" cy="{cy}" r="4.8" fill="#0f172a"/>')
    if digital_str:
        el.append(f'<rect x="178" y="64" width="118" height="44" rx="8" fill="#0f172a" stroke="#0284c7" stroke-width="2"/>')
        el.append(f'<text x="237" y="92" text-anchor="middle" font-family="Lexend,sans-serif" font-size="18" font-weight="900" fill="#38bdf8">{digital_str}</text>')
    if label:
        lx = 237 if digital_str else cx
        ly = 132 if digital_str else 178
        el.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#334155">{label}</text>')
    W = 310 if digital_str else 180
    H = 186 if (label and not digital_str) else 180
    svg = f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def compass_rose_svg(
    highlight: str = "E",
    turn_lbl: str = "",
    height_mm: float = 36,
) -> str:
    """8-point/4-point compass rose with optional turn callout badge."""
    cx, cy = 110.0, 92.0
    dirs = [
        ("N", 0, -60, True), ("S", 0, 66, True), ("E", 64, 4, True), ("W", -64, 4, True),
        ("NE", 42, -38, False), ("SE", 42, 46, False), ("SW", -42, 46, False), ("NW", -42, -38, False),
    ]
    el = [
        f'<circle cx="{cx}" cy="{cy}" r="50" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.8"/>',
        f'<line x1="{cx}" y1="{cy-46}" x2="{cx}" y2="{cy+46}" stroke="#334155" stroke-width="2.4"/>',
        f'<line x1="{cx-46}" y1="{cy}" x2="{cx+46}" y2="{cy}" stroke="#334155" stroke-width="2.4"/>',
        f'<line x1="{cx-32}" y1="{cy-32}" x2="{cx+32}" y2="{cy+32}" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="3,2"/>',
        f'<line x1="{cx-32}" y1="{cy+32}" x2="{cx+32}" y2="{cy-32}" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="3,2"/>',
        f'<polygon points="{cx},{cy-50} {cx-6},{cy-36} {cx+6},{cy-36}" fill="#0284c7"/>',
    ]
    for lbl, dx, dy, major in dirs:
        is_hl = (lbl == highlight)
        if is_hl:
            el.append(f'<circle cx="{cx+dx}" cy="{cy+dy-4}" r="14" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>')
        col = "#b91c1c" if is_hl else ("#0f172a" if major else "#475569")
        fs = "13" if major else "10.5"
        el.append(f'<text x="{cx+dx}" y="{cy+dy}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="{fs}" font-weight="900" fill="{col}">{lbl}</text>')
    if turn_lbl:
        el.append(f'<rect x="195" y="64" width="160" height="54" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>')
        el.append(f'<text x="275" y="96" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="800" fill="#065f46">{turn_lbl}</text>')
    W = 365 if turn_lbl else 220
    svg = f'<svg viewBox="0 0 {W} 182" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def grid_ref_svg(
    highlight_cell: tuple[str, int] = ("C", 4),
    label: str = "Clinic Desk",
    cols: int = 5,
    rows: int = 5,
    markers: list[tuple[str, int, str, str]] | None = None,
    height_mm: float = 38,
) -> str:
    """Simple alphanumeric map grid reference diagram (e.g. A1 to E5)."""
    cw, ch = 40.0, 28.0
    ox, oy = 46.0, 14.0
    letters = [chr(65 + i) for i in range(cols)]
    all_m = list(markers or [])
    if highlight_cell:
        all_m.insert(0, (highlight_cell[0], highlight_cell[1], label, "#0284c7"))
    m_map = {(c.upper(), r): (lbl, col) for c, r, lbl, col in all_m}
    el = []
    for ci, ch_lbl in enumerate(letters):
        for ri in range(rows):
            row_num = rows - ri
            x = ox + ci * cw
            y = oy + ri * ch
            hit = m_map.get((ch_lbl, row_num))
            fill = "#e0f2fe" if hit else "#ffffff"
            sw = "2.2" if hit else "1"
            sc = hit[1] if hit else "#94a3b8"
            el.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{fill}" stroke="{sc}" stroke-width="{sw}"/>')
            if hit:
                el.append(f'<text x="{x+cw/2}" y="{y+ch/2+3.5}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.6" font-weight="900" fill="{hit[1]}">{hit[0]}</text>')
    for ci, ch_lbl in enumerate(letters):
        el.append(f'<text x="{ox + ci*cw + cw/2}" y="{oy + rows*ch + 16}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#0f172a">{ch_lbl}</text>')
    for ri in range(rows):
        row_num = rows - ri
        el.append(f'<text x="{ox - 12}" y="{oy + ri*ch + ch/2 + 4}" text-anchor="end" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#0f172a">{row_num}</text>')
    W = ox + cols * cw + 18
    H = oy + rows * ch + 26
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def bar_chart_svg(
    title: str,
    y_lbl: str,
    bars: list[tuple[str, float, str]],
    max_y: float | None = None,
    step_y: float | None = None,
    height_mm: float = 40,
    show_values: bool = True,
    legend: list[tuple[str, str]] | None = None,
) -> str:
    """Clean vertical colour bar chart SVG with labelled axes, optional values, and optional legend."""
    W, H = 450.0, 212.0 if legend else 200.0
    ox, oy, gw, gh = 58.0, 34.0 if legend else 24.0, 370.0, 140.0
    top_v = max_y if max_y is not None else max((v for _, v, _ in bars), default=10) * 1.15
    if top_v <= 0:
        top_v = 10.0
    step = step_y if step_y is not None else max(1.0, round(top_v / 5.0))
    el = [
        f'<text x="{W/2}" y="15" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0f172a">{title}</text>',
        f'<text x="15" y="{oy + gh/2}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#475569" transform="rotate(-90 15 {oy + gh/2})">{y_lbl}</text>',
    ]
    if legend:
        lx = ox + 10
        for l_txt, l_col in legend:
            el.append(f'<rect x="{lx}" y="20" width="10" height="10" rx="2" fill="{l_col}" stroke="#0f172a" stroke-width="0.8"/>')
            el.append(f'<text x="{lx+14}" y="28.5" font-family="Lexend,sans-serif" font-size="9" font-weight="700" fill="#1e293b">{l_txt}</text>')
            lx += max(68, len(l_txt) * 6.5 + 24)
    v = 0.0
    while v <= top_v + 1e-6:
        yy = oy + gh - (v / top_v) * gh
        lbl = f"{int(v)}" if abs(v - round(v)) < 1e-6 else f"{v:.1f}"
        el.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox+gw}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        el.append(f'<text x="{ox-6}" y="{yy+3.5:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="9.5" font-weight="700" fill="#475569">{lbl}</text>')
        v += step
    el.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    el.append(f'<line x1="{ox}" y1="{oy+gh}" x2="{ox+gw}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    n = max(1, len(bars))
    slot = gw / n
    bw = min(46.0, slot * 0.58)
    for i, (b_lbl, b_val, b_col) in enumerate(bars):
        bx = ox + i * slot + (slot - bw) / 2.0
        bh = max(2.0, (b_val / top_v) * gh)
        by = oy + gh - bh
        val_txt = f"{int(b_val)}" if abs(b_val - round(b_val)) < 1e-6 else f"{b_val:.1f}"
        el.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{b_col}" stroke="#0f172a" stroke-width="1"/>')
        if show_values:
            el.append(f'<text x="{bx+bw/2:.1f}" y="{by-4:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="900" fill="#0f172a">{val_txt}</text>')
        el.append(f'<text x="{bx+bw/2:.1f}" y="{oy+gh+16:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.2" font-weight="800" fill="#1e293b">{b_lbl}</text>')
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def line_graph_svg(
    title: str,
    y_lbl: str,
    x_labels: list[str],
    y_vals: list[float],
    y_min: float,
    y_max: float,
    y_step: float,
    height_mm: float = 38,
) -> str:
    """Clean time-series line graph SVG with horizontal/vertical gridlines for reading values."""
    W, H = 440.0, 195.0
    ox, oy, gw, gh = 62.0, 26.0, 352.0, 134.0
    el = [
        f'<text x="{W/2}" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0f172a">{title}</text>',
        f'<text x="15" y="{oy+gh/2}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#475569" transform="rotate(-90 15 {oy+gh/2})">{y_lbl}</text>',
    ]
    v = y_min
    while v <= y_max + 1e-6:
        yy = oy + gh - ((v - y_min) / (y_max - y_min)) * gh
        lbl = f"{v:.1f}" if abs(y_step - round(y_step)) > 1e-6 else f"{int(round(v))}"
        el.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox+gw}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        el.append(f'<text x="{ox-6}" y="{yy+3.5:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="9" font-weight="700" fill="#475569">{lbl}</text>')
        v += y_step
    n = max(2, len(x_labels))
    pts = []
    for i, (xl, yv) in enumerate(zip(x_labels, y_vals)):
        xx = ox + (i / (n - 1)) * (gw - 24) + 12
        yy = oy + gh - ((yv - y_min) / (y_max - y_min)) * gh
        pts.append((xx, yy))
        el.append(f'<line x1="{xx:.1f}" y1="{oy}" x2="{xx:.1f}" y2="{oy+gh}" stroke="#e2e8f0" stroke-width="1"/>')
        el.append(f'<text x="{xx:.1f}" y="{oy+gh+16}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.2" font-weight="800" fill="#1e293b">{xl}</text>')
    el.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    el.append(f'<line x1="{ox}" y1="{oy+gh}" x2="{ox+gw}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    p_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    el.append(f'<polyline points="{p_str}" fill="none" stroke="#7e22ce" stroke-width="2.8"/>')
    for x, y in pts:
        el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#7e22ce" stroke="#fff" stroke-width="1.5"/>')
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def gable_wall_svg(w_str: str, rect_h_str: str, tri_h_str: str, win_str: str, height_mm: float = 34) -> str:
    """Labelled gable house wall with rectangular base, triangular roof apex, and window cutout."""
    svg = (
        f'<svg viewBox="0 0 360 154" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        '<polygon points="90,56 180,14 270,56" fill="#fef3c7" stroke="#d97706" stroke-width="2.4"/>'
        '<rect x="90" y="56" width="180" height="76" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.4"/>'
        '<rect x="138" y="74" width="84" height="40" fill="#ffffff" stroke="#64748b" stroke-width="2" stroke-dasharray="4,2"/>'
        f'<text x="180" y="90" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#475569">Window</text>'
        f'<text x="180" y="104" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">{win_str}</text>'
        '<line x1="180" y1="14" x2="180" y2="56" stroke="#b45309" stroke-width="1.8" stroke-dasharray="3,2"/>'
        '<rect x="184" y="34" width="34" height="14" rx="3" fill="#fef3c7" fill-opacity="0.95"/>'
        f'<text x="186" y="45" text-anchor="start" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#b45309">{tri_h_str}</text>'
        f'<text x="278" y="98" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0369a1">{rect_h_str}</text>'
        f'<text x="180" y="148" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">{w_str}</text>'
        '</svg>'
    )
    return svg_wrap(svg)


def scatter_grid_svg(
    title: str,
    x_lbl: str,
    y_lbl: str,
    points: list[tuple[float, float]],
    x_max: float,
    y_max: float,
    x_step: float,
    y_step: float,
    height_mm: float = 40,
) -> str:
    """Crisp scatter plot SVG with gridlines so learners can draw a line of best fit."""
    W, H = 440.0, 200.0
    ox, oy, gw, gh = 58.0, 24.0, 354.0, 140.0
    el = [
        f'<text x="{W/2}" y="15" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0f172a">{title}</text>',
        f'<text x="15" y="{oy+gh/2}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#475569" transform="rotate(-90 15 {oy+gh/2})">{y_lbl}</text>',
        f'<text x="{ox+gw/2}" y="{H-4}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#475569">{x_lbl}</text>',
    ]
    v = 0.0
    while v <= y_max + 1e-6:
        yy = oy + gh - (v / y_max) * gh
        el.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox+gw}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        el.append(f'<text x="{ox-6}" y="{yy+3.5:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="9" font-weight="700" fill="#475569">{int(round(v))}</text>')
        v += y_step
    x = 0.0
    while x <= x_max + 1e-6:
        xx = ox + (x / x_max) * gw
        el.append(f'<line x1="{xx:.1f}" y1="{oy}" x2="{xx:.1f}" y2="{oy+gh}" stroke="#e2e8f0" stroke-width="1"/>')
        el.append(f'<text x="{xx:.1f}" y="{oy+gh+14}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="700" fill="#475569">{int(round(x))}</text>')
        x += x_step
    el.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    el.append(f'<line x1="{ox}" y1="{oy+gh}" x2="{ox+gw}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    for px, py in points:
        sx = ox + (px / x_max) * gw
        sy = oy + gh - (py / y_max) * gh
        el.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="4.2" fill="#0284c7" stroke="#fff" stroke-width="1.2"/>')
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)


def elevation_cubes_svg(height_mm: float = 36) -> str:
    """3D stepped cube stack (3, 2, 1 high) rendered in painter's order with complete top & right 3D faces."""
    el = [
        '<rect x="6" y="6" width="146" height="128" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<text x="79" y="21" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">3D Cube Stack (6 cubes)</text>',
    ]
    s, dx, dy = 24, 12, -9
    x_start, y_bottom = 26, 114
    front_cols = ["#bae6fd", "#7dd3fc", "#38bdf8"]
    # Painter's order: col 0 -> 2, row 0 (bottom) -> h-1 (top)
    for col, h in [(0, 3), (1, 2), (2, 1)]:
        for row in range(h):
            fx = x_start + col * s
            fy = y_bottom - (row + 1) * s
            fc = front_cols[(row + col) % len(front_cols)]
            # Front face
            el.append(f'<rect x="{fx}" y="{fy}" width="{s}" height="{s}" fill="{fc}" stroke="#0284c7" stroke-width="1.6"/>')
            # Top face
            el.append(f'<polygon points="{fx},{fy} {fx+dx},{fy+dy} {fx+s+dx},{fy+dy} {fx+s},{fy}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" stroke-linejoin="round"/>')
            # Right side face
            el.append(f'<polygon points="{fx+s},{fy} {fx+s+dx},{fy+dy} {fx+s+dx},{fy+s+dy} {fx+s},{fy+s}" fill="#0ea5e9" stroke="#0284c7" stroke-width="1.5" stroke-linejoin="round"/>')
    el.append('<text x="68" y="128" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="800" fill="#dc2626">Front &#8593;</text>')
    for ox, title in [(170, "Front Elevation Grid"), (320, "Plan (Top View) Grid")]:
        el.append(f'<text x="{ox+48}" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#334155">{title}</text>')
        for r in range(4):
            for c in range(4):
                el.append(f'<rect x="{ox+c*24}" y="{30+r*24}" width="24" height="24" fill="#ffffff" stroke="#94a3b8" stroke-width="1.1"/>')
    svg = f'<svg viewBox="0 0 440 140" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return svg_wrap(svg)
