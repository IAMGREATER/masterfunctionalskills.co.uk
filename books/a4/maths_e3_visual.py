# -*- coding: utf-8 -*-
"""
books/a4/maths_e3_visual.py
=============================================================================
Website-style Visual Mathematics Learn & Worked Model pages for all 24 topics
of MasterFunctionalSkills_Maths_Entry_Level_3_Core_Guide.pdf.

Exports:
    build_e3_topic_pages(t_num, title, kicker, photo_rel, g_rule, w_rule)
        -> list[tuple[str, str]]
=============================================================================
"""

from __future__ import annotations

import a4_kit as K
import maths_l2_visual_components as V


# =============================================================================
# Readability & Layout Helpers (Entry Level 3: >= 10.5pt prose, short & clear)
# =============================================================================
def _p(text: str) -> str:
    """Ensure Entry 3 prose meets the >= 10.5pt readability floor."""
    return f'<span style="font-size:10.6pt;line-height:1.42;">{text}</span>'


def _para(text: str) -> str:
    return f'<p style="font-size:10.8pt;line-height:1.44;margin:0 0 2mm 0;">{text}</p>'


def _learn_page(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    caption: str,
    concept_html: str,
    bp_title: str,
    bp_badge: str,
    bp_body: str,
    g_rule: str,
    w_rule: str,
    bp_tone: str = "sky",
    tutor_note: str = "",
) -> tuple[str, str]:
    tip_block = (
        K.tutor_tip("Abdul", _p(tutor_note), kicker="TUTOR TIP")
        if tutor_note
        else ""
    )
    body = (
        K.page_title(title, kicker=kicker, badge=t_num)
        + V.concept_banner(photo_rel, caption, concept_html)
        + V.method_blueprint(bp_title, bp_badge, bp_body, tone=bp_tone)
        + K.tip_pair(g_rule, w_rule, golden_title="Golden Rule", watch_title="Watch Out!")
        + tip_block
    )
    return ("Learn &bull; Method", body)


def _model_page(
    t_num: int,
    title: str,
    model_html: str,
    trap_title: str,
    bad_title: str,
    bad_html: str,
    good_title: str,
    good_html: str,
    tutor_note: str,
    extra_html: str = "",
) -> tuple[str, str]:
    trap_card = V.method_blueprint(
        trap_title,
        "Spot the Mistake",
        V.trap_pair(bad_title, _p(bad_html), good_title, _p(good_html)),
        tone="amber",
    )
    tip_card = K.tutor_tip("Abdul", _p(tutor_note), kicker="EXAM CHECK")
    body = (
        K.page_title(f"{title}: Worked Example", kicker=f"Topic {t_num} &bull; Step-by-Step Guide", badge="W")
        + model_html
        + extra_html
        + trap_card
        + tip_card
    )
    return ("Worked Example", body)


def _table_e3(headers: list[str], rows: list[list], footer_row: list | None = None) -> str:
    """Wrapper around V.visual_table ensuring >= 10.5pt cell text."""
    def _fmt(cell):
        if isinstance(cell, tuple):
            return (_p(cell[0]), cell[1])
        return _p(str(cell))

    fmt_rows = [[_fmt(c) for c in r] for r in rows]
    fmt_foot = [_fmt(c) for c in footer_row] if footer_row else None
    return V.visual_table(headers, fmt_rows, footer_row=fmt_foot)


def _cheat_e3(cards: list[tuple[str, str, str]], cols: int = 3) -> str:
    return V.cheat_grid([(t, _p(b), tone) for t, b, tone in cards], cols=cols)


# =============================================================================
# Custom Entry Level 3 Real-World SVGs (T8, T13, T14, T15, T16, T17, T18, T21, T23, T24)
# =============================================================================
def _fraction_shapes_svg(height_mm: float = 34) -> str:
    """Clean visual bars/circles for 1/2, 1/4, 1/3, and 1/10."""
    el = []
    # 1/2 bar
    el.append('<text x="68" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#0369a1">1/2 (Half: &divide; 2)</text>')
    el.append('<rect x="18" y="26" width="50" height="28" fill="#0284c7" stroke="#0f172a" stroke-width="2"/>')
    el.append('<rect x="68" y="26" width="50" height="28" fill="#e0f2fe" stroke="#0f172a" stroke-width="2"/>')

    # 1/4 bar
    el.append('<text x="200" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#15803d">1/4 (Quarter: &divide; 4)</text>')
    for i in range(4):
        fill = "#16a34a" if i == 0 else "#dcfce7"
        el.append(f'<rect x="{140 + i*30}" y="26" width="30" height="28" fill="{fill}" stroke="#0f172a" stroke-width="2"/>')

    # 1/3 bar
    el.append('<text x="336" y="18" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#7e22ce">1/3 (Third: &divide; 3)</text>')
    for i in range(3):
        fill = "#9333ea" if i == 0 else "#f3e8ff"
        el.append(f'<rect x="{282 + i*36}" y="26" width="36" height="28" fill="{fill}" stroke="#0f172a" stroke-width="2"/>')

    # 1/10 bar
    el.append('<text x="200" y="76" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="800" fill="#b45309">1/10 (One Tenth: &divide; 10)</text>')
    for i in range(10):
        fill = "#d97706" if i == 0 else "#fef3c7"
        el.append(f'<rect x="{40 + i*32}" y="84" width="32" height="26" fill="{fill}" stroke="#0f172a" stroke-width="1.8"/>')

    svg = f'<svg viewBox="0 0 400 122" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg, "Shaded part shows 1 equal part out of the whole.")


