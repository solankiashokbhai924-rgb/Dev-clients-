# -*- coding: utf-8 -*-
"""
Core rendering engine for the GTU ME-I (DI03000161) Gujarati study guide.

Provides a Book(FPDF) subclass with:
  * Gujarati + Latin font registration with HarfBuzz shaping + fallback
  * rich text (inline **bold**) with manual wrapping (robust with shaping)
  * headings, paragraphs, bullets, question boxes, trick boxes, tables, figures
"""
from __future__ import annotations

import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos
import textutil as tu

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT_DIR = os.path.join(ROOT, "assets", "fonts")

# ---------------------------------------------------------------- palette
INK = (26, 28, 34)          # near-black text
NAVY = (18, 49, 94)         # primary
NAVY_D = (12, 34, 66)
SAFFRON = (191, 106, 22)    # accent
SAFFRON_L = (252, 244, 232)
BLUE_L = (236, 242, 250)
GREY_L = (245, 246, 248)
GREY_M = (214, 218, 224)
GREY_T = (108, 116, 128)
GREEN = (22, 110, 74)
GREEN_L = (234, 246, 239)
RED = (150, 36, 36)
WHITE = (255, 255, 255)

PAGE_W, PAGE_H = 210, 297
MARGIN_L, MARGIN_R = 16, 16
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R


