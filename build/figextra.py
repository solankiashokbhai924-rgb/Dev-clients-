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


# ---------------------------------------------------------------- new figures
def chain_drive():
    W, H = 430, 250
    c1, c2 = (110, 120), (312, 120)
    r1, r2 = 40, 26
    b = []
    # sprockets with teeth
    for (cx, cy), rr, n in ((c1, r1, 16), (c2, r2, 11)):
        b.append(Ci(cx, cy, rr, 1.7))
        b.append(Ci(cx, cy, rr - 8, 0.9, LIGHT, dash="3,3"))
        for k in range(n):
            a = 2 * math.pi * k / n
            b.append(L(cx + (rr - 5)*math.cos(a), cy + (rr - 5)*math.sin(a),
                       cx + (rr + 4)*math.cos(a), cy + (rr + 4)*math.sin(a), 1.4, INK2))
        b.append(pivot(cx, cy, 4))
    # chain: two straight runs + rollers
    b.append(L(c1[0], c1[1] - r1, c2[0], c2[1] - r2, 2.0))
    b.append(L(c1[0], c1[1] + r1, c2[0], c2[1] + r2, 2.0))
    for i in range(13):
        t = i / 12.0
        x = c1[0] + (c2[0] - c1[0])*t
        y1 = c1[1] - r1 + (c2[1] - r2 - (c1[1] - r1))*t
        y2 = c1[1] + r1 + (c2[1] + r2 - (c1[1] + r1))*t
        b.append(Ci(x, y1, 2.6, 0.9, INK2)); b.append(Ci(x, y2, 2.6, 0.9, INK2))
    b.append(T(c1[0], c1[1] + r1 + 34, "small sprocket (driver)", 9, INK2))
    b.append(T(c2[0], c2[1] + r2 + 46, "large sprocket (driven)", 9, INK2))
    b.append(T((c1[0] + c2[0])/2, c1[1] - r1 - 12, "chain", 9, RED))
    b.append(Arrow(c1[0] - 58, c1[1] - 20, c1[0] - 58, c1[1] + 20, 1.1, BLUE))
    b.append(T(c1[0] - 66, c1[1] + 4, "n1", 9, BLUE, anchor="end"))
    b.append(T(W/2, 22, "Chain drive (roller chain)", 9.5, INK2, italic=True))
    b.append(T(W/2, 214, "positive drive - no slip, exact velocity ratio, no initial tension", 8.5, INK2, italic=True))
    b.append(T(W/2, 231, "but: chordal / polygonal action, needs lubrication, costlier than belt", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))


def friction_block():
    W, H = 430, 260
    b = []
    gx, gy = 60, 150
    b.append(L(gx, gy, 372, gy, 2.6))
    for x in range(gx, 370, 14):
        b.append(L(x, gy, x - 12, gy + 12, 0.8, INK2))
    bx, by, bw, bh = 150, gy - 52, 96, 52
    b.append(P([(bx, by), (bx + bw, by), (bx + bw, by + bh), (bx, by + bh)], 1.8, close=True, fill="#f2f5f8"))
    b.append(T(bx + bw/2, by + 32, "block", 9, INK2))
    b.append(Arrow(bx + bw/2, by, bx + bw/2, by - 44, 1.3, INK))
    b.append(T(bx + bw/2 + 7, by - 46, "W", 9.5, INK, anchor="start"))
    b.append(Arrow(bx + bw/2, gy, bx + bw/2, gy + 40, 1.3, INK))
    b.append(T(bx + bw/2 - 7, gy + 44, "N", 9.5, INK, anchor="end"))
    b.append(Arrow(bx + bw + 4, by + 24, bx + bw + 74, by + 24, 1.4, RED))
    b.append(T(bx + bw + 80, by + 28, "P (applied)", 9, RED, anchor="start"))
    b.append(Arrow(bx - 4, gy - 8, bx - 74, gy - 8, 1.4, BLUE))
    b.append(T(bx - 80, gy - 4, "F = \u03bcN", 9, BLUE, anchor="end"))
    b.append(T(W/2, 22, "Friction between two surfaces in contact", 9.5, INK2, italic=True))
    b.append(T(W/2, 216, "advantage: clutch, brake, belt, screw jack, walking", 8.5, INK2, italic=True))
    b.append(T(W/2, 234, "disadvantage: heat, wear, efficiency loss, noise, maintenance", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))