def _ruler_svg(height_mm: float = 34) -> str:
    """Metric ruler from 0 cm to 6 cm showing mm ticks and a 4.5 cm bar."""
    el = [
        '<rect x="30" y="20" width="225" height="22" rx="4" fill="#fde68a" stroke="#b45309" stroke-width="2"/>',
        '<text x="142" y="35" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#78350f">Ribbon = 4.5 cm (45 mm)</text>',
        '<line x1="30" y1="45" x2="30" y2="58" stroke="#dc2626" stroke-width="2" stroke-dasharray="3,2"/>',
        '<line x1="255" y1="45" x2="255" y2="58" stroke="#dc2626" stroke-width="2" stroke-dasharray="3,2"/>',
        '<rect x="18" y="60" width="324" height="54" rx="4" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/>',
    ]
    for mm in range(61):
        x = 30 + mm * 5
        if mm % 10 == 0:
            h = 22
            sw = "2.2"
            col = "#0f172a"
            cm = mm // 10
            el.append(f'<text x="{x}" y="98" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#0f172a">{cm}</text>')
        elif mm % 5 == 0:
            h = 15
            sw = "1.6"
            col = "#0284c7"
        else:
            h = 9
            sw = "1.1"
            col = "#64748b"
        el.append(f'<line x1="{x}" y1="60" x2="{x}" y2="{60+h}" stroke="{col}" stroke-width="{sw}"/>')
    el.append('<text x="330" y="98" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0369a1">cm</text>')
    el.append('<text x="30" y="130" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#dc2626">Always start at 0!</text>')
    svg = f'<svg viewBox="0 0 360 138" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _scale_dial_svg(reading_g: int = 350, height_mm: float = 36) -> str:
    """Circular kitchen weighing scale 0 to 1,000 g (1 kg) in 50 g steps."""
    import math
    cx, cy, r = 110.0, 96.0, 74.0
    el = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f8fafc" stroke="#0284c7" stroke-width="3.2"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r-8}" fill="none" stroke="#e2e8f0" stroke-width="1"/>',
    ]
    for g in range(0, 1000, 50):
        ang = math.radians((g / 1000.0) * 360.0 - 90.0)
        is_major = (g % 100 == 0)
        r1 = r - (12 if is_major else 6)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        x2, y2 = cx + (r - 2) * math.cos(ang), cy + (r - 2) * math.sin(ang)
        el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{"#0f172a" if is_major else "#64748b"}" stroke-width="{"2.2" if is_major else "1.2"}"/>')
        if g % 200 == 0:
            tx, ty = cx + (r - 24) * math.cos(ang), cy + (r - 24) * math.sin(ang) + 4
            lbl = "0 / 1 kg" if g == 0 else f"{g}"
            fs = "9.5" if g == 0 else "10.5"
            el.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="{fs}" font-weight="800" fill="#0f172a">{lbl}</text>')
    p_ang = math.radians((reading_g / 1000.0) * 360.0 - 90.0)
    px, py = cx + 52 * math.cos(p_ang), cy + 52 * math.sin(p_ang)
    el.append(f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#dc2626" stroke-width="4" stroke-linecap="round"/>')
    el.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#0f172a"/>')
    el.append('<rect x="200" y="62" width="136" height="62" rx="8" fill="#ecfdf5" stroke="#16a34a" stroke-width="2"/>')
    el.append('<text x="268" y="86" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#15803d">Each small tick = 50 g</text>')
    el.append(f'<text x="268" y="108" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13.5" font-weight="900" fill="#0f172a">Reading: {reading_g} g</text>')
    svg = f'<svg viewBox="0 0 350 186" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _jug_svg(fill_ml: int = 750, height_mm: float = 38) -> str:
    """Measuring jug up to 1,000 ml (1 litre) with clear 100 ml ticks."""
    el = [
        '<path d="M 85 24 L 85 156 Q 85 166 95 166 L 195 166 Q 205 166 205 156 L 205 24" fill="#f8fafc" stroke="#0f172a" stroke-width="2.6"/>',
        '<path d="M 205 46 Q 232 46 232 84 Q 232 122 205 122" fill="none" stroke="#0f172a" stroke-width="4"/>',
    ]
    # Liquid height: 0 ml at y=162, 1000 ml at y=36 (span = 126)
    top_y = 162 - (fill_ml / 1000.0) * 126
    el.append(f'<rect x="87" y="{top_y:.1f}" width="116" height="{164 - top_y:.1f}" fill="#bae6fd" opacity="0.85"/>')
    el.append(f'<line x1="87" y1="{top_y:.1f}" x2="203" y2="{top_y:.1f}" stroke="#0284c7" stroke-width="3"/>')
    for ml in range(100, 1001, 100):
        y = 162 - (ml / 1000.0) * 126
        is_maj = (ml % 250 == 0 or ml == 500 or ml == 1000)
        el.append(f'<line x1="86" y1="{y:.1f}" x2="{112 if ml%500==0 else 102}" y2="{y:.1f}" stroke="#0f172a" stroke-width="{"2.2" if is_maj else "1.4"}"/>')
        if ml in (200, 500, 800, 1000):
            lbl = "1 litre (1,000 ml)" if ml == 1000 else f"{ml} ml"
            el.append(f'<text x="118" y="{y+3.5:.1f}" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">{lbl}</text>')
    el.append(f'<rect x="246" y="{top_y-14:.1f}" width="98" height="28" rx="6" fill="#0284c7"/>')
    el.append(f'<text x="295" y="{top_y+4:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12" font-weight="900" fill="#ffffff">{fill_ml} ml</text>')
    el.append(f'<line x1="205" y1="{top_y:.1f}" x2="246" y2="{top_y:.1f}" stroke="#0284c7" stroke-width="2" stroke-dasharray="4,3"/>')
    svg = f'<svg viewBox="0 0 356 176" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _thermometer_svg(curr_c: int = 21, target_c: int = 18, height_mm: float = 34) -> str:
    """Horizontal Celsius thermometer 0 C to 25 C."""
    x0, scale = 55.0, 16.0  # 0..25 -> 400 px wide
    tx_curr = x0 + curr_c * scale
    tx_targ = x0 + target_c * scale
    el = [
        '<rect x="34" y="48" width="430" height="28" rx="14" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>',
        '<circle cx="42" cy="62" r="18" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>',
        f'<rect x="44" y="54" width="{tx_curr - 44:.1f}" height="16" rx="4" fill="#dc2626"/>',
        f'<line x1="{tx_targ:.1f}" y1="22" x2="{tx_targ:.1f}" y2="82" stroke="#15803d" stroke-width="2.4" stroke-dasharray="4,3"/>',
        f'<rect x="{tx_targ-52:.1f}" y="3" width="104" height="19" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>',
        f'<text x="{tx_targ:.1f}" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#15803d">Target: {target_c}&deg;C</text>',
        f'<line x1="{tx_curr:.1f}" y1="22" x2="{tx_curr:.1f}" y2="82" stroke="#b91c1c" stroke-width="2.4"/>',
        f'<rect x="{tx_curr-48:.1f}" y="25" width="96" height="19" rx="4" fill="#fee2e2" stroke="#dc2626" stroke-width="1.5"/>',
        f'<text x="{tx_curr:.1f}" y="38" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#b91c1c">Now: {curr_c}&deg;C</text>',
    ]
    for deg in range(0, 26):
        x = x0 + deg * scale
        is_maj = (deg % 5 == 0)
        el.append(f'<line x1="{x:.1f}" y1="80" x2="{x:.1f}" y2="{94 if is_maj else 88}" stroke="#334155" stroke-width="{"2" if is_maj else "1.1"}"/>')
        if is_maj:
            el.append(f'<text x="{x:.1f}" y="110" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="800" fill="#0f172a">{deg}&deg;C</text>')
    svg = f'<svg viewBox="0 0 480 122" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _rect_perimeter_svg(w_lbl: str = "80 cm", h_lbl: str = "50 cm", height_mm: float = 34) -> str:
    """Rectangle with all 4 outer sides labelled clearly for perimeter."""
    svg = (
        f'<svg viewBox="0 0 320 155" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<rect x="65" y="32" width="190" height="90" rx="4" fill="#e0f2fe" stroke="#0284c7" stroke-width="3.5"/>'
        f'<text x="160" y="82" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="800" fill="#0369a1">Add all 4 outside sides</text>'
        f'<text x="160" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="900" fill="#0f172a">{w_lbl}</text>'
        f'<text x="160" y="142" text-anchor="middle" font-family="Lexend,sans-serif" font-size="12.5" font-weight="900" fill="#0f172a">{w_lbl}</text>'
        f'<text x="54" y="82" text-anchor="end" font-family="Lexend,sans-serif" font-size="12.5" font-weight="900" fill="#dc2626">{h_lbl}</text>'
        f'<text x="266" y="82" text-anchor="start" font-family="Lexend,sans-serif" font-size="12.5" font-weight="900" fill="#dc2626">{h_lbl}</text>'
        f'</svg>'
    )
    return V.svg_wrap(svg)


def _shapes_gallery_svg(height_mm: float = 36) -> str:
    """2D flat shapes vs 3D solid shapes visual guide."""
    el = [
        '<text x="125" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#0369a1">2D Flat Shapes</text>',
        '<line x1="250" y1="8" x2="250" y2="145" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="4,3"/>',
        '<text x="375" y="16" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#15803d">3D Solid Shapes</text>',
        # 2D: Triangle, Square, Rectangle, Circle
        '<polygon points="40,68 18,108 62,108" fill="#bae6fd" stroke="#0284c7" stroke-width="2.4"/>',
        '<text x="40" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Triangle</text>',
        '<rect x="78" y="72" width="36" height="36" fill="#fef3c7" stroke="#d97706" stroke-width="2.4"/>',
        '<text x="96" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Square</text>',
        '<rect x="130" y="76" width="52" height="32" fill="#dcfce7" stroke="#16a34a" stroke-width="2.4"/>',
        '<text x="156" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Rectangle</text>',
        '<circle cx="216" cy="90" r="20" fill="#f3e8ff" stroke="#9333ea" stroke-width="2.4"/>',
        '<text x="216" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Circle</text>',
        # 3D: Cube, Cuboid, Cylinder, Sphere
        '<polygon points="274,72 304,72 304,102 274,102" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>',
        '<polygon points="274,72 288,58 318,58 304,72" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>',
        '<polygon points="304,72 318,58 318,88 304,102" fill="#7dd3fc" stroke="#0284c7" stroke-width="2"/>',
        '<text x="294" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Cube</text>',

        '<polygon points="332,76 372,76 372,102 332,102" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>',
        '<polygon points="332,76 346,62 386,62 372,76" fill="#bbf7d0" stroke="#16a34a" stroke-width="2"/>',
        '<polygon points="372,76 386,62 386,88 372,102" fill="#86efac" stroke="#16a34a" stroke-width="2"/>',
        '<text x="358" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Cuboid</text>',

        '<path d="M 402 64 L 402 100 A 18 7 0 0 0 438 100 L 438 64" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>',
        '<ellipse cx="420" cy="64" rx="18" ry="7" fill="#fde68a" stroke="#d97706" stroke-width="2"/>',
        '<text x="420" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Cylinder</text>',

        '<circle cx="472" cy="84" r="20" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>',
        '<ellipse cx="472" cy="84" rx="20" ry="6" fill="none" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="3,2"/>',
        '<text x="472" y="126" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0f172a">Sphere</text>',
    ]
    svg = f'<svg viewBox="0 0 506 140" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _tally_svg(height_mm: float = 26) -> str:
    """Visual showing how a tally gate of 5 is drawn and counted."""
    el = []
    # Bundle 1, 2, 3 + 2 singles = 17
    for b in range(3):
        bx = 28 + b * 74
        for i in range(4):
            x = bx + i * 11
            el.append(f'<line x1="{x}" y1="22" x2="{x}" y2="54" stroke="#0f172a" stroke-width="3.2" stroke-linecap="round"/>')
        el.append(f'<line x1="{bx-6}" y1="50" x2="{bx+40}" y2="26" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>')
        el.append(f'<text x="{bx+17}" y="74" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#0369a1">5</text>')
    # 2 singles
    el.append('<line x1="256" y1="22" x2="256" y2="54" stroke="#0f172a" stroke-width="3.2" stroke-linecap="round"/>')
    el.append('<line x1="268" y1="22" x2="268" y2="54" stroke="#0f172a" stroke-width="3.2" stroke-linecap="round"/>')
    el.append('<text x="262" y="74" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11.5" font-weight="900" fill="#15803d">+ 2 = 17</text>')
    svg = f'<svg viewBox="0 0 320 86" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


def _venn_svg(height_mm: float = 34) -> str:
    """Two-circle Venn diagram showing Overlap (Both) and Outside (Neither)."""
    svg = (
        f'<svg viewBox="0 0 340 154" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'<rect x="12" y="8" width="316" height="138" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>'
        f'<circle cx="128" cy="78" r="52" fill="#bae6fd" fill-opacity="0.55" stroke="#0284c7" stroke-width="2.6"/>'
        f'<circle cx="204" cy="78" r="52" fill="#bbf7d0" fill-opacity="0.55" stroke="#16a34a" stroke-width="2.6"/>'
        f'<text x="102" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0369a1">Tea Only</text>'
        f'<text x="232" y="22" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#15803d">Coffee Only</text>'
        f'<text x="102" y="82" text-anchor="middle" font-family="Lexend,sans-serif" font-size="14" font-weight="900" fill="#0f172a">9</text>'
        f'<text x="166" y="76" text-anchor="middle" font-family="Lexend,sans-serif" font-size="13" font-weight="900" fill="#7e22ce">4</text>'
        f'<text x="166" y="92" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#7e22ce">Both</text>'
        f'<text x="228" y="82" text-anchor="middle" font-family="Lexend,sans-serif" font-size="14" font-weight="900" fill="#0f172a">11</text>'
        f'<text x="288" y="134" text-anchor="end" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#b91c1c">Neither: 3</text>'
        f'</svg>'
    )
    return V.svg_wrap(svg)


def _checking_estimating_svg(height_mm: float = 30) -> str:
    """Entry Level 3 inverse checking & rounding-to-estimate visual strip."""
    el = [
        '<rect x="14" y="10" width="256" height="76" rx="8" fill="#eff6ff" stroke="#0284c7" stroke-width="2"/>',
        '<text x="142" y="28" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#0369a1">Inverse Check (Reverse)</text>',
        '<text x="142" y="48" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">348 + 195 = 543</text>',
        '<text x="142" y="68" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#15803d">Check: 543 &minus; 195 = 348 &#10004;</text>',
        '<rect x="290" y="10" width="256" height="76" rx="8" fill="#ecfdf5" stroke="#16a34a" stroke-width="2"/>',
        '<text x="418" y="28" text-anchor="middle" font-family="Lexend,sans-serif" font-size="11" font-weight="900" fill="#15803d">Estimate First (Round)</text>',
        '<text x="418" y="48" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10.5" font-weight="800" fill="#0f172a">298 + 412 &asymp; 300 + 400</text>',
        '<text x="418" y="68" text-anchor="middle" font-family="Lexend,sans-serif" font-size="10" font-weight="800" fill="#0369a1">Sensible answer &asymp; 700</text>',
    ]
    svg = f'<svg viewBox="0 0 560 96" style="width:100%;height:{height_mm}mm;display:block;" xmlns="http://www.w3.org/2000/svg">{"".join(el)}</svg>'
    return V.svg_wrap(svg)


# =============================================================================
# Topics 1 to 24 Builders (Entry Level 3 Maths)
# =============================================================================

def _topic_1(title, kicker, photo_rel, g_rule, w_rule):
    pv_tbl = _table_e3(
        ["Hundreds (H)", "Tens (T)", "Units (U)", "Number", "In Words"],
        [
            [("4", "hl-sky"), ("6", "hl-purple"), ("8", "hl-emerald"), "<b>468</b>", "four hundred and sixty-eight"],
            [("6", "hl-sky"), ("0", "hl-amber"), ("2", "hl-emerald"), "<b>602</b>", "six hundred and two"],
        ],
    )
    pv_flow = V.flow_boxes([
        ("Hundreds", "500 (5 hundreds)", "sky"),
        ("Tens", "20 (2 tens)", "purple"),
        ("Units", "4 (4 units)", "emerald"),
        ("Write Digits", "524", "navy"),
    ])
    p1 = _learn_page(
        1, title, kicker, photo_rel,
        "Topic 1 Everyday Context: Counting Stock up to 1,000",
        _para("Whole numbers up to <b>1,000</b> use three place-value columns: <b>Hundreds (H)</b>, <b>Tens (T)</b>, and <b>Units (U)</b>.")
        + _para("Each column holds one digit from 0 to 9. If a column is empty, write a <b>0</b> to hold its place."),
        "Place-Value Grid: Hundreds, Tens &amp; Units", "H &bull; T &bull; U",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{pv_tbl}{pv_flow}</div>',
        g_rule, w_rule,
        tutor_note="Say the number out loud first. 'Six hundred and two' has no tens, so write <b>0</b> in the Tens box: <b>602</b>.",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Writing Words in Figures &amp; Breaking Down Digits",
        question_html=_p("Write <b>five hundred and twenty-four</b> in digits. Then state the value of each digit in <b>468</b>."),
        visual_html=_table_e3(
            ["Question", "H", "T", "U", "Final Digits"],
            [
                ["five hundred and twenty-four", ("5", "hl-sky"), ("2", "hl-purple"), ("4", "hl-emerald"), ("524", "hl-sky")],
                ["468 digit values", ("400", "hl-sky"), ("60", "hl-purple"), ("8", "hl-emerald"), ("468", "hl-emerald")],
            ],
        ),
        steps=[
            _p("Put <b>5</b> in Hundreds, <b>2</b> in Tens, and <b>4</b> in Units &rarr; <b>524</b>."),
            _p("In <b>468</b>, the 4 means <b>400</b>, the 6 means <b>60</b>, and the 8 means <b>8</b>."),
        ],
        answer_str="524 &nbsp;|&nbsp; 400 + 60 + 8",
        check_str="3 columns = 3 digits",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        1, title, m1,
        "Spot the Mistake: Zero Placeholders",
        "Writing 50024 or Dropping Zeros",
        "Writing <b>50024</b> for five hundred and twenty-four, or writing <b>62</b> for six hundred and two.",
        "One Digit Per Column",
        "Put one digit in each H, T, U column. Use <b>0</b> if there are no tens or units (<b>602</b>).",
        "Count your digits at the end. Any number from 100 to 999 must have exactly 3 digits.",
    )
    return [p1, p2]


def _topic_2(title, kicker, photo_rel, g_rule, w_rule):
    sym_cards = _cheat_e3([
        ("&gt; Greater Than", "<b>520 &gt; 480</b><br>Wide mouth opens to the bigger number.", "sky"),
        ("&lt; Less Than", "<b>310 &lt; 390</b><br>Pointy tip points to the smaller number.", "purple"),
        ("= Equal To", "<b>250 = 250</b><br>Both sides have the exact same value.", "emerald"),
    ], cols=3)
    nl = V.number_line_svg(
        400, 520, [400, 420, 440, 460, 480, 500, 520],
        [(419, "419 g", "#0284c7"), (475, "475 g", "#7e22ce"), (482, "482 g", "#d97706"), (503, "503 g", "#15803d")],
        [], title="Ordering Parcel Weights Lightest to Heaviest", height_mm=30,
    )
    p1 = _learn_page(
        2, title, kicker, photo_rel,
        "Topic 2 Everyday Context: Comparing Prices &amp; Weights",
        _para("To compare numbers up to 1,000, check the <b>Hundreds</b> digit first. If Hundreds match, check <b>Tens</b>, then <b>Units</b>.")
        + _para("The wide open end of <b>&gt;</b> or <b>&lt;</b> always faces the larger number."),
        "Comparison Symbols &amp; Number Line", "&lt; &nbsp; = &nbsp; &gt;",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{sym_cards}{nl}</div>',
        g_rule, w_rule,
        tutor_note="Think of the symbol as a hungry crocodile: it always opens wide to eat the bigger number!",
    )
    tbl = _table_e3(
        ["Parcel", "H", "T", "U", "Position"],
        [
            ["419 g", ("4", "hl-sky"), ("1", "hl-emerald"), "9", ("1st (Lightest)", "hl-emerald")],
            ["475 g", ("4", "hl-sky"), ("7", "hl-purple"), "5", "2nd"],
            ["482 g", ("4", "hl-sky"), ("8", "hl-amber"), "2", "3rd"],
            ["503 g", ("5", "hl-amber"), "0", "3", ("4th (Heaviest)", "hl-amber")],
        ],
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Ordering Parcel Weights Lightest to Heaviest",
        question_html=_p("Put these parcel weights in order from lightest to heaviest: <b>482 g, 419 g, 503 g, 475 g</b>."),
        visual_html=tbl,
        steps=[
            _p("Look at Hundreds: <b>503 g</b> starts with 5 hundreds, so it is the heaviest."),
            _p("The other three all have 4 hundreds, so compare Tens: <b>1 &lt; 7 &lt; 8</b>."),
            _p("Write from lightest to heaviest: <b>419 g, 475 g, 482 g, 503 g</b>."),
        ],
        answer_str="419 g, 475 g, 482 g, 503 g",
        check_str="419 < 475 < 482 < 503",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        2, title, m1,
        "Spot the Mistake: Order Direction &amp; Symbols",
        "Mixing Up Lightest &amp; Heaviest",
        "Writing largest first when asked for lightest to heaviest, or thinking <b>419 &gt; 475</b>.",
        "Underline the Order Word",
        "Underline <b>lightest</b> or <b>smallest</b> before you start, and tick off each number as you use it.",
        "Always count how many numbers were in the list so you do not miss one out.",
    )
    return [p1, p2]


def _topic_3(title, kicker, photo_rel, g_rule, w_rule):
    flow = V.flow_boxes([
        ("Step 1: Units", "Add right column first", "sky"),
        ("Step 2: Carry 10", "Write carry below Tens", "amber"),
        ("Step 3: Tens &amp; H", "Remember the carried 1!", "emerald"),
    ])
    demo_board = V.col_board(
        headers=["H", "T", "U"],
        rows=[{"op": "", "cells": ["1", "4", "7"]}, {"op": "+", "cells": ["2", "3", "6"]}],
        answer_row={"op": "", "cells": ["3", "8", "3"]},
        carries=["", "1", ""],
        note="7 + 6 = 13 -> write 3, carry 1 to Tens",
    )
    p1 = _learn_page(
        3, title, kicker, photo_rel,
        "Topic 3 Everyday Context: Adding Shop Sales &amp; Totals",
        _para("Column addition lines numbers up vertically by <b>Units</b>, <b>Tens</b>, and <b>Hundreds</b>.")
        + _para("Always add from <b>right to left</b>. If a column adds up to 10 or more, carry the 1 into the next column on the left."),
        "3-Step Column Addition Blueprint", "Carry the 1",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{flow}{demo_board}</div>',
        g_rule, w_rule,
    )
    board = V.col_board(
        headers=["H", "T", "U"],
        rows=[{"op": "", "cells": ["2", "4", "8"]}, {"op": "+", "cells": ["3", "7", "5"]}],
        answer_row={"op": "", "cells": ["6", "2", "3"]},
        carries=["1", "1", ""],
        note="Red digits = carried 1s from right column",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Adding Two 3-Digit Shop Totals",
        question_html=_p("A shop sells <b>248</b> items on Friday and <b>375</b> items on Saturday. Find the total items sold."),
        visual_html=board,
        steps=[
            _p("<b>Units:</b> 8 + 5 = 13. Write <b>3</b> in Units and carry <b>1</b> to Tens."),
            _p("<b>Tens:</b> 4 + 7 + 1 = 12. Write <b>2</b> in Tens and carry <b>1</b> to Hundreds."),
            _p("<b>Hundreds:</b> 2 + 3 + 1 = <b>6</b>. Total = <b>623 items</b>."),
        ],
        answer_str="623 items",
        check_str="250 + 375 = 625 (close!)",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        3, title, m1,
        "Spot the Mistake: Two Digits in One Column",
        "Writing 13 Inside Units",
        "Writing <b>51213</b> by squeezing 13 and 12 straight into single columns.",
        "One Digit Down, Carry the 1",
        "Only the last digit stays in the column. Carry the tens digit left and add it next.",
        "Estimate by rounding first: 250 + 380 = 630, so 623 is a very sensible answer.",
    )
    return [p1, p2]


def _topic_4(title, kicker, photo_rel, g_rule, w_rule):
    flow = V.flow_boxes([
        ("Top &ge; Bottom", "Subtract straight away", "sky"),
        ("Top &lt; Bottom", "Borrow 10 from left", "amber"),
        ("Always Check", "Add answer + bottom", "emerald"),
    ])
    demo = V.col_board(
        headers=["H", "T", "U"],
        borrows=["3", "14", "10"],
        rows=[
            {"op": "", "cells": [{"val": "4", "slashed": True}, {"val": "5", "slashed": True}, "0"]},
            {"op": "&minus;", "cells": ["1", "8", "5"]},
        ],
        answer_row={"op": "", "cells": ["2", "6", "5"]},
        note="Cross out reduced digits clearly in red",
    )
    p1 = _learn_page(
        4, title, kicker, photo_rel,
        "Topic 4 Everyday Context: Checking Remaining Stock",
        _para("Column subtraction always takes the <b>bottom number away from the top number</b>, starting at Units.")
        + _para("If the top digit is smaller than the bottom digit, borrow 1 from the column on its left to add 10."),
        "Borrowing &amp; Checking Blueprint", "Top Minus Bottom",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{flow}{demo}</div>',
        g_rule, w_rule,
    )
    board = V.col_board(
        headers=["H", "T", "U"],
        borrows=["5", "13", "12"],
        rows=[
            {"op": "", "cells": [{"val": "6", "slashed": True}, {"val": "4", "slashed": True}, "2"]},
            {"op": "&minus;", "cells": ["2", "7", "8"]},
        ],
        answer_row={"op": "", "cells": ["3", "6", "4"]},
        note="Borrow 1 ten -> 12 - 8; borrow 1 hundred -> 13 - 7",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Subtracting Dispatched Warehouse Boxes",
        question_html=_p("A warehouse has <b>642</b> boxes in stock. <b>278</b> boxes are sent out. How many boxes remain?"),
        visual_html=board,
        steps=[
            _p("<b>Units:</b> 2 &minus; 8 cannot be done. Borrow 1 from 4 (leaving 3), making 12 &minus; 8 = <b>4</b>."),
            _p("<b>Tens:</b> 3 &minus; 7 cannot be done. Borrow 1 from 6 (leaving 5), making 13 &minus; 7 = <b>6</b>."),
            _p("<b>Hundreds:</b> 5 &minus; 2 = <b>3</b>. Remaining = <b>364 boxes</b>."),
        ],
        answer_str="364 boxes",
        check_str="364 + 278 = 642",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        4, title, m1,
        "Spot the Mistake: Flipping Digits",
        "Swapping 2 &minus; 8 into 8 &minus; 2",
        "Doing <b>8 &minus; 2 = 6</b> because 2 is smaller than 8. That gives the wrong answer!",
        "Always Borrow, Never Flip",
        "Cross out the left neighbour, reduce it by 1, and add 10 to your top digit before subtracting.",
        "Always check subtraction by adding your answer back onto the number you took away: 364 + 278 = 642.",
    )
    return [p1, p2]


def _topic_5(title, kicker, photo_rel, g_rule, w_rule):
    tbl_cards = _cheat_e3([
        ("&times;2 Table", "Double the number.<br>Always ends in 0, 2, 4, 6, or 8.", "sky"),
        ("&times;5 Table", "Count in fives.<br>Always ends in <b>0 or 5</b>.", "emerald"),
        ("&times;10 Table", "Put a <b>0</b> on the end.<br>Digits shift one place left.", "purple"),
    ], cols=3)
    nl = V.number_line_svg(
        0, 40, [0, 5, 10, 15, 20, 25, 30, 35, 40],
        [(40, "8 x 5 = 40", "#15803d")],
        [(0, 10, "+5 +5", "#0284c7"), (10, 20, "+5 +5", "#0284c7"), (20, 30, "+5 +5", "#7e22ce"), (30, 40, "+5 +5", "#15803d")],
        title="Skip Counting in 5s: 8 Packs of 5 Masks", height_mm=30,
    )
    p1 = _learn_page(
        5, title, kicker, photo_rel,
        "Topic 5 Everyday Context: Counting Equal Packs",
        _para("Multiplication is <b>quick repeated addition</b>. Knowing your 2, 3, 4, 5, and 10 times tables helps you count packs fast.")
        + _para("Numbers can be multiplied in either order: <b>8 &times; 5</b> gives the same answer as <b>5 &times; 8</b>."),
        "Core Times Table Patterns (2, 3, 4, 5 &amp; 10)", "Equal Groups",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{tbl_cards}{nl}</div>',
        g_rule, w_rule,
    )
    bm = V.bar_model(
        [("5", "sky"), ("5", "sky"), ("5", "sky"), ("5", "sky"), ("5", "emerald"), ("5", "emerald"), ("5", "emerald"), ("5", "emerald")],
        total_label="8 equal packs &times; 5 masks = 40 masks",
        legend="5, 10, 15, 20, 25, 30, 35, 40",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Counting Masks in Equal Boxes",
        question_html=_p("A Community Clinic orders <b>8 packs</b> of face masks. Each pack holds <b>5 masks</b>. How many masks is that altogether?"),
        visual_html=bm,
        steps=[
            _p("Spot the equal groups: <b>8 packs &times; 5 masks</b>."),
            _p("Count up in 5s eight times: 5, 10, 15, 20, 25, 30, 35, <b>40</b>."),
        ],
        answer_str="40 masks",
        check_str="5 + 5 + 5 + 5 + 5 + 5 + 5 + 5 = 40",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        5, title, m1,
        "Spot the Mistake: Adding Instead of Multiplying",
        "Doing 8 + 5 = 13",
        "Adding the number of packs to the pack size instead of multiplying equal groups.",
        "Use 'Groups Of' Check",
        "8 packs of 5 means <b>8 &times; 5 = 40</b>. Check it is bigger than 8 + 5.",
        "For the 4 times table, just double the number and double it again (e.g. 6 &times; 2 = 12, 12 &times; 2 = 24).",
    )
    return [p1, p2]


def _topic_6(title, kicker, photo_rel, g_rule, w_rule):
    part_flow = V.flow_boxes([
        ("Split 24", "20 + 4", "sky"),
        ("Multiply Tens", "20 &times; 3 = 60", "purple"),
        ("Multiply Units", "4 &times; 3 = 12", "amber"),
        ("Add Together", "60 + 12 = 72", "emerald"),
    ])
    col_m = V.col_board(
        headers=["T", "U"],
        rows=[{"op": "", "cells": ["2", "4"]}, {"op": "&times;", "cells": ["", "3"]}],
        answer_row={"op": "", "cells": ["7", "2"]},
        carries=["1", ""],
        note="4 x 3 = 12 (carry 1); then 2 x 3 + 1 = 7",
    )
    p1 = _learn_page(
        6, title, kicker, photo_rel,
        "Topic 6 Everyday Context: Multiplying Batch Orders",
        _para("You can multiply a 2-digit number by a 1-digit number in two clear ways: <b>Partitioning</b> (splitting Tens and Units) or the <b>Column Method</b>.")
        + _para("With the column method, always multiply the <b>Units</b> first, then the <b>Tens</b>, and add any carried digit."),
        "Partitioning vs Column Multiplication", "2-Digit &times; 1-Digit",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{part_flow}{col_m}</div>',
        g_rule, w_rule,
    )
    board = V.col_board(
        headers=["H", "T", "U"],
        rows=[{"op": "", "cells": ["", "3", "5"]}, {"op": "&times;", "cells": ["", "", "4"]}],
        answer_row={"op": "", "cells": ["1", "4", "0"]},
        carries=["", "2", ""],
        note="5 x 4 = 20 (write 0, carry 2); 3 x 4 + 2 = 14",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Multiplying Juice Cartons in Crates",
        question_html=_p("A delivery has <b>4 crates</b>. Each crate holds <b>35 cartons</b> of juice. How many cartons are delivered?"),
        visual_html=board,
        steps=[
            _p("<b>Units:</b> 5 &times; 4 = 20. Write <b>0</b> in Units and carry <b>2</b> to Tens."),
            _p("<b>Tens:</b> 3 &times; 4 = 12, then add the carried 2: 12 + 2 = <b>14</b>."),
            _p("Write 14 across Hundreds and Tens &rarr; <b>140 cartons</b>."),
        ],
        answer_str="140 cartons",
        check_str="(30 x 4) + (5 x 4) = 120 + 20 = 140",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        6, title, m1,
        "Spot the Mistake: Multiplying Before Carrying",
        "Adding Carry Before Multiplying",
        "Doing <b>(3 + 2) &times; 4 = 20</b> instead of multiplying 3 &times; 4 first and adding 2 at the end.",
        "Multiply First, Add Carry Last",
        "Always multiply the column digit first (<b>3 &times; 4 = 12</b>), then add the carried digit (<b>12 + 2 = 14</b>).",
        "Partitioning is a great check: 30 &times; 4 = 120 and 5 &times; 4 = 20, making 140.",
    )
    return [p1, p2]


def _topic_7(title, kicker, photo_rel, g_rule, w_rule):
    flow = V.flow_boxes([
        ("Find Closest Table", "4 &times; 7 = 28", "sky"),
        ("Find Leftover", "29 &minus; 28 = 1", "amber"),
        ("Write Answer", "7 remainder 1", "emerald"),
    ])
    bm = V.bar_model(
        [("7", "sky"), ("7", "sky"), ("7", "sky"), ("7", "sky"), ("1 left", "amber")],
        total_label="29 items shared between 4 people = 7 each + 1 left over",
    )
    p1 = _learn_page(
        7, title, kicker, photo_rel,
        "Topic 7 Everyday Context: Sharing Stock &amp; Teams",
        _para("<b>Division</b> shares a total into equal groups. Use your times tables backwards to find how many fit into each group.")
        + _para("Any items left over that cannot make another full group are called the <b>remainder</b>."),
        "Sharing with Remainders Blueprint", "Equal Groups + Leftover",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{flow}{bm}</div>',
        g_rule, w_rule,
    )
    tbl = _table_e3(
        ["4 Times Table", "Total Used", "Left Over from 29", "Fits?"],
        [
            ["4 &times; 6", "24", "29 &minus; 24 = 5", "Too small (5 &ge; 4)"],
            ["4 &times; 7", ("28", "hl-emerald"), ("29 &minus; 28 = 1", "hl-emerald"), ("Best fit (1 &lt; 4)", "hl-emerald")],
            ["4 &times; 8", "32", "Not enough!", "Too big"],
        ],
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Sharing Safety Badges with a Remainder",
        question_html=_p("Share <b>29 safety badges</b> equally between <b>4 team members</b>. How many does each get, and how many are left over?"),
        visual_html=tbl,
        steps=[
            _p("Check the 4 times table up to 29: <b>4 &times; 7 = 28</b> (4 &times; 8 = 32 is too big)."),
            _p("Subtract to find the remainder: <b>29 &minus; 28 = 1</b> badge left over."),
        ],
        answer_str="7 badges each, 1 left over (7 r 1)",
        check_str="(4 x 7) + 1 = 28 + 1 = 29",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        7, title, m1,
        "Spot the Mistake: Remainder Too Big",
        "Leaving a Remainder &ge; Divisor",
        "Writing <b>29 &divide; 4 = 6 remainder 5</b>. Because 5 is bigger than 4, you could give 1 more to each person!",
        "Remainder Must Be Smaller",
        "Check that your remainder is always smaller than the number you divided by (<b>1 &lt; 4</b>).",
        "Read real-life questions carefully: sometimes you need an extra box or taxi to fit the remainder.",
    )
    return [p1, p2]


def _topic_8(title, kicker, photo_rel, g_rule, w_rule):
    frac_cards = _cheat_e3([
        ("1/2 (Half)", "Divide by <b>2</b><br>e.g. 1/2 of 20 = 10", "sky"),
        ("1/4 (Quarter)", "Divide by <b>4</b><br>(halve &amp; halve again)", "emerald"),
        ("1/3 (Third)", "Divide by <b>3</b><br>e.g. 1/3 of 24 = 8", "purple"),
        ("1/10 (Tenth)", "Divide by <b>10</b><br>e.g. 1/10 of 50 = 5", "amber"),
    ], cols=2)
    fsvg = _fraction_shapes_svg(height_mm=30)
    p1 = _learn_page(
        8, title, kicker, photo_rel,
        "Topic 8 Everyday Context: Fractions of Money &amp; Lengths",
        _para("A <b>fraction</b> shows equal parts of a whole. The bottom number (<b>denominator</b>) tells you how many equal parts to divide by.")
        + _para("Some fractions are equal to each other, such as <b>2/4 = 1/2</b> and <b>5/10 = 1/2</b>."),
        "Key Unit Fractions &amp; Equal Parts", "1/2, 1/4, 1/3, 1/10",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{frac_cards}{fsvg}</div>',
        g_rule, w_rule,
    )
    bm = V.bar_model(
        [("&pound;8", "emerald"), ("&pound;8", "sky"), ("&pound;8", "sky"), ("&pound;8", "sky")],
        total_label="Whole amount = &pound;32 split into 4 equal quarters",
        legend="1 quarter = &pound;32 &divide; 4 = &pound;8.00",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Finding 1/4 of a Price",
        question_html=_p("Find <b>1/4</b> of <b>&pound;32</b> for a shop money-off saving."),
        visual_html=bm,
        steps=[
            _p("The bottom number of <b>1/4</b> is <b>4</b>, so split &pound;32 into 4 equal parts."),
            _p("Divide by 4: <b>&pound;32 &divide; 4 = &pound;8</b> (or halve twice: 32 &rarr; 16 &rarr; 8)."),
        ],
        answer_str="£8.00",
        check_str="£8 + £8 + £8 + £8 = £32",
        tone="emerald",
        layout="stack",
    )
    p2 = _model_page(
        8, title, m1,
        "Spot the Mistake: Unequal Parts or Wrong Divisor",
        "Dividing by the Top Number",
        "Trying to divide by 1, or shading shapes split into unequal slices.",
        "Divide by the Bottom Number",
        "Always divide by the bottom number (4 for quarters, 3 for thirds, 10 for tenths) and check all parts are equal.",
        "To find 3/4 of an amount, first find 1/4 (&divide; 4) and then multiply by 3.",
    )
    return [p1, p2]


def _topic_9(title, kicker, photo_rel, g_rule, w_rule):
    pv_tbl = _table_e3(
        ["Units (&pound;)", ".", "Tenths (10p)", "Hundredths (1p)", "Written Value"],
        [
            ["4", ".", ("5", "hl-sky"), ("0", "hl-emerald"), "<b>&pound;4.50</b> (4 pounds 50p)"],
            ["0", ".", ("7", "hl-purple"), ("5", "hl-amber"), "<b>&pound;0.75</b> (75 pence)"],
        ],
    )
    nl = V.number_line_svg(
        1.0, 2.2, [1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2],
        [(2.0, "2.0 (NOT 1.10!)", "#15803d")],
        [(1.4, 1.6, "+0.2", "#0284c7"), (1.6, 1.8, "+0.2", "#0284c7"), (1.8, 2.0, "+0.2", "#15803d")],
        title="Decimal Sequence (+0.2): Crossing the Whole Number 2.0", height_mm=30,
    )
    p1 = _learn_page(
        9, title, kicker, photo_rel,
        "Topic 9 Everyday Context: Money &amp; Decimal Steps (E3.8&ndash;E3.9)",
        _para("The <b>decimal point</b> separates whole pounds (or whole units) from parts smaller than 1. Money always uses <b>two digits</b> after the point.")
        + _para("In a <b>decimal sequence (E3.9)</b>, add or subtract the same steady step (such as 0.1, 0.2, 0.25, or 0.5) each time."),
        "Money Place Value &amp; Decimal Sequence Line", "E3.8 &amp; E3.9",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{pv_tbl}{nl}</div>',
        g_rule, w_rule,
    )
    seq_flow = V.flow_boxes([
        ("0.4 &rarr; 0.7", "Step = +0.3", "sky"),
        ("1.0 &rarr; 1.3", "+0.3 each time", "purple"),
        ("Next Term", "1.3 + 0.3 = 1.6", "amber"),
        ("Following Term", "1.6 + 0.3 = 1.9", "emerald"),
    ])
    m1 = V.worked_model_box(
        badge="Worked Model &bull; E3.9",
        title="Continuing a Decimal Number Sequence",
        question_html=_p("Find the next two numbers in the decimal sequence: <b>0.4, 0.7, 1.0, 1.3, ___, ___</b>."),
        visual_html=seq_flow,
        steps=[
            _p("Find the step rule between neighbours: <b>0.7 &minus; 0.4 = +0.3</b>."),
            _p("Add 0.3 to 1.3: <b>1.3 + 0.3 = 1.6</b>."),
            _p("Add 0.3 again: <b>1.6 + 0.3 = 1.9</b>."),
        ],
        answer_str="1.6, 1.9",
        check_str="1.0 - 0.7 = 0.3 and 1.3 - 1.0 = 0.3",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        9, title, m1,
        "Spot the Mistake: Crossing Whole Numbers &amp; Pence",
        "Writing 1.10 After 1.8 or £3.5",
        "Adding +0.2 to 1.8 and writing <b>1.10</b>, or writing 3 pounds 50p as <b>&pound;3.5</b>.",
        "Ten Tenths Make 1 Whole",
        "After 1.8, adding 0.2 gives <b>2.0</b> (not 1.10). Always write two decimal places for money (<b>&pound;3.50</b>).",
        "Think of 0.1 as 10p! Adding 20p to £1.80 gives £2.00, never £1.10.",
    )
    return [p1, p2]


def _topic_10(title, kicker, photo_rel, g_rule, w_rule):
    nl = V.number_line_svg(
        60, 70, [60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70],
        [(65, "65 -> Rounds UP", "#d97706"), (67, "67 -> Nearest 10 is 70", "#15803d")],
        [(67, 70, "+3 away", "#15803d")],
        title="67 Is Only 3 Away from 70 (and 7 Away from 60)", height_mm=30,
    )
    rules = _cheat_e3([
        ("Nearest 10", "Look at the <b>Units</b> digit.<br>0&ndash;4 down &bull; 5&ndash;9 up.", "sky"),
        ("Nearest 100", "Look at the <b>Tens</b> digit.<br>0&ndash;49 down &bull; 50&ndash;99 up.", "purple"),
    ], cols=2)
    p1 = _learn_page(
        10, title, kicker, photo_rel,
        "Topic 10 Everyday Context: Quick Price &amp; Stock Estimates",
        _para("<b>Rounding</b> gives a simple nearby number ending in 0 or 00. It makes mental checks fast.")
        + _para("Check the digit right after the rounding column: <b>5 or more rounds UP</b>; <b>4 or less rounds DOWN</b>."),
        "Rounding Rules &amp; Number Line", "Nearest 10 &amp; 100",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{nl}{rules}</div>',
        g_rule, w_rule,
    )
    tbl = _table_e3(
        ["Number", "Rounding Target", "Decider Digit", "Rule Applied", "Rounded Answer"],
        [
            ["67", "Nearest 10", ("Units = 7", "hl-sky"), "7 &ge; 5 (round up)", ("70", "hl-emerald")],
            ["235", "Nearest 100", ("Tens = 3", "hl-purple"), "3 &le; 4 (round down)", ("200", "hl-sky")],
        ],
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Rounding to Nearest 10 and Nearest 100",
        question_html=_p("Round <b>67</b> to the nearest 10, and round <b>235</b> to the nearest 100."),
        visual_html=tbl,
        steps=[
            _p("For <b>67</b> to the nearest 10: check Units digit (<b>7</b>). Since 7 &ge; 5, round 60 up to <b>70</b>."),
            _p("For <b>235</b> to the nearest 100: check Tens digit (<b>3</b>). Since 3 &le; 4, stay at <b>200</b>."),
        ],
        answer_str="67 &rarr; 70 &nbsp;|&nbsp; 235 &rarr; 200",
        check_str="235 is closer to 200 (35 away) than 300 (65 away)",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        10, title, m1,
        "Spot the Mistake: Checking the Wrong Digit",
        "Rounding 235 to 300",
        "Looking at the <b>5</b> at the end of 235 and rounding up to 300 when asked for nearest 100.",
        "Check the Neighbour to the Right",
        "To round to the nearest <b>100</b>, underline Hundreds and check the <b>Tens</b> digit (3 &lt; 5 &rarr; <b>200</b>).",
        "Remember: numbers ending in 5 (like 85) always round UP to the higher ten (90).",
    )
    return [p1, p2]


def _topic_11(title, kicker, photo_rel, g_rule, w_rule):
    add_board = V.col_board(
        headers=["&pound;", "10p", "1p"],
        dot_after=1,
        rows=[{"op": "", "cells": ["2", "8", "5"]}, {"op": "+", "cells": ["1", "6", "5"]}],
        answer_row={"op": "", "cells": ["4", "5", "0"]},
        carries=["1", "1", ""],
        note="Line up decimal points straight down!",
    )
    chg_flow = V.flow_boxes([
        ("Total Cost", "&pound;4.50", "sky"),
        ("Count Up to &pound;5", "+50p", "amber"),
        ("Change Given", "&pound;0.50 (50p)", "emerald"),
    ])
    p1 = _learn_page(
        11, title, kicker, photo_rel,
        "Topic 11 Everyday Context: Paying &amp; Checking Change",
        _para("To find a total bill, line up the <b>decimal points</b> vertically and add from right to left.")
        + _para("To work out change, subtract the total from the note you paid with (e.g. &pound;5, &pound;10, or &pound;20) &mdash; or count up!"),
        "Lining Up Points &amp; Counting Up Change", "&pound; and pence",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{add_board}{chg_flow}</div>',
        g_rule, w_rule,
    )
    sub_board = V.col_board(
        headers=["&pound;", "10p", "1p"],
        dot_after=1,
        borrows=["4", "10", ""],
        rows=[
            {"op": "", "cells": [{"val": "5", "slashed": True}, "0", "0"]},
            {"op": "&minus;", "cells": ["4", "5", "0"]},
        ],
        answer_row={"op": "", "cells": ["0", "5", "0"]},
        note="Write £5 as £5.00 before subtracting",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Adding Two Costs &amp; Giving Change from &pound;5",
        question_html=_p("You buy a sandwich for <b>&pound;2.85</b> and a hot drink for <b>&pound;1.65</b>. You pay with a <b>&pound;5 note</b>. Find your change."),
        visual_html=sub_board,
        steps=[
            _p("Add the two costs first: <b>&pound;2.85 + &pound;1.65 = &pound;4.50</b>."),
            _p("Write the &pound;5 note as <b>&pound;5.00</b> and subtract: <b>&pound;5.00 &minus; &pound;4.50 = &pound;0.50</b>."),
        ],
        answer_str="£0.50 (50p)",
        check_str="£4.50 + £0.50 = £5.00",
        tone="emerald",
        layout="side",
    )
    p2 = _model_page(
        11, title, m1,
        "Spot the Mistake: Mixing Pounds and Pence",
        "Writing 50p as £50 or £0.5",
        "Forgetting to convert pence into pounds (e.g. writing <b>&pound;2.85 + 65 = &pound;67.85</b>).",
        "Use Two Decimal Places",
        "Write 65p as <b>&pound;0.65</b> and &pound;5 as <b>&pound;5.00</b> so every amount matches in pounds.",
        "Counting up on a shop till is super reliable: from £4.50, add 50p to reach £5.00.",
    )
    return [p1, p2]


def _topic_13(title, kicker, photo_rel, g_rule, w_rule):
    c1 = V.clock_svg(9, 15, label="Quarter past 9 am", digital_str="09:15", height_mm=34)
    c2 = V.clock_svg(14, 0, label="2:00 pm (+12 hrs)", digital_str="14:00", height_mm=34)
    clocks_grid = f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:2.6mm;">{c1}{c2}</div>'
    p1 = _learn_page(
        13, title, kicker, photo_rel,
        "Topic 12 Everyday Context: Shift Times &amp; Bus Timetables",
        _para("On a clock face, the <b>short hand</b> points to the hour and the <b>long hand</b> counts minutes in 5s.")
        + _para("Morning times use <b>am</b>. Afternoon/evening times use <b>pm</b>. For <b>24-hour digital</b> time after 12:59 pm, add <b>12</b> to the hour."),
        "Analogue Clock Faces &amp; 12h / 24h Digital", "60 mins = 1 hour",
        clocks_grid,
        g_rule, w_rule,
    )
    c3 = V.clock_svg(16, 30, label="Half past 4 (pm)", digital_str="16:30", height_mm=38)
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Writing Afternoon Clock Time in 24-Hour Format",
        question_html=_p("A shift ends at <b>half past 4 in the afternoon</b>. Write this time on a 12-hour clock and a 24-hour digital clock."),
        visual_html=c3,
        steps=[
            _p("Half past 4 means 30 minutes past 4. Afternoon = <b>pm</b> &rarr; <b>4:30 pm</b>."),
            _p("For 24-hour format, add 12 to the pm hour: <b>4 + 12 = 16</b>."),
            _p("Keep the minutes the same (30) and drop 'pm' &rarr; <b>16:30</b>."),
        ],
        answer_str="4:30 pm &nbsp;|&nbsp; 16:30 (24-hour)",
        check_str="16 - 12 = 4 pm",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        13, title, m1,
        "Spot the Mistake: Mixing 24-Hour with am / pm",
        "Writing '16:30 pm'",
        "Putting <b>am</b> or <b>pm</b> after a 24-hour time, or forgetting that 12:30 pm stays <b>12:30</b> (do not add 12!).",
        "24-Hour Never Uses am / pm",
        "Use 4 digits with a colon (<b>09:15</b>, <b>16:30</b>) and no am/pm. Only add 12 from 1:00 pm onwards.",
        "Always check: 15 minutes = quarter past, 30 minutes = half past, 45 minutes = quarter to.",
    )
    return [p1, p2]


