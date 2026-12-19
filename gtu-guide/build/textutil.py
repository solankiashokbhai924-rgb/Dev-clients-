# -*- coding: utf-8 -*-
"""Script-aware text measurement & drawing.

The Gujarati subset font has no Latin glyphs, so every string is split into
Gujarati / Latin runs and each run is drawn with its own font. This keeps
HarfBuzz shaping inside Gujarati runs while Latin text uses Noto Sans.
"""

GUJ_RANGES = ((0x0A80, 0x0AFF), (0x200C, 0x200D))


def _is_guj(ch: str) -> bool:
    o = ord(ch)
    for a, b in GUJ_RANGES:
        if a <= o <= b:
            return True
    return False


def runs(text: str):
    """Split into [(chunk, is_gujarati)] runs."""
    out = []
    cur = ""
    cur_is = None
    for ch in text:
        is_g = _is_guj(ch)
        # spaces attach to the current run
        if ch == " " and cur_is is not None:
            cur += ch
            continue
        if cur_is is None:
            cur_is = is_g
            cur = ch
        elif is_g == cur_is:
            cur += ch
        else:
            out.append((cur, cur_is))
            cur, cur_is = ch, is_g
    if cur:
        out.append((cur, cur_is))
    return out


def font_for(pdf, is_guj, bold):
    family = "guj" if is_guj else "lat"
    pdf.set_font(family, "B" if bold else "", pdf._cur_size if hasattr(pdf, "_cur_size") else 10)


def measure(pdf, text, size, bold=False):
    total = 0.0
    for chunk, is_g in runs(text):
        pdf.set_font("guj" if is_g else "lat", "B" if bold else "", size)
        total += pdf.get_string_width(chunk)
    return total


def draw(pdf, x, y, text, size, bold=False, color=(26, 28, 34), baseline=False):
    """Draw text runs starting at x (left). If baseline False, y is the cell top."""
    cx = x
    for chunk, is_g in runs(text):
        pdf.set_font("guj" if is_g else "lat", "B" if bold else "", size)
        pdf.set_text_color(*color)
        w = pdf.get_string_width(chunk)
        if baseline:
            pdf.text(cx, y, chunk)
        else:
            pdf.set_xy(cx, y)
            pdf.cell(w, size * 0.42, chunk)
        cx += w
    return cx - x


def draw_centered(pdf, cx, y, text, size, bold=False, color=(26, 28, 34), baseline=True):
    w = measure(pdf, text, size, bold)
    return draw(pdf, cx - w / 2, y, text, size, bold, color, baseline)


def draw_right(pdf, rx, y, text, size, bold=False, color=(26, 28, 34), baseline=True):
    w = measure(pdf, text, size, bold)
    return draw(pdf, rx - w, y, text, size, bold, color, baseline)
