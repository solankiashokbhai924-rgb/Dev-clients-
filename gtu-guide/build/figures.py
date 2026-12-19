# -*- coding: utf-8 -*-
"""Hand-drawable 2D line-art figures (pure vector, no bitmaps).

Uniform template: every figure is drawn on a 100 x 44 design canvas inside a
wide frame. The central band x=24..76 holds the machine drawing; the two
gutters hold right-aligned (left) and left-aligned (right) labels so labels can
never collide with the machine. Panel-type figures (defects, joints, mills) put
their labels under each panel instead.
"""
from __future__ import annotations

import math
import textutil as tu

INK = (26, 28, 34)
NAVY = (18, 49, 94)
GREY = (118, 124, 134)
MID = (176, 182, 192)
LIGHT = (233, 236, 241)
WARM = (250, 236, 214)
WARM2 = (247, 221, 195)
HOT = (236, 184, 152)
SAFF = (191, 106, 22)
RED = (150, 36, 36)
GREEN = (22, 110, 74)
WHITE = (255, 255, 255)

DW, DH = 100.0, 44.0
GUT_L, GUT_R = 23.4, 76.6
FS = 7.0


class G:
    def __init__(self, pdf, x, y, w, h):
        self.p = pdf
        self.s = min(w / DW, h / DH)
        self.ox = x + (w - DW * self.s) / 2
        self.oy = y + (h - DH * self.s) / 2
        pdf.set_line_width(0.3)
        pdf.set_draw_color(*INK)
        self.fs = FS

    # ---------- mapping
    def X(self, u):
        return self.ox + u * self.s

    def Y(self, v):
        return self.oy + v * self.s

    # ---------- primitives
    def line(self, u1, v1, u2, v2, w=0.35, color=INK, dash=None):
        self.p.set_line_width(w)
        self.p.set_draw_color(*color)
        if dash:
            self.p.dashed_line(self.X(u1), self.Y(v1), self.X(u2), self.Y(v2), dash, dash * 0.65)
        else:
            self.p.line(self.X(u1), self.Y(v1), self.X(u2), self.Y(v2))

    def poly(self, pts, w=0.35, color=INK, fill=None):
        self.p.set_line_width(w)
        self.p.set_draw_color(*color)
        if fill:
            self.p.set_fill_color(*fill)
            self.p.polygon([(self.X(u), self.Y(v)) for u, v in pts], style="DF")
        else:
            self.p.polygon([(self.X(u), self.Y(v)) for u, v in pts], style="D")

    def rect(self, u, v, w_, h_, w=0.35, color=INK, fill=None, radius=0):
        self.p.set_line_width(w)
        self.p.set_draw_color(*color)
        style = "DF" if fill else "D"
        if fill:
            self.p.set_fill_color(*fill)
        if radius:
            self.p.rect(self.X(u), self.Y(v), w_ * self.s, h_ * self.s, style=style,
                        round_corners=True, corner_radius=radius)
        else:
            self.p.rect(self.X(u), self.Y(v), w_ * self.s, h_ * self.s, style=style)

    def circle(self, u, v, r, w=0.35, color=INK, fill=None):
        self.ellipse(u, v, r, r, w, color, fill)

    def ellipse(self, u, v, rw, rh, w=0.35, color=INK, fill=None):
        self.p.set_line_width(w)
        self.p.set_draw_color(*color)
        style = "DF" if fill else "D"
        if fill:
            self.p.set_fill_color(*fill)
        self.p.ellipse(self.X(u) - rw * self.s, self.Y(v) - rh * self.s,
                       2 * rw * self.s, 2 * rh * self.s, style=style)

    def arrow(self, u1, v1, u2, v2, w=0.4, color=INK, head=2.4):
        self.line(u1, v1, u2, v2, w, color)
        x1, y1, x2, y2 = self.X(u1), self.Y(v1), self.X(u2), self.Y(v2)
        ang = math.atan2(y2 - y1, x2 - x1)
        h = head * 0.55 * self.s
        for sgn in (+1, -1):
            self.p.line(x2, y2, x2 - h * math.cos(ang - sgn * 0.40), y2 - h * math.sin(ang - sgn * 0.40))

    def arc(self, u, v, r, a1, a2, w=0.35, color=INK, steps=24):
        prev = None
        for i in range(steps + 1):
            a = math.radians(a1 + (a2 - a1) * i / steps)
            cur = (u + r * math.cos(a), v + r * math.sin(a))
            if prev:
                self.line(prev[0], prev[1], cur[0], cur[1], w, color)
            prev = cur

    # ---------- text
    def txt(self, u, v, s, size=None, color=INK, bold=False, align="C"):
        size = self.fs if size is None else size
        w = tu.measure(self.p, s, size, bold)
        x = self.X(u)
        if align == "C":
            x -= w / 2
        elif align == "R":
            x -= w
        tu.draw(self.p, x, self.Y(v), s, size, bold, color, baseline=True)

    def tag(self, u, v, s, size=5.4, color=INK):
        w = tu.measure(self.p, s, size)
        x = self.X(u) - w / 2
        y = self.Y(v)
        self.p.set_fill_color(255, 255, 255)
        self.p.rect(x - 0.5, y - size * 0.26, w + 1.0, size * 0.34, style="F")
        tu.draw(self.p, x, y, s, size, False, color, baseline=True)

    def _leader(self, pu, pv, ex, lv, s, size, align, color):
        self.line(pu, pv, ex, lv, 0.18, GREY)
        self.p.set_fill_color(*GREY)
        self.p.ellipse(self.X(pu) - 0.45, self.Y(pv) - 0.45, 0.9, 0.9, style="F")
        tx = GUT_L if align == "R" else GUT_R
        self.txt(tx, lv, s, size, color, False, align)

    def lab_l(self, pu, pv, lv, s, size=FS, color=INK):
        """Label in the left gutter, right aligned."""
        self._leader(pu, pv, GUT_L + 1.0, lv, s, size, "R", color)

    def lab_r(self, pu, pv, lv, s, size=FS, color=INK):
        self._leader(pu, pv, GUT_R - 1.0, lv, s, size, "L", color)

    def dim(self, u1, v1, u2, v2, s, size=5.4, color=GREY):
        self.line(u1, v1, u2, v2, 0.18, color)
        for (uu, vv) in ((u1, v1), (u2, v2)):
            self.p.set_line_width(0.18)
            self.p.set_draw_color(*color)
            self.p.line(self.X(uu) - 0.7, self.Y(vv), self.X(uu) + 0.7, self.Y(vv))
        self.txt((u1 + u2) / 2, (v1 + v2) / 2 - 0.6, s, size, color)

    def hatch(self, pts, step=1.5, color=MID):
        ys = [v for _, v in pts]
        xs = [u for u, _ in pts]

        def inside(u, v):
            c = False
            j = len(pts) - 1
            for i in range(len(pts)):
                ui, vi = pts[i]
                uj, vj = pts[j]
                if ((vi > v) != (vj > v)) and (u < (uj - ui) * (v - vi) / (vj - vi) + ui):
                    c = not c
                j = i
            return c

        v = min(ys) + step
        while v < max(ys):
            seg, prev, u = [], False, min(xs)
            while u < max(xs):
                cur = inside(u, v)
                if cur != prev:
                    seg.append(u)
                prev = cur
                u += step
            for i in range(0, len(seg) - 1, 2):
                self.line(seg[i], v, seg[i + 1], v, 0.13, color)
            v += step