def _topic_14(title, kicker, photo_rel, g_rule, w_rule):
    conv = V.flow_boxes([
        ("1 cm = 10 mm", "Fingernail width", "sky"),
        ("1 m = 100 cm", "Doorway width", "emerald"),
        ("1 km = 1,000 m", "10-minute walk", "purple"),
    ], with_arrows=False)
    rsvg = _ruler_svg(height_mm=31)
    p1 = _learn_page(
        14, title, kicker, photo_rel,
        "Topic 13 Everyday Context: Measuring Timber &amp; Rooms",
        _para("Metric lengths use <b>millimetres (mm)</b> for tiny items, <b>centimetres (cm)</b> for everyday objects, and <b>metres (m)</b> for rooms.")
        + _para("Always line up the object with the <b>0 mark</b> on the ruler &mdash; not the wooden or plastic edge."),
        "Metric Length Ruler &amp; Key Conversions", "mm &bull; cm &bull; m",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{rsvg}{conv}</div>',
        g_rule, w_rule,
    )
    bm = V.bar_model(
        [("1 metre = 100 cm", "sky"), ("+ 40 cm", "emerald")],
        total_label="1 m 40 cm = 100 cm + 40 cm = 140 cm",
    )
    tick_rule_13 = V.method_blueprint(
        "Reading Unnumbered Ruler &amp; Scale Divisions",
        "Scale Tip",
        _p("Count the small gaps between two big numbers (e.g. 10 tiny gaps between 0 cm and 1 cm means each tiny tick is <b>1 mm</b>; a halfway taller tick is <b>0.5 cm = 5 mm</b>)."),
        tone="emerald",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Converting Metres and Centimetres",
        question_html=_p("A workbench is <b>1 metre and 40 cm</b> long. What is its total length in <b>centimetres</b>?"),
        visual_html=bm,
        steps=[
            _p("Recall the conversion fact: <b>1 metre = 100 cm</b>."),
            _p("Add the extra 40 cm: <b>100 + 40 = 140 cm</b>."),
        ],
        answer_str="140 cm",
        check_str="140 cm = 1.40 m",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        14, title, m1,
        "Spot the Mistake: Mixing 10 and 100",
        "Thinking 1 m = 10 cm",
        "Converting 1 m 40 cm into 50 cm, or measuring from the end of the ruler instead of 0.",
        "Centi = 100 (Century)",
        "'Centi' means 100 (like 100 years in a century, or 100p in £1), so <b>1 m = 100 cm</b>.",
        "To compare lengths like 140 cm and 1.5 m, put both into centimetres first (140 cm vs 150 cm).",
        extra_html=tick_rule_13,
    )
    return [p1, p2]


