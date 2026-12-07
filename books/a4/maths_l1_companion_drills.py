# -*- coding: utf-8 -*-
"""
books/a4/maths_l1_companion_drills.py
=============================================================================
Practice-first Extension Drills & Multi-Step Exam Questions for all 34
worksheets of MasterFunctionalSkills_Maths_Level_1_Companion_Workbook.pdf.

Exports:
  - build_l1_companion_worksheet_html(ws_idx, unit_num, title, context_note, qs)
      -> (page1_html, page2_html)
  - L1_DRILL_ANSWER_KEY
      -> list[tuple[int, str, list[str], list[str]]]

Strictly Level 1 Pearson Edexcel Functional Skills scope, UK English spelling,
no Answer: lines inside squared working boxes, 0 overflows.
=============================================================================
"""

from __future__ import annotations

import a4_kit as K
import maths_l2_visual_components as V


# ---------------------------------------------------------------------------
# Compact Inline SVG Helpers for Level 1 Data & Geometry Exam Questions
# ---------------------------------------------------------------------------
def _svg_bar_chart_clean(
    title: str,
    y_lbl: str,
    bars: list[tuple[str, float, str]],
    max_y: float,
    step_y: float,
    height_mm: float = 31.0,
) -> str:
    """Bar chart SVG without top-of-bar value labels so learners read the axis."""
    W, H = 400.0, 186.0
    ox, oy, gw, gh = 54.0, 22.0, 326.0, 130.0
    el = [
        f'<text x="{W/2}" y="14" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0f172a">{title}</text>',
        f'<text x="14" y="{oy + gh/2}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#475569" transform="rotate(-90 14 {oy + gh/2})">{y_lbl}</text>',
    ]
    half_step = step_y / 2.0
    v = 0.0
    while v <= max_y + 1e-6:
        yy = oy + gh - (v / max_y) * gh
        is_major = abs((v / step_y) - round(v / step_y)) < 1e-6
        col = "#cbd5e1" if is_major else "#f1f5f9"
        el.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox+gw}" y2="{yy:.1f}" stroke="{col}" stroke-width="1"/>')
        if is_major:
            lbl = f"{int(v)}" if abs(v - round(v)) < 1e-6 else f"{v:g}"
            el.append(f'<text x="{ox-6}" y="{yy+3.5:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="9.5" font-weight="700" fill="#334155">{lbl}</text>')
        v += half_step
    el.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    el.append(f'<line x1="{ox}" y1="{oy+gh}" x2="{ox+gw}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    n = max(1, len(bars))
    slot = gw / n
    bw = min(44.0, slot * 0.58)
    for i, (b_lbl, b_val, b_col) in enumerate(bars):
        bx = ox + i * slot + (slot - bw) / 2.0
        bh = max(2.0, (b_val / max_y) * gh)
        by = oy + gh - bh
        el.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="{b_col}" stroke="#0f172a" stroke-width="1.1"/>')
        el.append(f'<text x="{bx+bw/2:.1f}" y="{oy+gh+15:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#1e293b">{b_lbl}</text>')
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _svg_dual_bar_chart(
    title: str,
    y_lbl: str,
    series_names: tuple[str, str],
    series_cols: tuple[str, str],
    cats: list[tuple[str, float, float]],
    max_y: float,
    step_y: float,
    height_mm: float = 31.0,
) -> str:
    """Clean dual bar chart SVG with legend."""
    W, H = 410.0, 190.0
    ox, oy, gw, gh = 54.0, 26.0, 336.0, 128.0
    el = [
        f'<text x="150" y="14" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0f172a">{title}</text>',
        f'<rect x="258" y="5" width="10" height="10" rx="2" fill="{series_cols[0]}" stroke="#0f172a" stroke-width="0.8"/>',
        f'<text x="272" y="14" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">{series_names[0]}</text>',
        f'<rect x="330" y="5" width="10" height="10" rx="2" fill="{series_cols[1]}" stroke="#0f172a" stroke-width="0.8"/>',
        f'<text x="344" y="14" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">{series_names[1]}</text>',
        f'<text x="14" y="{oy + gh/2}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#475569" transform="rotate(-90 14 {oy + gh/2})">{y_lbl}</text>',
    ]
    half_step = step_y / 2.0
    v = 0.0
    while v <= max_y + 1e-6:
        yy = oy + gh - (v / max_y) * gh
        is_major = abs((v / step_y) - round(v / step_y)) < 1e-6
        col = "#cbd5e1" if is_major else "#f1f5f9"
        el.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox+gw}" y2="{yy:.1f}" stroke="{col}" stroke-width="1"/>')
        if is_major:
            el.append(f'<text x="{ox-6}" y="{yy+3.5:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="9.5" font-weight="700" fill="#334155">{v:g}</text>')
        v += half_step
    el.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    el.append(f'<line x1="{ox}" y1="{oy+gh}" x2="{ox+gw}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    n = max(1, len(cats))
    slot = gw / n
    bw = min(26.0, slot * 0.30)
    for i, (c_lbl, v1, v2) in enumerate(cats):
        cx = ox + i * slot + slot / 2.0
        for idx, (val, col) in enumerate(((v1, series_cols[0]), (v2, series_cols[1]))):
            bx = cx - bw - 1.5 if idx == 0 else cx + 1.5
            bh = max(2.0, (val / max_y) * gh)
            by = oy + gh - bh
            el.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2.5" fill="{col}" stroke="#0f172a" stroke-width="1"/>')
        el.append(f'<text x="{cx:.1f}" y="{oy+gh+15:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#1e293b">{c_lbl}</text>')
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _svg_pictogram(
    title: str,
    key_label: str,
    rows: list[tuple[str, float]],
    height_mm: float = 31.0,
) -> str:
    """Pictogram with full, half, quarter, and three-quarter square icons."""
    W = 420.0
    row_h = 26.0
    oy = 26.0
    H = oy + len(rows) * row_h + 28.0
    sz = 18.0
    el = [
        f'<text x="{W/2}" y="15" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0f172a">{title}</text>',
    ]
    for ri, (lbl, count) in enumerate(rows):
        y = oy + ri * row_h
        el.append(f'<rect x="8" y="{y}" width="{W-16}" height="{row_h-4}" rx="4" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>')
        el.append(f'<text x="18" y="{y+15}" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">{lbl}</text>')
        full_n = int(count)
        frac = count - full_n
        x0 = 108.0
        for fi in range(full_n):
            ix = x0 + fi * (sz + 6)
            el.append(f'<rect x="{ix}" y="{y+2}" width="{sz}" height="{sz}" rx="3" fill="#0284c7" stroke="#0f172a" stroke-width="1.2"/>')
        if frac > 0.05:
            ix = x0 + full_n * (sz + 6)
            # Uniform 2x2 grid square showing clear quarters (1/4, 2/4=1/2, 3/4)
            el.append(f'<rect x="{ix}" y="{y+2}" width="{sz}" height="{sz}" rx="3" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>')
            q_list = []
            if abs(frac - 0.25) < 0.05:
                q_list = [(0, 0)]
            elif abs(frac - 0.5) < 0.05:
                q_list = [(0, 0), (0, 1)]
            elif abs(frac - 0.75) < 0.05:
                q_list = [(0, 0), (0, 1), (1, 0)]
            hs = sz / 2.0
            for qi, qj in q_list:
                el.append(f'<rect x="{ix + qi*hs:.1f}" y="{y + 2 + qj*hs:.1f}" width="{hs:.1f}" height="{hs:.1f}" fill="#0284c7" stroke="#0f172a" stroke-width="0.9"/>')
            el.append(f'<line x1="{ix+hs:.1f}" y1="{y+2}" x2="{ix+hs:.1f}" y2="{y+2+sz}" stroke="#94a3b8" stroke-width="0.8"/>')
            el.append(f'<line x1="{ix}" y1="{y+2+hs:.1f}" x2="{ix+sz}" y2="{y+2+hs:.1f}" stroke="#94a3b8" stroke-width="0.8"/>')
    ky = oy + len(rows) * row_h + 4
    el.append(f'<rect x="108" y="{ky}" width="15" height="15" rx="2.5" fill="#0284c7" stroke="#0f172a" stroke-width="1.2"/>')
    el.append(f'<text x="130" y="{ky+12}" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0369a1">{key_label}</text>')
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _svg_line_graph(
    title: str,
    y_lbl: str,
    points: list[tuple[str, float]],
    min_y: float,
    max_y: float,
    step_y: float,
    height_mm: float = 31.0,
) -> str:
    """Clean time-series line graph SVG with gridlines and dots."""
    W, H = 410.0, 184.0
    ox, oy, gw, gh = 54.0, 22.0, 332.0, 128.0
    el = [
        f'<text x="{W/2}" y="14" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0f172a">{title}</text>',
        f'<text x="14" y="{oy + gh/2}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#475569" transform="rotate(-90 14 {oy + gh/2})">{y_lbl}</text>',
    ]
    half_step = step_y / 2.0
    v = min_y
    while v <= max_y + 1e-6:
        yy = oy + gh - ((v - min_y) / (max_y - min_y)) * gh
        is_major = abs(((v - min_y) / step_y) - round((v - min_y) / step_y)) < 1e-6
        col = "#cbd5e1" if is_major else "#f1f5f9"
        el.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox+gw}" y2="{yy:.1f}" stroke="{col}" stroke-width="1"/>')
        if is_major:
            el.append(f'<text x="{ox-6}" y="{yy+3.5:.1f}" text-anchor="end" font-family="Lexend,sans-serif" font-size="9.5" font-weight="700" fill="#334155">{v:g}</text>')
        v += half_step
    el.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    el.append(f'<line x1="{ox}" y1="{oy+gh}" x2="{ox+gw}" y2="{oy+gh}" stroke="#334155" stroke-width="2"/>')
    n = max(2, len(points))
    coords = []
    for i, (xlbl, yval) in enumerate(points):
        px = ox + (i / (n - 1)) * (gw - 24) + 12
        py = oy + gh - ((yval - min_y) / (max_y - min_y)) * gh
        coords.append((px, py, xlbl))
        el.append(f'<line x1="{px:.1f}" y1="{oy}" x2="{px:.1f}" y2="{oy+gh}" stroke="#f1f5f9" stroke-width="1"/>')
        el.append(f'<text x="{px:.1f}" y="{oy+gh+15:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#1e293b">{xlbl}</text>')
    poly = " ".join(f"{px:.1f},{py:.1f}" for px, py, _ in coords)
    el.append(f'<polyline points="{poly}" fill="none" stroke="#0284c7" stroke-width="2.8" stroke-linejoin="round"/>')
    for px, py, _ in coords:
        el.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#dc2626" stroke="#ffffff" stroke-width="1.4"/>')
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _svg_gift_box_net(height_mm: float = 34.0) -> str:
    """Clean accurately proportioned net of a 12cm x 6cm x 6cm cuboid (2 squares 6x6 + 4 rectangles 12x6)."""
    W, H = 360.0, 156.0
    el = [
        '<rect x="78" y="44" width="34" height="68" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="112" y="44" width="34" height="68" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="146" y="44" width="34" height="68" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="180" y="44" width="34" height="68" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="112" y="10" width="34" height="34" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>',
        '<rect x="112" y="112" width="34" height="34" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>',
        '<text x="129" y="30" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#15803d">6&times;6</text>',
        '<text x="129" y="132" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#15803d">6&times;6</text>',
        '<text x="95" y="81" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">12&times;6</text>',
        '<text x="129" y="81" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">12&times;6</text>',
        '<text x="163" y="81" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">12&times;6</text>',
        '<text x="197" y="81" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">12&times;6</text>',
        '<text x="285" y="70" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#475569">4 rectangles (12 &times; 6 cm)</text>',
        '<text x="285" y="88" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#15803d">+ 2 end squares (6 &times; 6 cm)</text>',
    ]
    svg = f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _svg_display_stand_views(height_mm: float = 22.0) -> str:
    """Visual diagram of the 4-cube display stand with Plan and Front Elevation arrows."""
    el = [
        '<text x="90" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0369a1">4-Cube Display Stand</text>',
        # Bottom 3 cubes (front faces)
        '<rect x="30" y="64" width="32" height="32" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="62" y="64" width="32" height="32" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        '<rect x="94" y="64" width="32" height="32" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        # Top-left cube
        '<rect x="30" y="32" width="32" height="32" fill="#7dd3fc" stroke="#0284c7" stroke-width="2"/>',
        # Plan & Front guides
        '<text x="78" y="26" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.5" font-weight="800" fill="#15803d">&#8595; Plan (Top)</text>',
        '<text x="152" y="82" text-anchor="start" font-family="Lexend,sans-serif" font-size="8.5" font-weight="800" fill="#dc2626">&#8592; Front View</text>',
        '<rect x="236" y="42" width="22" height="22" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>',
        '<rect x="258" y="42" width="22" height="22" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>',
        '<rect x="280" y="42" width="22" height="22" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>',
        '<text x="269" y="78" text-anchor="middle" font-family="Lexend,sans-serif" font-size="8.5" font-weight="800" fill="#15803d">Plan = 3 squares</text>',
    ]
    svg = f'<svg viewBox="0 0 340 105" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _svg_protractor_angles(height_mm: float = 28.0) -> str:
    """Protractor scale reading an angle of 55 deg alongside a 180 deg straight-line angle."""
    import math
    el = [
        '<rect x="8" y="8" width="384" height="114" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<path d="M 38 98 A 66 66 0 0 1 170 98 Z" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<circle cx="104" cy="98" r="3.5" fill="#0f172a"/>',
        '<line x1="104" y1="98" x2="170" y2="98" stroke="#0f172a" stroke-width="2.2"/>',
        # 55 deg ray from right base: x = 104 + 66*cos(55), y = 98 - 66*sin(55)
        f'<line x1="104" y1="98" x2="{104 + 64*math.cos(math.radians(55)):.1f}" y2="{98 - 64*math.sin(math.radians(55)):.1f}" stroke="#dc2626" stroke-width="2.6"/>',
        '<text x="172" y="102" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">0&deg;</text>',
        '<text x="104" y="25" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0369a1">90&deg;</text>',
        '<text x="34" y="102" text-anchor="end" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">180&deg;</text>',
        '<text x="150" y="42" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#dc2626">55&deg;</text>',
        # Straight line angle on right
        '<line x1="215" y1="92" x2="375" y2="92" stroke="#0f172a" stroke-width="2.5"/>',
        '<line x1="295" y1="92" x2="335" y2="34" stroke="#16a34a" stroke-width="2.6"/>',
        '<text x="262" y="60" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="900" fill="#0284c7">x = ?</text>',
        '<text x="342" y="78" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="900" fill="#16a34a">54&deg;</text>',
        '<text x="295" y="110" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#334155">Straight line = 180&deg;</text>',
    ]
    svg = f'<svg viewBox="0 0 400 130" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _svg_symmetry_scale(height_mm: float = 28.0) -> str:
    """Line symmetry shapes (Left) alongside an unnumbered 0-200g dial scale (Right)."""
    el = [
        '<rect x="8" y="8" width="384" height="110" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        # Rectangle with 2 dashed symmetry lines
        '<rect x="44" y="26" width="84" height="50" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>',
        '<line x1="86" y1="18" x2="86" y2="84" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,2"/>',
        '<line x1="36" y1="51" x2="136" y2="51" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,2"/>',
        '<text x="86" y="106" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.4" font-weight="800" fill="#15803d">Rectangle: 2 lines of symmetry</text>',
        # Scale bar 0 to 200 in 5 gaps per 100
        '<line x1="184" y1="74" x2="364" y2="74" stroke="#0f172a" stroke-width="2.4"/>',
    ]
    for i in range(11):
        x = 184 + i * 18
        maj = (i % 5 == 0)
        el.append(f'<line x1="{x}" y1="{54 if maj else 62}" x2="{x}" y2="74" stroke="#0f172a" stroke-width="{2.2 if maj else 1.3}"/>')
        if maj:
            el.append(f'<text x="{x}" y="92" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0f172a">{i*20} g</text>')
    # Arrow at i=7 (140 g)
    ax = 184 + 7 * 18
    el.append(f'<polygon points="{ax},56 {ax-5},44 {ax+5},44" fill="#dc2626"/>')
    el.append(f'<text x="{ax}" y="38" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#dc2626">Pointer?</text>')
    svg = f'<svg viewBox="0 0 400 126" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