# =====================================================================  UNIT 1
def sand_mould(g: G):
    g.rect(27, 11, 45, 24, 0.55)                         # mould box
    g.line(27, 23, 72, 23, 0.35, SAFF, dash=1.0)         # parting line
    # pouring basin
    g.poly([(30, 11), (30, 14), (32.6, 17)], w=0.45)
    g.poly([(36, 11), (36, 14), (33.4, 17)], w=0.45)
    g.line(30, 11, 36, 11, 0.45)
    # sprue
    g.line(32.6, 17, 34.2, 23, 0.5)
    g.line(33.4, 17, 35.0, 23, 0.5)
    # runner + gate
    g.line(34.2, 23, 34.2, 26.5, 0.5)
    g.line(35.0, 23, 35.0, 26.5, 0.5)
    g.line(34.2, 26.5, 44, 26.5, 0.5)
    g.line(35.0, 26.5, 44, 26.5, 0.5)
    g.line(42.5, 26.5, 42.5, 29, 0.5)
    g.line(44, 26.5, 44, 29, 0.5)
    # cavity
    g.poly([(44, 29), (44, 19), (46.5, 16.6), (61, 16.6), (63, 19), (63, 29)])
    # core
    g.ellipse(53, 23.5, 6.4, 3.0, 0.5, INK, fill=WHITE)
    g.hatch([(46.6, 20.5), (59.4, 20.5), (59.4, 26.5), (46.6, 26.5)], 1.3)
    g.ellipse(53, 23.5, 6.4, 3.0, 0.5, INK)
    # riser
    g.rect(66, 12, 5.5, 11, 0.5)
    g.line(66, 23, 71.5, 23, 0.5)
    # labels left
    g.lab_l(31.5, 12.5, 8.0, "પોરિંગ બેસિન")
    g.lab_l(33.8, 20.0, 16.0, "સ્પ્રુ")
    g.lab_l(34.6, 26.5, 24.0, "રનર")
    g.lab_l(43, 28.0, 32.0, "ગેટ (In-gate)")
    # labels right
    g.lab_r(68.7, 14.0, 8.0, "રાઇઝર")
    g.lab_r(53, 22.0, 16.0, "કોર (Core)")
    g.lab_r(61, 20.0, 24.0, "મોલ્ડ કેવિટી")
    g.lab_r(27.2, 15.5, 32.0, "કોપ / ડ્રેગ")
    g.txt(49.5, 39.5, "પાર્ટિંગ લાઇન (Cope–Drag વચ્ચે)", 5.8, SAFF)


def cupola(g: G):
    # shell
    g.poly([(40, 36), (40, 24), (42, 10), (42, 7)], w=0.5)
    g.poly([(60, 36), (60, 24), (58, 10), (58, 7)], w=0.5)
    g.line(42, 7, 46, 3, 0.5)
    g.line(58, 7, 54, 3, 0.5)
    g.line(46, 3, 54, 3, 0.5)
    g.rect(46, 1, 8, 1.8, 0.4)
    g.line(40, 36, 60, 36, 0.6)
    # lining
    g.line(42.4, 36, 42.4, 9, 0.22, MID)
    g.line(57.6, 36, 57.6, 9, 0.22, MID)
    for v in (14, 19, 24, 29):
        g.line(42.4, v, 57.6, v, 0.22, MID)
    g.line(42.4, 19, 57.6, 19, 0.5, SAFF)
    # wind box + tuyeres
    g.rect(34, 25, 6, 6, 0.4)
    g.rect(60, 25, 6, 6, 0.4)
    g.line(40, 28, 42.4, 28, 0.55)
    g.line(57.6, 28, 60, 28, 0.55)
    # charging door + tap hole + slag hole
    g.rect(60, 9.5, 4.5, 4, 0.45)
    g.line(60, 34.5, 64.5, 34.5, 0.55)
    g.line(40, 31, 34, 31, 0.55)
    # legs
    g.line(42, 36, 42, 39.5, 0.5)
    g.line(58, 36, 58, 39.5, 0.5)
    g.line(40, 39.5, 60, 39.5, 0.5)
    # labels left
    g.lab_l(34.2, 28, 7.0, "બ્લાસ્ટ / ટ્યુયર")
    g.lab_l(40.4, 13, 15.0, "પ્રિહીટિંગ ઝોન")
    g.lab_l(40.4, 22, 23.0, "મેલ્ટિંગ ઝોન")
    g.lab_l(40.4, 27, 31.0, "ઓક્સિડાઇઝિંગ ઝોન")
    g.lab_l(34, 31, 39.0, "સ્લેગ હોલ")
    # labels right
    g.lab_r(46, 2.5, 4.0, "ચિમની")
    g.lab_r(64.5, 11.5, 10.5, "ચાર્જિંગ ડોર")
    g.lab_r(57.8, 16.5, 17.5, "રિડ્યુસિંગ ઝોન")
    g.lab_r(57.8, 33, 24.5, "વેલ (પિગ આયર્ન)")
    g.lab_r(64.5, 34.5, 31.5, "ટેપ-હોલ")
    g.txt(50, 42.5, "કોક + ચૂનાનું પથરું + સ્ક્રેપ ઉપરથી ભરાય", 5.6, GREY)


def centrifugal(g: G):
    g.rect(30, 33, 34, 3, 0.5)
    g.ellipse(47, 20, 12.5, 8, 0.6)
    g.ellipse(47, 20, 9, 5.6, 0.3, MID)
    g.ellipse(47, 20, 7, 4.2, 0.45, RED, fill=WARM2)
    g.circle(38, 32, 2.6, 0.45, INK, fill=LIGHT)
    g.circle(56, 32, 2.6, 0.45, INK, fill=LIGHT)
    g.arc(47, 20, 11, 195, 250, 0.35, SAFF)
    g.rect(63, 27, 9, 7, 0.45)
    g.txt(67.5, 31.2, "મોટર", 5.4, INK)
    g.line(59.5, 30, 63, 30, 0.45)
    # ladle
    g.poly([(40, 2.5), (47, 2.5), (45.5, 6.5), (41.5, 6.5)], fill=LIGHT)
    g.line(43.5, 6.5, 44.5, 10, 0.4)
    g.lab_l(43, 5, 5.0, "પોરિંગ લેડલ")
    g.lab_l(35, 20, 14.0, "ફરતું મોલ્ડ")
    g.lab_l(38, 32, 24.0, "સપોર્ટ રોલર")
    g.lab_r(56, 12, 8.0, "રોટેશન (N rpm)")
    g.lab_r(56, 26, 20.0, "ધાતુની સપાટી")
    g.lab_r(47, 37.5, 30.0, "બેઝ / ફાઉન્ડેશન")
    g.txt(47, 42.0, "મોલ્ડ ફરે » કેન્દ્રત્યાગી બળથી ધાતુ દિવાલ પર ભરાય", 5.6, GREY)