def _topic_15(title, kicker, photo_rel, g_rule, w_rule):
    dial = _scale_dial_svg(reading_g=350, height_mm=34)
    facts = _cheat_e3([
        ("1 kg = 1,000 g", "Standard bag of sugar", "sky"),
        ("1/2 kg = 500 g", "Half of 1,000 g", "emerald"),
        ("1/4 kg = 250 g", "Quarter of 1,000 g", "purple"),
    ], cols=3)
    p1 = _learn_page(
        15, title, kicker, photo_rel,
        "Topic 14 Everyday Context: Kitchen &amp; Parcel Scales",
        _para("Weighing scales measure mass in <b>grams (g)</b> for light food or letters, and <b>kilograms (kg)</b> for heavy parcels or people.")
        + _para("There are <b>1,000 grams</b> in <b>1 kilogram</b>. Always check how much each small tick mark on a dial stands for."),
        "Weighing Scale Dial &amp; Kilogram Benchmarks", "1,000 g = 1 kg",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{dial}{facts}</div>',
        g_rule, w_rule,
    )
    tbl = _table_e3(
        ["Ingredient / Item", "Weight in kg", "Calculation", "Weight in Grams (g)"],
        [
            ["Full bag of sugar", "1 kg", "1 &times; 1,000", ("1,000 g", "hl-sky")],
            ["Recipe flour needed", "1/2 kg (0.5 kg)", "1,000 &divide; 2", ("500 g", "hl-emerald")],
            ["Butter block", "1/4 kg (0.25 kg)", "1,000 &divide; 4", ("250 g", "hl-purple")],
        ],
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Converting Kilograms to Grams",
        question_html=_p("A baker needs <b>half a kilogram</b> of flour. How many <b>grams</b> is this?"),
        visual_html=tbl,
        steps=[
            _p("Recall the kilogram conversion: <b>1 kg = 1,000 g</b>."),
            _p("Find half (1/2) by dividing by 2: <b>1,000 &divide; 2 = 500 g</b>."),
        ],
        answer_str="500 grams (500 g)",
        check_str="500 g + 500 g = 1,000 g = 1 kg",
        tone="emerald",
        layout="stack",
    )
    p2 = _model_page(
        15, title, m1,
        "Spot the Mistake: Misreading Scale Ticks",
        "Counting Every Tick as 10 g",
        "Looking at one tick past 300 g and writing <b>310 g</b> when the gap from 300 to 400 has only 2 steps.",
        "Check the Step Between Numbers",
        "Count the spaces between 300 and 400. Two spaces means each tick is <b>50 g</b> (so one tick past 300 is <b>350 g</b>).",
        "Remember: 'kilo' always means 1,000 — so 1 kg = 1,000 g just like 1 km = 1,000 m.",
    )
    return [p1, p2]


