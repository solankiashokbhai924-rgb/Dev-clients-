# -*- coding: utf-8 -*-
"""Two extra figures needed by the repeat-question booklet: flywheel rim, cam types."""
import math
import figlib as F
from figlib import svg, L, P, Ci, T, Arc, Arrow, Hatch, pivot, INK, INK2, LIGHT, RED, BLUE


def flywheel_rim():
    W, H = 440, 300
    cx, cy = 196, 148
    R, r_in, hub = 106, 78, 24
    b = [Ci(cx, cy, R, 2.3), Ci(cx, cy, r_in, 2.3), Ci(cx, cy, hub, 1.8)]
    for a in range(0, 360, 60):
        x1 = cx + hub*math.cos(math.radians(a)); y1 = cy - hub*math.sin(math.radians(a))
        x2 = cx + (r_in - 2)*math.cos(math.radians(a)); y2 = cy - (r_in - 2)*math.sin(math.radians(a))
        b.append(L(x1, y1, x2, y2, 3.4, INK2))
    b.append(pivot(cx, cy, 4.2))
    # rim thickness t (between the two circles), on the upper-right
    a = math.radians(40)
    px1, py1 = cx + R*math.cos(a), cy - R*math.sin(a)
    px2, py2 = cx + r_in*math.cos(a), cy + (r_in)*math.sin(a)*0  # placeholder
    px2, py2 = cx + r_in*math.cos(a), cy - r_in*math.sin(a)
    b.append(L((px1 + px2)/2, (py1 + py2)/2, (px1 + px2)/2 + 26, (py1 + py2)/2 - 16, 0.8, RED, dash="2,2"))
    b.append(T((px1 + px2)/2 + 30, (py1 + py2)/2 - 16, "t = rim thickness", 8.5, RED, anchor="start"))
    # diameter arrow
    b.append(Arrow(cx - R, cy + 116, cx + R, cy + 116, 1.0, BLUE))
    b.append(T(cx, cy + 133, "D   (v = \u03c0DN/60)", 9, BLUE))
    # width b arrow on the right
    b.append(Arrow(cx + R + 26, cy - 46, cx + R + 26, cy + 46, 1.0, BLUE))
    b.append(T(cx + R + 34, cy + 4, "b", 9.5, BLUE, anchor="start"))
    b.append(T(cx - 70, cy - 66, "rim", 9, INK2, anchor="end"))
    b.append(T(cx, cy + hub + 20, "hub", 9, INK2))
    b.append(T(cx + 30, cy + 40, "spokes", 9, INK2, anchor="start"))
    b.append(T(W/2 + 6, 24, "Rim type flywheel", 9.5, INK2, italic=True))
    b.append(T(W/2 + 6, 289, "I \u2248 m\u00b7r\u00b2  (mass mostly in the rim);   rim stress \u03c3 = \u03c1v\u00b2", 9, INK, italic=True))
    return svg(W, H, "".join(b))


def cam_types():
    W, H = 470, 250
    b = []
    # 1) disc cam: base circle + one lobe
    c1 = (86, 104)
    b.append(Ci(*c1, 26, 1.0, LIGHT, dash="3,3"))
    prof = []
    for i in range(0, 361, 3):
        th = i * math.pi/180
        rr = 26 + 16*(0.5 - 0.5*math.cos(th)) if i <= 180 else 26
        prof.append((c1[0] + rr*math.cos(th), c1[1] - rr*math.sin(th)))
    b.append(P(prof, 1.9))
    b.append(pivot(*c1, 3))
    b.append(L(c1[0], c1[1] - 26, c1[0], c1[1] - 62, 1.7))
    b.append(Arrow(c1[0], c1[1] - 62, c1[0], c1[1] - 74, 1.1))
    b.append(T(c1[0] + 6, c1[1] - 70, "follower", 8, INK2, anchor="start"))
    b.append(T(c1[0], 178, "1. disc / radial cam", 9, INK2))

    # 2) cylindrical cam: drum with a helical groove
    c2 = (240, 100)
    hw, hh = 34, 44
    b.append(P([(c2[0] - hw, c2[1] - hh), (c2[0] + hw, c2[1] - hh), (c2[0] + hw, c2[1] + hh), (c2[0] - hw, c2[1] + hh)], 1.6, close=True))
    b.append(Arc(c2[0], c2[1] - hh, hw, 0, 180, 1.0, LIGHT, dash="3,3"))
    pts = []
    for i in range(0, 41):
        u = i/40.0
        pts.append((c2[0] - hw + 2*hw*u, c2[1] - hh + 8 + 2*hh*u*0.85))
    b.append(P(pts, 1.4, INK2))
    b.append(L(c2[0] + hw, c2[1] - hh + 6, c2[0] + hw + 20, c2[1] - hh + 6, 1.5))
    b.append(T(c2[0] + hw + 24, c2[1] - hh + 2, "follower", 8, INK2, anchor="start"))
    b.append(T(c2[0], 178, "2. cylindrical cam", 9, INK2))

    # 3) wedge cam
    c3 = (390, 100)
    b.append(P([(c3[0] - 48, c3[1] - 34), (c3[0] + 42, c3[1] - 10), (c3[0] + 42, c3[1] + 10), (c3[0] - 48, c3[1] + 34)], 1.7, close=True, fill="#f2f5f8"))
    b.append(Arrow(c3[0] - 78, c3[1], c3[0] - 52, c3[1], 1.2, RED))
    b.append(T(c3[0] - 80, c3[1] + 14, "motion", 8, RED, anchor="end"))
    b.append(L(c3[0] + 4, c3[1] - 30, c3[0] + 4, c3[1] - 58, 1.6))
    b.append(Arrow(c3[0] + 4, c3[1] - 58, c3[0] + 4, c3[1] - 70, 1.1))
    b.append(T(c3[0] + 9, c3[1] - 66, "follower", 8, INK2, anchor="start"))
    b.append(T(c3[0], 178, "3. wedge cam", 9, INK2))

    b.append(T(W/2, 214, "cam types — disc (rotating), cylindrical (groove), wedge (translating)", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))