def die_casting(g: G):
    g.rect(30, 38, 44, 3, 0.45)
    g.rect(58, 12, 9, 26, 0.55)
    g.rect(67, 12, 9, 26, 0.55)
    g.poly([(61, 16), (73, 16), (73, 30), (61, 30)], fill=WARM)
    g.txt(67, 23.8, "કેવિટી", 5.2, (120, 60, 10))
    g.poly([(36, 24), (36, 36), (56, 36), (56, 25), (58, 21)], w=0.5)
    g.line(36, 24, 56, 24, 0.5)
    g.rect(31, 18, 4.5, 11, 0.45)
    g.rect(30, 15, 7, 3, 0.4)
    g.rect(36, 24, 20, 12, 0.45, fill=WARM2)
    g.txt(46, 30.5, "મોલ્ટન મેટલ", 5.0, (120, 60, 10))
    g.line(76, 20, 82, 20, 0.5)
    g.line(76, 26, 82, 26, 0.5)
    g.line(82, 16, 82, 30, 0.5)
    g.lab_l(33, 20, 8.0, "પ્લંજર")
    g.lab_l(44, 33, 17.0, "ગૂસનેક + પોટ")
    g.lab_l(58, 21, 26.0, "નોઝલ")
    g.lab_r(61, 13, 7.0, "સ્થિર ડાઇ")
    g.lab_r(72, 13, 15.5, "મૂવિંગ ડાઇ")
    g.lab_r(82, 23, 25.0, "ઇજેક્ટર પિન")
    g.lab_r(73, 29, 33.5, "દબાણથી ભરાય")
    g.txt(50, 42.5, "હોટ ચેમ્બર ડાઇ કાસ્ટિંગ", 5.8, NAVY)


def investment(g: G):
    # 1 wax tree
    g.line(34, 38, 34, 12, 0.6)
    for v in (15, 21, 27, 33):
        g.line(34, v, 29, v - 1, 0.4)
        g.line(34, v, 39, v - 1, 0.4)
        g.circle(28.2, v - 1, 1.5, 0.35, SAFF, fill=WARM)
        g.circle(39.8, v - 1, 1.5, 0.35, SAFF, fill=WARM)
    g.rect(30, 38, 8, 2, 0.4)
    g.txt(34, 43.5, "1. વેક્સ ટ્રી", 5.6, NAVY)
    # 2 shell
    g.poly([(48, 10), (48, 38), (60, 38), (60, 10)], w=0.55)
    g.poly([(50.5, 10), (50.5, 35.5), (57.5, 35.5), (57.5, 10)], w=0.22, color=MID)
    g.line(48, 10, 60, 10, 0.55)
    g.txt(54, 22, "શેલ", 5.2, NAVY)
    g.txt(54, 43.5, "2. સિરામિક શેલ", 5.6, NAVY)
    # 3 pour
    g.poly([(70, 10), (70, 38), (82, 38), (82, 10)], w=0.55)
    g.rect(72, 11.5, 8, 8, 0.4, fill=WARM2)
    g.txt(76, 16.4, "ધાતુ", 5.0, (120, 60, 10))
    g.line(76, 10, 76, 11.5, 0.4)
    g.txt(76, 43.5, "3. પોરિંગ", 5.6, NAVY)
    g.arrow(41, 25, 46, 25, 0.4, GREY)
    g.arrow(63, 25, 68, 25, 0.4, GREY)
    g.lab_l(28.2, 12, 8.0, "વેક્સ પેટર્ન")
    g.lab_r(82, 12, 6.0, "વેક્સ બહાર")
    g.lab_r(82, 30, 26.0, "કેવિટી ખાલી")


def casting_defects(g: G):
    def panel(u0, lab):
        g.rect(u0, 6, 22, 22, 0.45)
        g.txt(u0 + 11, 32.5, lab, 5.6, NAVY)

    panel(2, "બ્લોહોલ")
    for (u, v, r) in [(7, 11, 1.4), (13, 16, 1.0), (18, 10, 0.7), (10, 21, 0.9)]:
        g.circle(u, v, r, 0.4, INK, fill=WHITE)
    g.txt(13, 36.5, "ગેસ ફસાય", 4.8, GREY)

    panel(26, "મિસરન")
    g.poly([(29, 8), (29, 26), (44, 26), (44, 19), (37, 19), (37, 23), (31, 23)])
    g.tag(36, 12, "અધૂરું ભરાયું", 4.8, RED)
    g.txt(37, 36.5, "ધાતુ ઠંડી પડી", 4.8, GREY)

    panel(50, "શ્રિન્કેજ")
    g.poly([(56, 9), (64, 15), (56, 21)], fill=LIGHT)
    g.tag(61, 27.5, "સંકોચાઈને ખાલી", 4.8, RED)
    g.txt(61, 36.5, "ઠંડા થતાં સંકોચો", 4.8, GREY)

    panel(74, "ફિન")
    g.rect(77, 10, 16, 14, 0.45)
    for i in range(4):
        g.line(80 + i * 4, 10, 80 + i * 4, 7, 0.35)
        g.line(80 + i * 4, 24, 80 + i * 4, 27, 0.35)
    g.txt(85, 36.5, "મોલ્ડ છેડેથી ધાતુ", 4.8, GREY)


def gating_types(g: G):
    def one(u0, kind, lab, note):
        g.rect(u0, 8, 20, 24, 0.45)
        g.line(u0, 20, u0 + 20, 20, 0.22, SAFF, dash=0.8)
        g.line(u0 + 4, 8, u0 + 4, 16, 0.45)
        if kind == "top":
            g.line(u0 + 4, 16, u0 + 13, 10, 0.45)
            g.rect(u0 + 11, 10, 7, 9, 0.4)
        elif kind == "bottom":
            g.line(u0 + 4, 16, u0 + 4, 29, 0.45)
            g.line(u0 + 4, 29, u0 + 11, 29, 0.45)
            g.rect(u0 + 11, 10, 7, 19, 0.4)
        else:
            g.line(u0 + 4, 16, u0 + 11, 20, 0.45)
            g.rect(u0 + 11, 12, 7, 15, 0.4)
        g.txt(u0 + 10, 36.0, lab, 5.6, NAVY)
        g.txt(u0 + 10, 40.5, note, 4.8, GREY)

    one(4, "top", "ટોપ ગેટ", "ઝડપી, ટર્બ્યુલન્સ વધુ")
    one(30, "bottom", "બોટમ ગેટ", "શાંત ભરાવો, સારી સપાટી")
    one(56, "part", "પાર્ટિંગ લાઇન ગેટ", "સૌથી વધુ વપરાય")
    g.txt(90, 20, "લાલ ડેશ =", 5.2, SAFF, align="L")
    g.txt(90, 24.5, "પાર્ટિંગ લાઇન", 5.2, SAFF, align="L")