def _topic_16(title, kicker, photo_rel, g_rule, w_rule):
    jug = _jug_svg(fill_ml=750, height_mm=34)
    facts = _cheat_e3([
        ("1 litre = 1,000 ml", "Big carton of milk", "sky"),
        ("1/2 litre = 500 ml", "Standard water bottle", "emerald"),
        ("1/4 litre = 250 ml", "One mug of tea", "purple"),
    ], cols=3)
    p1 = _learn_page(
        16, title, kicker, photo_rel,
        "Topic 15 Everyday Context: Measuring Liquids &amp; Drinks",
        _para("<b>Capacity</b> is how much liquid a container holds. Small amounts (like medicine spoons) use <b>millilitres (ml)</b>; bottles and buckets use <b>litres (l)</b>.")
        + _para("There are <b>1,000 millilitres</b> in <b>1 litre</b>. Read a measuring jug on a flat table at eye level."),
        "Measuring Jug &amp; Litre Benchmarks", "1,000 ml = 1 litre",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{jug}{facts}</div>',
        g_rule, w_rule,
    )
    bm = V.bar_model(
        [("1 litre = 1,000 ml", "sky"), ("0.5 litre = 500 ml", "emerald")],
        total_label="1.5 litres = 1,000 ml + 500 ml = 1,500 ml",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Converting Litres into Millilitres",
        question_html=_p("A kettle holds <b>1.5 litres</b> of water. Convert this capacity into <b>millilitres</b>."),
        visual_html=bm,
        steps=[
            _p("Split 1.5 litres into whole litres and half a litre: <b>1 litre + 0.5 litre</b>."),
            _p("Convert each part: <b>1 litre = 1,000 ml</b> and <b>0.5 litre = 500 ml</b>."),
            _p("Add them together: <b>1,000 + 500 = 1,500 ml</b>."),
        ],
        answer_str="1,500 ml",
        check_str="1.5 x 1,000 = 1,500 ml",
        tone="sky",
        layout="stack",
    )
    tick_rule_15 = V.method_blueprint(
        "Reading Unnumbered Jug &amp; Scale Markings",
        "2-Step Scale Rule",
        _p("<b>Step 1:</b> Find the jump between two labelled numbers (e.g. 500 ml to 800 ml = 300 ml). <b>Step 2:</b> Divide by the number of equal gaps (3 gaps &rarr; <b>100 ml per tick</b>)."),
        tone="purple",
    )
    p2 = _model_page(
        16, title, m1,
        "Spot the Mistake: Multiplying by 100 Instead of 1,000",
        "Writing 1.5 litres = 150 ml",
        "Only using two zeros (150 ml) instead of three zeros for 1,000 ml in a litre.",
        "Milli = 1,000 Parts",
        "1 litre is <b>1,000 ml</b>, so 1.5 litres must be over 1,000 ml &rarr; <b>1,500 ml</b>.",
        "Look at daily targets carefully: if a resident needs 1,500 ml and drinks 1,100 ml, subtract to find the 400 ml remaining.",
        extra_html=tick_rule_15,
    )
    return [p1, p2]