def structure_vs_machine():
    W, H = 520, 268
    b = []
    A, B, C = (80, 158), (204, 158), (142, 66)
    b.append(P([A, B, C], 2.2, close=True))
    for p in (A, B, C):
        b.append(pivot(p[0], p[1], 3.4))
    for p in (A, B):
        b.append(L(p[0] - 16, p[1] + 12, p[0] + 16, p[1] + 12, 1.4))
        b.append(L(p[0] - 10, p[1] + 20, p[0] + 10, p[1] + 20, 1.4))
    b.append(Arrow(C[0], C[1] - 40, C[0], C[1] - 8, 1.3, RED))
    b.append(T(C[0], C[1] - 46, "load", 8.5, RED))
    b.append(T(142, 196, "structure (truss)", 9.5, INK2))
    b.append(T(142, 212, "members fixed - no relative motion", 8.5, INK2, italic=True))
    # machine : slider-crank
    ox, oy = 352, 158
    cr = 44
    px, py = ox + cr*math.cos(math.radians(-40)), oy + cr*math.sin(math.radians(-40))
    b.append(pivot(ox, oy, 3.2)); b.append(L(ox, oy, px, py, 2.6)); b.append(pivot(px, py, 3))
    sx = px + 86
    b.append(L(px, py, sx, oy, 2.2))
    b.append(P([(sx - 12, oy - 13), (sx + 14, oy - 13), (sx + 14, oy + 13), (sx - 12, oy + 13)], 1.7, close=True, fill="#f2f5f8"))
    b.append(pivot(sx + 1, oy, 2.6))
    b.append(L(sx - 40, oy + 26, sx + 46, oy + 26, 2.2))
    for x in range(int(sx) - 34, int(sx) + 44, 12):
        b.append(L(x, oy + 26, x - 10, oy + 36, 0.8, INK2))
    b.append(T(ox - 12, oy + 2, "crank", 8.5, INK2, anchor="end"))
    b.append(T((px + sx)/2 - 6, py - 12, "connecting rod", 8.5, INK2))
    b.append(T(sx + 2, oy - 40, "slider", 8.5, INK2))
    b.append(T(352, 196, "machine (slider-crank)", 9.5, INK2))
    b.append(T(352, 212, "links move relatively - motion is modified", 8.5, INK2, italic=True))
    b.append(T(W/2, 22, "Structure vs Machine", 9.5, INK2, italic=True))
    b.append(T(W/2, 246, "structure transmits force only;  machine transmits force and", 8.5, INK2, italic=True))
    b.append(T(W/2, 260, "modifies relative motion (it contains a mechanism)", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))


def dyn_class_tree():
    W, H = 460, 260
    b = []
    def box(x, y, w, h, txt, fill="#f2f5f8", size=9):
        b.append(P([(x - w/2, y - h/2), (x + w/2, y - h/2), (x + w/2, y + h/2), (x - w/2, y + h/2)], 1.5, close=True, fill=fill))
        b.append(T(x, y + 4, txt, size))
    box(230, 40, 150, 30, "Dynamometer")
    b.append(L(230, 55, 230, 74, 1.2, INK2)); b.append(L(120, 74, 340, 74, 1.2, INK2))
    b.append(L(120, 74, 120, 90, 1.2, INK2)); b.append(L(340, 74, 340, 90, 1.2, INK2))
    box(120, 106, 150, 32, "Absorption type")
    box(340, 106, 158, 32, "Transmission type")
    for x, items in ((120, ["Prony brake", "Rope brake", "Eddy current"]), (340, ["Epicyclic train", "Torsion", "Belt / gear"])):
        b.append(L(x, 122, x, 138, 1.2, INK2))
        for i, it in enumerate(items):
            yy = 152 + i*32
            b.append(L(x, 138 + i*32, x, yy - 12, 1.2, INK2)) if i == 0 else b.append(L(x - 62, yy - 28 + 0, x - 62, yy - 12, 1.2, INK2))
            box(x, yy, 132, 24, it, "#ffffff", 8.5)
        b.append(L(x - 62, 140, x - 62, 152 - 12 + 64, 1.2, INK2))
    b.append(T(W/2, 22, "Classification of dynamometers", 9.5, INK2, italic=True))
    b.append(T(W/2, 250, "absorption - energy of the engine is wasted as heat;  transmission - energy is transmitted to a load", 8, INK2, italic=True))
    return svg(W, H, "".join(b))


def fly_vs_gov():
    W, H = 470, 300
    b = []
    cxf, cyf = 124, 124
    b.append(Ci(cxf, cyf, 56, 2.2)); b.append(Ci(cxf, cyf, 40, 1.2, INK2)); b.append(Ci(cxf, cyf, 10, 1.4))
    for a in range(0, 360, 90):
        b.append(L(cxf + 10*math.cos(math.radians(a)), cyf - 10*math.sin(math.radians(a)),
                   cxf + 40*math.cos(math.radians(a)), cyf - 40*math.sin(math.radians(a)), 2.6, INK2))
    b.append(L(cxf - 84, cyf, cxf + 84, cyf, 1.3, LIGHT, dash="4,3"))
    b.append(pivot(cxf, cyf, 3.4))
    b.append(T(cxf, cyf + 78, "flywheel", 9.5, INK2))
    b.append(T(cxf, cyf + 100, "stores energy - I\u03c9\u00b2/2", 8.5, INK2, italic=True))
    b.append(T(cxf, cyf + 116, "reduces fluctuation of speed", 8.5, INK2, italic=True))
    b.append(T(cxf, cyf + 132, "one wheel mounted on the shaft", 8.5, INK2, italic=True))
    ox, oy = 340, 58
    b.append(L(ox - 40, oy, ox + 40, oy, 2.0))
    b.append(L(ox, oy, ox, oy + 98, 2.4))
    for sx in (-1, 1):
        b.append(L(ox, oy, ox + sx*54, oy + 68, 2.0))
        b.append(Ci(ox + sx*54, oy + 68, 11, 1.8, fill="#f2f5f8"))
        b.append(L(ox + sx*54, oy + 68, ox, oy + 98, 1.6))
    b.append(Ci(ox, oy + 98, 6, 1.4))
    b.append(L(ox - 22, oy + 106, ox + 22, oy + 106, 2.2))
    b.append(T(ox, oy + 138, "governor", 9.5, INK2))
    b.append(T(ox, oy + 160, "controls mean speed", 8.5, INK2, italic=True))
    b.append(T(ox, oy + 176, "(throttle / fuel supply)", 8.5, INK2, italic=True))
    b.append(T(W/2, 22, "Flywheel vs Governor", 9.5, INK2, italic=True))
    b.append(T(W/2, 268, "flywheel - cycle to cycle (energy storage);", 8.5, INK2, italic=True))
    b.append(T(W/2, 284, "governor - over a long period (speed control)", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))