def pattern_allowances(g: G):
    # small blocks: shrinkage / draft / machining / shake
    g.rect(4, 10, 16, 12, 0.45, fill=WARM)
    g.txt(12, 26, "શ્રિન્કેજ", 5.4, NAVY)
    g.txt(12, 30.5, "મોટું બનાવો", 4.8, GREY)
    g.poly([(26, 10), (36, 10), (34, 22), (28, 22)], fill=LIGHT)
    g.line(28, 22, 28, 25, 0.4)
    g.txt(31, 30.5, "ડ્રાફ્ટ (ટેપર)", 5.4, NAVY)
    g.txt(31, 34.5, "બહાર કાઢવા", 4.8, GREY)
    g.rect(42, 12, 14, 9, 0.45, fill=LIGHT)
    g.line(42, 12, 42, 21, 0.25, SAFF, dash=0.7)
    g.txt(49, 26, "મશીનિંગ", 5.4, NAVY)
    g.txt(49, 30.5, "વધારાની ધાતુ", 4.8, GREY)
    g.rect(60, 12, 14, 9, 0.45)
    g.rect(60, 15, 14, 3, 0.3, fill=WARM2)
    g.txt(67, 26, "શેક / કેમ્પર", 5.4, NAVY)
    g.txt(67, 30.5, "સરળ બેસે", 4.8, GREY)
    g.txt(50, 2.5, "પેટર્ન એલાઉન્સના પ્રકાર", 5.8, NAVY)
    g.txt(50, 40.5, "દરેક એલાઉન્સ પેટર્નને કાસ્ટિંગ કરતાં મોટી બનાવે", 5.4, GREY)


# =====================================================================  UNIT 2
def arc_welding(g: G):
    g.rect(26, 24, 16, 13, 0.5)
    g.txt(34, 30, "AC/DC", 6.0, INK, True)
    g.txt(34, 34.5, "વેલ્ડિંગ સપ્લાય", 4.8, GREY)
    g.line(42, 27, 54, 19, 0.5)
    g.line(42, 36, 55, 39, 0.5, GREY)
    g.poly([(54, 15), (62, 17), (61, 21), (53, 19)], fill=LIGHT)
    g.line(57.5, 19, 60, 30, 0.9)
    g.rect(50, 30, 26, 3, 0.5)
    g.line(50, 33, 76, 33, 0.22, MID)
    for i in range(6):
        g.line(59.4 + i * 0.8, 29.8, 60.1 + i * 0.8, 28.4, 0.2, SAFF)
    g.ellipse(64, 29.7, 4.2, 1.2, 0.3, RED, fill=HOT)
    g.poly([(60, 33), (60, 37), (66, 37)], w=0.45)
    g.lab_l(57.5, 17, 8.0, "ઇલેક્ટ્રોડ હોલ્ડર")
    g.lab_l(59.5, 24, 16.0, "ઇલેક્ટ્રોડ (કન્ઝ્યુમેબલ)")
    g.lab_l(61.5, 29, 24.0, "આર્ક")
    g.lab_l(34, 29, 32.0, "પાવર સોર્સ")
    g.lab_r(68, 29.7, 8.0, "વેલ્ડ પૂલ / બીડ")
    g.lab_r(74, 31.6, 16.0, "વર્ક-પીસ")
    g.lab_r(64, 37, 24.0, "અર્થ ક્લેમ્પ")
    g.lab_r(56, 37.5, 32.0, "રિટર્ન કેબલ")
    g.txt(50, 42.0, "(+) ઇલેક્ટ્રોડ અથવા (−) — પોલેરિટી પ્રમાણે", 5.4, GREY)


def tig(g: G):
    g.rect(26, 22, 7, 18, 0.45, radius=1.4)
    g.rect(28, 19, 3, 3, 0.4)
    g.line(29.5, 19, 29.5, 15, 0.4)
    g.line(29.5, 15, 50, 11, 0.4, GREY)
    g.poly([(48, 10), (58, 13), (56, 18), (46, 15)], fill=LIGHT)
    g.line(56, 16, 58, 27, 0.5)
    g.poly([(53, 18), (50, 27), (55, 28), (58, 19)], w=0.4)
    g.rect(46, 29, 30, 3, 0.5)
    g.ellipse(59, 28.9, 4.2, 1.2, 0.3, RED, fill=HOT)
    g.line(70, 12, 60, 28, 0.6)
    g.lab_l(29.5, 28, 7.0, "આર્ગોન સિલિન્ડર")
    g.lab_l(29.5, 17, 15.0, "ફ્લોમીટર / રેગ્યુલેટર")
    g.lab_l(52, 26, 23.0, "સિરામિક નોઝલ")
    g.lab_l(55, 18, 31.0, "ટંગસ્ટન ઇલેક્ટ્રોડ")
    g.lab_r(58, 27, 7.0, "આર્ક")
    g.lab_r(70, 12, 15.0, "ફિલર રોડ")
    g.lab_r(66, 30.5, 23.0, "વેલ્ડ પૂલ")
    g.lab_r(72, 32, 31.0, "વર્ક-પીસ")
    g.txt(50, 42.0, "નોન-કન્ઝ્યુમેબલ ઇલેક્ટ્રોડ + શિલ્ડિંગ ગેસ (GTAW)", 5.4, GREY)


def mig(g: G):
    g.circle(31, 12, 5.2, 0.45, INK, fill=LIGHT)
    g.circle(31, 12, 1.6, 0.35)
    g.rect(38, 8, 12, 8, 0.45)
    g.txt(44, 12.8, "વાયર ફીડ", 4.8, INK)
    g.line(36, 12, 38, 12, 0.4, GREY)
    g.poly([(48, 12), (60, 10.5), (61, 15.5), (49, 17)], fill=LIGHT)
    g.line(60, 15, 61, 27, 0.9)
    g.poly([(58, 17), (56, 27), (61, 27), (63, 17)], w=0.4)
    g.rect(26, 27, 7, 12, 0.45, radius=1.2)
    g.line(29.5, 27, 52, 20, 0.35, GREY)
    g.rect(49, 29, 27, 3, 0.5)
    g.ellipse(61, 28.9, 4.4, 1.2, 0.3, RED, fill=HOT)
    g.lab_l(31, 7, 5.0, "વાયર સ્પૂલ")
    g.lab_l(29.5, 32, 13.0, "શિલ્ડિંગ ગેસ")
    g.lab_l(60, 22, 21.0, "કન્ટેક્ટ ટ્યુબ + વાયર")
    g.lab_l(56, 22, 30.0, "ગેસ નોઝલ")
    g.lab_r(64, 29, 7.0, "આર્ક")
    g.lab_r(76, 31, 15.0, "વર્ક-પીસ")
    g.lab_r(61, 15, 23.0, "ટોર્ચ")
    g.lab_r(44, 8, 31.0, "સતત વાયર ફીડ")
    g.txt(50, 42.0, "કન્ઝ્યુમેબલ વાયર ઇલેક્ટ્રોડ + ગેસ (GMAW)", 5.4, GREY)