def _topic_17(title, kicker, photo_rel, g_rule, w_rule):
    therm = _thermometer_svg(curr_c=21, target_c=18, height_mm=31)
    nl = V.number_line_svg(
        0, 25, [0, 5, 10, 15, 20, 25],
        [(18, "18°C Target", "#15803d"), (21, "21°C Now", "#dc2626")],
        [(18, 21, "+3°C warmer", "#dc2626")],
        title="Comparing Target 18°C and Room Reading 21°C", height_mm=28,
    )
    p1 = _learn_page(
        17, title, kicker, photo_rel,
        "Topic 16 Everyday Context: Room &amp; Fridge Thermometers",
        _para("Thermometers measure temperature in <b>degrees Celsius (&deg;C)</b>. Water freezes at <b>0&deg;C</b>, and a warm room is around <b>20&deg;C</b>.")
        + _para("Always check the scale markings before reading: each small tick might stand for <b>1&deg;C</b> or <b>2&deg;C</b>."),
        "Reading a Thermometer Scale (&deg;C)", "Degrees Celsius",
        f'<div style="display:flex;flex-direction:column;gap:2mm;">{therm}{nl}</div>',
        g_rule, w_rule,
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Finding the Temperature Difference",
        question_html=_p("The thermometer in a Community Clinic room reads <b>21&deg;C</b>. The recommended temperature is <b>18&deg;C</b>. By how many degrees is it too warm?"),
        visual_html=_thermometer_svg(curr_c=21, target_c=18, height_mm=34),
        steps=[
            _p("Read the current temperature carefully: <b>21&deg;C</b> (one tick past 20&deg;C)."),
            _p("Read the target temperature: <b>18&deg;C</b> (two ticks below 20&deg;C)."),
            _p("Subtract to find the difference: <b>21 &minus; 18 = 3&deg;C</b> too warm."),
        ],
        answer_str="3°C too warm",
        check_str="18 + 3 = 21°C",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        17, title, m1,
        "Spot the Mistake: Counting Ticks as 1&deg;C",
        "Ignoring Scale Steps",
        "Reading one tick above 20&deg;C as 21&deg;C when the scale only has 5 ticks up to 30&deg;C (which means 2&deg;C per tick!).",
        "Check Every 5&deg;C or 10&deg;C Gap",
        "Count how many gaps sit between 10 and 20. Ten gaps = 1&deg;C each; five gaps = 2&deg;C each.",
        "Always write the unit <b>&deg;C</b> after every temperature answer.",
    )
    return [p1, p2]


def _topic_18(title, kicker, photo_rel, g_rule, w_rule):
    rsvg = _rect_perimeter_svg("80 cm", "50 cm", height_mm=33)
    flow = V.flow_boxes([
        ("Top + Bottom", "80 + 80 = 160 cm", "sky"),
        ("Left + Right", "50 + 50 = 100 cm", "purple"),
        ("All 4 Sides", "160 + 100 = 260 cm", "emerald"),
    ])
    p1 = _learn_page(
        18, title, kicker, photo_rel,
        "Topic 17 Everyday Context: Edging, Skirting &amp; Fencing",
        _para("<b>Perimeter</b> is the total distance all the way around the <b>outside edges</b> of a flat shape.")
        + _para("Imagine walking right around the border of a garden or notice board. Add <b>every side</b> together."),
        "Walking Around the Outside Edges", "Add All Sides",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{rsvg}{flow}</div>',
        g_rule, w_rule,
    )
    board = V.col_board(
        headers=["H", "T", "U"],
        rows=[
            {"op": "", "cells": ["", "8", "0"]},
            {"op": "+", "cells": ["", "5", "0"]},
            {"op": "+", "cells": ["", "8", "0"]},
            {"op": "+", "cells": ["", "5", "0"]},
        ],
        answer_row={"op": "", "cells": ["2", "6", "0"]},
        note="Tick off all 4 sides as you add them",
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Perimeter of a Rectangular Notice Board",
        question_html=_p("A rectangular notice board is <b>80 cm</b> long and <b>50 cm</b> wide. Find its perimeter."),
        visual_html=board,
        steps=[
            _p("A rectangle has 4 sides: opposite sides are equal (<b>80 cm, 50 cm, 80 cm, 50 cm</b>)."),
            _p("Add the two long sides: <b>80 + 80 = 160 cm</b>."),
            _p("Add the two short sides: <b>50 + 50 = 100 cm</b>. Total = <b>260 cm</b>."),
        ],
        answer_str="260 cm (or 2.6 m)",
        check_str="(80 + 50) x 2 = 130 x 2 = 260 cm",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        18, title, m1,
        "Spot the Mistake: Only Adding Two Sides",
        "Forgetting the Unlabelled Sides",
        "Writing <b>80 + 50 = 130 cm</b> because only two sides were labelled on the picture.",
        "Label All 4 Sides First",
        "Write the missing measurements on the opposite sides before adding so you always add <b>all 4 edges</b>.",
        "Tick off each side on the drawing as you write it into your sum.",
    )
    return [p1, p2]