class Book(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_margins(MARGIN_L, 18, MARGIN_R)
        self.set_auto_page_break(True, 20)
        self.add_font("guj", "", os.path.join(FONT_DIR, "NotoSansGujarati-400.ttf"))
        self.add_font("guj", "B", os.path.join(FONT_DIR, "NotoSansGujarati-700.ttf"))
        self.add_font("lat", "", os.path.join(FONT_DIR, "NotoSans-400.ttf"))
        self.add_font("lat", "B", os.path.join(FONT_DIR, "NotoSans-700.ttf"))
        self.set_fallback_fonts(["lat"])
        self.set_text_shaping(True)
        self.chapter = ""
        self.chapter_no = ""
        self.footer_note = "GTU Diploma Mechanical · Semester 3 · Manufacturing Engineering-I (DI03000161)"
        self.page_offset = 0          # for front-matter numbering
        self.toc_map = {}
        self.toc_order = []
        self._suppress_header = False

    def start(self, chapter, no="", title=None, kicker=None):
        """Begin a new chapter page with correct running header."""
        self.chapter = chapter
        self.chapter_no = no
        self.add_page()
        if title:
            self.h1(title, kicker=kicker)

    # ------------------------------------------------------------ header/footer
    def header(self):
        if self._suppress_header or not self.chapter:
            return
        self.set_font("guj", "", 7.6)
        self.set_text_color(*GREY_T)
        self.set_xy(MARGIN_L, 8.0)
        self.cell(CONTENT_W * 0.7, 5, self.chapter, align="L", new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font("guj", "B", 7.6)
        self.set_text_color(*SAFFRON)
        self.cell(CONTENT_W * 0.3, 5, self.chapter_no, align="R")
        self.set_draw_color(*GREY_M)
        self.set_line_width(0.3)
        self.line(MARGIN_L, 13.4, PAGE_W - MARGIN_R, 13.4)
        self.set_y(17.0)

    def footer(self):
        if self._suppress_header or self.page_no() == 1:
            return
        self.set_y(-14)
        self.set_draw_color(*GREY_M)
        self.set_line_width(0.3)
        self.line(MARGIN_L, PAGE_H - 14, PAGE_W - MARGIN_R, PAGE_H - 14)
        self.set_font("guj", "", 7.0)
        self.set_text_color(*GREY_T)
        self.cell(CONTENT_W * 0.75, 6, self.footer_note, align="L")
        self.set_font("guj", "B", 8.0)
        self.set_text_color(*NAVY)
        self.cell(CONTENT_W * 0.25, 6, str(self.page_no() + self.page_offset), align="R")

    # ------------------------------------------------------------ text utils
    def set_size(self, size, style=""):
        self.set_font("guj", style, size)

    def _tokens(self, text):
        """Split text into (word, bold) tokens, honouring **bold** markers."""
        out = []
        bold = False
        for chunk in text.split("**"):
            for w in chunk.split(" "):
                if w == "":
                    continue
                out.append((w, bold))
                out.append(("  ", bold))  # placeholder spacing handled by width calc
            bold = not bold
        # rebuild: we need spaces between words; simpler approach below
        return out

    def tokenize(self, text):
        """Return list of (segment, bold). Segments keep their trailing space."""
        parts = []
        bold = False
        for i, chunk in enumerate(text.split("**")):
            bold = (i % 2 == 1)
            parts.append((chunk, bold))
        return parts

    def _word_list(self, text):
        """Yield (word_with_space, bold) units for wrapping."""
        units = []
        for seg, bold in self.tokenize(text):
            words = seg.split(" ")
            for i, w in enumerate(words):
                if w == "" and i != len(words) - 1:
                    continue
                units.append((w, bold))
            # add a space unit between segments
            if seg and units:
                pass
        # merge into words with single spaces
        merged = []
        for w, bold in units:
            if not merged:
                merged.append([w, bold])
            else:
                merged[-1][0] += " " + w
        return [(w, b) for w, b in merged if w.strip()]

    def _w(self, text, size, bold=False):
        return tu.measure(self, text, size, bold)

    def wrap_rich(self, text, width, size):
        """Wrap rich text into lines: list of list[(word, bold)]."""
        self.set_font("guj", "", size)
        words = []
        for seg, bold in self.tokenize(text):
            for w in seg.split(" "):
                if w != "":
                    words.append((w, bold))
            if seg.endswith(" ") or (seg and not seg.endswith(" ")):
                pass
        # insert explicit space tokens by tracking segment boundaries
        toks = []
        for si, (seg, bold) in enumerate(self.tokenize(text)):
            ws = [w for w in seg.split(" ") if w != ""]
            for i, w in enumerate(ws):
                toks.append([w, bold])
        if not toks:
            return []
        lines, cur, cur_w = [], [], 0.0
        space_w = self._w(" ", size)
        for w, bold in toks:
            ww = self._w(w, size, bold)
            add = ww if not cur else space_w + ww
            if cur and cur_w + add > width:
                lines.append(cur)
                cur, cur_w = [[w, bold]], ww
            else:
                cur.append([w, bold])
                cur_w += add
        if cur:
            lines.append(cur)
        return lines

    def draw_rich_line(self, x, y, line, size, color=INK, align="L", width=None):
        space_w = self._w(" ", size)
        total = sum(self._w(w, size, b) for w, b in line) + space_w * (len(line) - 1)
        if align == "C" and width:
            cx = x + (width - total) / 2
        elif align == "R" and width:
            cx = x + width - total
        else:
            cx = x
        for i, (w, bold) in enumerate(line):
            tu.draw(self, cx, y, w, size, bold, color)
            cx += self._w(w, size, bold) + space_w

    def rich(
        self,
        text,
        size=9.8,
        lh=1.62,
        color=INK,
        x=None,
        width=None,
        align="L",
        indent=0.0,
        keep_together=False,
        space_after=0.0,
    ):
        """Draw a rich paragraph; returns height used (mm)."""
        x = self.l_margin if x is None else x
        width = (CONTENT_W - (x - self.l_margin)) if width is None else width
        lines = self.wrap_rich(text, width - indent, size)
        step = size * 0.3528 * lh
        # widows: avoid leaving 1 line at page bottom
        for i, line in enumerate(lines):
            if self.get_y() + step > self.page_break_trigger:
                self.add_page()
            self.draw_rich_line(x + indent, self.get_y() + 1.6, line, size, color, align, width - indent)
            self.set_y(self.get_y() + step)
        if space_after:
            self.set_y(self.get_y() + space_after)
        return len(lines) * step

    def para(self, text, size=9.8, lh=1.62, color=INK, space_after=1.6, indent=0.0, align="L"):
        self.rich(text, size=size, lh=lh, color=color, space_after=space_after, indent=indent, align=align)

    # ------------------------------------------------------------ blocks
    def vspace(self, h):
        self.set_y(self.get_y() + h)

    def space_needed(self, h):
        if self.get_y() + h > self.page_break_trigger:
            self.add_page()
            return True
        return False

    def h1(self, text, kicker=None, num=None):
        """Big unit opening heading (starts on current page)."""
        if text not in self.toc_map:
            self.toc_map[text] = self.page_no() + 1 if self.page_no() == 0 else self.page_no()
            self.toc_order.append(text)
        self.space_needed(40)
        y = self.get_y()
        if kicker:
            self.set_font("guj", "B", 8.2)
            self.set_text_color(*SAFFRON)
            self.set_xy(MARGIN_L, y)
            self.cell(CONTENT_W, 5, kicker, align="L")
            y += 7.4
        # rule
        self.set_fill_color(*NAVY)
        self.rect(MARGIN_L, y, 3.2, 11.5, style="F")
        self.set_font("guj", "B", 19)
        self.set_text_color(*NAVY_D)
        self.set_xy(MARGIN_L + 6, y - 1.4)
        self.cell(CONTENT_W - 6, 13, text, align="L")
        self.set_y(y + 14.5)

    def h2(self, text, sub=None):
        self.space_needed(30)
        y = self.get_y() + 1.2
        self.set_fill_color(*GREY_L)
        self.set_draw_color(*NAVY)
        self.set_line_width(0.45)
        self.line(MARGIN_L, y, MARGIN_L, y + 8.6)
        self.set_font("guj", "B", 12.4)
        self.set_text_color(*NAVY_D)
        self.set_xy(MARGIN_L + 3.4, y)
        self.cell(CONTENT_W - 3.4, 8.6, text, align="L")
        y += 9.6
        if sub:
            self.set_font("guj", "", 8.4)
            self.set_text_color(*GREY_T)
            self.set_xy(MARGIN_L + 3.4, y - 1.2)
            self.cell(CONTENT_W - 3.4, 5, sub, align="L")
            y += 4.2
        self.set_y(y + 1.2)

    def h3(self, text, color=INK):
        self.space_needed(14)
        self.set_font("guj", "B", 10.6)
        self.set_text_color(*color)
        self.set_x(MARGIN_L)
        self.multi_cell(CONTENT_W, 6.4, text, align="L")
        self.set_y(self.get_y() + 0.6)

    def bullets(self, items, size=9.6, lh=1.55, marker="•", indent=4.6, gap=0.9, color=INK):
        for it in items:
            self.space_needed(7.5)
            y0 = self.get_y()
            self.set_font("guj", "B", size)
            self.set_text_color(*SAFFRON)
            self.set_xy(MARGIN_L + 0.6, y0 + 1.4)
            self.cell(indent, size * 0.42, marker)
            self.rich(
                it,
                size=size,
                lh=lh,
                color=color,
                x=MARGIN_L + indent,
                width=CONTENT_W - indent,
                space_after=gap,
            )
        self.set_y(self.get_y() + 1.0)

    def numbered(self, items, size=9.6, lh=1.55, start=1, indent=7.4, gap=0.9):
        for i, it in enumerate(items, start):
            self.space_needed(7.5)
            y0 = self.get_y()
            self.set_font("guj", "B", size)
            self.set_text_color(*SAFFRON)
            self.set_xy(MARGIN_L + 0.6, y0 + 1.4)
            self.cell(indent, size * 0.42, f"{i}.")
            self.rich(it, size=size, lh=lh, x=MARGIN_L + indent, width=CONTENT_W - indent, space_after=gap)
        self.set_y(self.get_y() + 1.0)

    # ------------------------------------------------------------ question block
    def tier_bar(self, label, note="", color=SAFFRON):
        self.space_needed(26)
        y = self.get_y()
        self.set_fill_color(*color)
        self.rect(MARGIN_L, y, CONTENT_W, 7.4, style="F")
        self.set_font("guj", "B", 8.8)
        self.set_text_color(*WHITE)
        self.set_xy(MARGIN_L + 3, y + 0.5)
        self.cell(CONTENT_W * 0.55, 6.4, label, align="L")
        if note:
            self.set_font("guj", "", 7.6)
            self.set_xy(MARGIN_L + CONTENT_W * 0.45, y + 0.7)
            self.cell(CONTENT_W * 0.55 - 3, 6.0, note, align="R")
        self.set_y(y + 9.4)

    def qhead(self, code, marks, guj, eng, tags):
        """Question banner: code + marks badge + Gujarati/English text + repeat tags."""
        qw = CONTENT_W - 10
        self.set_font("guj", "B", 9.9)
        n1 = len(self.wrap_rich(guj, qw, 9.9))
        n2 = len(self.wrap_rich(eng, qw, 8.2)) if eng else 0
        need = 7.4 + n1 * 5.55 + n2 * 4.55 + (6.9 if tags else 0)
        keep = {7: 40.0, 4: 24.0}.get(marks, 12.0)
        if self.get_y() + need + keep > self.page_break_trigger:
            self.add_page()
        y = self.get_y()
        self.set_fill_color(*BLUE_L)
        self.set_draw_color(*NAVY)
        self.set_line_width(0.25)
        self.rect(MARGIN_L, y, CONTENT_W, need, style="DF")
        self.set_fill_color(*NAVY)
        self.rect(MARGIN_L, y, 2.2, need, style="F")
        # code
        self.set_font("guj", "B", 7.8)
        self.set_text_color(*NAVY)
        self.set_xy(MARGIN_L + 4.6, y + 1.8)
        self.cell(24, 4.0, code, align="L")
        # marks badge
        bw = 15.5
        self.set_fill_color(*SAFFRON)
        self.rect(PAGE_W - MARGIN_R - bw - 2.2, y + 1.6, bw, 6.0, style="F")
        self.set_font("lat", "B", 7.6)
        self.set_text_color(*WHITE)
        self.set_xy(PAGE_W - MARGIN_R - bw - 2.2, y + 2.0)
        self.cell(bw, 5.2, f"{marks} MARKS", align="C")
        # text block
        ty = y + 6.4
        self.set_y(ty)
        self.rich(guj, size=9.9, lh=1.55, color=INK, x=MARGIN_L + 5.4, width=CONTENT_W - 10.4, space_after=0)
        if eng:
            self.rich(f"({eng})", size=8.2, lh=1.5, color=GREY_T, x=MARGIN_L + 5.4, width=CONTENT_W - 10.4, space_after=0)
        if tags:
            self.set_font("guj", "", 7.2)
            self.set_text_color(*GREEN)
            self.set_xy(MARGIN_L + 5.4, y + need - 5.2)
            self.cell(CONTENT_W - 12, 4.0, "રિપીટ: " + tags, align="L")
        self.set_y(y + need + 2.4)

    def trick(self, text, label="પરીક્ષા ટ્રીક"):
        lines = self.wrap_rich(text, CONTENT_W - 7.6, 8.7)
        h = len(lines) * 4.05 + 8.6
        self.space_needed(h + 3)
        y = self.get_y()
        self.set_fill_color(*SAFFRON_L)
        self.set_draw_color(*SAFFRON)
        self.set_line_width(0.3)
        self.rect(MARGIN_L, y, CONTENT_W, h, style="DF")
        self.set_font("guj", "B", 7.3)
        self.set_fill_color(*SAFFRON)
        self.rect(MARGIN_L, y, 18.0, 5.0, style="F")
        self.set_text_color(*WHITE)
        self.set_xy(MARGIN_L + 1.4, y + 0.6)
        self.cell(15.4, 3.9, label, align="C")
        for i, line in enumerate(lines):
            self.draw_rich_line(MARGIN_L + 3.6, y + 6.9 + i * 4.05, line, 8.7, (90, 52, 8),
                                align="L", width=CONTENT_W - 7.2)
        self.set_y(y + h + 2.6)

    def note(self, text, label="યાદ રાખો", color=GREEN, fill=GREEN_L, size=8.8):
        lines = self.wrap_rich(text, CONTENT_W - 8, size)
        h = len(lines) * 4.1 + 8.4
        self.space_needed(h + 3)
        y = self.get_y()
        self.set_fill_color(*fill)
        self.set_draw_color(*color)
        self.set_line_width(0.3)
        self.rect(MARGIN_L, y, CONTENT_W, h, style="DF")
        self.set_font("guj", "B", 7.3)
        self.set_fill_color(*color)
        self.rect(MARGIN_L, y, 17.0, 5.0, style="F")
        self.set_text_color(*WHITE)
        self.set_xy(MARGIN_L + 1.3, y + 0.6)
        self.cell(14.4, 3.9, label, align="C")
        for i, line in enumerate(lines):
            self.draw_rich_line(MARGIN_L + 3.6, y + 6.9 + i * 4.1, line, size, (16, 60, 40),
                                align="L", width=CONTENT_W - 7.2)
        self.set_y(y + h + 2.4)

    # ------------------------------------------------------------ tables
    def table(self, headers, rows, widths, size=8.3, head_size=8.3, align=None, zebra=True, header_bg=NAVY):
        total = sum(widths)
        scale = CONTENT_W / total
        widths = [w * scale for w in widths]
        align = align or ["L"] * len(headers)

        def n_lines(txt, w, sz, bold=False):
            return max(1, len(self.wrap_rich(txt, w - 3.2, sz)))

        def row_h(cells, sz):
            h = 0.0
            for i, c in enumerate(cells):
                n = n_lines(c, widths[i], sz)
                h = max(h, n * (sz * 0.3528 * 1.42) + 3.0)
            return h

        hh = row_h(headers, head_size)

        def paint_header(top):
            self.set_fill_color(*header_bg)
            self.set_draw_color(*header_bg)
            self.set_line_width(0.2)
            self.rect(MARGIN_L, top, CONTENT_W, hh, style="F")
            x = MARGIN_L
            for i, htxt in enumerate(headers):
                self.set_y(top + 1.2)
                self.rich(htxt, size=head_size, lh=1.42, color=WHITE,
                          x=x + 1.6, width=widths[i] - 3.2, align=align[i])
                x += widths[i]

        if self.get_y() + hh + row_h(rows[0], size) > self.page_break_trigger:
            self.add_page()
        top = self.get_y()
        paint_header(top)
        self.set_y(top + hh)

        for ri, row in enumerate(rows):
            rh = row_h(row, size)
            if self.get_y() + rh > self.page_break_trigger:
                self.add_page()
                paint_header(self.get_y())
                self.set_y(self.get_y() + hh)
            y = self.get_y()
            if zebra and ri % 2 == 1:
                self.set_fill_color(*GREY_L)
                self.rect(MARGIN_L, y, CONTENT_W, rh, style="F")
            x = MARGIN_L
            for i, cell in enumerate(row):
                self.set_y(y + 1.3)
                self.rich(cell, size=size, lh=1.42, color=INK,
                          x=x + 1.6, width=widths[i] - 3.2, align=align[i])
                x += widths[i]
            self.set_draw_color(*GREY_M)
            self.set_line_width(0.2)
            self.line(MARGIN_L, y + rh, MARGIN_L + CONTENT_W, y + rh)
            self.set_y(y + rh)
        self.set_y(self.get_y() + 2.8)

    # ------------------------------------------------------------ figure frame
    def figure(self, key, caption, tip=None, height=None):
        """Draw a registered figure with caption + drawing tip."""
        from figures import FIGURES, G
        fn, h_default = FIGURES[key]
        height = height or h_default
        cap_lines = self.wrap_rich(caption, CONTENT_W - 8, 8.3) if caption else []
        tip_lines = self.wrap_rich(tip, CONTENT_W - 26, 7.6) if tip else []
        h_cap = len(cap_lines) * 3.7 + 1.4 if cap_lines else 0
        h_tip = len(tip_lines) * 3.5 + 4.6 if tip_lines else 0
        total = height + h_cap + h_tip + 4
        if self.get_y() + total > self.page_break_trigger:
            self.add_page()
        y = self.get_y()
        self.set_draw_color(*GREY_M)
        self.set_fill_color(253, 253, 251)
        self.set_line_width(0.3)
        self.rect(MARGIN_L, y, CONTENT_W, height, style="DF")
        fn(G(self, MARGIN_L + 2, y + 2, CONTENT_W - 4, height - 4))
        yy = y + height
        if cap_lines:
            for line in cap_lines:
                self.draw_rich_line(MARGIN_L + 2, yy + 0.6, line, 8.3, NAVY_D, align="C", width=CONTENT_W - 4)
                yy += 3.7
        if tip_lines:
            self.set_fill_color(*SAFFRON_L)
            self.set_draw_color(*SAFFRON_L)
            self.rect(MARGIN_L + 2, yy + 1.0, CONTENT_W - 4, h_tip - 0.8, style="F")
            self.set_font("guj", "B", 7.3)
            self.set_text_color(*SAFFRON)
            self.set_xy(MARGIN_L + 3.4, yy + 2.0)
            self.cell(22, 3.6, "દોરવાની ટ્રીક:", align="L")
            ty = yy + 1.8
            for line in tip_lines:
                self.draw_rich_line(MARGIN_L + 26, ty, line, 7.6, (90, 52, 8), align="L", width=CONTENT_W - 30)
                ty += 3.5
            yy += h_tip
        self.set_y(yy + 2.6)

    def rect_clip(self, x, y, w, h):
        """context manager clipping to a rect (fpdf supports clip via rect_clip? use simple rect)."""
        from contextlib import contextmanager

        @contextmanager
        def _cm():
            # fpdf2 does not expose clipping; emulate by just yielding
            yield
        return _cm()

    # ------------------------------------------------------------ small parts
    def kv_box(self, title, body, fill=BLUE_L, border=NAVY, title_color=NAVY):
        lines = self.wrap_rich(body, CONTENT_W - 22, 8.6) if body else []
        h = len(lines) * 4.0 + 6.8
        self.space_needed(h + 3)
        y = self.get_y()
        self.set_fill_color(*fill)
        self.set_draw_color(*border)
        self.set_line_width(0.3)
        self.rect(MARGIN_L, y, CONTENT_W, h, style="DF")
        self.set_font("guj", "B", 7.6)
        self.set_fill_color(*border)
        self.rect(MARGIN_L, y, 3.0, h, style="F")
        self.set_text_color(*title_color)
        self.set_xy(MARGIN_L + 5, y + 1.4)
        self.cell(CONTENT_W - 8, 4.2, title, align="L")
        self.set_y(y + 5.4)
        self.rich(body, size=8.6, lh=1.45, color=INK, x=MARGIN_L + 5.2, width=CONTENT_W - 8.4)
        self.set_y(y + h + 2.2)

    def two_col(self, items, size=8.9, gap=6):
        """items: list of strings rendered as bullets in two columns."""
        half = (CONTENT_W - gap) / 2
        col = 0
        y_start = self.get_y()
        ys = [y_start, y_start]
        for it in items:
            lines = self.wrap_rich("• " + it, half, size)
            h = len(lines) * 4.05 + 0.9
            if ys[col] + h > self.page_break_trigger:
                self.add_page()
                ys = [self.get_y(), self.get_y()]
            x = MARGIN_L + col * (half + gap)
            yy = ys[col]
            for line in lines:
                self.draw_rich_line(x, yy, line, size, INK, align="L", width=half)
                yy += 4.05
            ys[col] = yy + 0.9
            col = 1 - col
        self.set_y(max(ys) + 1.5)