def gas_welding_setup(g: G):
    g.rect(26, 20, 7.5, 18, 0.45, radius=1.2)
    g.rect(37, 20, 7.5, 18, 0.45, radius=1.2)
    g.circle(29.75, 17, 2.0, 0.4, INK, fill=LIGHT)
    g.circle(40.75, 17, 2.0, 0.4, INK, fill=LIGHT)
    g.line(29.75, 20, 57, 25, 0.4)
    g.line(40.75, 20, 57, 27.5, 0.4, GREY)
    g.poly([(56, 23), (68, 19.5), (69.5, 25), (57.5, 28.5)], fill=LIGHT)
    g.line(68, 25, 70.5, 29, 0.8)
    g.rect(48, 32, 27, 3, 0.5)
    g.ellipse(64, 31.9, 4.2, 1.2, 0.3, RED, fill=HOT)
    g.poly([(70.5, 29), (68.6, 31.6), (70.5, 33.2), (72.4, 31.6)], fill=WARM)
    g.lab_l(29.75, 26, 7.0, "ઓક્સિજન સિલિન્ડર")
    g.lab_l(40.75, 26, 15.0, "એસિટિલિન સિલિન્ડર")
    g.lab_l(29.75, 17, 23.0, "રેગ્યુલેટર (2)")
    g.lab_l(66, 22, 31.0, "ટોર્ચ + ટિપ")
    g.lab_r(70.5, 31, 7.0, "જ્યોત")
    g.lab_r(75, 32, 15.0, "વર્ક-પીસ")
    g.lab_r(52, 26, 23.0, "હોઝ (O2 / C2H2)")
    g.lab_r(45, 32, 31.0, "રિટર્ન કેબલ નહીં")
    g.txt(50, 5.5, "ઓક્સી-એસિટિલિન ગેસ વેલ્ડિંગ સેટ-અપ", 5.8, NAVY)


def flames(g: G):
    def flame(u0, lab, desc, kind):
        cx = u0 + 9
        g.poly([(cx - 4.6, 30), (cx, 8), (cx + 4.6, 30)], w=0.45)
        g.line(cx - 4.6, 30, cx + 4.6, 30, 0.45)
        g.poly([(cx - 1.7, 30), (cx, 18), (cx + 1.7, 30)], w=0.4)
        if kind == "ox":
            g.poly([(cx - 0.7, 30), (cx, 22.5), (cx + 0.7, 30)], w=0.3, color=SAFF)
        if kind == "carb":
            g.line(cx - 2.6, 24, cx + 2.6, 24, 0.3, SAFF)
            g.line(cx - 3.1, 26.5, cx + 3.1, 26.5, 0.3, SAFF)
        g.txt(cx, 36.0, lab, 5.6, NAVY)
        g.txt(cx, 40.5, desc, 4.8, GREY)

    flame(4, "ન્યુટ્રલ", "O2 : C2H2 = 1 : 1", "neutral")
    flame(36, "ઓક્સિડાઇઝિંગ", "વધુ ઓક્સિજન", "ox")
    flame(68, "કાર્બ્યુરાઇઝિંગ", "વધુ એસિટિલિન", "carb")
    g.tag(8.6, 20, "આંતરિક કોન", 4.6)
    g.tag(20, 12, "બાહ્ય પર્દો", 4.6)
    g.txt(50, 4.0, "ઓક્સી-એસિટિલિન જ્યોતના ત્રણ પ્રકાર", 5.8, NAVY)


def spot_welding(g: G):
    g.rect(30, 5, 30, 8, 0.5)
    g.txt(45, 10.3, "ટ્રાન્સફોર્મર", 5.2, INK)
    g.poly([(32, 13), (38, 13), (40, 24), (36, 25)], w=0.9)
    g.poly([(58, 13), (52, 13), (50, 24), (54, 25)], w=0.9)
    g.line(38, 24, 40, 31, 1.8)
    g.line(52, 24, 50, 31, 1.8)
    g.rect(34, 31, 22, 1.8, 0.4, fill=LIGHT)
    g.rect(34, 32.8, 22, 1.8, 0.4, fill=WARM)
    g.ellipse(45, 32.4, 3.0, 1.4, 0.3, RED, fill=HOT)
    g.arrow(45, 21, 45, 28, 0.4, SAFF)
    g.lab_l(36, 20, 8.0, "કોપર ઇલેક્ટ્રોડ")
    g.lab_l(60, 8, 16.0, "ટ્રાન્સફોર્મર")
    g.lab_l(38, 33, 24.0, "ઉપરની શીટ")
    g.lab_l(36, 37, 32.0, "નીચેની શીટ")
    g.lab_r(50, 20, 8.0, "દબાણ (F)")
    g.lab_r(54, 31, 16.0, "બીજો ઇલેક્ટ્રોડ")
    g.lab_r(55, 32.4, 24.0, "વેલ્ડ નગેટ")
    g.lab_r(44, 37, 32.0, "વર્ક-પીસ")
    g.txt(50, 42.0, "I = હજારો એમ્પિયર, t = 0.1–0.5 સેકન્ડ", 5.4, GREY)


def seam_welding(g: G):
    g.circle(40, 20, 6.4, 0.6, INK, fill=LIGHT)
    g.circle(40, 20, 1.5, 0.35)
    g.circle(66, 20, 6.4, 0.6, INK, fill=LIGHT)
    g.circle(66, 20, 1.5, 0.35)
    g.rect(30, 26.6, 46, 1.8, 0.4, fill=LIGHT)
    g.rect(30, 28.4, 46, 1.8, 0.4, fill=WARM)
    for i in range(5):
        g.ellipse(40 + i * 8, 28.2, 2.0, 1.1, 0.25, RED, fill=HOT)
    g.arrow(26, 28.2, 30, 28.2, 0.4, GREY)
    g.lab_l(40, 13.6, 8.0, "રોલર ઇલેક્ટ્રોડ")
    g.lab_l(30, 27.5, 17.0, "શીટ")
    g.lab_l(40, 28.2, 26.0, "નગેટની લાઇન")
    g.lab_r(66, 13.6, 8.0, "બીજો રોલર")
    g.lab_r(74, 29.2, 17.0, "બહાર નીકળતી સીમ")
    g.lab_r(56, 32, 26.0, "શીટ ખસે » સતત વેલ્ડ")
    g.txt(50, 42.0, "સીમ વેલ્ડિંગ (Resistance seam welding)", 5.6, NAVY)


def thermit(g: G):
    g.poly([(40, 6), (36, 24), (56, 24), (52, 6)], fill=(246, 244, 240))
    g.txt(46, 13, "થર્મિટ મિક્સ", 5.2, INK)
    g.txt(46, 17.5, "Fe2O3 + Al", 4.8, GREY)
    g.line(46, 6, 46, 2.5, 0.45)
    g.txt(46, 1.5, "ઇગ્નાઇટર", 4.8, INK)
    g.poly([(34, 28), (34, 40), (64, 40), (64, 28)], w=0.5)
    g.rect(26, 31, 8, 7, 0.45)
    g.rect(64, 31, 8, 7, 0.45)
    g.ellipse(46, 35, 6.5, 3.0, 0.35, RED, fill=HOT)
    g.line(46, 24, 46, 32, 0.5)
    g.lab_l(46, 24, 8.0, "ટેપ હોલ")
    g.lab_l(34, 31, 17.0, "રેલ (સ્ટીલ)")
    g.lab_l(40, 12, 26.0, "ક્રુસિબલ")
    g.lab_l(34, 37, 34.0, "મોલ્ડ બોક્સ")
    g.lab_r(72, 31, 8.0, "બીજો રેલ છેડો")
    g.lab_r(52, 35, 17.0, "મોલ્ટન સ્ટીલ")
    g.lab_r(54, 6, 26.0, "ઇગ્નાઇટર")
    g.lab_r(46, 21, 34.0, "મેગ્નેશિયમ લાઇનિંગ")
    g.txt(50, 42.5, "રેલ જોડવા માટે સૌથી યોગ્ય પ્રક્રિયા", 5.4, GREY)