def _topic_19(title, kicker, photo_rel, g_rule, w_rule):
    gal = _shapes_gallery_svg(height_mm=34)
    cards = _cheat_e3([
        ("2D = Flat on Paper", "Triangle (3 sides), Square (4 equal sides), Rectangle (4 sides), Circle (round).", "sky"),
        ("3D = Solid Objects", "Cube (6 square faces), Cuboid (box), Cylinder (tin can), Sphere (ball).", "emerald"),
    ], cols=2)
    p1 = _learn_page(
        19, title, kicker, photo_rel,
        "Topic 18 Everyday Context: Packaging, Boxes &amp; Signs",
        _para("<b>2D shapes</b> are flat shapes drawn on paper (you can measure their edges and corners).")
        + _para("<b>3D shapes</b> are solid objects you can pick up and hold, with flat or curved <b>faces</b>, <b>edges</b>, and <b>corners</b>."),
        "2D Flat Shapes vs 3D Solid Shapes", "Shape Gallery",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{gal}{cards}</div>',
        g_rule, w_rule,
    )
    tbl = _table_e3(
        ["3D Shape", "Everyday Example", "Flat Faces", "Curved Surfaces"],
        [
            ["<b>Cube</b>", "Dice, sugar cube", "6 equal squares", "0"],
            ["<b>Cuboid</b>", "Cereal box, brick", "6 rectangles (or squares)", "0"],
            ["<b>Cylinder</b>", "Soup tin, pipe", ("2 circles", "hl-emerald"), ("1 curved side", "hl-sky")],
            ["<b>Sphere</b>", "Football, orange", "0", "1 round surface"],
        ],
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Naming a 3D Shape from Its Faces",
        question_html=_p("A food tin has <b>two flat circular ends</b> and <b>one curved side</b>. Name this 3D shape."),
        visual_html=tbl,
        steps=[
            _p("Check whether the shape is flat (2D) or solid (3D): a food tin is a solid <b>3D shape</b>."),
            _p("Match its faces: 2 flat circles + 1 curved tube surface = <b>Cylinder</b>."),
        ],
        answer_str="Cylinder",
        check_str="Think of a tin can or toilet roll tube",
        tone="emerald",
        layout="stack",
    )
    p2 = _model_page(
        19, title, m1,
        "Spot the Mistake: Mixing 2D and 3D Names",
        "Calling a Box a 'Rectangle'",
        "Calling a cereal box a <b>rectangle</b> (2D) or calling a football a <b>circle</b> (2D).",
        "Flat vs Solid Name Check",
        "Ask: can I hold it in my hand? Solid box = <b>Cuboid</b> (or Cube); solid ball = <b>Sphere</b>; tin = <b>Cylinder</b>.",
        "A square is a special rectangle where all 4 sides are the exact same length.",
    )
    sym_svg = (
        '<svg viewBox="0 0 490 128" style="width:100%;height:36mm;display:block;" xmlns="http://www.w3.org/2000/svg">'
        # Square (4)
        '<rect x="18" y="22" width="56" height="56" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.2"/>'
        '<line x1="46" y1="14" x2="46" y2="86" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,3"/>'
        '<line x1="10" y1="50" x2="82" y2="50" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,3"/>'
        '<line x1="12" y1="16" x2="80" y2="84" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3"/>'
        '<line x1="80" y1="16" x2="12" y2="84" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3"/>'
        '<text x="46" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">Square: 4</text>'
        # Rectangle (2)
        '<rect x="104" y="30" width="76" height="40" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>'
        '<line x1="142" y1="20" x2="142" y2="80" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,3"/>'
        '<line x1="96" y1="50" x2="188" y2="50" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,3"/>'
        '<text x="142" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">Rectangle: 2</text>'
        # Equilateral Triangle (3)
        '<polygon points="232,22 202,78 262,78" fill="#fef3c7" stroke="#d97706" stroke-width="2.2"/>'
        '<line x1="232" y1="14" x2="232" y2="84" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,3"/>'
        '<line x1="204" y1="36" x2="252" y2="72" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3"/>'
        '<line x1="260" y1="36" x2="212" y2="72" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3"/>'
        '<text x="232" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">Equilateral: 3</text>'
        # Isosceles (1)
        '<polygon points="312,20 290,78 334,78" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2.2"/>'
        '<line x1="312" y1="14" x2="312" y2="84" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,3"/>'
        '<text x="312" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">Isosceles: 1</text>'
        # Regular Hexagon (6)
        '<polygon points="400,24 422,36 422,64 400,76 378,64 378,36" fill="#fee2e2" stroke="#dc2626" stroke-width="2.2"/>'
        '<line x1="400" y1="18" x2="400" y2="82" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="3,2"/>'
        '<line x1="370" y1="50" x2="430" y2="50" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="3,2"/>'
        '<text x="400" y="102" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9.5" font-weight="800" fill="#0f172a">Reg. Hexagon: 6</text>'
        '<text x="245" y="120" text-anchor="middle" font-family="Lexend,sans-serif" font-size="9" font-weight="700" fill="#475569">Dashed red lines = mirror fold lines (Scalene triangle has 0 lines of symmetry)</text>'
        '</svg>'
    )
    sym_model = V.worked_model_box(
        badge="DfE E3.19",
        title="Lines of Symmetry in 2D Shapes",
        question_html=_p("How many <b>lines of symmetry</b> does a <b>rectangle</b> have, and why do the diagonal corners NOT count?"),
        visual_html=V.svg_wrap(sym_svg, "A line of symmetry folds a shape into two matching halves."),
        steps=[
            _p("Fold vertically straight down the middle: both halves match cleanly (<b>1 line</b>)."),
            _p("Fold horizontally straight across the middle: both halves match cleanly (<b>2 lines</b>)."),
            _p("Fold diagonally corner-to-corner: the corners stick out and do NOT overlap! Total = <b>2 lines of symmetry</b>."),
        ],
        answer_str="2 lines of symmetry",
        check_str="Regular shapes have as many lines of symmetry as sides",
        tone="sky",
        layout="stack",
    )
    sym_trap = V.trap_pair(
        "Thinking Rectangles Have 4 Lines",
        "Counting the two diagonals of a rectangle — a diagonal fold only matches on a <b>square</b>!",
        "Use an Imaginary Mirror",
        "Check if both sides fold flat onto each other. Rectangle = <b>2</b>; Square = <b>4</b>.",
    )
    p3_body = (
        K.page_title(f"{title}: Lines of Symmetry", kicker="Topic 19 &bull; DfE E3.19 Mirror Lines", badge="E3.19")
        + sym_model
        + sym_trap
    )
    p3 = ("Lines of Symmetry", p3_body)
    return [p1, p2, p3]


def _topic_20(title, kicker, photo_rel, g_rule, w_rule):
    rose = V.compass_rose_svg(highlight="E", turn_lbl="N + 1/4 CW -> E", height_mm=35)
    turns = _cheat_e3([
        ("Quarter Turn (90&deg;)", "Turns 1 main compass point (e.g. N &rarr; E).", "sky"),
        ("Half Turn (180&deg;)", "Faces the exact opposite way (e.g. N &rarr; S).", "purple"),
        ("Clockwise vs Anti", "Clockwise = right (clock hands).<br>Anticlockwise = left.", "emerald"),
    ], cols=3)
    p1 = _learn_page(
        20, title, kicker, photo_rel,
        "Topic 19 Everyday Context: Delivery Routes &amp; Directions",
        _para("Use clear position words (<b>left, right, forwards, between, opposite</b>) and the 8-point compass: <b>N, NE, E, SE, S, SW, W, NW</b>.")
        + _para("Going clockwise from the top: <b>N &rarr; E &rarr; S &rarr; W</b> (<i>Never Eat Shredded Wheat</i>)."),
        "8-Point Compass Rose &amp; Turns", "N &bull; E &bull; S &bull; W",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{rose}{turns}</div>',
        g_rule, w_rule,
    )
    rose2 = V.compass_rose_svg(highlight="W", turn_lbl="E + 180° -> W", height_mm=36)
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Following Compass Turns Step by Step",
        question_html=_p("You face <b>North</b>, make a <b>quarter turn clockwise (90&deg;)</b>, and then make a <b>half turn (180&deg;)</b>. Which direction are you facing now?"),
        visual_html=rose2,
        steps=[
            _p("Start facing <b>North</b> (straight up on the compass)."),
            _p("A quarter turn clockwise (90&deg; right) moves you from North to <b>East</b>."),
            _p("A half turn (180&deg;) from East faces the exact opposite side &rarr; <b>West</b>."),
        ],
        answer_str="West",
        check_str="N -> E (90°) -> S (180°) -> W (270°)",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        20, title, m1,
        "Spot the Mistake: Wrong Turn Direction",
        "Turning Left for Clockwise",
        "Turning left (to West) when asked to turn <b>90&deg; clockwise</b> from North.",
        "Picture a Clock Face",
        "Clock hands move from 12 to 3 (<b>right</b>) for clockwise. From North, turning right goes to <b>East</b>.",
        "Always sketch a quick cross with N at the top, E right, S bottom, and W left before answering.",
    )
    return [p1, p2]


def _topic_21(title, kicker, photo_rel, g_rule, w_rule):
    gsvg = V.grid_ref_svg(
        highlight_cell=("C", 4),
        label="Clinic",
        cols=5, rows=5,
        markers=[("B", 2, "Cafe", "#15803d"), ("E", 5, "Leisure", "#7e22ce")],
        height_mm=37,
    )
    flow = V.flow_boxes([
        ("Step 1: Across", "Find Column C", "sky"),
        ("Step 2: Up", "Go up to Row 4", "emerald"),
        ("Grid Reference", "Write C4", "navy"),
    ])
    p1 = _learn_page(
        21, title, kicker, photo_rel,
        "Topic 20 Everyday Context: Town &amp; Floor-Plan Maps",
        _para("A <b>grid reference</b> gives the exact square of a place on a map using a <b>letter</b> and a <b>number</b>.")
        + _para("Always go <b>along the corridor</b> (horizontal letter) first, then <b>up the stairs</b> (vertical number)."),
        "Along the Corridor, Up the Stairs", "Letter First &bull; Number Second",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{gsvg}{flow}</div>',
        g_rule, w_rule,
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Finding Places on a Local Map Grid",
        question_html=_p("On the town grid map, the <b>Community Clinic</b> is in <b>Column C, Row 4</b> and the <b>Cafe</b> is in <b>Column B, Row 2</b>. Write their grid references."),
        visual_html=V.grid_ref_svg(
            highlight_cell=("C", 4),
            label="Clinic",
            cols=5, rows=5,
            markers=[("B", 2, "Cafe", "#15803d"), ("D", 1, "Bus Stop", "#d97706")],
            height_mm=38,
        ),
        steps=[
            _p("For the <b>Community Clinic</b>: move across to letter <b>C</b>, then up to number <b>4</b> &rarr; <b>C4</b>."),
            _p("For the <b>Cafe</b>: move across to letter <b>B</b>, then up to number <b>2</b> &rarr; <b>B2</b>."),
        ],
        answer_str="Community Clinic = C4 &nbsp;|&nbsp; Cafe = B2",
        check_str="Letter first (A-E), number second (1-5)",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        21, title, m1,
        "Spot the Mistake: Swapping Letter and Number",
        "Writing 4C Instead of C4",
        "Reading the side number first and writing <b>4C</b> instead of <b>C4</b>.",
        "Alphabetical Letter First",
        "Always write the bottom <b>letter</b> first, followed by the side <b>number</b> (e.g. <b>C4</b>, <b>B2</b>).",
        "Use two fingers on the paper: one on the letter, one on the number, and slide them until they meet.",
    )
    return [p1, p2]