# ---------------------------------------------------------------------------
# All 34 Level 1 Companion Worksheets Data
# ---------------------------------------------------------------------------
_WS_SPECS: list[dict] = [
    # 1
    {
        "ws_num": 1,
        "title": "Place Value &amp; Negative Temperatures",
        "tone": "sky",
        "badge": "NUMBER",
        "strip_title": "Key Rules &amp; Place Value Checks",
        "pills": [
            ("Large Numbers", "Group digits in 3s from the right (HTh, TTh, Th, H, T, U).", "sky"),
            ("Comparing", "Check digit count first, then compare left to right.", "purple"),
            ("Negatives", "Further below zero = colder/smaller: &minus;14&deg;C &lt; &minus;6&deg;C &lt; 2&deg;C.", "emerald"),
        ],
        "drills": [
            ("1", "Write in figures: <i>Sixty-four thousand, three hundred and nine</i>."),
            ("2", "Write in figures: <i>Four hundred and eight thousand and fifty</i>."),
            ("3", "Write in words: <b>72,415</b>."),
            ("4", "What is the value of the digit <b>6</b> in <b>264,810</b>?"),
            ("5", "Order smallest to largest: <b>48,210; 48,095; 47,990; 48,205</b>."),
            ("6", "Order coldest to warmest: <b>3&deg;C, &minus;7&deg;C, 0&deg;C, &minus;14&deg;C, &minus;2&deg;C</b>."),
            ("7", "Temperature starts at <b>&minus;9&deg;C</b> and rises by <b>14&deg;C</b>. New temperature?"),
            ("8", "Temperature starts at <b>4&deg;C</b> and drops by <b>11&deg;C</b>. New temperature?"),
            ("9", "Find the temperature difference between <b>&minus;8&deg;C</b> and <b>6&deg;C</b>."),
            ("10", "Round <b>347,620</b> to the nearest <b>1,000</b>."),
        ],
        "drill_ans": [
            "64,309",
            "408,050",
            "Seventy-two thousand, four hundred and fifteen",
            "60,000 (sixty thousand)",
            "47,990; 48,095; 48,205; 48,210",
            "&minus;14&deg;C, &minus;7&deg;C, &minus;2&deg;C, 0&deg;C, 3&deg;C",
            "5&deg;C",
            "&minus;7&deg;C",
            "14&deg;C",
            "348,000",
        ],
        "exam_qs": [
            {"q": "A logistics depot records parcel totals for four regions: North <b>108,450</b>, South <b>180,045</b>, East <b>108,540</b>, and West <b>108,095</b>. Put these totals in order from <b>largest to smallest</b> and find the difference between the largest and smallest totals.", "marks": 3},
            {"q": "A cold storage freezer is set to <b>&minus;18&deg;C</b>. A delivery door is left open so the temperature rises by <b>11&deg;C</b>. Later, the cooling system lowers the temperature by <b>8&deg;C</b>. What is the final temperature, and how many degrees is it below <b>0&deg;C</b>?", "marks": 3},
            {"q": "Over four winter nights, outdoor temperatures in Edinburgh are <b>&minus;6&deg;C, &minus;11&deg;C, 2&deg;C,</b> and <b>&minus;3&deg;C</b>. Identify the coldest and warmest nights, and calculate the temperature difference between them.", "marks": 3},
            {"q": "A small business bank account starts with an overdraft of <b>&minus;&pound;145</b>. A customer pays in <b>&pound;320</b>, and the business then pays a supplier bill of <b>&pound;210</b>. What is the new bank balance?", "marks": 2},
        ],
        "exam_ans": [
            "South (180,045), East (108,540), North (108,450), West (108,095); Difference = 71,950",
            "&minus;15&deg;C (15&deg;C below 0&deg;C)",
            "Coldest: &minus;11&deg;C; Warmest: 2&deg;C; Difference = 13&deg;C",
            "&minus;&pound;35 (&pound;35 overdrawn)",
        ],
    },
    # 2
    {
        "ws_num": 2,
        "title": "Column Addition &amp; Subtraction",
        "tone": "sky",
        "badge": "NUMBER",
        "strip_title": "Column Method &amp; Money Checks",
        "pills": [
            ("Align Columns", "Line up units under units (or decimal points vertically).", "sky"),
            ("Exchanging", "When top digit is smaller, borrow 10 from the column to the left.", "amber"),
            ("Reverse Check", "Add your answer back to check subtraction, or round to estimate.", "emerald"),
        ],
        "drills": [
            ("1", "Calculate: <b>2,468 + 1,375</b>"),
            ("2", "Calculate: <b>4,592 + 3,849</b>"),
            ("3", "Calculate: <b>12,450 + 6,785</b>"),
            ("4", "Calculate: <b>5,420 &minus; 1,865</b>"),
            ("5", "Calculate: <b>7,000 &minus; 2,438</b>"),
            ("6", "Calculate: <b>10,304 &minus; 4,679</b>"),
            ("7", "Calculate: <b>&pound;46.85 + &pound;19.45</b>"),
            ("8", "Calculate: <b>&pound;125.40 + &pound;87.95</b>"),
            ("9", "Calculate: <b>&pound;80.00 &minus; &pound;34.65</b>"),
            ("10", "Calculate: <b>&pound;250.00 &minus; &pound;168.42</b>"),
        ],
        "drill_ans": [
            "3,843", "8,441", "19,235", "3,555", "4,562",
            "5,625", "&pound;66.30", "&pound;213.35", "&pound;45.35", "&pound;81.58",
        ],
        "exam_qs": [
            {"q": "A community library receives three book deliveries: <b>1,485</b> fiction books, <b>960</b> non-fiction books, and <b>675</b> children's books. How many books are delivered in total? Show a rounding check to the nearest hundred.", "marks": 3},
            {"q": "A bakery has a monthly ingredient budget of <b>&pound;2,500.00</b>. In week 1 it spends <b>&pound;645.80</b>, in week 2 <b>&pound;589.50</b>, and in week 3 <b>&pound;712.40</b>. How much money remains for week 4?", "marks": 3},
            {"q": "A warehouse starts the week with <b>8,420</b> cardboard boxes. On Monday <b>2,675</b> boxes are used and on Tuesday <b>1,890</b> boxes are used. On Wednesday <b>1,500</b> new boxes are delivered. How many boxes are in stock now?", "marks": 3},
            {"q": "Sam buys a winter coat for <b>&pound;64.95</b> and boots for <b>&pound;48.50</b>. He pays with <b>&pound;120.00</b> in cash. How much change should he receive?", "marks": 2},
        ],
        "exam_ans": [
            "3,120 books (Rounding check: 1,500 + 1,000 + 700 = 3,200)",
            "&pound;552.30",
            "5,355 boxes",
            "&pound;6.55",
        ],
    },
    # 3
    {
        "ws_num": 3,
        "title": "Multiplication &amp; Division",
        "tone": "sky",
        "badge": "NUMBER",
        "strip_title": "Written Multiplication &amp; Bus Stop Division",
        "pills": [
            ("Long Multiply", "Multiply by units first, then by tens (write a <b>0 placeholder</b>!), then add.", "sky"),
            ("Bus Stop Divide", "Work left to right; carry any remainder across to the next digit.", "purple"),
            ("Remainders", "Round <b>UP</b> if every item needs a box; round <b>DOWN</b> for full sets.", "emerald"),
        ],
        "drills": [
            ("1", "Calculate: <b>48 &times; 7</b>"),
            ("2", "Calculate: <b>136 &times; 9</b>"),
            ("3", "Calculate: <b>64 &times; 25</b>"),
            ("4", "Calculate: <b>145 &times; 24</b>"),
            ("5", "Calculate: <b>318 &times; 16</b>"),
            ("6", "Calculate: <b>648 &divide; 6</b>"),
            ("7", "Calculate: <b>945 &divide; 7</b>"),
            ("8", "Calculate: <b>1,152 &divide; 8</b>"),
            ("9", "Calculate: <b>864 &divide; 12</b>"),
            ("10", "Calculate: <b>195 &divide; 15</b>"),
        ],
        "drill_ans": [
            "336", "1,224", "1,600", "3,480", "5,088",
            "108", "135", "144", "72", "13",
        ],
        "exam_qs": [
            {"q": "A catering company prepares packed lunches for a conference. Each crate holds <b>24</b> lunch boxes, and <b>38</b> full crates are loaded onto the delivery van. How many lunch boxes are there altogether?", "marks": 3},
            {"q": "A print shop has <b>385</b> leaflets to pack into envelopes. Each envelope holds a maximum of <b>16</b> leaflets. How many envelopes are needed so that <b>all</b> leaflets are packed?", "marks": 3},
            {"q": "A gardener buys <b>14</b> bags of compost at <b>&pound;6.75</b> each and <b>8</b> wooden border edging rolls at <b>&pound;12.50</b> each. Calculate the total cost.", "marks": 3},
            {"q": "A coach firm shares <b>&pound;1,134</b> equally among <b>9</b> drivers as an end-of-year bonus. How much does each driver receive?", "marks": 2},
        ],
        "exam_ans": [
            "912 lunch boxes",
            "25 envelopes (385 &divide; 16 = 24 r 1, round up)",
            "&pound;194.50 (&pound;94.50 + &pound;100.00)",
            "&pound;126.00",
        ],
    },
    # 4
    {
        "ws_num": 4,
        "title": "Multiplying &amp; Dividing by 10, 100 &amp; 1,000",
        "tone": "sky",
        "badge": "NUMBER",
        "strip_title": "Place-Value Shifting Rules",
        "pills": [
            ("Multiply (&times;)", "Digits move <b>LEFT</b>: &times;10 (1 place), &times;100 (2 places), &times;1,000 (3 places).", "sky"),
            ("Divide (&divide;)", "Digits move <b>RIGHT</b>: &divide;10 (1 place), &divide;100 (2 places), &divide;1,000 (3 places).", "emerald"),
            ("Zero Fillers", "Add trailing zeros if needed (e.g. 4.5 &times; 100 = 450).", "amber"),
        ],
        "drills": [
            ("1", "Calculate: <b>47 &times; 10</b>"),
            ("2", "Calculate: <b>62 &times; 100</b>"),
            ("3", "Calculate: <b>3.8 &times; 10</b>"),
            ("4", "Calculate: <b>4.65 &times; 100</b>"),
            ("5", "Calculate: <b>0.75 &times; 1,000</b>"),
            ("6", "Calculate: <b>4,800 &divide; 10</b>"),
            ("7", "Calculate: <b>65,000 &divide; 100</b>"),
            ("8", "Calculate: <b>345 &divide; 10</b>"),
            ("9", "Calculate: <b>820 &divide; 100</b>"),
            ("10", "Calculate: <b>4,250 &divide; 1,000</b>"),
        ],
        "drill_ans": [
            "470", "6,200", "38", "465", "750",
            "480", "650", "34.5", "8.2", "4.25",
        ],
        "exam_qs": [
            {"q": "An office manager orders <b>100</b> boxes of envelopes at <b>&pound;2.85</b> per box and <b>10</b> packs of printer paper at <b>&pound;14.60</b> per pack. Calculate the total cost of the order.", "marks": 3},
            {"q": "A community raffle raises <b>&pound;2,450</b>. The money is shared equally between <b>100</b> local youth projects. How much money does each project receive?", "marks": 3},
            {"q": "A hardware store buys <b>1,000</b> steel bolts for <b>&pound;180.00</b>. Work out the cost of <b>one</b> bolt in pounds and in pence, then find the cost of <b>100</b> bolts.", "marks": 3},
            {"q": "A caf&eacute; uses <b>0.35 litres</b> of milk for each large milkshake. How many litres of milk are needed to make <b>100</b> large milkshakes?", "marks": 2},
        ],
        "exam_ans": [
            "&pound;431.00 (&pound;285 + &pound;146)",
            "&pound;24.50",
            "&pound;0.18 (18p) per bolt; &pound;18.00 for 100 bolts",
            "35 litres",
        ],
    },
    # 5
    {
        "ws_num": 5,
        "title": "Order of Operations (BIDMAS) &amp; Rules",
        "tone": "sky",
        "badge": "NUMBER",
        "strip_title": "BIDMAS Priority &amp; Word Formulas",
        "pills": [
            ("Priority Order", "<b>B</b>rackets &rarr; <b>I</b>ndices (e.g. 4&sup2;) &rarr; <b>D/M</b> &rarr; <b>A/S</b>.", "sky"),
            ("Left to Right", "D &amp; M have equal rank (left to right). A &amp; S have equal rank (left to right).", "purple"),
            ("Word Formulas", "Swap words for numbers, then work out using BIDMAS.", "emerald"),
        ],
        "drills": [
            ("1", "Work out: <b>8 + 5 &times; 4</b>"),
            ("2", "Work out: <b>30 &minus; 6 &times; 3</b>"),
            ("3", "Work out: <b>(9 + 6) &times; 4</b>"),
            ("4", "Work out: <b>48 &divide; (10 &minus; 2)</b>"),
            ("5", "Work out: <b>24 &divide; 4 + 7</b>"),
            ("6", "Work out: <b>20 &minus; 8 + 5</b>"),
            ("7", "Work out: <b>5&sup2; + 9</b>"),
            ("8", "Work out: <b>40 &minus; 3&sup2; &times; 2</b>"),
            ("9", "Work out: <b>(14 &minus; 5)&sup2; &divide; 9</b>"),
            ("10", "Rule: <b>Pay = 45 + 12 &times; hours</b>. Find Pay for <b>6 hours</b>."),
        ],
        "drill_ans": [
            "28", "12", "60", "6", "13",
            "17", "34", "22", "9", "&pound;117 (117)",
        ],
        "exam_qs": [
            {"q": "A van hire company calculates hire charges using the rule: <b>Cost = &pound;40 + (&pound;28 &times; days) + (&pound;0.50 &times; extra miles)</b>. Calculate the total cost of hiring a van for <b>5 days</b> and driving <b>60 extra miles</b>.", "marks": 3},
            {"q": "A plumber charges a <b>&pound;35</b> call-out fee plus <b>&pound;42 per hour</b>. He works for <b>3 hours</b> and gives a loyalty discount of <b>&pound;15</b>. Write a single calculation and find the final bill.", "marks": 3},
            {"q": "Two learners work out <b>36 &minus; 12 &divide; 4 + 2</b>. Priya gets <b>8</b> and Leo gets <b>35</b>. Show step-by-step BIDMAS working to prove who is correct and explain the mistake made by the other learner.", "marks": 3},
            {"q": "A window cleaner uses the formula: <b>Charge = &pound;12 + (number of windows &times; &pound;2.50)</b>. A customer pays <b>&pound;47.00</b>. How many windows were cleaned?", "marks": 2},
        ],
        "exam_ans": [
            "&pound;210.00 (40 + 140 + 30)",
            "35 + 42 &times; 3 &minus; 15 = &pound;146.00",
            "Leo is correct (35): 36 &minus; 3 + 2 = 35. Priya subtracted before dividing.",
            "14 windows",
        ],
    },
    # 6
    {
        "ws_num": 6,
        "title": "Simplifying &amp; Equivalent Fractions",
        "tone": "purple",
        "badge": "FRACTIONS &amp; %",
        "strip_title": "Simplifying &amp; Scaling Fractions",
        "pills": [
            ("Simplify", "Divide top and bottom by the same highest common factor.", "purple"),
            ("Equivalent", "Multiply or divide top and bottom by the <b>same number</b>.", "sky"),
            ("Mixed Numbers", "Divide top by bottom: e.g. 13 &divide; 4 = 3 r 1 &rarr; 3 &frac14;.", "emerald"),
        ],
        "drills": [
            ("1", "Simplify fully: <b>12/18</b>"),
            ("2", "Simplify fully: <b>15/35</b>"),
            ("3", "Simplify fully: <b>24/36</b>"),
            ("4", "Simplify fully: <b>28/40</b>"),
            ("5", "Find missing number: <b>3/4 = ? / 20</b>"),
            ("6", "Find missing number: <b>5/6 = 25 / ?</b>"),
            ("7", "Find missing number: <b>18/24 = ? / 4</b>"),
            ("8", "Write <b>13/4</b> as a mixed number."),
            ("9", "Which is larger: <b>3/4</b> or <b>7/10</b>?"),
            ("10", "Order smallest to largest: <b>1/2, 2/5, 3/4</b>."),
        ],
        "drill_ans": [
            "2/3", "3/7", "2/3", "7/10", "15",
            "30", "3", "3 1/4", "3/4", "2/5, 1/2, 3/4",
        ],
        "exam_qs": [
            {"q": "In a survey of <b>60</b> gym members, <b>24</b> attend morning classes, <b>18</b> attend afternoon classes, and the rest attend evening classes. Write each group as a fraction of the total in its <b>simplest form</b>.", "marks": 3},
            {"q": "A baker tests three cake recipes using flour: Recipe A uses <b>3/4 kg</b>, Recipe B uses <b>5/8 kg</b>, and Recipe C uses <b>7/10 kg</b>. Convert the fractions to compare them and list the recipes from <b>least flour to most flour</b>.", "marks": 3},
            {"q": "On a college course, <b>45 out of 75</b> learners passed their practice paper on the first attempt. Express this pass rate as a simplified fraction, and find an equivalent fraction out of <b>100</b>.", "marks": 3},
            {"q": "Three friends share pizzas cut into eighths. Together they eat <b>19 slices</b> (19/8 pizzas). Write this amount as a mixed number, and state how many whole pizzas must be ordered.", "marks": 2},
        ],
        "exam_ans": [
            "Morning: 2/5; Afternoon: 3/10; Evening: 3/10",
            "Recipe B (5/8 = 0.625), Recipe C (7/10 = 0.700), Recipe A (3/4 = 0.750)",
            "3/5; 60/100",
            "2 3/8 pizzas; 3 whole pizzas must be ordered",
        ],
    },
    # 7
    {
        "ws_num": 7,
        "title": "Fractions of Amounts",
        "tone": "purple",
        "badge": "FRACTIONS &amp; %",
        "strip_title": "Finding Fractions of Quantities",
        "pills": [
            ("Two-Step Rule", "<b>Divide by bottom</b> (denominator), then <b>multiply by top</b> (numerator).", "purple"),
            ("Remaining Part", "Subtract the used fraction from the whole (e.g. 1 &minus; 3/8 = 5/8 left).", "amber"),
            ("Units Matter", "Check if units need converting first (e.g. 1 kg = 1,000 g).", "emerald"),
        ],
        "drills": [
            ("1", "Calculate: <b>1/4 of &pound;64</b>"),
            ("2", "Calculate: <b>1/6 of 72 kg</b>"),
            ("3", "Calculate: <b>3/5 of &pound;85</b>"),
            ("4", "Calculate: <b>2/3 of 90 minutes</b>"),
            ("5", "Calculate: <b>5/8 of 120 m</b>"),
            ("6", "Calculate: <b>3/7 of &pound;140</b>"),
            ("7", "Calculate: <b>4/9 of 180 g</b>"),
            ("8", "Calculate: <b>7/10 of &pound;250</b>"),
            ("9", "Calculate: <b>2/5 of 1 kg</b> (give answer in grams)"),
            ("10", "Calculate: <b>3/4 of 2 hours</b> (give answer in minutes)"),
        ],
        "drill_ans": [
            "&pound;16", "12 kg", "&pound;51", "60 minutes", "75 m",
            "&pound;60", "80 g", "&pound;175", "400 g", "90 minutes",
        ],
        "exam_qs": [
            {"q": "A laptop costs <b>&pound;540.00</b>. A customer pays a deposit of <b>2/9</b> of the price today and pays the remainder in <b>6 equal monthly instalments</b>. Calculate the deposit and each monthly instalment.", "marks": 3},
            {"q": "A warehouse holds <b>360</b> tins of paint. In the morning <b>3/8</b> of the tins are sold, and in the afternoon <b>1/5</b> of the <b>original</b> stock is sold. How many tins remain at the end of the day?", "marks": 3},
            {"q": "A charity fun run is <b>12 km</b> long. Maya runs <b>5/6</b> of the distance before stopping for water, while Ben runs <b>3/4</b> of the distance before stopping. How many metres further did Maya run than Ben?", "marks": 3},
            {"q": "A <b>480 g</b> jar of pasta sauce contains <b>3/5</b> tomato pur&eacute;e by weight. How many grams of other ingredients are in the jar?", "marks": 2},
        ],
        "exam_ans": [
            "Deposit = &pound;120.00; Monthly instalment = &pound;70.00",
            "153 tins (360 &minus; 135 &minus; 72)",
            "1,000 m (10 km &minus; 9 km = 1 km)",
            "192 g (2/5 of 480)",
        ],
    },
    # 8
    {
        "ws_num": 8,
        "title": "Decimals &amp; Caf&eacute; Receipt",
        "tone": "purple",
        "badge": "FRACTIONS &amp; %",
        "strip_title": "Decimal Alignment, Rounding &amp; Money",
        "pills": [
            ("Decimal Points", "Stack decimal points vertically; pad gaps with trailing zeros (e.g. 5.00).", "purple"),
            ("Rounding", "Check the next digit right: <b>5 or more rounds UP</b>; 4 or less stays.", "sky"),
            ("Money Format", "Always give money answers to <b>2 decimal places</b> (e.g. &pound;4.50).", "emerald"),
        ],
        "drills": [
            ("1", "Calculate: <b>14.65 + 7.80</b>"),
            ("2", "Calculate: <b>36.4 + 8.75</b>"),
            ("3", "Calculate: <b>25.00 &minus; 13.68</b>"),
            ("4", "Calculate: <b>42.3 &minus; 18.75</b>"),
            ("5", "Calculate: <b>4.35 &times; 6</b>"),
            ("6", "Calculate: <b>7.85 &times; 4</b>"),
            ("7", "Calculate: <b>27.60 &divide; 4</b>"),
            ("8", "Calculate: <b>38.25 &divide; 5</b>"),
            ("9", "Round <b>16.472</b> to <b>1 decimal place</b>."),
            ("10", "Order smallest to largest: <b>0.6, 0.58, 0.605, 0.09</b>."),
        ],
        "drill_ans": [
            "22.45", "45.15", "11.32", "23.55", "26.10",
            "31.40", "6.90", "7.65", "16.5", "0.09, 0.58, 0.6, 0.605",
        ],
        "exam_qs": [
            {"q": "At a town caf&eacute;, Hannah orders <b>3 lattes at &pound;2.95 each</b>, <b>2 toasted paninis at &pound;4.65 each</b>, and <b>4 flapjacks at &pound;1.80 each</b>. She pays with a <b>&pound;50.00</b> note. Calculate the total bill and her change.", "marks": 3},
            {"q": "Four parcels weigh <b>2.45 kg, 2.08 kg, 2.5 kg,</b> and <b>2.405 kg</b>. Put the weights in order from lightest to heaviest, then calculate their combined weight rounded to <b>1 decimal place</b>.", "marks": 3},
            {"q": "A joiner cuts <b>4</b> equal shelves from a <b>6.50 m</b> timber board. Each shelf measures <b>1.38 m</b> long. How many metres of wood are left over?", "marks": 3},
            {"q": "Five friends split a restaurant bill of <b>&pound;86.75</b> equally between them. How much does each person pay?", "marks": 2},
        ],
        "exam_ans": [
            "Total = &pound;25.35; Change = &pound;24.65",
            "2.08 kg, 2.405 kg, 2.45 kg, 2.5 kg; Combined = 9.435 kg &rarr; 9.4 kg",
            "0.98 m",
            "&pound;17.35",
        ],
    },
    # 9
    {
        "ws_num": 9,
        "title": "Key Percentages &amp; Discounts",
        "tone": "purple",
        "badge": "FRACTIONS &amp; %",
        "strip_title": "Percentage Building Blocks",
        "pills": [
            ("Key Values", "<b>50%</b> = &divide;2 &bull; <b>25%</b> = &divide;4 &bull; <b>10%</b> = &divide;10 &bull; <b>1%</b> = &divide;100.", "purple"),
            ("Build Others", "<b>5%</b> = half of 10% &bull; <b>20%</b> = 2 &times; 10% &bull; <b>15%</b> = 10% + 5%.", "sky"),
            ("Discounts &amp; VAT", "Discount = <b>subtract</b> from original; VAT / pay rise = <b>add</b> to original.", "amber"),
        ],
        "drills": [
            ("1", "Find <b>50%</b> of <b>&pound;146</b>"),
            ("2", "Find <b>25%</b> of <b>&pound;220</b>"),
            ("3", "Find <b>10%</b> of <b>&pound;380</b>"),
            ("4", "Find <b>5%</b> of <b>&pound;240</b>"),
            ("5", "Find <b>20%</b> of <b>&pound;160</b>"),
            ("6", "Find <b>15%</b> of <b>&pound;80</b>"),
            ("7", "Find <b>75%</b> of <b>&pound;120</b>"),
            ("8", "Find <b>30%</b> of <b>250 kg</b>"),
            ("9", "Decrease <b>&pound;180</b> by <b>20%</b>"),
            ("10", "Increase <b>&pound;240</b> by <b>15%</b>"),
        ],
        "drill_ans": [
            "&pound;73", "&pound;55", "&pound;38", "&pound;12", "&pound;32",
            "&pound;12", "&pound;90", "75 kg", "&pound;144", "&pound;276",
        ],
        "exam_qs": [
            {"q": "A washing machine has a ticket price of <b>&pound;420.00</b>. In a weekend sale, the store takes <b>25% off</b>, and then offers an extra <b>&pound;15.00</b> voucher off the reduced price. What is the final price paid?", "marks": 3},
            {"q": "Tradesperson A quotes <b>&pound;360.00</b> for repairs, plus <b>20% VAT</b>. Firm B quotes <b>&pound;450.00</b> including VAT, with a <b>10%</b> new-customer discount. Which quote is cheaper, and by how much?", "marks": 3},
            {"q": "An office administrator earns <b>&pound;1,840</b> per month and receives a <b>5%</b> pay rise. Calculate her new monthly salary and her total extra earnings over <b>12 months</b>.", "marks": 3},
            {"q": "A rail season ticket costs <b>&pound;160.00</b>. A discount card saves <b>15%</b>. How much money does the discount card save on this ticket?", "marks": 2},
        ],
        "exam_ans": [
            "&pound;300.00 (&pound;420 &minus; &pound;105 &minus; &pound;15)",
            "Firm B is cheaper by &pound;27.00 (A: &pound;432.00; B: &pound;405.00)",
            "New monthly = &pound;1,932; Extra over 12 months = &pound;1,104",
            "&pound;24.00",
        ],
    },
    # 10
    {
        "ws_num": 10,
        "title": "Fraction, Decimal &amp; Percentage Equivalence",
        "tone": "purple",
        "badge": "FRACTIONS &amp; %",
        "strip_title": "Converting Between F, D &amp; %",
        "pills": [
            ("Dec &harr; %", "Dec &times; 100 = % (0.35 = 35%). % &divide; 100 = Dec (8% = 0.08).", "purple"),
            ("Frac &rarr; %", "Scale denominator to <b>100</b>, or divide top &divide; bottom &times; 100.", "sky"),
            ("Compare", "Convert all numbers into the <b>same format</b> (%) before ordering.", "emerald"),
        ],
        "drills": [
            ("1", "Convert <b>1/4</b> to a decimal and a percentage."),
            ("2", "Convert <b>3/5</b> to a decimal and a percentage."),
            ("3", "Convert <b>7/10</b> to a decimal and a percentage."),
            ("4", "Convert <b>9/20</b> to a decimal and a percentage."),
            ("5", "Convert <b>0.35</b> to a percentage and simplified fraction."),
            ("6", "Convert <b>0.08</b> to a percentage and simplified fraction."),
            ("7", "Convert <b>75%</b> to a decimal and simplified fraction."),
            ("8", "Convert <b>12%</b> to a decimal and simplified fraction."),
            ("9", "Which is larger: <b>4/5</b> or <b>78%</b>?"),
            ("10", "Order smallest to largest: <b>0.42, 2/5, 45%</b>."),
        ],
        "drill_ans": [
            "0.25, 25%", "0.6, 60%", "0.7, 70%", "0.45, 45%", "35%, 7/20",
            "8%, 2/25", "0.75, 3/4", "0.12, 3/25", "4/5 (80%)", "2/5 (40%), 0.42, 45%",
        ],
        "exam_qs": [
            {"q": "Three warehouse teams report their on-time dispatch rates: Team A achieved <b>17/20</b>, Team B achieved <b>0.82</b>, and Team C achieved <b>84%</b>. Convert all three to percentages and rank the teams from highest to lowest.", "marks": 3},
            {"q": "At a college bake sale, <b>35%</b> of the cakes sold are chocolate, <b>2/5</b> are lemon, and the rest are carrot cake. What percentage and simplified fraction of the cakes sold are carrot cake?", "marks": 3},
            {"q": "A sports shop compares two offers on an <b>&pound;80</b> jacket: Offer A gives <b>3/10 off</b>, while Offer B gives <b>25% off</b>. Which offer saves more money, and by how much?", "marks": 3},
            {"q": "Out of <b>50</b> candidates sitting a theory test, <b>39</b> pass. Write the pass rate as a decimal and as a percentage.", "marks": 2},
        ],
        "exam_ans": [
            "Team A: 85%, Team C: 84%, Team B: 82%",
            "25% or 1/4",
            "Offer A saves more by &pound;4.00 (A: &pound;24 off; B: &pound;20 off)",
            "0.78 and 78%",
        ],
    },
    # 11
    {
        "ws_num": 11,
        "title": "Ratio Sharing &amp; Punch Recipe",
        "tone": "purple",
        "badge": "FRACTIONS &amp; %",
        "strip_title": "Simplifying &amp; Sharing in a Ratio",
        "pills": [
            ("Simplify", "Divide both sides of the ratio by the same highest common factor.", "purple"),
            ("Share Total", "Add parts &rarr; Total &divide; parts = <b>1 part</b> &rarr; Multiply each side.", "sky"),
            ("Given 1 Part", "Divide the given amount by its ratio number to find <b>1 part</b> first.", "emerald"),
        ],
        "drills": [
            ("1", "Simplify ratio: <b>12 : 18</b>"),
            ("2", "Simplify ratio: <b>25 : 40</b>"),
            ("3", "Share <b>&pound;45</b> in the ratio <b>2 : 1</b>."),
            ("4", "Share <b>&pound;72</b> in the ratio <b>5 : 3</b>."),
            ("5", "Share <b>90 kg</b> in the ratio <b>4 : 5</b>."),
            ("6", "Share <b>120 ml</b> in the ratio <b>1 : 2 : 3</b>."),
            ("7", "Paint mixes red and white in ratio <b>2 : 5</b>. For <b>10 L</b> red, how much white?"),
            ("8", "Squash and water mix <b>1 : 4</b>. How much water for <b>300 ml</b> squash?"),
            ("9", "Share <b>&pound;84</b> in ratio <b>3 : 4</b>. What is the larger share?"),
            ("10", "Boys to girls in a club is <b>3 : 7</b>. There are <b>21</b> girls. How many boys?"),
        ],
        "drill_ans": [
            "2 : 3", "5 : 8", "&pound;30 and &pound;15", "&pound;45 and &pound;27", "40 kg and 50 kg",
            "20 ml, 40 ml, 60 ml", "25 L", "1,200 ml (1.2 L)", "&pound;48", "9 boys",
        ],
        "exam_qs": [
            {"q": "A party punch mixes cranberry juice, orange juice, and lemonade in the ratio <b>2 : 3 : 5</b>. A host makes <b>25 litres</b> of punch. How many litres of each drink are needed?", "marks": 3},
            {"q": "Mortar is mixed using cement and sand in the ratio <b>1 : 4</b> by weight. A builder uses <b>18 kg</b> of cement. How many kilograms of sand are needed, and what is the total weight of mortar made?", "marks": 3},
            {"q": "Two business partners, Sam and Nia, share profits of <b>&pound;3,600</b> in the ratio <b>5 : 4</b>. Nia puts <b>1/4</b> of her share into savings. How much does Nia save?", "marks": 3},
            {"q": "A caf&eacute; blends arabica and robusta coffee beans in the ratio <b>7 : 3</b>. One week the caf&eacute; uses <b>42 kg</b> of arabica beans. What total mass of coffee blend does it make?", "marks": 2},
        ],
        "exam_ans": [
            "Cranberry: 5 L; Orange: 7.5 L; Lemonade: 12.5 L",
            "Sand: 72 kg; Total mortar: 90 kg",
            "&pound;400.00 (Nia's share = &pound;1,600; 1/4 = &pound;400)",
            "60 kg",
        ],
    },
    # 12
    {
        "ws_num": 12,
        "title": "Metric Length Conversions",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Metric Length Conversion Chain",
        "pills": [
            ("Key Facts", "<b>1 km = 1,000 m</b> &bull; <b>1 m = 100 cm</b> &bull; <b>1 cm = 10 mm</b>.", "emerald"),
            ("Big &rarr; Small", "<b>Multiply</b> (&times;10, &times;100, &times;1,000) to convert to smaller units.", "sky"),
            ("Small &rarr; Big", "<b>Divide</b> (&divide;10, &divide;100, &divide;1,000) to convert to larger units.", "amber"),
        ],
        "drills": [
            ("1", "Convert <b>6 m</b> to <b>cm</b>."),
            ("2", "Convert <b>3.4 m</b> to <b>cm</b>."),
            ("3", "Convert <b>450 cm</b> to <b>m</b>."),
            ("4", "Convert <b>85 mm</b> to <b>cm</b>."),
            ("5", "Convert <b>12.5 cm</b> to <b>mm</b>."),
            ("6", "Convert <b>2.8 km</b> to <b>m</b>."),
            ("7", "Convert <b>4,650 m</b> to <b>km</b>."),
            ("8", "Convert <b>1.2 m</b> to <b>mm</b>."),
            ("9", "Calculate <b>2.4 m + 85 cm</b> (in cm)."),
            ("10", "Calculate <b>5 km &minus; 1,400 m</b> (in m)."),
        ],
        "drill_ans": [
            "600 cm", "340 cm", "4.5 m", "8.5 cm", "125 mm",
            "2,800 m", "4.65 km", "1,200 mm", "325 cm", "3,600 m",
        ],
        "exam_qs": [
            {"q": "A carpenter has a <b>4.2 m</b> length of timber. She cuts off three shelves each measuring <b>95 cm</b> and one short bracket measuring <b>350 mm</b>. How many centimetres of timber remain?", "marks": 3},
            {"q": "A runner trains on a park track that is <b>650 m</b> per lap. On Saturday she completes <b>8 laps</b>. How many kilometres does she run in total?", "marks": 3},
            {"q": "An electrician needs <b>28 m</b> of cable to wire a workshop. Cable is sold in <b>650 cm</b> reels costing <b>&pound;9.50</b> per reel. How many reels must he buy, and what is the total cost?", "marks": 3},
            {"q": "A picture frame has an outer width of <b>58 cm</b> and needs a border gap of <b>45 mm</b> on both left and right sides. What is the width of the artwork inside in centimetres?", "marks": 2},
        ],
        "exam_ans": [
            "100 cm (1 m)",
            "5.2 km",
            "5 reels; &pound;47.50",
            "49 cm",
        ],
    },
    # 13
    {
        "ws_num": 13,
        "title": "Metric Weight &amp; Capacity",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Grams, Kilograms, Millilitres &amp; Litres",
        "pills": [
            ("Weight (Mass)", "<b>1 tonne = 1,000 kg</b> &bull; <b>1 kg = 1,000 g</b>.", "emerald"),
            ("Capacity", "<b>1 litre = 1,000 ml</b> &bull; 0.5 L = 500 ml &bull; 0.25 L = 250 ml.", "sky"),
            ("Match Units", "Convert every amount to the <b>same unit</b> before adding or subtracting.", "purple"),
        ],
        "drills": [
            ("1", "Convert <b>4.5 kg</b> to <b>g</b>."),
            ("2", "Convert <b>2,750 g</b> to <b>kg</b>."),
            ("3", "Convert <b>0.85 kg</b> to <b>g</b>."),
            ("4", "Convert <b>3.2 litres</b> to <b>ml</b>."),
            ("5", "Convert <b>1,650 ml</b> to <b>litres</b>."),
            ("6", "Convert <b>450 ml</b> to <b>litres</b>."),
            ("7", "Convert <b>3.5 tonnes</b> to <b>kg</b>."),
            ("8", "Calculate <b>2 kg &minus; 650 g</b> (in g)."),
            ("9", "Calculate <b>1.5 litres + 750 ml</b> (in litres)."),
            ("10", "How many <b>250 ml</b> cups fill a <b>3-litre</b> jug?"),
        ],
        "drill_ans": [
            "4,500 g", "2.75 kg", "850 g", "3,200 ml", "1.65 litres",
            "0.45 litres", "3,500 kg", "1,350 g", "2.25 litres", "12 cups",
        ],
        "exam_qs": [
            {"q": "A caf&eacute; prepares <b>4.5 litres</b> of iced tea in a dispenser. Customers buy <b>12</b> small glasses of <b>250 ml</b> each and <b>3</b> large bottles of <b>400 ml</b> each. How many millilitres of iced tea remain?", "marks": 3},
            {"q": "A delivery van has a maximum payload of <b>1.2 tonnes</b>. It is loaded with <b>35</b> crates each weighing <b>28 kg</b>. Can it also carry an extra pallet weighing <b>250 kg</b> without exceeding the limit? Show your working.", "marks": 3},
            {"q": "A baker buys a <b>5 kg</b> sack of flour. She uses <b>1.4 kg</b> for bread, <b>850 g</b> for scones, and <b>1,250 g</b> for cakes. How much flour is left in kilograms?", "marks": 3},
            {"q": "A bottle of floor cleaner holds <b>2.4 litres</b>. The label states: <i>&ldquo;Mix 60 ml of cleaner per bucket of water.&rdquo;</i> How many full buckets can be made from one bottle?", "marks": 2},
        ],
        "exam_ans": [
            "300 ml (4,500 &minus; 3,000 &minus; 1,200)",
            "No: 980 + 250 = 1,230 kg &gt; 1,200 kg (30 kg over limit)",
            "1.5 kg (1,500 g)",
            "40 buckets",
        ],
    },
    # 14
    {
        "ws_num": 14,
        "title": "Time &amp; Metric Unit Conversions",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Time Units &amp; Metric Conversions",
        "pills": [
            ("Time Facts", "<b>1 hr = 60 mins</b> &bull; <b>1 min = 60 secs</b> &bull; <b>1 week = 7 days</b>.", "emerald"),
            ("Decimal Hours", "<b>0.5 hr = 30 mins</b> (NOT 50!) &bull; <b>0.25 hr = 15 mins</b>.", "amber"),
            ("Metric Rules", "<b>1 km = 1,000 m</b> &bull; <b>1 kg = 1,000 g</b> &bull; <b>1 L = 1,000 ml</b>.", "sky"),
        ],
        "drills": [
            ("1", "Convert <b>2 hours 40 minutes</b> into minutes."),
            ("2", "Convert <b>195 minutes</b> into hours and minutes."),
            ("3", "Convert <b>1.5 hours</b> into minutes."),
            ("4", "Convert <b>2.25 hours</b> into hours and minutes."),
            ("5", "Convert <b>4 minutes 20 seconds</b> into seconds."),
            ("6", "Convert <b>310 seconds</b> into minutes and seconds."),
            ("7", "Convert <b>3.4 km</b> into <b>metres</b>."),
            ("8", "Convert <b>2,750 g</b> into <b>kilograms</b>."),
            ("9", "Convert <b>0.85 litres</b> into <b>millilitres</b>."),
            ("10", "Calculate <b>3.5 m + 120 cm + 500 mm</b> (in metres)."),
        ],
        "drill_ans": [
            "160 minutes", "3 hours 15 minutes", "90 minutes", "2 hours 15 minutes", "260 seconds",
            "5 minutes 10 seconds", "3,400 m", "2.75 kg", "850 ml", "5.2 m",
        ],
        "exam_qs": [
            {"q": "A courier posts four gift hampers. Each hamper weighs <b>1.35 kg</b> and the outer crate weighs <b>600 g</b>. Postage costs <b>&pound;8.50</b> up to <b>5 kg</b>, or <b>&pound;12.00</b> over <b>5 kg</b> (up to 8 kg). Which postage rate applies?", "marks": 3},
            {"q": "A driving instructor works <b>3 hours 45 minutes</b> in the morning and <b>2.5 hours</b> in the afternoon. What is his total working time in hours and minutes, and how much does he earn at <b>&pound;28.00 per hour</b>?", "marks": 3},
            {"q": "A packer fills <b>3 trays</b> holding <b>450 g</b> each, inside a box weighing <b>250 g</b>. Find the total weight in <b>kg</b>. If packing starts at <b>09:40</b> and finishes at <b>10:15</b>, how many minutes did it take?", "marks": 3},
            {"q": "A gardener buys <b>3 planks of wood</b> each measuring <b>1.8 m</b> long, plus a <b>75 cm</b> offcut. What is the total length of wood in <b>metres</b>?", "marks": 2},
        ],
        "exam_ans": [
            "&pound;12.00 (Total = 4 &times; 1.35 + 0.6 = 6.0 kg &gt; 5 kg)",
            "6 hours 15 minutes; &pound;175.00",
            "1.6 kg; 35 minutes",
            "6.15 m",
        ],
    },
    # 15
    {
        "ws_num": 15,
        "title": "24-Hour Time &amp; Journey Duration",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "24-Hour Clocks &amp; Timetables",
        "pills": [
            ("24-Hour Format", "Always use <b>4 digits</b> (e.g. 08:15). Add <b>12</b> to pm hours (1 pm&ndash;11 pm).", "emerald"),
            ("Bridge Method", "Jump to the <b>next whole hour</b> first, then add hours and minutes.", "sky"),
            ("60-Min Hour", "Never subtract times like ordinary decimals (1 hour = 60 mins).", "amber"),
        ],
        "drills": [
            ("1", "Write <b>7:35 am</b> in 24-hour time."),
            ("2", "Write <b>2:50 pm</b> in 24-hour time."),
            ("3", "Write <b>10:15 pm</b> in 24-hour time."),
            ("4", "Write <b>16:40</b> in 12-hour time (am/pm)."),
            ("5", "Write <b>00:25</b> in 12-hour time (am/pm)."),
            ("6", "Find duration from <b>08:20</b> to <b>11:05</b>."),
            ("7", "Find duration from <b>13:45</b> to <b>17:10</b>."),
            ("8", "Start <b>09:35</b>, add <b>1 hour 50 minutes</b>. Finish time?"),
            ("9", "Finish <b>16:15</b>, subtract <b>2 hours 40 minutes</b>. Start time?"),
            ("10", "A train due at <b>14:48</b> is delayed by <b>27 minutes</b>. New arrival time?"),
        ],
        "drill_ans": [
            "07:35", "14:50", "22:15", "4:40 pm", "12:25 am",
            "2 hours 45 minutes", "3 hours 25 minutes", "11:25", "13:35", "15:15",
        ],
        "exam_qs": [
            {
                "q": "The timetable shows morning buses from Town Hall to Retail Park.<br>"
                     + V.visual_table(
                         ["Stop", "Bus A", "Bus B", "Bus C"],
                         [["Town Hall", "08:15", "09:10", "10:05"], ["Station", "08:32", "09:27", "10:22"], ["Retail Park", "09:04", "09:59", "10:54"]],
                     )
                     + "How long does the bus take from Town Hall to Retail Park? If Maya reaches the Station at <b>09:35</b>, how long must she wait for the next bus, and when does she reach Retail Park?",
                "marks": 3,
                "weight": 1.35,
            },
            {
                "q": "A baker starts mixing dough at the time shown on the clock (<b>morning</b>) and finishes baking <b>3 hours 35 minutes</b> later. At what time (in 24-hour format) does she finish?"
                     + V.clock_svg(5, 40, "Start Time (am)", height_mm=32),
                "marks": 3,
                "weight": 1.25,
            },
            {
                "q": "Liam works a shift from <b>08:45</b> to <b>17:15</b> with an unpaid <b>45-minute</b> lunch break. How many paid hours does he work, and how much does he earn at <b>&pound;12.40 per hour</b>?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "49 minutes; wait 47 minutes (10:22 bus); arrives 10:54",
            "09:15 (05:40 + 3 h 35 m)",
            "7 hours 45 minutes (7.75 hours); &pound;96.10",
        ],
    },
    # 16
    {
        "ws_num": 16,
        "title": "Perimeter &amp; Skirting Boards",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Perimeter &amp; Real-World Edging",
        "pills": [
            ("Perimeter", "Total distance around the <b>outside edge</b>: add all side lengths.", "emerald"),
            ("Rectangle", "Perimeter = <b>2 &times; (length + width)</b>. Check units match first.", "sky"),
            ("Doorways / Gates", "When fitting skirting or fencing, <b>subtract</b> any gate or doorway gap.", "amber"),
        ],
        "drills": [
            ("1", "Perimeter of a square with side <b>9 cm</b>."),
            ("2", "Perimeter of a rectangle <b>11 m</b> by <b>6 m</b>."),
            ("3", "Perimeter of a rectangle <b>8.5 cm</b> by <b>4.5 cm</b>."),
            ("4", "Perimeter of a triangle with sides <b>7 cm, 9 cm, 12 cm</b>."),
            ("5", "Perimeter of a regular hexagon with side <b>6.5 cm</b>."),
            ("6", "A rectangle has perimeter <b>30 m</b> and length <b>9 m</b>. Find its width."),
            ("7", "A square has perimeter <b>52 cm</b>. Find the length of one side."),
            ("8", "Room <b>5 m</b> by <b>4 m</b> has a <b>1 m</b> doorway. Skirting needed?"),
            ("9", "Lawn <b>12 m</b> by <b>7 m</b>. Edging costs <b>&pound;4 per metre</b>. Total cost?"),
            ("10", "Regular pentagon has perimeter <b>45 m</b>. Length of one side?"),
        ],
        "drill_ans": [
            "36 cm", "34 m", "26 cm", "28 cm", "39 cm",
            "6 m", "13 cm", "17 m", "&pound;152", "9 m",
        ],
        "exam_qs": [
            {
                "q": "A gardener fits wooden edging around the L-shaped patio shown below.<br>"
                     + V.l_shape_svg("10 m", "7 m", "4 m", "3 m", "? m", "? m", split_mode=False, height_mm=34)
                     + "Find the two missing side lengths, calculate the total perimeter, and find the cost at <b>&pound;6.50 per metre</b>.",
                "marks": 3,
                "weight": 1.4,
            },
            {
                "q": "A community hall measures <b>12.5 m</b> long by <b>8.0 m</b> wide. Skirting board is fitted around all four walls, leaving gaps for two doorways each <b>1.2 m</b> wide. Skirting is sold in <b>3 m</b> lengths at <b>&pound;14.00</b> each. How many lengths must be bought, and what is the total cost?",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "A rectangular paddock is <b>45 m</b> long and <b>28 m</b> wide. A farmer puts <b>3 strands</b> of wire fencing around the outside (no gate gap). How many metres of wire are needed altogether?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "Missing sides: 4 m and 6 m; Perimeter = 34 m; Cost = &pound;221.00",
            "38.6 m needed &rarr; 13 lengths; Cost = &pound;182.00",
            "438 m (146 m &times; 3)",
        ],
    },
    # 17
    {
        "ws_num": 17,
        "title": "Area of Rectangles &amp; Carpet Cost",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Area of Rectangles &amp; Flooring Costs",
        "pills": [
            ("Area Formula", "<b>Area = length &times; width</b> (answer in square units: cm&sup2;, m&sup2;).", "emerald"),
            ("Convert First", "Both dimensions must be in the <b>same unit</b> before multiplying.", "sky"),
            ("Whole Packs", "Always <b>round UP</b> to whole packs or tins when covering an area!", "amber"),
        ],
        "drills": [
            ("1", "Area of a square with side <b>8 cm</b>."),
            ("2", "Area of a rectangle <b>12 m</b> by <b>5 m</b>."),
            ("3", "Area of a rectangle <b>9.5 m</b> by <b>4 m</b>."),
            ("4", "Area of a rectangle <b>6.5 cm</b> by <b>3.2 cm</b>."),
            ("5", "A rectangle has area <b>72 m&sup2;</b> and length <b>9 m</b>. Find its width."),
            ("6", "A rectangle has area <b>54 cm&sup2;</b> and width <b>6 cm</b>. Find its perimeter."),
            ("7", "Area of a rectangle <b>3 m</b> by <b>80 cm</b> (in <b>m&sup2;</b>)."),
            ("8", "Carpet costs <b>&pound;18 per m&sup2;</b>. Cost for a <b>5 m</b> by <b>4 m</b> room?"),
            ("9", "A wall is <b>4 m</b> by <b>3 m</b>. One tin covers <b>5 m&sup2;</b>. Tins needed?"),
            ("10", "A square has perimeter <b>24 cm</b>. Find its area."),
        ],
        "drill_ans": [
            "64 cm&sup2;", "60 m&sup2;", "38 m&sup2;", "20.8 cm&sup2;", "8 m",
            "30 cm", "2.4 m&sup2;", "&pound;360", "3 tins", "36 cm&sup2;",
        ],
        "exam_qs": [
            {"q": "A lounge measures <b>6.5 m</b> long by <b>4.2 m</b> wide. Carpet costs <b>&pound;22.00 per m&sup2;</b>, plus a fixed fitting charge of <b>&pound;45.00</b>. Calculate the total cost of carpeting the lounge.", "marks": 3},
            {"q": "A rectangular kitchen floor measures <b>4.5 m</b> by <b>3.6 m</b>. Floor tiles are sold in packs that cover <b>1.5 m&sup2;</b> per pack and cost <b>&pound;24.00 per pack</b>. How many packs must be bought, and what is the total cost?", "marks": 3},
            {"q": "A garden lawn is <b>14 m</b> long by <b>9 m</b> wide. In the middle is a rectangular flowerbed measuring <b>4 m</b> by <b>2.5 m</b>. Turf costs <b>&pound;6.50 per m&sup2;</b>. Calculate the cost to turf the remaining lawn.", "marks": 3},
            {"q": "A rectangular wall is <b>8 m</b> wide and <b>2.5 m</b> high. It needs <b>2 coats</b> of paint. Each tin covers <b>10 m&sup2;</b>. How many tins of paint are needed?", "marks": 2},
        ],
        "exam_ans": [
            "Area = 27.3 m&sup2;; Total cost = &pound;645.60 (&pound;600.60 + &pound;45)",
            "Area = 16.2 m&sup2;; 11 packs; Cost = &pound;264.00",
            "Lawn = 116 m&sup2; (126 &minus; 10); Cost = &pound;754.00",
            "4 tins (40 m&sup2; &divide; 10)",
        ],
    },
    # 18
    {
        "ws_num": 18,
        "title": "Composite L-Shape Area",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Splitting &amp; Subtracting L-Shapes",
        "pills": [
            ("Split &amp; Add", "Cut the L-shape into <b>two rectangles</b> (A and B), find each area, then add.", "emerald"),
            ("Outer Cutout", "Or multiply the <b>big outer rectangle</b> and <b>subtract</b> the missing cutout.", "sky"),
            ("Missing Lengths", "Opposite parallel sides match: subtract known part from total length.", "purple"),
        ],
        "drills": [
            ("1", "L-shape splits into <b>6 m &times; 4 m</b> and <b>3 m &times; 2 m</b>. Total area?"),
            ("2", "L-shape splits into <b>8 cm &times; 3 cm</b> and <b>5 cm &times; 4 cm</b>. Total area?"),
            ("3", "Outer rectangle <b>10 m &times; 7 m</b> minus cutout <b>4 m &times; 3 m</b>. Area?"),
            ("4", "Outer rectangle <b>12 cm &times; 8 cm</b> minus cutout <b>5 cm &times; 4 cm</b>. Area?"),
            ("5", "L-shape has outer width <b>11 m</b> and top width <b>4 m</b>. Missing step width?"),
            ("6", "L-shape has outer height <b>9 m</b> and right step height <b>3.5 m</b>. Missing height?"),
            ("7", "Two identical <b>5 m &times; 3 m</b> rectangles form an L-shape. Total area?"),
            ("8", "Patio area is <b>26 m&sup2;</b>. Slabs cover <b>2 m&sup2;</b> per pack. Packs needed?"),
            ("9", "Hall area is <b>35 m&sup2;</b>. Underlay costs <b>&pound;4.50 per m&sup2;</b>. Total cost?"),
            ("10", "T-shape made from top bar <b>10 cm &times; 2 cm</b> and stem <b>4 cm &times; 6 cm</b>. Area?"),
        ],
        "drill_ans": [
            "30 m&sup2;", "44 cm&sup2;", "58 m&sup2;", "76 cm&sup2;", "7 m",
            "5.5 m", "30 m&sup2;", "13 packs", "&pound;157.50", "44 cm&sup2;",
        ],
        "exam_qs": [
            {
                "q": "A homeowner lays laminate flooring in the L-shaped hallway shown below.<br>"
                     + V.l_shape_svg("9 m", "7 m", "4 m", "3 m", "? m", "? m", split_mode=True, height_mm=34)
                     + "Find the missing side lengths, calculate the total floor area, and work out the flooring cost at <b>&pound;18.00 per m&sup2;</b>.",
                "marks": 4,
                "weight": 1.4,
            },
            {
                "q": "A rectangular workshop floor measures <b>14 m</b> by <b>10 m</b>. A rectangular office cabin measuring <b>5 m</b> by <b>4 m</b> sits in one corner. The remaining workshop floor is coated with resin costing <b>&pound;7.50 per m&sup2;</b>. Calculate the total resin cost.",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "A caf&eacute; decking forms an L-shape made of a main rectangle <b>8.5 m by 4 m</b> joined to a side rectangle <b>3.5 m by 3 m</b>. Stain costs <b>&pound;16.00 per tin</b> and each tin covers <b>15 m&sup2;</b>. How many tins must be bought, and at what cost?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "Missing sides: 4 m &amp; 5 m; Area = 28 + 15 = 43 m&sup2;; Cost = &pound;774.00",
            "Remaining area = 120 m&sup2; (140 &minus; 20); Cost = &pound;900.00",
            "Area = 44.5 m&sup2; (34 + 10.5); 3 tins needed; Cost = &pound;48.00",
        ],
    },
    # 19
    {
        "ws_num": 19,
        "title": "Volume of Cuboids &amp; Aquariums",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Volume of Cubes &amp; Cuboids",
        "pills": [
            ("Volume Formula", "<b>Volume = length &times; width &times; height</b> (units: cm&sup3;, m&sup3;).", "emerald"),
            ("Water Capacity", "<b>1,000 cm&sup3; = 1 litre</b> &bull; <b>1 m&sup3; = 1,000 litres</b>.", "sky"),
            ("Air Gaps", "If a tank is filled below the rim, subtract the gap from the <b>height</b> first.", "amber"),
        ],
        "drills": [
            ("1", "Volume of a cube with side <b>4 cm</b>."),
            ("2", "Volume of a cuboid <b>8 cm &times; 5 cm &times; 3 cm</b>."),
            ("3", "Volume of a cuboid <b>10 cm &times; 6 cm &times; 4 cm</b>."),
            ("4", "Volume of a cuboid <b>3 m &times; 2 m &times; 1.5 m</b>."),
            ("5", "Volume of a cuboid <b>50 cm &times; 20 cm &times; 30 cm</b> (in cm&sup3;)."),
            ("6", "Convert <b>30,000 cm&sup3;</b> to <b>litres</b> (1,000 cm&sup3; = 1 L)."),
            ("7", "Convert <b>45 litres</b> to <b>cm&sup3;</b>."),
            ("8", "Cuboid has volume <b>160 cm&sup3;</b>, length <b>8 cm</b>, width <b>5 cm</b>. Height?"),
            ("9", "Storage box <b>40 cm &times; 30 cm &times; 25 cm</b>. Capacity in <b>litres</b>?"),
            ("10", "How many <b>2 cm</b> cubes fit in a box <b>8 cm &times; 6 cm &times; 4 cm</b>?"),
        ],
        "drill_ans": [
            "64 cm&sup3;", "120 cm&sup3;", "240 cm&sup3;", "9 m&sup3;", "30,000 cm&sup3;",
            "30 litres", "45,000 cm&sup3;", "4 cm", "30 litres", "24 cubes",
        ],
        "exam_qs": [
            {
                "q": "An aquarium tank has the internal dimensions shown below (<b>1,000 cm&sup3; = 1 litre</b>).<br>"
                     + V.solid_svg("cuboid", {"l": "80 cm", "w": "30 cm", "h": "45 cm"}, height_mm=29)
                     + "The owner leaves a <b>5 cm</b> air gap at the top and fills the rest with water. How many litres of water are in the tank?",
                "marks": 3,
                "weight": 1.35,
            },
            {
                "q": "A garden waste skip is a cuboid measuring <b>3.2 m</b> long, <b>1.5 m</b> wide, and <b>1.2 m</b> deep. Calculate its volume in m&sup3;. If soil weighs <b>1,400 kg per m&sup3;</b>, what is the mass of a full skip of soil?",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "A warehouse packs small gift boxes measuring <b>10 cm &times; 10 cm &times; 8 cm</b> into a large shipping carton measuring <b>50 cm &times; 40 cm &times; 32 cm</b>. How many gift boxes fit inside one carton?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "96 litres (80 &times; 30 &times; 40 = 96,000 cm&sup3;)",
            "Volume = 5.76 m&sup3;; Mass = 8,064 kg",
            "80 gift boxes (5 &times; 4 &times; 4)",
        ],
    },
    # 20
    {
        "ws_num": 20,
        "title": "Angles, Right Angles &amp; Protractor Scales",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Angle Types, Straight Lines &amp; Turns",
        "pills": [
            ("Angle Types", "Acute (&lt;90&deg;) &bull; Right (=90&deg;) &bull; Obtuse (90&deg;&ndash;180&deg;) &bull; Reflex (&gt;180&deg;).", "emerald"),
            ("Lines &amp; Points", "Angles on a straight line = <b>180&deg;</b> &bull; Around a point = <b>360&deg;</b>.", "sky"),
            ("Protractor", "Place the centre crosshair on the corner and count up from the <b>0&deg;</b> baseline.", "purple"),
        ],
        "drills": [
            ("1", "Classify an angle of <b>42&deg;</b>."),
            ("2", "Classify an angle of <b>135&deg;</b>."),
            ("3", "Classify an angle of <b>240&deg;</b>."),
            ("4", "Two angles on a straight line are <b>118&deg;</b> and <b>x</b>. Find <b>x</b>."),
            ("5", "Three angles around a point are <b>140&deg;, 95&deg;,</b> and <b>y</b>. Find <b>y</b>."),
            ("6", "Two angles on a straight line are <b>47&deg;</b> and <b>a</b>. Find <b>a</b>."),
            ("7", "A right angle (<b>90&deg;</b>) is split into <b>38&deg;</b> and <b>b</b>. Find <b>b</b>."),
            ("8", "How many degrees are in <b>1/4</b> of a full turn (a right angle)?"),
            ("9", "How many degrees clockwise from <b>North</b> to <b>South-East</b>?"),
            ("10", "How many degrees are in <b>3/4</b> of a full turn?"),
        ],
        "drill_ans": [
            "Acute", "Obtuse", "Reflex", "62&deg;", "125&deg;",
            "133&deg;", "52&deg;", "90&deg;", "135&deg;", "270&deg;",
        ],
        "exam_qs": [
            {
                "q": "The diagram shows a protractor reading one angle on the left, and two angles on a straight line on the right.<br>"
                     + _svg_protractor_angles(height_mm=29)
                     + "a) Classify the <b>55&deg;</b> angle measured on the protractor. &emsp; b) Calculate the missing angle <b>x</b> on the straight line and name its angle type.",
                "marks": 3,
                "weight": 1.35,
            },
            {"q": "Four pathways meet at a park roundabout (a full turn of 360&deg;). Three of the angles between pathways are <b>85&deg;</b>, <b>112&deg;</b>, and <b>68&deg;</b>. Calculate the fourth angle.", "marks": 3},
            {"q": "A wheelchair ramp rises from level ground at an angle of <b>18&deg;</b>. What is the obtuse angle on the straight line next to <b>18&deg;</b>? Is <b>18&deg;</b> an acute or obtuse angle?", "marks": 3},
            {"q": "A clock minute hand moves clockwise from the <b>12</b> to the <b>5</b>. Through how many degrees does the minute hand turn?", "marks": 2},
        ],
        "exam_ans": [
            "a) Acute (&lt; 90&deg;); b) x = 126&deg; (Obtuse angle)",
            "95&deg; (360 &minus; 265)",
            "162&deg; (180 &minus; 18); 18&deg; is acute",
            "150&deg; (5 &times; 30&deg;)",
        ],
    },
    # 21
    {
        "ws_num": 21,
        "title": "3D Shapes &amp; Packaging Nets",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "3D Solids, Faces &amp; Nets",
        "pills": [
            ("F, E, V", "<b>Faces</b> = flat surfaces &bull; <b>Edges</b> = lines &bull; <b>Vertices</b> = corners.", "emerald"),
            ("Common Solids", "Cuboid (6F, 12E, 8V) &bull; Triangular prism (5F, 9E, 6V) &bull; Sq. pyramid (5F, 8E, 5V).", "sky"),
            ("2D Nets", "Unfold a 3D box flat &mdash; match the shapes and count every face.", "amber"),
        ],
        "drills": [
            ("1", "State the faces, edges, and vertices of a <b>cuboid</b>."),
            ("2", "State the faces, edges, and vertices of a <b>triangular prism</b>."),
            ("3", "State the faces, edges, and vertices of a <b>square-based pyramid</b>."),
            ("4", "State the faces, edges, and vertices of a <b>cube</b>."),
            ("5", "Which 3D shape has a net made of <b>6 identical squares</b>?"),
            ("6", "Which 3D shape has a net of <b>1 square and 4 triangles</b>?"),
            ("7", "Which 3D shape has a net of <b>2 triangles and 3 rectangles</b>?"),
            ("8", "A cube has edge length <b>5 cm</b>. Total length of all 12 edges?"),
            ("9", "A cuboid is <b>6 cm &times; 4 cm &times; 3 cm</b>. Area of its largest face?"),
            ("10", "What 2D shape is every face of a <b>cube</b>?"),
        ],
        "drill_ans": [
            "6 faces, 12 edges, 8 vertices",
            "5 faces, 9 edges, 6 vertices",
            "5 faces, 8 edges, 5 vertices",
            "6 faces, 12 edges, 8 vertices",
            "Cube",
            "Square-based pyramid",
            "Triangular prism",
            "60 cm",
            "24 cm&sup2;",
            "Square",
        ],
        "exam_qs": [
            {
                "q": "A packaging designer draws the net of a cardboard gift box made from <b>2 squares (6 cm &times; 6 cm)</b> and <b>4 rectangles (12 cm &times; 6 cm)</b>.<br>"
                     + _svg_gift_box_net(height_mm=33)
                     + "Name the 3D solid formed when folded, and calculate the <b>total surface area</b> of cardboard needed for one box.",
                "marks": 3,
                "weight": 1.35,
            },
            {
                "q": "A wooden shipping crate is a cuboid measuring <b>80 cm</b> long, <b>50 cm</b> wide, and <b>40 cm</b> high. Metal protective edging is fastened along <b>all 12 edges</b>. Calculate the total length of metal edging needed in <b>metres</b>.",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "A packaging box net is made from <b>2 triangles</b> and <b>3 rectangles</b>. Name the 3D shape it folds into, and state its number of <b>faces, edges, and vertices</b>.",
                "marks": 3,
                "weight": 1.2,
            },
        ],
        "exam_ans": [
            "Cuboid (square prism); Total area = 2(36) + 4(72) = 360 cm&sup2;",
            "6.8 m (4 &times; (80 + 50 + 40) = 680 cm)",
            "Triangular prism; 5 faces, 9 edges, 6 vertices",
        ],
    },
    # 22
    {
        "ws_num": 22,
        "title": "Scale Plans &amp; Real Dimensions",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Map &amp; Floor-Plan Scale Conversions",
        "pills": [
            ("Plan &rarr; Real", "Multiply plan cm by the scale number, then divide by 100 for <b>metres</b>.", "emerald"),
            ("Real &rarr; Plan", "Convert real metres to <b>cm</b> (&times;100), then divide by the scale number.", "sky"),
            ("Quick Check", "At <b>1 : 50</b>, 2 cm = 1 m. At <b>1 : 100</b>, 1 cm = 1 m!", "purple"),
        ],
        "drills": [
            ("1", "Scale <b>1 cm = 2 m</b>. Plan length <b>6 cm</b> &rarr; Real length?"),
            ("2", "Scale <b>1 cm = 5 m</b>. Plan length <b>4.5 cm</b> &rarr; Real length?"),
            ("3", "Scale <b>1 cm = 4 m</b>. Real length <b>28 m</b> &rarr; Plan length?"),
            ("4", "Scale <b>1 : 100</b>. Plan length <b>7.5 cm</b> &rarr; Real length in metres?"),
            ("5", "Scale <b>1 : 100</b>. Real length <b>12 m</b> &rarr; Plan length in cm?"),
            ("6", "Scale <b>1 : 50</b>. Plan length <b>8 cm</b> &rarr; Real length in metres?"),
            ("7", "Scale <b>1 : 50</b>. Real length <b>6.5 m</b> &rarr; Plan length in cm?"),
            ("8", "Scale <b>1 : 200</b>. Plan length <b>5 cm</b> &rarr; Real length in metres?"),
            ("9", "Scale <b>1 : 20</b>. Plan length <b>15 cm</b> &rarr; Real length in metres?"),
            ("10", "Map scale <b>1 cm : 5 km</b>. Map distance <b>3.6 cm</b> &rarr; Real distance?"),
        ],
        "drill_ans": [
            "12 m", "22.5 m", "7 cm", "7.5 m", "12 cm",
            "4 m", "13 cm", "10 m", "3 m", "18 km",
        ],
        "exam_qs": [
            {"q": "An architect's floor plan uses a scale of <b>1 : 50</b>. On the plan, a rectangular office measures <b>14 cm</b> long by <b>9 cm</b> wide. Calculate the real dimensions in metres and the real floor area in m&sup2;.", "marks": 3},
            {"q": "A homeowner wants to place a <b>2.4 m</b> sofa and a <b>0.9 m</b> armchair along one wall. On a <b>1 : 40</b> scale plan, the wall measures <b>9 cm</b> long. Will both fit along the wall, and how much space is left in centimetres?", "marks": 3},
            {"q": "A walking map has a scale of <b>1 cm = 2.5 km</b>. Two villages are <b>6.4 cm</b> apart on the map. Find the real distance between them, and work out the total distance for a round-trip walk there and back in <b>metres</b>.", "marks": 3},
            {"q": "A rectangular tennis court measures <b>24 m</b> by <b>11 m</b>. What dimensions (in cm) should be drawn on a sports club plan using a scale of <b>1 : 200</b>?", "marks": 2},
        ],
        "exam_ans": [
            "7 m by 4.5 m; Real area = 31.5 m&sup2;",
            "Real wall = 3.6 m (360 cm); Furniture = 3.3 m; Yes, 30 cm left",
            "16 km one way; 32 km = 32,000 m round trip",
            "12 cm by 5.5 cm",
        ],
    },
    # 23
    {
        "ws_num": 23,
        "title": "Compass Directions &amp; Routes",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "8-Point Compass, Turns &amp; Grid References",
        "pills": [
            ("8 Points", "N, NE, E, SE, S, SW, W, NW (<b>45&deg;</b> each step; <b>90&deg;</b> = quarter turn).", "emerald"),
            ("Turn Direction", "<b>Clockwise</b> follows a clock (N &rarr; E &rarr; S &rarr; W). Anticlockwise is opposite.", "sky"),
            ("Grid Refs", "Read <b>Across</b> (letter) first, then <b>Up</b> (number), e.g. D4.", "amber"),
        ],
        "drills": [
            ("1", "Facing <b>North</b>, turn <b>90&deg; clockwise</b>. New direction?"),
            ("2", "Facing <b>East</b>, turn <b>180&deg;</b>. New direction?"),
            ("3", "Facing <b>South</b>, turn <b>90&deg; anticlockwise</b>. New direction?"),
            ("4", "Facing <b>North-East</b>, turn <b>90&deg; clockwise</b>. New direction?"),
            ("5", "Facing <b>West</b>, turn <b>135&deg; clockwise</b>. New direction?"),
            ("6", "Facing <b>North-West</b>, turn <b>180&deg;</b>. New direction?"),
            ("7", "How many degrees clockwise from <b>North</b> to <b>South-West</b>?"),
            ("8", "On a grid, move <b>2 East</b> and <b>3 North</b> from <b>B1</b>. New square?"),
            ("9", "Town B is <b>South-East</b> of Town A. Direction of Town A from Town B?"),
            ("10", "Facing <b>South-West</b>, turn <b>45&deg; anticlockwise</b>. New direction?"),
        ],
        "drill_ans": [
            "East", "West", "East", "South-East", "North-East",
            "South-East", "225&deg;", "D4", "North-West", "South",
        ],
        "exam_qs": [
            {
                "q": "The park map grid uses <b>1 square = 100 m</b> (North is up).<br>"
                     + V.grid_ref_svg(highlight_cell=("B", 2), label="Gate", cols=5, rows=5, markers=[("D", 4, "Cafe", "#15803d"), ("E", 2, "Pond", "#d97706")], height_mm=29)
                     + "State the grid reference of the <b>Cafe</b>, and describe a grid-line route from the <b>Gate</b> to the <b>Cafe</b> using compass directions and distances in metres.",
                "marks": 3,
                "weight": 1.4,
            },
            {
                "q": "A delivery driver leaves a depot facing <b>North</b>. At the first junction he turns <b>90&deg; clockwise</b>, drives 3 km, then turns <b>45&deg; anticlockwise</b> onto a bypass, and finally turns <b>180&deg;</b> to reverse into a bay. Which compass direction is the front of the van facing?"
                     + V.compass_rose_svg("N", "Start: North", height_mm=26),
                "marks": 3,
                "weight": 1.25,
            },
            {
                "q": "A coastal ferry sails from Port A to Island B, which lies <b>North-East</b> of Port A. On the return trip from Island B to Port A, which compass direction does it sail? If the crossing leaves at <b>10:15</b> and takes <b>35 minutes</b>, at what time does it arrive?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "Cafe is at D4; Route: 200 m East to D2, then 200 m North to D4 (400 m total)",
            "South-West (N &rarr; E &rarr; NE &rarr; SW)",
            "South-West; arrives 10:50",
        ],
    },
    # 24
    {
        "ws_num": 24,
        "title": "Direct Proportion &amp; Value Comparisons",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Unitary Method &amp; Best-Value Checks",
        "pills": [
            ("Unitary Method", "Divide to find <b>1 item / 1 unit</b> first, then multiply by what you need.", "emerald"),
            ("Best Value", "Compare prices for the <b>exact same quantity</b> (e.g. per item, 100 g, or 1 L).", "sky"),
            ("Scale Recipes", "Find the multiplier (Needed &divide; Serves) and scale every ingredient.", "purple"),
        ],
        "drills": [
            ("1", "<b>5</b> notebooks cost <b>&pound;7.50</b>. Cost of <b>8</b> notebooks?"),
            ("2", "<b>6</b> pens cost <b>&pound;4.20</b>. Cost of <b>11</b> pens?"),
            ("3", "<b>4 kg</b> of apples cost <b>&pound;6.80</b>. Cost of <b>7 kg</b>?"),
            ("4", "Recipe for <b>4</b> people uses <b>300 g</b> pasta. How much for <b>6</b> people?"),
            ("5", "Recipe for <b>8</b> scones uses <b>200 g</b> butter. How much for <b>12</b> scones?"),
            ("6", "A machine prints <b>180</b> flyers in <b>6 minutes</b>. How many in <b>10 minutes</b>?"),
            ("7", "Better value: <b>4 tins for &pound;3.60</b> or <b>6 tins for &pound;5.10</b>?"),
            ("8", "Better value: <b>500 g rice for &pound;1.30</b> or <b>1 kg for &pound;2.40</b>?"),
            ("9", "Better value: <b>1.5 L juice for &pound;2.10</b> or <b>2 L for &pound;2.70</b>?"),
            ("10", "<b>3</b> packs of floor tiles cost <b>&pound;12.60</b>. How much do <b>5</b> packs cost?"),
        ],
        "drill_ans": [
            "&pound;12.00", "&pound;7.70", "&pound;11.90", "450 g", "300 g",
            "300 flyers", "6 tins (&pound;0.85 vs &pound;0.90)", "1 kg (&pound;2.40 vs &pound;2.60/kg)",
            "2 L (&pound;1.35/L vs &pound;1.40/L)", "&pound;21.00",
        ],
        "exam_qs": [
            {"q": "A biscuit recipe for <b>12</b> biscuits uses <b>180 g</b> flour, <b>120 g</b> butter, and <b>90 g</b> sugar. A baker wants to make <b>30</b> biscuits. Calculate how much of each ingredient is needed.", "marks": 3},
            {"q": "A supermarket sells washing powder in two boxes: <b>Small (600 g) for &pound;2.70</b> and <b>Large (1.5 kg) for &pound;6.30</b>. Compare the price per <b>100 g</b> (or per kg) to show which size is better value.", "marks": 3},
            {"q": "A caf&eacute; buys coffee beans from two suppliers: Supplier A sells <b>4 kg</b> for <b>&pound;46.00</b>, and Supplier B sells <b>7 kg</b> for <b>&pound;78.40</b>. Which supplier is cheaper per kilogram, and how much would <b>10 kg</b> cost from that supplier?", "marks": 3},
            {"q": "A car travels <b>135 miles</b> using <b>15 litres</b> of petrol. How many litres of petrol are needed for a <b>225-mile</b> journey at the same fuel rate?", "marks": 2},
        ],
        "exam_ans": [
            "450 g flour, 300 g butter, 225 g sugar",
            "Large box (&pound;0.42 per 100 g vs &pound;0.45 per 100 g)",
            "Supplier B (&pound;11.20/kg vs &pound;11.50/kg); 10 kg = &pound;112.00",
            "25 litres",
        ],
    },
    # 25
    {
        "ws_num": 25,
        "title": "Tally Tables &amp; Fractions of Totals",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Tally Counting &amp; Frequency Proportions",
        "pills": [
            ("Tally Gate", "Four vertical marks crossed by a 5th line = group of <b>5</b>.", "amber"),
            ("Check Total", "Add the Frequency column and verify it equals the total surveyed.", "sky"),
            ("Frac &amp; %", "Write <b>Part &divide; Total</b>, then simplify or multiply by 100 for %.", "emerald"),
        ],
        "drills": [
            ("1", "Count the tally marks: <b><s>||||</s> &nbsp; <s>||||</s> &nbsp; |||</b>"),
            ("2", "Count the tally marks: <b><s>||||</s> &nbsp; <s>||||</s> &nbsp; <s>||||</s> &nbsp; ||||</b>"),
            ("3", "Total frequency is <b>40</b>. Three rows are <b>14, 11, 9</b>. Find the 4th row."),
            ("4", "<b>15 out of 60</b> visitors chose Tea. Write as a simplified fraction."),
            ("5", "<b>18 out of 45</b> commuters chose Train. Simplified fraction?"),
            ("6", "<b>12 out of 50</b> learners cycle. Write as a percentage."),
            ("7", "<b>27 out of 90</b> chose Blue. Simplified fraction and percentage?"),
            ("8", "<b>20</b> people are <b>2/5</b> of a survey. What is the total surveyed?"),
            ("9", "Survey of <b>80</b> shoppers: <b>35%</b> paid by card. How many paid by card?"),
            ("10", "Out of <b>120</b> parcels, <b>18</b> were Express. Percentage Express?"),
        ],
        "drill_ans": [
            "13", "19", "6", "1/4", "2/5",
            "24%", "3/10 and 30%", "50 people", "28 shoppers", "15%",
        ],
        "exam_qs": [
            {"q": "A caf&eacute; records Saturday morning drink orders: Latte <b>28</b>, Americano <b>16</b>, Cappuccino <b>24</b>, and Tea <b>12</b>. Find the total drinks sold, and express Latte orders as a <b>simplified fraction</b> and a <b>percentage</b> of the total.", "marks": 3},
            {"q": "A survey asks <b>120</b> commuters how they travel to work: <b>45</b> travel by bus, <b>30</b> drive, <b>18</b> cycle, and the rest walk. What fraction (in simplest form) of commuters walk?", "marks": 3},
            {"q": "A sports shop records trainer sizes sold to <b>50</b> runners: Size 6 (8), Size 7 (12), Size 8 (15), Size 9 (9), Size 10 (6). What percentage of runners bought <b>Size 8 or larger</b>?", "marks": 3},
            {"q": "During a quality check of <b>200</b> ceramic mugs, <b>14</b> are chipped. Write the proportion of <b>unblemished</b> (not chipped) mugs as a percentage.", "marks": 2},
        ],
        "exam_ans": [
            "Total = 80; Latte = 7/20 = 35%",
            "9/40 (27 out of 120)",
            "60% (30 out of 50)",
            "93% (186 out of 200)",
        ],
    },
    # 26
    {
        "ws_num": 26,
        "title": "Reading Bar Charts",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Bar Chart Scales &amp; Comparisons",
        "pills": [
            ("Read Scale", "Check the gap between numbered gridlines (each step may be 2, 5, or 10).", "amber"),
            ("Difference", "&ldquo;How many more&rdquo; or &ldquo;gap&rdquo; means <b>Highest &minus; Lowest</b>.", "sky"),
            ("Midpoints", "A bar halfway between 40 and 50 represents <b>45</b>.", "emerald"),
        ],
        "drills": [
            ("1", "Vertical axis ticks are <b>0, 10, 20, 30</b>. Value halfway between 10 and 20?"),
            ("2", "Vertical axis ticks are <b>0, 20, 40, 60</b>. One-quarter from 20 to 40?"),
            ("3", "Bar heights: Mon <b>24</b>, Tue <b>38</b>, Wed <b>19</b>. Total over 3 days?"),
            ("4", "Using Q3, how many more on Tuesday than Wednesday?"),
            ("5", "Bar heights: Red <b>45</b>, Blue <b>60</b>, Green <b>35</b>, Yellow <b>20</b>. Total?"),
            ("6", "Using Q5, what simplified fraction chose <b>Blue</b>?"),
            ("7", "Using Q5, what percentage chose <b>Yellow</b>?"),
            ("8", "Four teams sold <b>32, 48, 56, 24</b> tickets. Range (highest &minus; lowest)?"),
            ("9", "If <b>1 cm</b> bar height = <b>15 books</b>, how tall is a bar for <b>60 books</b>?"),
            ("10", "Bar for May is <b>72</b>; June is <b>90</b>. Find the total for both months."),
        ],
        "drill_ans": [
            "15", "25", "81", "19", "160",
            "3/8", "12.5%", "32", "4 cm", "162",
        ],
        "exam_qs": [
            {
                "q": "The bar chart shows weekly gym class bookings at a leisure centre.<br>"
                     + _svg_bar_chart_clean("Weekly Gym Class Bookings", "Bookings", [("Yoga", 45, "#0284c7"), ("Spin", 65, "#16a34a"), ("Swim", 60, "#d97706"), ("BoxFit", 30, "#7e22ce")], max_y=70, step_y=10, height_mm=31)
                     + "a) Total bookings across all four classes? b) How many more Spin than BoxFit bookings? c) What percentage of all bookings were for Swim?",
                "marks": 4,
                "weight": 1.45,
            },
            {
                "q": "A bookshop bar chart shows monthly sales: Jan <b>140</b>, Feb <b>115</b>, Mar <b>165</b>, Apr <b>180</b>. Calculate the mean monthly sales across the four months, and state which months were above the mean.",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "On a bar chart with vertical scale <b>0, 20, 40, 60, 80</b>, Friday's bar reaches three-quarters of the way between <b>40</b> and <b>60</b>. Find Friday's value, and if Saturday is <b>20%</b> higher than Friday, find Saturday's value.",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "a) 200 bookings; b) 35 more; c) 30% (60/200)",
            "Mean = 150 books; Mar and Apr were above the mean",
            "Friday = 55; Saturday = 66",
        ],
    },
    # 27
    {
        "ws_num": 27,
        "title": "Dual Bar Charts &amp; Comparisons",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Side-by-Side Group Comparisons",
        "pills": [
            ("Check Key", "Match each bar colour in the legend to the correct group or week.", "amber"),
            ("Pair Gaps", "Subtract within each category to find where the difference is largest.", "sky"),
            ("Totals", "Sum one colour at a time when comparing overall totals.", "emerald"),
        ],
        "drills": [
            ("1", "Week 1: <b>20, 35, 25</b>; Week 2: <b>30, 40, 35</b>. Total for Week 2?"),
            ("2", "Using Q1, how much higher is the Week 2 total than Week 1?"),
            ("3", "Club members: Adults <b>42</b>, Juniors <b>28</b>. How many more Adults?"),
            ("4", "Shop A: <b>18, 22, 30</b>; Shop B: <b>24, 19, 32</b>. Which sold more total?"),
            ("5", "Monday sales rose from <b>40</b> to <b>55</b>. Change in sales?"),
            ("6", "Tuesday sales fell from <b>64</b> to <b>48</b>. Change in sales?"),
            ("7", "Online sales <b>120</b>, In-store sales <b>80</b>. % of total sold Online?"),
            ("8", "Team Red scores <b>12, 18, 15</b>; Blue scores <b>14, 16, 21</b>. Difference in totals?"),
            ("9", "Day shift <b>45</b> staff, Night shift <b>15</b> staff. Ratio Day : Night simplified?"),
            ("10", "Jan target <b>80</b> (actual <b>92</b>); Feb target <b>80</b> (actual <b>76</b>). Net vs target?"),
        ],
        "drill_ans": [
            "105", "25", "14", "Shop B (75 vs 70)", "+15",
            "&minus;16 (down 16)", "60%", "6 (Blue 51 vs Red 45)", "3 : 1", "+8 above target",
        ],
        "exam_qs": [
            {
                "q": "The dual bar chart shows bike sales at two branches (<b>North</b> and <b>South</b>) from January to March.<br>"
                     + _svg_dual_bar_chart("Bike Sales: North vs South", "Bikes Sold", ("North", "South"), ("#0284c7", "#f59e0b"), [("Jan", 30, 25), ("Feb", 40, 45), ("Mar", 50, 35)], max_y=60, step_y=10, height_mm=31)
                     + "a) Which branch sold more bikes in total over the 3 months, and by how many? b) In which month was the gap between branches largest?",
                "marks": 4,
                "weight": 1.45,
            },
            {
                "q": "A college compares enrolments in Term 1 vs Term 2: Plumbing (Term 1: <b>40</b>, Term 2: <b>50</b>), Electrical (Term 1: <b>35</b>, Term 2: <b>33</b>), Carpentry (Term 1: <b>25</b>, Term 2: <b>37</b>). Which course had the biggest increase, and what was the total Term 2 enrolment across all three courses?",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "A caf&eacute; records morning vs afternoon coffee sales: Mon (AM <b>45</b>, PM <b>30</b>), Tue (AM <b>50</b>, PM <b>35</b>), Wed (AM <b>55</b>, PM <b>45</b>). If every coffee sells for <b>&pound;2.80</b>, how much more money was taken in mornings than afternoons?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "a) North sold 15 more (120 vs 105); b) March (gap of 15 bikes)",
            "Carpentry (+12); Total Term 2 = 120 learners",
            "&pound;112.00 (40 more coffees &times; &pound;2.80)",
        ],
    },
    # 28
    {
        "ws_num": 28,
        "title": "Pictograms &amp; Key Multipliers",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Reading Keys &amp; Part-Symbols",
        "pills": [
            ("Read the Key", "Always check what <b>1 full symbol</b> represents before counting.", "amber"),
            ("Part Symbols", "Half = <b>&divide;2</b> &bull; Quarter = <b>&divide;4</b> &bull; Three-quarters = <b>&times;3/4</b>.", "sky"),
            ("Draw Rows", "Divide the total value by the key number to find symbols needed.", "purple"),
        ],
        "drills": [
            ("1", "Key: 1 symbol = <b>4</b> items. Value of <b>5</b> full symbols?"),
            ("2", "Key: 1 symbol = <b>8</b> items. Value of <b>3.5</b> symbols?"),
            ("3", "Key: 1 symbol = <b>12</b> items. Value of <b>2</b> full + <b>1/4</b> symbol?"),
            ("4", "Key: 1 symbol = <b>20</b> items. Value of <b>4</b> full + <b>3/4</b> symbol?"),
            ("5", "Key: 1 symbol = <b>10</b> items. Symbols needed for <b>45</b> items?"),
            ("6", "Key: 1 symbol = <b>8</b> items. Symbols needed for <b>30</b> items?"),
            ("7", "Key: 1 symbol = <b>6</b> books. Mon <b>3.5</b> symbols, Tue <b>4</b> symbols. Total books?"),
            ("8", "Key: 1 symbol = <b>16</b> bottles. How many bottles is <b>3/4</b> of a symbol?"),
            ("9", "Key: 1 symbol = <b>4</b> cars. Total across 5 days is <b>11.5</b> symbols. Total cars?"),
            ("10", "Key: 1 symbol = <b>24</b> tins. Difference between <b>4.5</b> and <b>2.25</b> symbols?"),
        ],
        "drill_ans": [
            "20", "28", "27", "95", "4.5 symbols",
            "3.75 (3 3/4) symbols", "45 books", "12 bottles", "46 cars", "54 tins",
        ],
        "exam_qs": [
            {
                "q": "The pictogram shows parcels delivered by a courier from Monday to Thursday.<br>"
                     + _svg_pictogram("Parcels Delivered (Mon–Thu)", "Key: 1 full square = 8 parcels", [("Monday", 4.0), ("Tuesday", 3.5), ("Wednesday", 5.25), ("Thursday", 2.75)], height_mm=31)
                     + "a) How many parcels were delivered on Wednesday? b) Total parcels over the 4 days? c) On Friday <b>36</b> parcels are delivered — how many symbols represent Friday?",
                "marks": 4,
                "weight": 1.45,
            },
            {
                "q": "A bakery uses a pictogram where <b>1 circle = 12 loaves</b>. On Saturday it sells <b>4</b> full circles of white bread and <b>2 and 3/4</b> circles of brown bread. White loaves cost <b>&pound;1.50</b> each and brown loaves cost <b>&pound;1.80</b> each. Calculate total sales value.",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "A school library records books borrowed: Year 7 = <b>50</b>, Year 8 = <b>35</b>, Year 9 = <b>60</b>. Choose a sensible key (e.g. <b>1 symbol = 10 books</b>) and state the exact number of symbols needed for each year group.",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "a) 42 parcels; b) 124 parcels (32+28+42+22); c) 4.5 symbols",
            "&pound;131.40 (White: 48 &times; &pound;1.50 = &pound;72.00; Brown: 33 &times; &pound;1.80 = &pound;59.40)",
            "Key = 10 books: Y7 = 5, Y8 = 3.5, Y9 = 6 (or Key = 5: 10, 7, 12)",
        ],
    },
    # 29
    {
        "ws_num": 29,
        "title": "Line Graphs &amp; Trends",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Reading Line Graphs &amp; Rates of Change",
        "pills": [
            ("Read Values", "Move straight up from the time axis to the line, then across to the vertical axis.", "amber"),
            ("Steepest Slope", "The steepest line segment shows the <b>fastest increase or decrease</b>.", "sky"),
            ("Flat Lines", "A horizontal flat line means <b>zero change</b> during that period.", "emerald"),
        ],
        "drills": [
            ("1", "Points: 09:00 is <b>12&deg;C</b>, 11:00 is <b>18&deg;C</b>. Temperature rise?"),
            ("2", "Value at 10:00 is <b>14</b>, at 12:00 is <b>22</b>. Estimate value at 11:00?"),
            ("3", "Sales: Mon <b>40</b>, Tue <b>55</b>, Wed <b>70</b>, Thu <b>85</b>. Overall trend?"),
            ("4", "Using Q3, by how much do sales rise each day?"),
            ("5", "Tank water: 08:00 <b>500 L</b>, 10:00 <b>380 L</b>, 12:00 <b>260 L</b>. Litres used per hour?"),
            ("6", "Temperature falls from <b>21&deg;C</b> at 14:00 to <b>9&deg;C</b> at 20:00. Drop per hour?"),
            ("7", "Value rises from <b>25</b> to <b>45</b> between 10:00 and 11:00. Total rise?"),
            ("8", "Plant height: Wk 1 <b>8 cm</b>, Wk 2 <b>14 cm</b>, Wk 3 <b>17 cm</b>, Wk 4 <b>26 cm</b>. Steepest week?"),
            ("9", "Distance: 10 min <b>2 km</b>, 20 min <b>4 km</b>, 30 min <b>4 km</b>, 40 min <b>6 km</b>. 20&ndash;30 min?"),
            ("10", "Visitors at 13:00 = <b>120</b>, drops by <b>35%</b> by 16:00. Count at 16:00?"),
        ],
        "drill_ans": [
            "6&deg;C", "18", "Steady upward (increasing) trend", "15 per day", "60 L/hour",
            "2&deg;C/hour", "+20", "Week 3 to Week 4 (+9 cm)", "Stopped / rested (0 km)", "78 visitors",
        ],
        "exam_qs": [
            {
                "q": "The line graph shows the temperature (&deg;C) inside a greenhouse from <b>06:00 to 16:00</b>.<br>"
                     + _svg_line_graph("Greenhouse Temperature (06:00–16:00)", "Temp (°C)", [("06:00", 10), ("08:00", 13), ("10:00", 22), ("12:00", 26), ("14:00", 24), ("16:00", 18)], min_y=8, max_y=28, step_y=4, height_mm=31)
                     + "a) What was the temperature at 10:00? b) Between which two times did the temperature rise fastest? c) Difference between highest and lowest temperatures?",
                "marks": 4,
                "weight": 1.45,
            },
            {
                "q": "A caf&eacute; tracks hot chocolate sales over five months: Oct <b>65</b>, Nov <b>110</b>, Dec <b>165</b>, Jan <b>140</b>, Feb <b>95</b>. Describe the overall trend across the five months, and calculate the mean monthly sales.",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "A water tank holds <b>400 litres</b> at 09:00. Water is pumped out at a steady rate until <b>160 litres</b> remain at 13:00. How many litres per hour were pumped out, and at what time will the tank reach <b>40 litres</b>?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "a) 22&deg;C; b) 08:00 to 10:00 (+9&deg;C); c) 16&deg;C (26 &minus; 10)",
            "Rises to December peak (165) then falls; Mean = 115 (575 &divide; 5)",
            "60 litres/hour; reaches 40 litres at 15:00",
        ],
    },
    # 30
    {
        "ws_num": 30,
        "title": "Pie Chart Proportions",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Pie Chart Angles &amp; Fractions of 360&deg;",
        "pills": [
            ("Full Circle", "A complete pie chart always adds up to <b>360&deg;</b>.", "amber"),
            ("Key Angles", "<b>180&deg;</b> = 1/2 &bull; <b>90&deg;</b> = 1/4 &bull; <b>120&deg;</b> = 1/3 &bull; <b>60&deg;</b> = 1/6 &bull; <b>36&deg;</b> = 1/10.", "sky"),
            ("Calculate", "Count = <b>(Angle &divide; 360) &times; Total</b>, or find degrees per 1 person!", "emerald"),
        ],
        "drills": [
            ("1", "Sector angle <b>90&deg;</b> in a pie chart of <b>120</b> people. How many people?"),
            ("2", "Sector angle <b>180&deg;</b> in a pie chart of <b>240</b> items. How many items?"),
            ("3", "Sector angle <b>60&deg;</b> in a pie chart of <b>180</b> cars. How many cars?"),
            ("4", "Sector angle <b>120&deg;</b> in a pie chart of <b>90</b> students. How many students?"),
            ("5", "Sector angle <b>45&deg;</b> in a pie chart of <b>80</b> pets. How many pets?"),
            ("6", "Sector angle <b>36&deg;</b> in a pie chart of <b>150</b> meals. How many meals?"),
            ("7", "Three sectors of a pie chart are <b>135&deg;, 95&deg;,</b> and <b>70&deg;</b>. Fourth angle?"),
            ("8", "Total <b>60</b> people; <b>15</b> chose Bus. Pie chart angle for Bus?"),
            ("9", "Total <b>90</b> items; <b>30</b> are Red. Pie chart angle for Red?"),
            ("10", "A <b>90&deg;</b> sector represents <b>22</b> people. Total people in the survey?"),
        ],
        "drill_ans": [
            "30 people", "120 items", "30 cars", "30 students", "10 pets",
            "15 meals", "60&deg;", "90&deg;", "120&deg;", "88 people",
        ],
        "exam_qs": [
            {
                "q": "The pie chart shows the favourite sports of <b>120</b> college learners.<br>"
                     + V.pie_chart_svg([("Football", 150, "#0284c7"), ("Swimming", 90, "#16a34a"), ("Gym", 75, "#d97706"), ("Tennis", 45, "#7e22ce")], size_mm=31)
                     + "Calculate the exact number of learners for <b>each</b> of the four sports.",
                "marks": 4,
                "weight": 1.4,
            },
            {
                "q": "A bakery surveys <b>72</b> customers on their favourite pastry: Croissant (<b>24</b>), Danish (<b>18</b>), Pain au Chocolat (<b>18</b>), and Brioche (<b>12</b>). Calculate the angle in degrees for each slice of a pie chart.",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "In a pie chart of holiday choices, the <b>Beach</b> sector has an angle of <b>108&deg;</b> and represents <b>54</b> people. How many people took part in the survey altogether, and how many are in the <b>City Break</b> sector if its angle is <b>72&deg;</b>?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "Football: 50; Swimming: 30; Gym: 25; Tennis: 15",
            "Croissant: 120&deg;; Danish: 90&deg;; Pain au Chocolat: 90&deg;; Brioche: 60&deg;",
            "Total = 180 people; City Break = 36 people",
        ],
    },
    # 31
    {
        "ws_num": 31,
        "title": "Mean Average Drills",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Mean Average &amp; Reverse-Total Method",
        "pills": [
            ("Mean Formula", "<b>Mean = Sum of all values &divide; Count of values</b>.", "amber"),
            ("Reverse Mean", "<b>Total sum = Mean &times; Count</b> (use this to find a missing value!).", "sky"),
            ("Sense Check", "The mean must sit between the smallest and largest values in the set.", "emerald"),
        ],
        "drills": [
            ("1", "Find the mean of: <b>6, 8, 10, 12</b>"),
            ("2", "Find the mean of: <b>14, 19, 22, 17</b>"),
            ("3", "Find the mean of: <b>25, 30, 42, 35, 28</b>"),
            ("4", "Find the mean of: <b>120, 145, 135, 160</b>"),
            ("5", "Find the mean of: <b>4.5, 5.2, 6.1, 4.2</b>"),
            ("6", "Find the mean of: <b>&pound;12.40, &pound;15.60, &pound;14.00</b>"),
            ("7", "The mean of <b>4</b> numbers is <b>15</b>. What is their total sum?"),
            ("8", "Mean of <b>5</b> scores is <b>24</b>. Four scores are <b>20, 26, 22, 28</b>. Find the 5th."),
            ("9", "The mean mass of <b>6</b> parcels is <b>3.5 kg</b>. Total mass?"),
            ("10", "Mean of <b>3</b> numbers is <b>10</b>. A 4th number <b>14</b> is added. New mean?"),
        ],
        "drill_ans": [
            "9", "18", "32", "140", "5.0",
            "&pound;14.00", "60", "24", "21 kg", "11",
        ],
        "exam_qs": [
            {"q": "A delivery driver records daily miles driven over five weekdays: Mon <b>118</b>, Tue <b>142</b>, Wed <b>96</b>, Thu <b>154</b>, Fri <b>130</b>. Calculate the mean daily distance driven.", "marks": 3},
            {"q": "To earn a fitness badge, Priya needs a mean of <b>8,000 steps per day</b> over 5 days. On the first 4 days she walks <b>7,400</b>, <b>8,200</b>, <b>6,900</b>, and <b>8,500</b> steps. How many steps must she walk on Day 5?", "marks": 3},
            {"q": "Six workers in a small shop earn a mean weekly wage of <b>&pound;420</b>. One worker earning <b>&pound;360</b> leaves, and a new worker joins so the new mean becomes <b>&pound;440</b>. What is the new worker's weekly wage?", "marks": 3},
            {"q": "A caf&eacute; records daily tips across 4 shifts: <b>&pound;24.50, &pound;31.00, &pound;19.50, &pound;29.00</b>. Calculate the mean tip per shift.", "marks": 2},
        ],
        "exam_ans": [
            "128 miles (640 &divide; 5)",
            "9,000 steps (40,000 &minus; 31,000)",
            "&pound;480 (2,640 &minus; 2,160)",
            "&pound;26.00 (&pound;104.00 &divide; 4)",
        ],
    },
    # 32
    {
        "ws_num": 32,
        "title": "Range &amp; Consistency",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Range Formula &amp; Comparing Two Data Sets",
        "pills": [
            ("Range Formula", "<b>Range = Highest value &minus; Lowest value</b> (measures spread).", "amber"),
            ("Consistency", "A <b>smaller range</b> means values are <b>more consistent</b> (less spread out).", "emerald"),
            ("Full Comparison", "Compare <b>both</b> the <b>Mean</b> (average) and the <b>Range</b> (consistency)!", "sky"),
        ],
        "drills": [
            ("1", "Find the range of: <b>12, 18, 9, 25, 14</b>"),
            ("2", "Find the range of: <b>42, 68, 51, 39, 64</b>"),
            ("3", "Find the range of: <b>&pound;4.20, &pound;7.50, &pound;3.80, &pound;6.10</b>"),
            ("4", "Find the range of: <b>&minus;6&deg;C, 4&deg;C, &minus;2&deg;C, 9&deg;C</b>"),
            ("5", "Find the range of: <b>108, 124, 95, 131, 112</b>"),
            ("6", "Lowest value is <b>14</b> and range is <b>19</b>. Find the highest value."),
            ("7", "Highest value is <b>85</b> and range is <b>27</b>. Find the lowest value."),
            ("8", "Set A has range <b>12</b>; Set B has range <b>21</b>. Which is more consistent?"),
            ("9", "Find both the <b>mean</b> and <b>range</b> of: <b>10, 14, 16, 12, 18</b>"),
            ("10", "Find both the <b>mean</b> and <b>range</b> of: <b>3.2, 4.8, 3.6, 4.4</b>"),
        ],
        "drill_ans": [
            "16", "29", "&pound;3.70", "15&deg;C", "36",
            "33", "58", "Set A", "Mean = 14, Range = 8", "Mean = 4.0, Range = 1.6",
        ],
        "exam_qs": [
            {"q": "Two bus routes record arrival delays (in minutes) over 5 days:<br>Route A: <b>4, 6, 5, 8, 7</b> &emsp; Route B: <b>1, 14, 3, 12, 5</b>.<br>Calculate the <b>mean</b> and <b>range</b> for both routes. Which route is more consistent, and why?", "marks": 3},
            {"q": "A baker weighs five loaves of bread: <b>795 g, 812 g, 788 g, 804 g, 801 g</b>. Quality control requires a mean weight of at least <b>800 g</b> and a range no greater than <b>25 g</b>. Does this batch pass both checks?", "marks": 3},
            {"q": "Over one week in January, daily maximum temperatures were: <b>3&deg;C, &minus;2&deg;C, 5&deg;C, &minus;4&deg;C, 1&deg;C, 0&deg;C, 4&deg;C</b>. Calculate the range and the mean temperature for the week.", "marks": 3},
            {"q": "A darts player has scores across 4 games with a range of <b>28</b> and a lowest score of <b>45</b>. If her mean score across the 4 games was <b>58</b>, find her highest score and the total of all 4 games.", "marks": 2},
        ],
        "exam_ans": [
            "Route A: Mean = 6 min, Range = 4 min; Route B: Mean = 7 min, Range = 13 min. Route A is late by fewer minutes on average and more consistent (smaller range).",
            "Yes: Mean = 800 g (pass) and Range = 24 g &le; 25 g (pass)",
            "Range = 9&deg;C (5 &minus; (&minus;4)); Mean = 1&deg;C (7 &divide; 7)",
            "Highest score = 73; Total = 232",
        ],
    },
    # 33
    {
        "ws_num": 33,
        "title": "Probability Scale &amp; Dice",
        "tone": "amber",
        "badge": "DATA &amp; CHANCE",
        "strip_title": "Probability Scale (0 to 1) &amp; Single Events",
        "pills": [
            ("Scale 0 to 1", "<b>0</b> = Impossible &bull; <b>0.5 (1/2)</b> = Even chance &bull; <b>1</b> = Certain.", "amber"),
            ("Formula", "<b>P(event) = Favourable outcomes &divide; Total outcomes</b> (simplify!).", "sky"),
            ("Not Happening", "<b>P(not A) = 1 &minus; P(A)</b> (e.g. 1 &minus; 0.35 = 0.65).", "purple"),
        ],
        "drills": [
            ("1", "What word describes a probability of <b>0</b> on the probability scale?"),
            ("2", "What word describes a probability of <b>0.5</b> on the probability scale?"),
            ("3", "Probability of rolling a <b>4</b> on a fair 6-sided dice?"),
            ("4", "Probability of rolling an <b>even number</b> on a fair 6-sided dice?"),
            ("5", "Probability of rolling a number <b>greater than 4</b> on a 6-sided dice?"),
            ("6", "Bag has <b>3</b> red, <b>5</b> blue, <b>2</b> green counters. Find <b>P(red)</b>."),
            ("7", "Using Q6, find <b>P(not blue)</b> as a simplified fraction."),
            ("8", "Probability it rains tomorrow is <b>0.35</b>. Probability it does <b>not</b> rain?"),
            ("9", "Spinner has <b>8</b> equal sections (1&ndash;8). Find <b>P(multiple of 3)</b>."),
            ("10", "Probability a bus is on time is <b>85%</b>. Write <b>P(late)</b> as a decimal."),
        ],
        "drill_ans": [
            "Impossible", "Even chance", "1/6", "1/2", "1/3",
            "3/10", "1/2", "0.65", "1/4", "0.15",
        ],
        "exam_qs": [
            {
                "q": "A drinks box contains <b>12</b> tea bags, <b>8</b> coffee sachets, and <b>4</b> hot chocolate sachets. One item is picked at random.<br>"
                     + V.prob_scale_svg([(0.0, "C", "#7e22ce"), (0.167, "B", "#dc2626"), (0.5, "A", "#0284c7")], height_mm=24)
                     + "Find as simplified fractions: a) P(tea bag), b) P(hot chocolate), c) P(coffee or tea). State which letter (A, B, or C) marks P(tea), P(hot chocolate), and P(juice).",
                "marks": 3,
                "weight": 1.35,
            },
            {
                "q": "A fair 8-sided spinner is numbered <b>1, 2, 3, 4, 5, 6, 7, 8</b>. Find, as simplified fractions and percentages, the probability of landing on: a) an odd number, b) a number less than 3, c) a number greater than 8.",
                "marks": 3,
                "weight": 1.0,
            },
            {
                "q": "In a charity raffle, <b>250</b> tickets are sold. Maya buys <b>15</b> tickets and Sam buys <b>10</b> tickets. What is the probability (as a percentage) that Maya wins the first prize, and what is the probability that <b>neither</b> Maya nor Sam wins?",
                "marks": 3,
                "weight": 1.0,
            },
        ],
        "exam_ans": [
            "a) 1/2 (A); b) 1/6 (B); c) 5/6; P(juice) = 0 (C)",
            "a) 1/2 (50%); b) 1/4 (25%); c) 0 (0%)",
            "P(Maya) = 6% (15/250); P(neither) = 90% (225/250)",
        ],
    },
    # 34
    {
        "ws_num": 34,
        "title": "Line Symmetry, 2D Shapes &amp; Reading Scales",
        "tone": "emerald",
        "badge": "MEASURES &amp; SHAPES",
        "strip_title": "Mirror Lines, 2D Shapes &amp; Unnumbered Scale Ticks",
        "pills": [
            ("Line Symmetry", "A mirror line splits a shape into <b>2 matching halves</b> (Square = 4, Rectangle = 2).", "emerald"),
            ("2D Shapes", "Square/Rectangle have <b>90&deg; right angles</b>; Regular hexagon has <b>6 equal sides</b>.", "sky"),
            ("Scale Ticks", "<b>1 tick = Labelled Jump &divide; Number of equal spaces</b>.", "amber"),
        ],
        "drills": [
            ("1", "How many lines of symmetry does a <b>square</b> have?"),
            ("2", "How many lines of symmetry does a <b>non-square rectangle</b> have?"),
            ("3", "How many lines of symmetry does an <b>equilateral triangle</b> have?"),
            ("4", "How many equal sides does a <b>regular pentagon</b> have?"),
            ("5", "How many lines of symmetry does a <b>parallelogram</b> have?"),
            ("6", "Scale from <b>0 to 100 g</b> has <b>5 equal spaces</b>. Value of 1 tick?"),
            ("7", "Using Q6, what weight is <b>3 ticks</b> past 100 g?"),
            ("8", "Thermometer goes from <b>10&deg;C to 20&deg;C</b> in <b>5 spaces</b>. Value of 1 tick?"),
            ("9", "Using Q8, what temperature is <b>2 ticks below 20&deg;C</b>?"),
            ("10", "Jug goes from <b>0 ml to 500 ml</b> in <b>10 spaces</b>. Value of <b>7 ticks</b>?"),
        ],
        "drill_ans": [
            "4", "2", "3", "5", "0",
            "20 g", "160 g", "2&deg;C", "16&deg;C", "350 ml",
        ],
        "exam_qs": [
            {
                "q": "Look at the symmetrical rectangle and the unnumbered weighing scale diagram.<br>"
                     + _svg_symmetry_scale(height_mm=29)
                     + "a) How many lines of symmetry would a <b>square</b> patio tile have compared to this rectangle? &emsp; b) Read the exact weight shown by the red pointer on the scale (in grams).",
                "marks": 3,
                "weight": 1.35,
            },
            {"q": "A baker weighs flour on a dial with <b>4 equal spaces</b> between <b>1.0 kg</b> and <b>2.0 kg</b>. The needle stops <b>3 ticks past 1.0 kg</b>. Write the weight of the flour in <b>kilograms</b> and in <b>grams</b>.", "marks": 3},
            {"q": "A rectangular garden flowerbed measures <b>6 cm long by 4 cm wide</b> on a square grid where each 1 cm square equals <b>1 m</b>. Draw a sketch plan description: state its perimeter, its area, and how many lines of symmetry the flowerbed has.", "marks": 3},
            {"q": "A kitchen fridge dial goes from <b>0&deg;C to 10&deg;C</b> in <b>5 equal spaces</b>. What temperature is shown by <b>2 ticks past 0&deg;C</b>?", "marks": 2},
        ],
        "exam_ans": [
            "a) Square has 4 lines vs 2 for rectangle; b) 140 g",
            "1.75 kg (1,750 g)",
            "Perimeter = 20 m; Area = 24 m&sup2;; 2 lines of symmetry",
            "4&deg;C (2 &times; 2&deg;C)",
        ],
    },
]

_L1_CORE_REF = {
    1: "T1–2", 2: "T3", 3: "T4–5", 4: "T16", 5: "T13–14", 6: "T15", 7: "T6", 8: "T7",
    9: "T8", 10: "T15", 11: "T9", 12: "T20", 13: "T21–22", 14: "T18, T20–22",
    15: "T18–19", 16: "T23", 17: "T24", 18: "T27", 19: "T27", 20: "T25, T29",
    21: "T28", 22: "T29", 23: "T26", 24: "T10", 25: "T30", 26: "T31", 27: "T31",
    28: "T32", 29: "T37", 30: "T37", 31: "T33", 32: "T34", 33: "T36", 34: "T16, T25",
}


# ---------------------------------------------------------------------------
# Exported Answer Key for Reference Solutions Section
# ---------------------------------------------------------------------------
L1_DRILL_ANSWER_KEY: list[tuple[int, str, list[str], list[str]]] = [
    (spec["ws_num"], spec["title"], list(spec["drill_ans"]), list(spec["exam_ans"]))
    for spec in _WS_SPECS
]


# ---------------------------------------------------------------------------
# Exported Worksheet Builder
# ---------------------------------------------------------------------------
def build_l1_companion_worksheet_html(
    ws_idx: int,
    unit_num: int,
    title: str,
    context_note: str,
    qs: list,
) -> tuple[str, str]:
    """Return (page1_html, page2_html) body HTML for a Level 1 Companion worksheet.

    Page 1: Compact 1-row V.quick_reminder_strip + 10-question V.fluency_drill_grid
            (cols=2, box_h_mm=16.5, 5mm grid, NO Answer: line).
    Page 2: 3-4 multi-step Level 1 exam-style questions via K.practice_stack(..., answer_label=None).
    """
    if not (0 <= ws_idx < len(_WS_SPECS)):
        raise IndexError(f"ws_idx must be in 0..{len(_WS_SPECS)-1}, got {ws_idx}")

    spec = _WS_SPECS[ws_idx]
    disp_title = title.strip() if title and title.strip() else spec["title"]
    u_num = unit_num if unit_num else spec["ws_num"]
    lead_txt = context_note.strip() if context_note and context_note.strip() else None
    core_ref = _L1_CORE_REF.get(u_num, "")
    ref_tag = f" &bull; Core Guide {core_ref}" if core_ref else ""

    p1_html = (
        K.page_title(
            disp_title,
            kicker=f"Worksheet {u_num} of 34 &bull; Level 1 Workbook Practice{ref_tag}",
            badge=u_num,
            lead=lead_txt,
        )
        + V.quick_reminder_strip(
            spec["strip_title"],
            spec["pills"],
            badge=spec["badge"],
        )
        + V.fluency_drill_grid(
            "Part A: Quick Practice Drills",
            "10 Drills &bull; Show Working",
            spec["drills"],
            cols=2,
            box_h_mm=16.5,
            tone=spec["tone"],
        )
    )

    p2_html = (
        K.page_title(
            f"{disp_title} &bull; Exam&#8209;Style Practice",
            kicker=f"Worksheet {u_num} &bull; Part B: Multi-Step Level 1 Questions{ref_tag}",
            badge=u_num,
        )
        + K.practice_stack(
            spec["exam_qs"],
            start=1,
            grid=True,
            fill=True,
            answer_label=None,
        )
    )

    return p1_html, p2_html