def weld_joints(g: G):
    def base(u0, label, kind):
        g.line(u0, 14, u0 + 12, 14, 0.6)
        g.line(u0, 14, u0, 18, 0.6)
        g.line(u0 + 12, 14, u0 + 12, 18, 0.6)
        if kind == "butt":
            g.line(u0 + 6, 14, u0 + 6, 18, 0.45)
            g.rect(u0 + 12, 15, 8, 1.6, 0.45, fill=LIGHT)
        elif kind == "lap":
            g.rect(u0 + 6, 12.6, 10, 1.6, 0.45, fill=LIGHT)
        elif kind == "T":
            g.rect(u0 + 4, 6, 3.4, 8, 0.45, fill=LIGHT)
        elif kind == "corner":
            g.line(u0 + 12, 14, u0 + 15, 6, 0.45)
        else:
            g.rect(u0 + 12, 10, 8, 4, 0.45, fill=LIGHT)
        g.txt(u0 + 7, 24, label, 5.2, NAVY)

    base(3, "બટ જોઇન્ટ", "butt")
    base(23, "લેપ જોઇન્ટ", "lap")
    base(43, "T જોઇન્ટ", "T")
    base(63, "કોર્નર જોઇન્ટ", "corner")
    base(83, "એજ જોઇન્ટ", "edge")
    g.txt(50, 31, "દરેક જોઇન્ટમાં વેલ્ડ લાઇન (ગાઢ) દર્શાવેલી છે", 5.2, GREY)


# =====================================================================  UNIT 3
def rolling(g: G):
    g.circle(50, 15, 6.6, 0.6, INK, fill=LIGHT)
    g.circle(50, 30, 6.6, 0.6, INK, fill=LIGHT)
    g.circle(50, 15, 1.5, 0.35)
    g.circle(50, 30, 1.5, 0.35)
    g.rect(28, 20.2, 22, 4.6, 0.4, fill=WARM)
    g.rect(50, 21.2, 22, 2.6, 0.4, fill=WARM2)
    g.rect(72, 21.7, 10, 1.6, 0.4, fill=HOT)
    g.arrow(28, 28, 46, 28, 0.4, INK)
    g.arc(50, 15, 9, 145, 215, 0.35, SAFF)
    g.arc(50, 30, 9, 325, 395, 0.35, SAFF)
    g.lab_l(50, 8.4, 6.0, "ઉપરનો રોલ")
    g.lab_l(28, 22.5, 14.0, "સ્ટોક (જાડો)")
    g.lab_l(40, 28, 23.0, "ફીડ દિશા")
    g.lab_l(50, 36.6, 32.0, "નીચેનો રોલ")
    g.lab_r(71, 22.5, 7.0, "પ્રોડક્ટ (પાતળો)")
    g.lab_r(66, 21.2, 16.0, "થિનિંગ ઝોન")
    g.lab_r(56, 15, 25.0, "રોલ ફરવાની દિશા")
    g.lab_r(50, 21.2, 34.0, "રોલ ગેપ")
    g.txt(50, 41.5, "ઘર્ષણથી સ્ટોક ખેંચાય » જાડાઈ ઘટે, લંબાઈ વધે", 5.4, GREY)


def rolling_mills(g: G):
    def mill(u0, label, rolls):
        g.rect(u0, 6, 16, 26, 0.4)
        for (v, r) in rolls:
            g.circle(u0 + 8, v, r, 0.5, INK, fill=LIGHT)
        g.txt(u0 + 8, 36.5, label, 5.2, NAVY)

    mill(4, "2-હાઇ", [(12, 4.2), (26, 4.2)])
    mill(26, "3-હાઇ", [(10, 3.6), (19, 3.6), (28, 3.6)])
    mill(48, "4-હાઇ", [(9, 2.2), (14, 2.2), (24, 2.2), (29, 2.2)])
    mill(70, "ક્લસ્ટર", [(11, 3.0), (15, 2.0), (24, 3.0), (28, 2.0)])
    g.txt(50, 42.0, "ક્લસ્ટર: 2 મોટા બેક-અપ રોલ + 2 નાના વર્ક રોલ", 5.2, GREY)


def forging(g: G):
    # open die (left)
    g.rect(6, 6, 18, 4.5, 0.45, fill=LIGHT)
    g.line(15, 10.5, 15, 14, 0.5)
    g.rect(6, 14, 18, 2.6, 0.45, fill=WARM)
    g.rect(6, 16.6, 18, 4, 0.45, fill=LIGHT)
    g.rect(3, 20.6, 24, 5, 0.5)
    g.arrow(15, 2, 15, 5, 0.4, SAFF)
    g.txt(15, 1.0, "હેમર", 4.8, INK)
    g.txt(15, 30, "ઓપન ડાઇ", 5.4, NAVY)
    g.txt(15, 27, "એન્વિલ", 4.8, INK)
    g.txt(15, 34.5, "સાદા આકાર", 4.8, GREY)
    # closed die (right)
    g.poly([(38, 6), (38, 11), (44, 13), (56, 13), (62, 11), (62, 6)], w=0.45)
    g.poly([(38, 26), (38, 21), (44, 19), (56, 19), (62, 21), (62, 26)], w=0.45)
    g.line(36, 6, 64, 6, 0.45)
    g.line(36, 26, 64, 26, 0.45)
    g.line(36, 13, 38, 13, 0.3)
    g.line(62, 13, 64, 13, 0.3)
    g.txt(50, 30, "ક્લોઝ્ડ (ડ્રોપ) ડાઇ", 5.4, NAVY)
    g.txt(50, 34.5, "ચોક્કસ આકાર + ફ્લેશ", 4.8, GREY)
    g.lab_r(50, 13, 8.0, "ફ્લેશ લાઇન")
    g.lab_r(50, 8, 16.5, "ઉપરનો ડાઇ")
    g.lab_r(50, 23, 24.5, "નીચેનો ડાઇ")
    g.lab_r(50, 19, 32.0, "કેવિટી (બોલ્ટ/રોડ)")
    g.lab_l(15, 15, 12.0, "વર્ક-પીસ (ગરમ)")


def extrusion(g: G):
    # forward
    g.rect(24, 8, 24, 10, 0.5)
    g.rect(26, 10, 7, 6, 0.45, fill=LIGHT)
    g.rect(33, 10, 11, 6, 0.45, fill=WARM)
    g.arrow(26, 13, 33, 13, 0.4, SAFF)
    g.poly([(48, 8), (48, 11), (51, 11), (51, 8)], w=0.45)
    g.poly([(48, 18), (48, 15), (51, 15), (51, 18)], w=0.45)
    g.line(48, 11, 48, 15, 0.45)
    g.rect(51, 12, 13, 1.8, 0.4, fill=HOT)
    g.arrow(64, 16, 70, 16, 0.35, SAFF)
    g.txt(36, 5.5, "ફોરવર્ડ એક્સટ્રુઝન", 5.4, NAVY)
    # backward
    g.rect(24, 24, 24, 10, 0.5)
    g.rect(41, 25, 7, 8, 0.45, fill=WARM)
    g.rect(30, 26, 5, 6, 0.45, fill=LIGHT)
    g.line(29, 25.6, 41, 25.6, 0.4)
    g.arrow(41, 32, 35, 32, 0.4, SAFF)
    g.poly([(41, 29), (41, 33), (43.4, 33), (43.4, 29)], w=0.45)
    g.txt(36, 40.5, "બેકવર્ડ એક્સટ્રુઝન", 5.4, NAVY)
    g.lab_l(24, 13, 8.0, "રેમ + કન્ટેનર")
    g.lab_l(38, 13, 17.0, "બિલેટ")
    g.lab_l(49.5, 10, 26.0, "ડાઇ")
    g.lab_l(43, 29, 35.0, "ડાઇ (સ્થિર)")
    g.lab_r(57, 13, 8.0, "એક્સટ્રુડેડ પ્રોડક્ટ")
    g.lab_r(64, 12.9, 17.0, "પ્રોડક્ટ બહાર")
    g.lab_r(48, 27, 26.0, "રેમ સ્થિર")
    g.lab_r(38, 32, 35.0, "પ્રોડક્ટ રેમની વિરુદ્ધ")