def _topic_22(title, kicker, photo_rel, g_rule, w_rule):
    tsvg = _tally_svg(height_mm=24)
    ttbl = _table_e3(
        ["Drink Ordered", "Tally Marks", "Frequency (Total)"],
        [
            ["Coffee", "3 gates of 5 + 2 singles", ("17", "hl-sky")],
            ["Tea", "2 gates of 5 + 2 singles", ("12", "hl-emerald")],
            ["Orange Juice", "1 gate of 5 + 3 singles", ("8", "hl-amber")],
        ],
        footer_row=["<b>Total Drinks</b>", "All groups added", "<b>37</b>"],
    )
    p1 = _learn_page(
        22, title, kicker, photo_rel,
        "Topic 21 Everyday Context: Tallying Shop &amp; Cafe Orders",
        _para("A <b>tally chart</b> records counts quickly using straight lines grouped in <b>fives</b>: four upright lines and one diagonal gate across.")
        + _para("The number column at the end is called the <b>frequency</b> (how many altogether)."),
        "Tally Gates of 5 &amp; Frequency Table", "Count in Fives",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{tsvg}{ttbl}</div>',
        g_rule, w_rule,
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Turning Tally Marks into Frequency Totals",
        question_html=_p("A cafe records breakfast drinks: Coffee has <b>3 full tally bundles</b> and <b>2 single lines</b>. Find the total coffees and how many more coffees than juice (8) were sold."),
        visual_html=_tally_svg(height_mm=28),
        steps=[
            _p("Each full tally bundle stands for <b>5</b>. Count in fives for 3 bundles: <b>5, 10, 15</b>."),
            _p("Add the 2 single marks: <b>15 + 2 = 17 coffees</b>."),
            _p("Find the difference from juice (8): <b>17 &minus; 8 = 9 more coffees</b>."),
        ],
        answer_str="17 coffees &nbsp;|&nbsp; 9 more than juice",
        check_str="(3 x 5) + 2 = 17",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        22, title, m1,
        "Spot the Mistake: Drawing 6 Marks in One Bundle",
        "5 Upright Lines + 1 Slash = 6",
        "Drawing 5 upright lines and then adding the diagonal line on the 6th count.",
        "4 Upright, 5th Ties the Gate",
        "Draw <b>4 upright lines</b> (||||), then draw the <b>5th line diagonally</b> across them to close the bundle.",
        "Add up all the frequency numbers at the end to check they match the total items you counted.",
    )
    return [p1, p2]


def _topic_23(title, kicker, photo_rel, g_rule, w_rule):
    bchart = V.bar_chart_svg(
        "College Learners by Subject", "Learners",
        [("English", 18, "#0284c7"), ("Maths", 24, "#15803d"), ("Digital", 12, "#d97706")],
        max_y=30, step_y=5, height_mm=38,
    )
    flow = V.flow_boxes([
        ("1. Check Scale", "Axis steps (e.g. 5s)", "sky"),
        ("2. Read Bar Top", "Use ruler across", "purple"),
        ("3. Compare", "Subtract to find difference", "emerald"),
    ])
    p1 = _learn_page(
        23, title, kicker, photo_rel,
        "Topic 22 Everyday Context: Reading Survey Bar Charts",
        _para("A <b>bar chart</b> uses upright bars of different heights to compare amounts clearly.")
        + _para("Look at the number scale on the left side first: each grid line might step up in <b>1s, 2s, 5s, or 10s</b>."),
        "Bar Chart Scale &amp; Comparison Blueprint", "Check the Scale",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{bchart}{flow}</div>',
        g_rule, w_rule,
    )
    tbl = _table_e3(
        ["Subject", "Bar Height", "Comparison"],
        [
            ["English", ("18 learners", "hl-sky"), "2nd most popular"],
            ["Maths", ("24 learners", "hl-emerald"), "Tallest bar (Most learners)"],
            ["Digital Skills", ("12 learners", "hl-amber"), "Shortest bar (24 &minus; 12 = 12 fewer)"],
        ],
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Comparing Totals on a Bar Chart",
        question_html=_p("In the college survey chart, <b>18</b> study English, <b>24</b> study Maths, and <b>12</b> study Digital Skills. Which subject is most popular, and how many more study Maths than Digital Skills?"),
        visual_html=tbl,
        steps=[
            _p("Find the tallest bar: <b>Maths</b> has the highest value (<b>24 learners</b>)."),
            _p("Read Digital Skills: <b>12 learners</b>."),
            _p("Subtract to compare: <b>24 &minus; 12 = 12 more learners</b>."),
        ],
        answer_str="Maths (24) &nbsp;|&nbsp; 12 more learners",
        check_str="12 + 12 = 24",
        tone="emerald",
        layout="stack",
    )
    p2 = _model_page(
        23, title, m1,
        "Spot the Mistake: Counting Grid Lines as 1",
        "Ignoring the Axis Scale",
        "Counting 3 grid boxes up and saying <b>3</b> when each grid line actually jumps by <b>5</b> or <b>10</b>.",
        "Write the Value on Top of Each Bar",
        "Before answering any questions, read the scale and write each bar's number lightly at the top of the bar.",
        "When drawing a bar chart, leave equal gaps between bars and give both axes clear labels.",
    )
    return [p1, p2]


def _topic_24(title, kicker, photo_rel, g_rule, w_rule):
    venn = _venn_svg(height_mm=33)
    carroll = _table_e3(
        ["Shift", "Wears Glasses", "Does NOT Wear Glasses"],
        [
            ["Morning", ("7", "hl-sky"), ("5", "hl-amber")],
            ["Afternoon", ("5", "hl-sky"), ("3", "hl-emerald")],
        ],
        footer_row=["<b>Total</b>", "<b>12</b>", "<b>8 (Sum = 20)</b>"],
    )
    both_vis = f'<div style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:2.6mm;align-items:center;">{venn}{carroll}</div>'
    p1 = _learn_page(
        24, title, kicker, photo_rel,
        "Topic 23 Everyday Context: Sorting Groups &amp; Surveys",
        _para("<b>Venn diagrams</b> sort items into overlapping circles. The middle overlap holds items that have <b>BOTH</b> features.")
        + _para("<b>Carroll diagrams</b> sort items into a <b>2 &times; 2 grid</b> using 'Yes' and 'No' boxes."),
        "Venn Circles vs 2&times;2 Carroll Grid", "Sorting Data",
        both_vis,
        g_rule, w_rule,
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Placing &amp; Checking Counts in a Carroll Diagram",
        question_html=_p("In a team check of <b>20 workers</b>, <b>12</b> wear glasses (7 in the morning, 5 in the afternoon) and <b>8</b> do not. How many do not wear glasses in the afternoon if 5 work the morning?"),
        visual_html=carroll,
        steps=[
            _p("Find the column labelled <b>Does NOT Wear Glasses</b> (total = <b>8 workers</b>)."),
            _p("Subtract the 5 morning workers: <b>8 &minus; 5 = 3 afternoon workers</b>."),
            _p("Check all four boxes add up to 20: <b>7 + 5 + 5 + 3 = 20</b>."),
        ],
        answer_str="3 workers (8 in total do not wear glasses)",
        check_str="12 + 8 = 20 total workers",
        tone="sky",
        layout="side",
    )
    p2 = _model_page(
        24, title, m1,
        "Spot the Mistake: Counting the Overlap Twice",
        "Double-Counting Venn Middle",
        "Adding Tea (9 + 4 = 13) and Coffee (4 + 11 = 15) together to get 28 instead of counting the 4 overlap people once.",
        "Add Each Region Once",
        "Add the four separate regions of a Venn diagram once each: <b>9 + 4 + 11 + 3 = 27</b>.",
        "Always check that all numbers inside your Venn or Carroll diagram add up to the starting total.",
    )
    return [p1, p2]


def _topic_12(title, kicker, photo_rel, g_rule, w_rule):
    csvg = _checking_estimating_svg(height_mm=28)
    cards = _cheat_e3([
        ("+ and &minus; Check", "Use <b>subtraction</b> to check addition, and <b>addition</b> to check subtraction.", "emerald"),
        ("&times; and &divide; Check", "Use <b>multiplication</b> to check division (e.g. 84 &divide; 6 = 14 &rarr; 14 &times; 6 = 84).", "sky"),
        ("Estimate First", "Round numbers to the nearest 10 or 100 to spot silly mistakes.", "amber"),
    ], cols=3)
    p1 = _learn_page(
        12, title, kicker, photo_rel,
        "Topic 24 Everyday Context: Checking Answers &amp; Estimating",
        _para("In Entry 3 exams, you are often asked to <b>check your answer</b> or <b>estimate</b> a total (DfE E3.1&ndash;E3.5).")
        + _para("Use the <b>opposite (reverse) sum</b> to check exact answers, or <b>round to the nearest 10 or 100</b> to see if an answer looks right."),
        "Reverse Checking &amp; Rounding to Estimate", "E3.1&ndash;E3.5",
        f'<div style="display:flex;flex-direction:column;gap:2.2mm;">{csvg}{cards}</div>',
        g_rule, w_rule,
    )
    tbl = _table_e3(
        ["Original Sum", "How to Check", "Check Result"],
        [
            ["348 + 195 = 543", "Reverse with subtraction", ("543 &minus; 195 = 348", "hl-emerald")],
            ["84 &divide; 6 = 14", "Reverse with multiplication", ("14 &times; 6 = 84", "hl-sky")],
            ["&pound;19.80 + &pound;31.20", "Round to nearest &pound;10", ("&pound;20 + &pound;30 = &pound;50", "hl-amber")],
        ],
    )
    m1 = V.worked_model_box(
        badge="Worked Model",
        title="Using a Reverse Check &amp; Quick Estimate",
        question_html=_p("Sam works out <b>425 &minus; 168 = 257</b> and buys items costing <b>&pound;19.80</b> and <b>&pound;31.20</b>. Show a check for the subtraction and estimate the total cost."),
        visual_html=tbl,
        steps=[
            _p("Reverse subtraction with addition: <b>257 + 168 = 425</b> (matches the starting number)."),
            _p("Round to nearest &pound;10 to estimate: <b>&pound;20 + &pound;30 = &pound;50</b>."),
        ],
        answer_str="Check: 257 + 168 = 425 &nbsp;|&nbsp; Estimate: &pound;50",
        check_str="Opposite signs check each other (+ checks -, x checks /)",
        tone="sky",
        layout="stack",
    )
    p2 = _model_page(
        12, title, m1,
        "Spot the Mistake: Repeating the Same Sum as a Check",
        "Writing the Exact Same Sum",
        "Writing <b>348 + 195 = 543</b> again when asked to show a check.",
        "Always Use the Opposite Sum",
        "Use <b>543 &minus; 195 = 348</b> (subtraction) or estimate <b>350 + 200 = 550</b> to earn the check mark.",
        "Read the question carefully: if it says 'show a check', write down a reverse calculation or a rounded estimate.",
    )
    return [p1, p2]


_BUILDERS = {
    1: _topic_1,
    2: _topic_2,
    3: _topic_3,
    4: _topic_4,
    5: _topic_5,
    6: _topic_6,
    7: _topic_7,
    8: _topic_8,
    9: _topic_9,
    10: _topic_10,
    11: _topic_11,
    13: _topic_13,
    14: _topic_14,
    15: _topic_15,
    16: _topic_16,
    17: _topic_17,
    18: _topic_18,
    19: _topic_19,
    20: _topic_20,
    21: _topic_21,
    22: _topic_22,
    23: _topic_23,
    24: _topic_24,
    12: _topic_12,
}


def build_e3_topic_pages(
    t_num: int,
    title: str,
    kicker: str,
    photo_rel: str,
    g_rule: str,
    w_rule: str,
) -> list[tuple[str, str]]:
    """Return bespoke website-style visual mathematics pages for Entry Level 3 (Topics 1-24)."""
    builder = _BUILDERS.get(t_num)
    if builder is None:
        raise ValueError(f"Topic {t_num} is outside Entry Level 3 (expected 1..24)")
    return builder(title, kicker, photo_rel, g_rule, w_rule)