def wire_drawing(g: G):
    # die block
    g.poly([(44, 12), (50, 15), (50, 29), (44, 32)], fill=LIGHT)
    # thick wire entering
    g.rect(16, 20.4, 28, 3.2, 0.4, fill=WARM)
    # thin wire leaving
    g.rect(50, 21.2, 22, 1.6, 0.4, fill=HOT)
    # capstan drum
    g.circle(78, 22, 6.5, 0.55, INK, fill=LIGHT)
    g.circle(78, 22, 2.0, 0.35)
    # pull arrow
    g.arrow(70, 33, 75, 29, 0.35, SAFF)
    # dims
    g.dim(20, 15.5, 20, 20.4, "d1")
    g.dim(62, 16.5, 62, 21.2, "d2")
    # labels (top row, short words, no overlap)
    g.txt(14, 6.5, "જાડો વાયર", 6.2, INK, False, "L")
    g.txt(52, 6.5, "ડાઇ (કોનિકલ)", 6.2, INK, False, "L")
    g.txt(74, 10.5, "પાતળો વાયર", 6.2, INK, False, "R")
    g.txt(80, 35.5, "કેપ્સ્ટન ડ્રમ", 6.2, INK, False, "C")
    g.txt(58, 35.5, "પુલિંગ બળ", 6.0, SAFF, False, "C")
    # leaders
    for (u, v1, v2) in ((26, 8.0, 19.6), (58, 8.0, 12.0), (70, 21.0, 20.4)):
        g.line(u, v1, u, v2, 0.18, GREY)
    g.line(78, 28.5, 78, 33.0, 0.18, GREY)
    g.txt(50, 41.0, "દરેક પાસમાં વ્યાસ ઘટે, લંબાઈ વધે — કોલ્ડ વર્કિંગ", 5.4, GREY)


def blasted_sheet(g: G):
    g.rect(28, 8, 20, 5, 0.5)
    g.rect(26, 13, 24, 5, 0.45, fill=LIGHT)
    g.rect(26, 20, 7, 7, 0.45)
    g.rect(43, 20, 7, 7, 0.45)
    g.arrow(38, 1.5, 38, 7, 0.4, SAFF)
    g.txt(38, 12.5, "શીટ", 4.6, INK)
    g.lab_l(38, 10, 6.0, "પંચ")
    g.lab_l(30, 15, 14.0, "શીટ મેટલ")
    g.lab_l(29, 24, 22.0, "ડાઇ")
    g.txt(56, 12, "બ્લેન્કિંગ = પ્રોડક્ટનો આકાર કાપવો", 5.4, INK, align="L")
    g.txt(56, 16.5, "પંચિંગ = શીટમાં છિદ્ર પાડવું", 5.4, INK, align="L")
    g.txt(56, 21, "શીયરિંગ = સીધી લાઇનમાં કાપવું", 5.4, INK, align="L")
    g.lab_r(44, 4, 28.0, "પ્રેસ બળ")
    g.txt(50, 40.0, "બ્લેન્કિંગ / પંચિંગ / શીયરિંગ", 5.6, NAVY)


# =====================================================================  UNIT 4
def injection_moulding(g: G):
    g.rect(26, 14, 26, 9, 0.5, fill=(246, 246, 248))
    g.line(28, 18.5, 50, 18.5, 0.45)
    for i in range(7):
        u = 30 + i * 2.8
        g.line(u, 14.5, u + 1.2, 22.5, 0.2, GREY)
    g.poly([(32, 4), (38, 4), (37.4, 14), (32.6, 14)])
    g.txt(35, 2.8, "હોપર", 4.8, INK)
    for i in range(3):
        g.rect(29 + i * 8, 23, 5, 2, 0.3, fill=HOT)
    g.poly([(52, 16), (56, 17.2), (56, 20), (52, 21.5)], fill=WARM2)
    g.rect(56, 11, 9, 15, 0.5)
    g.rect(65, 11, 9, 15, 0.5)
    g.poly([(59, 14.5), (71, 14.5), (71, 22.5), (59, 22.5)], fill=WARM)
    g.line(74, 18, 79, 18, 0.6)
    g.lab_l(35, 18.5, 6.0, "સ્ક્રુ + બેરલ")
    g.lab_l(28, 24, 13.0, "હીટર")
    g.lab_l(54, 18.5, 20.0, "નોઝલ")
    g.lab_l(56, 12, 28.0, "મૂવિંગ પ્લેટન")
    g.lab_r(65, 12, 7.0, "ફિક્સ્ડ પ્લેટન")
    g.lab_r(71, 18, 15.0, "મોલ્ડ કેવિટી")
    g.lab_r(79, 19, 23.0, "ક્લેમ્પિંગ યુનિટ")
    g.lab_r(56, 24, 31.0, "હીટર બેન્ડ")
    g.txt(50, 41.5, "સ્ક્રુ પાછળ જાય » પ્લાસ્ટિક પિગળે » આગળ ધકેલે » કેવિટી ભરાય", 5.2, GREY)


def blow_moulding(g: G):
    g.rect(26, 12, 12, 7, 0.45, fill=LIGHT)
    g.txt(32, 23, "એક્સટ્રુડર", 4.8, INK)
    g.line(38, 15.5, 45, 15.5, 0.5)
    g.line(45, 15.5, 45, 17, 0.5)
    g.poly([(43.6, 17), (46.4, 17), (46.4, 31), (43.6, 31)], fill=WARM2)
    g.poly([(50, 8), (47.5, 13), (47.5, 31), (50, 35), (56, 35), (56, 8)])
    g.poly([(66, 8), (68.5, 13), (68.5, 31), (66, 35), (60, 35), (60, 8)])
    g.line(56, 8, 60, 8, 0.35)
    g.line(56, 35, 60, 35, 0.35)
    g.arrow(58, 2.5, 58, 11, 0.4, SAFF)
    g.lab_l(45, 24, 8.0, "પેરિસન (ટ્યુબ)")
    g.lab_l(32, 15, 16.0, "એક્સટ્રુડર")
    g.lab_l(50, 20, 24.0, "મોલ્ડનો ઉપરનો અર્ધો")
    g.lab_l(47.5, 32, 32.0, "મોલ્ડનો નીચેનો અર્ધો")
    g.lab_r(58, 4, 6.0, "એર બ્લો (હવા)")
    g.lab_r(68.5, 20, 14.0, "મોલ્ડ દિવાલ")
    g.lab_r(64, 35, 22.0, "પ્રોડક્ટનો આકાર")
    g.txt(50, 41.5, "હવાના દબાણથી પેરિસન ફૂલે » મોલ્ડનો આકાર લે (PET બોટલ)", 5.2, GREY)


def compression_moulding(g: G):
    g.rect(32, 2, 26, 3, 0.45)
    g.rect(32, 36, 26, 3, 0.45)
    g.line(45, 5, 45, 10, 1.2)
    g.line(45, 31, 45, 36, 1.2)
    g.rect(30, 10, 30, 6, 0.5, fill=LIGHT)
    g.rect(30, 25, 30, 6, 0.5, fill=LIGHT)
    g.poly([(34, 16), (34, 25), (56, 25), (56, 16)], fill=WARM2)
    g.ellipse(45, 20.5, 7, 2.6, 0.3, SAFF, fill=HOT)
    g.rect(64, 8, 3, 24, 0.35, fill=HOT)
    g.arrow(45, 5.6, 45, 9, 0.4, SAFF)
    g.lab_l(30, 13, 6.0, "ઉપરનો ડાઇ")
    g.lab_l(34, 20, 14.0, "ચાર્જ (થર્મોસેટ)")
    g.lab_l(30, 28, 22.0, "નીચેનો ડાઇ")
    g.lab_l(45, 34, 30.0, "હાઇડ્રોલિક પ્રેસ")
    g.lab_r(65.5, 12, 7.0, "હીટર / સ્ટીમ")
    g.lab_r(50, 20, 15.0, "દબાણ + ગરમી")
    g.lab_r(56, 16, 23.0, "મોલ્ડ કેવિટી")
    g.lab_r(45, 37, 31.0, "ઇજેક્ટર (નીચે)")
    g.txt(50, 41.5, "150–200 °C ગરમી + દબાણ » થર્મોસેટ સેટ થાય", 5.2, GREY)


def rotational_moulding(g: G):
    g.rect(28, 10, 30, 22, 0.5, fill=(246, 244, 240))
    g.ellipse(43, 21, 8.5, 7.5, 0.55, INK)
    g.txt(43, 22, "મોલ્ડ", 4.8, INK)
    g.arc(43, 21, 10, 200, 340, 0.3, SAFF)
    g.line(22, 21, 34, 21, 0.5)
    g.line(52, 21, 64, 21, 0.5)
    g.arrow(53, 15, 56, 16.5, 0.3, SAFF)
    g.lab_l(43, 11, 6.0, "ઓવન (ગરમી)")
    g.lab_l(24, 21, 14.0, "સ્પિન્ડલ")
    g.lab_l(43, 21, 22.0, "બે અક્ષ પર ફરતું મોલ્ડ")
    g.lab_r(62, 21, 8.0, "મોટર + ગિયર")
    g.lab_r(58, 32, 17.0, "કૂલિંગ એર")
    g.lab_r(43, 34, 26.0, "ઓવનની દિવાલ")
    g.txt(50, 41.5, "પાવડર પિગળીને દિવાલ પર સમાન કોટ » ટાંકી, ડ્રમ, ટોય્સ", 5.2, GREY)


def plastic_extrusion(g: G):
    g.poly([(30, 4), (36, 4), (35.4, 14), (30.6, 14)])
    g.txt(33, 2.8, "હોપર", 4.8, INK)
    g.rect(26, 14, 26, 9, 0.5, fill=(246, 246, 248))
    g.line(28, 18.5, 50, 18.5, 0.45)
    for i in range(7):
        u = 30 + i * 2.8
        g.line(u, 14.5, u + 1.2, 22.5, 0.2, GREY)
    g.poly([(52, 16), (56.5, 17.2), (56.5, 20), (52, 21.5)], fill=WARM2)
    g.rect(57, 17, 15, 1.4, 0.4, fill=HOT)
    g.rect(57, 20, 15, 1.4, 0.4, fill=HOT)
    g.rect(59, 23, 13, 5, 0.4, fill=(232, 240, 248))
    g.rect(57, 29.5, 15, 3, 0.4, fill=HOT)
    g.lab_l(33, 18.5, 6.0, "સ્ક્રુ + બેરલ")
    g.lab_l(30.5, 23, 13.0, "હીટર")
    g.lab_l(54, 18.5, 20.0, "ડાઇ (પ્રોફાઇલ)")
    g.lab_l(59, 29.5, 27.0, "પ્રોડક્ટ (પાઇપ)")
    g.lab_r(72, 20, 7.0, "ખેંચવાનું યુનિટ")
    g.lab_r(72, 25, 15.0, "કૂલિંગ ટેન્ક")
    g.lab_r(50, 15, 23.0, "સતત ફીડ")
    g.txt(50, 41.5, "સતત ઉત્પાદન: પાઇપ, ફિલ્મ, પ્રોફાઇલ, કેબલ કવર", 5.2, GREY)


def spi_codes(g: G):
    labels = [("1", "PETE", "બોટલ"), ("2", "HDPE", "જાર"), ("3", "PVC", "પાઇપ"),
              ("4", "LDPE", "બેગ"), ("5", "PP", "કન્ટેનર"), ("6", "PS", "કપ"),
              ("7", "OTHER", "ABS/PC/Nylon")]
    for i, (num, code, use) in enumerate(labels):
        u = 6 + (i % 4) * 22
        v = 6 + (i // 4) * 17
        g.rect(u, v, 19, 13, 0.4, fill=(246, 246, 248))
        g.txt(u + 3.4, v + 7.6, num, 9.0, NAVY, True)
        g.txt(u + 10.5, v + 6.4, code, 5.0, INK)
        g.txt(u + 10.5, v + 11.0, use, 4.4, GREY)
    g.txt(50, 41.0, "1–6 = સહેલાઈથી રિસાઇકલ · 7 = અન્ય (ABS, PC, Nylon)", 5.2, GREY)


FIGURES = {
    "sand_mould": (sand_mould, 74),
    "cupola": (cupola, 78),
    "centrifugal": (centrifugal, 74),
    "die_casting": (die_casting, 74),
    "investment": (investment, 72),
    "casting_defects": (casting_defects, 68),
    "gating_types": (gating_types, 68),
    "pattern_allowances": (pattern_allowances, 64),
    "arc_welding": (arc_welding, 74),
    "tig": (tig, 74),
    "mig": (mig, 74),
    "gas_welding_setup": (gas_welding_setup, 74),
    "flames": (flames, 66),
    "spot_welding": (spot_welding, 74),
    "seam_welding": (seam_welding, 66),
    "thermit": (thermit, 74),
    "weld_joints": (weld_joints, 52),
    "rolling": (rolling, 74),
    "rolling_mills": (rolling_mills, 68),
    "forging": (forging, 66),
    "extrusion": (extrusion, 72),
    "wire_drawing": (wire_drawing, 68),
    "blasted_sheet": (blasted_sheet, 66),
    "injection_moulding": (injection_moulding, 72),
    "blow_moulding": (blow_moulding, 72),
    "compression_moulding": (compression_moulding, 72),
    "rotational_moulding": (rotational_moulding, 72),
    "plastic_extrusion": (plastic_extrusion, 68),
    "spi_codes": (spi_codes, 62),
}
