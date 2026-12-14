"""Gear trains, belt drives, balancing and vibration sketches."""
import math
from figlib import (svg, L, P, Ci, Arc, T, Arrow, Hatch, pivot, spring,
                    INK, INK2, LIGHT, RED, BLUE)

def gear(cx, cy, r, teeth=20, w=1.5, c=INK, fill="none"):
    """gear outline with simple teeth marks"""
    out = [Ci(cx, cy, r, w, c, fill=fill)]
    for i in range(teeth):
        a = 2*math.pi*i/teeth
        out.append(L(cx + r*math.cos(a), cy + r*math.sin(a),
                     cx + (r + r*0.14)*math.cos(a), cy + (r + r*0.14)*math.sin(a), w*0.9, c))
    out.append(Ci(cx, cy, r*0.16, 0.9, c))
    return "".join(out)

def gear_simple():
    W, H = 420, 230
    b = []
    b.append(gear(110, 120, 46, 14)); b.append(gear(250, 120, 30, 10))
    b.append(L(110, 120, 250, 120, 0.8, LIGHT, dash="4,3"))
    b.append(T(110, 186, "A (driver)", 9, INK2)); b.append(T(250, 186, "B (driven)", 9, INK2))
    b.append(T(180, 108, "mesh", 8.5, RED))
    b.append(Arc(110, 120, 46, 40, 100, 1.0, BLUE))
    b.append(Arc(250, 120, 30, 220, 280, 1.0, BLUE))
    b.append(T(W/2, 22, "Simple gear train — one mesh, N$_B$/N$_A$ = T$_A$/T$_B$", 9.5, INK2, italic=True))
    b.append(T(W/2, 212, "idler ઉમેરવાથી ફક્ત દિશા બદલાય, speed ratio નહીં", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def gear_compound6(teeth=(25, 60, 30, 100, 32, 84), labels=None, W=580, H=280):
    tA, tB, tC, tD, tE, tF = teeth
    labels = labels or [f"A-{tA}", f"B-{tB}", f"C-{tC}", f"D-{tD}", f"E-{tE}", f"F-{tF}"]
    y = 140
    # choose radius scale so the whole train fits the sheet
    span = tA + tB + tC + tD + tE + tF
    k = min(0.62, (W - 92)/(span*2))
    R = lambda t: k*t
    xa = 52
    xb = xa + R(tA) + R(tB)
    xd = xb + R(tC) + R(tD)
    xf = xd + R(tE) + R(tF)
    b = [L(16, y, W - 16, y, 0.7, LIGHT, dash="5,4")]
    b.append(gear(xa, y, R(tA), 12)); b.append(T(xa - 4, y - R(tA) - 10, labels[0], 9, INK2, anchor="end"))
    b.append(gear(xb, y, R(tB), 18)); b.append(T(xb, y - R(tB) - 10, labels[1], 9, INK2))
    b.append(gear(xb, y, R(tC), 12)); b.append(T(xb + R(tC) + 6, y + R(tC) + 12, labels[2], 9, INK2, anchor="start"))
    b.append(gear(xd, y, R(tD), 24)); b.append(T(xd, y - R(tD) - 10, labels[3], 9, INK2))
    b.append(gear(xd, y, R(tE), 12)); b.append(T(xd - R(tE) - 6, y + R(tE) + 14, labels[4], 9, INK2, anchor="end"))
    b.append(gear(xf, y, R(tF), 20)); b.append(T(xf, y - R(tF) - 10, labels[5], 9, INK2))
    for x, lab in ((xa, "motor shaft"), (xb, "shaft 2 (B+C)"), (xd, "shaft 3 (D+E)"), (xf, "shaft 4")):
        b.append(L(x, 54, x, 224, 0.6, LIGHT, dash="2,4")); b.append(T(x, 240, lab, 8, INK2))
    b.append(T(W/2, 22, "Compound gear train (machine-tool gear box)", 9.5, INK2, italic=True))
    b.append(T(W/2, 40, "A drives B , C drives D , E drives F   (B & C same shaft,  D & E same shaft)", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))

def reverted_vs_compound():
    W, H = 520, 330
    b = []
    R = lambda t: 0.42*t
    b.append(T(W/2, 22, "Reverted gear train (below) vs compound gear train (above)", 9.5, INK2, italic=True))
    y1 = 96
    x1 = 56
    x2 = x1 + R(20) + R(50)
    x3 = x2 + R(25) + R(60)
    b.append(gear(x1, y1, R(20), 10)); b.append(T(x1 - 16, y1 - 12, "A", 8.5, INK2, anchor="end"))
    b.append(gear(x2, y1, R(50), 14)); b.append(T(x2, y1 - 30, "B", 8.5, INK2))
    b.append(gear(x2, y1, R(25), 9));  b.append(T(x2, y1 + 26, "C", 8.5, INK2))
    b.append(gear(x3, y1, R(60), 16)); b.append(T(x3, y1 - 36, "D", 8.5, INK2))
    for x in (x1, x2, x3):
        b.append(L(x, y1 - 44, x, y1 + 46, 0.6, LIGHT, dash="2,4"))
    b.append(T(56, y1 + 66, "compound : shafts are parallel but not co-axial", 8.5, INK2, anchor="start"))
    y2 = 232
    xi = 300
    xm = xi + R(18) + R(52)
    b.append(gear(xi, y2, R(18), 9)); b.append(T(xi - 18, y2 - 14, "A", 8.5, INK2, anchor="end"))
    b.append(gear(xm, y2, R(52), 15)); b.append(T(xm, y2 - 34, "B", 8.5, INK2))
    b.append(gear(xm, y2, R(22), 10)); b.append(T(xm - 22, y2 + 30, "C", 8.5, INK2, anchor="end"))
    b.append(gear(xi, y2, R(44), 14, 1.7, INK, "#fdeee4"))
    b.append(T(xi + 24, y2 + 30, "D", 8.5, RED, anchor="start"))
    for x in (xi, xm):
        b.append(L(x, y2 - 52, x, y2 + 46, 0.6, LIGHT, dash="2,4"))
    b.append(T(300, 148, "reverted : input & output shafts are co-axial (A, D)", 8.5, INK2, anchor="start"))
    b.append(T(W/2, 316, "for a reverted train :  r(A) + r(B) = r(C) + r(D)", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def epicyclic():
    W, H = 400, 262
    cx, cy = 190, 132
    b = [Ci(cx, cy, 96, 1.6, INK, dash="6,3")]
    b.append(gear(cx, cy, 30, 12))
    for ang in (90, 30, 150):
        b.append(gear(cx + 62*math.cos(math.radians(ang)), cy - 62*math.sin(math.radians(ang)), 22, 9))
    b.append(L(cx, cy, cx + 62*math.cos(math.radians(30)), cy - 62*math.sin(math.radians(30)), 1.6, RED))
    b.append(pivot(cx, cy))
    b.append(T(cx - 14, cy + 44, "sun S", 9, INK2, anchor="end"))
    b.append(T(cx + 34, cy - 58, "planet P", 9, RED, anchor="start"))
    b.append(T(cx - 104, cy + 4, "ring R", 8.5, INK2, anchor="end"))
    b.append(T(cx + 10, cy - 12, "arm", 8.5, RED, anchor="start"))
    b.append(T(W/2, 20, "Epicyclic (planetary) gear train - sun, planet, arm, ring", 9.5, INK2, italic=True))
    b.append(T(W/2, 240, "arm fixed :  N_S T_S + N_A (T_P + T_S) = N_R T_R", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def belt_open():
    W, H = 480, 280
    b = []
    o1, o2 = (110, 130), (360, 130)
    r1, r2 = 58, 36
    b.append(Ci(*o1, r1, 1.6)); b.append(Ci(*o2, r2, 1.6))
    b.append(pivot(*o1)); b.append(pivot(*o2))
    b.append(L(o1[0], o1[1] - r1, o2[0], o2[1] - r2, 1.8))
    b.append(L(o1[0], o1[1] + r1, o2[0], o2[1] + r2, 1.8))
    b.append(L(o1[0], o1[1], o2[0], o2[1], 0.8, LIGHT, dash="4,3"))
    b.append(T((o1[0] + o2[0])/2, 142, "C", 10, INK2, italic=True))
    b.append(Arc(*o1, r1*0.65, -60, 60, 1.0, RED))
    b.append(T(o1[0] + 30, o1[1] - 46, "θ$_1$", 10, RED))
    b.append(T(o1[0], o1[1] + r1 + 22, "driver  N$_1$, D", 9, INK2))
    b.append(T(o2[0], o2[1] + r2 + 22, "driven  N$_2$, d", 9, INK2))
    b.append(T(150, 60, "tight side", 9, RED, anchor="start"))
    b.append(T(150, 188, "slack side", 9, INK2, anchor="start"))
    b.append(T(W/2, 22, "Open belt drive — velocity ratio  N$_2$/N$_1$ = D/d (slip વગર)", 9.5, INK2, italic=True))
    b.append(T(W/2, 258, "sin α = (D−d)/2C ,  θ$_1$ = 180° + 2α ,  θ$_2$ = 180° − 2α", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def belt_crossed():
    W, H = 430, 250
    o1, o2 = (110, 110), (320, 110)
    r1, r2 = 50, 34
    b = [Ci(*o1, r1, 1.6), Ci(*o2, r2, 1.6), pivot(*o1), pivot(*o2)]
    d = o2[0] - o1[0]; dy = 0
    ang = math.atan2(r1 + r2, d)
    for s in (1, -1):
        b.append(L(o1[0] + r1*math.sin(ang)*s, o1[1] - r1*math.cos(ang)*s,
                   o2[0] - r2*math.sin(ang)*s, o2[1] + r2*math.cos(ang)*s, 1.8))
    b.append(T(o1[0], o1[1] + r1 + 20, "driver", 9, INK2)); b.append(T(o2[0], o2[1] + r2 + 20, "driven", 9, INK2))
    b.append(Arc(*o1, r1*0.6, 20, 160, 1.0, BLUE)); b.append(Arc(*o2, r2*0.6, 200, 340, 1.0, BLUE))
    b.append(T(W/2, 22, "Crossed belt — opposite direction of rotation", 9.5, INK2, italic=True))
    b.append(T(W/2, 226, "L = 2C + (π/2)(D+d) + (D+d)²/4C", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def stepped_pulley():
    W, H = 470, 250
    b = []
    x = 90
    for i, r in enumerate((22, 32, 42)):
        b.append(P([(x - 6, 160 - r), (x + 6, 160 - r), (x + 6, 160 + r), (x - 6, 160 + r)], 1.4, close=True))
        b.append(L(x - 6, 160 - r, x + 6, 160 - r, 1.8)); b.append(L(x - 6, 160 + r, x + 6, 160 + r, 1.8))
    b.append(L(40, 160, 140, 160, 1.0, LIGHT, dash="3,3"))
    b.append(P([(250 - 6, 160 - 34), (250 + 6, 160 - 34), (250 + 6, 160 + 34), (250 - 6, 160 + 34)], 1.4, close=True))
    b.append(L(246, 126, 256, 126, 1.8)); b.append(L(246, 194, 256, 194, 1.8))
    b.append(L(40, 160, 300, 160, 0.8, LIGHT, dash="4,3"))
    b.append(T(90, 208, "stepped (cone) pulley", 9, INK2)); b.append(T(250, 216, "countershaft", 9, INK2))
    b.append(Arrow(110, 70, 170, 70, 1.1, RED)); b.append(T(190, 74, "belt shifted to change speed", 9, RED, anchor="start"))
    b.append(T(W/2, 22, "Stepped pulley drive — speed steps (N$_2$/N$_1$ = D/d)", 9.5, INK2, italic=True))
    b.append(T(W/2, 238, "speed changes in steps by shifting the belt from one step to another", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def fast_loose():
    W, H = 440, 230
    b = []
    for x, r, lab in ((110, 44, "fast pulley"), (210, 44, "loose pulley"), (330, 30, "machine")):
        b.append(Ci(x, 120, r, 1.6)); b.append(pivot(x, 120))
        b.append(T(x, 120 + r + 18, lab, 9, INK2))
    b.append(L(60, 76, 360, 76, 1.8)); b.append(L(60, 164, 360, 164, 1.8))
    b.append(L(40, 120, 390, 120, 1.0, LIGHT, dash="3,3"))
    b.append(T(150, 62, "belt", 9, INK2)); b.append(T(150, 180, "belt", 9, INK2))
    b.append(T(W/2, 22, "Fast and loose pulley drive (line shaft)", 9.5, INK2, italic=True))
    b.append(T(W/2, 216, "fast pulley shaft સાથે keyed; loose pulley free ફરે → machine ચાલુ/બંધ", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def balance_polygon():
    W, H = 470, 300
    data = [(12, 40, 0), (10, 50, 60), (18, 60, 135), (15, 30, 270)]
    ox, oy = 120, 190
    k = 0.10
    pts = [(ox, oy)]
    for (m, r, a) in data:
        rr = m*r*k
        pts.append((pts[-1][0] + rr*math.cos(math.radians(a)),
                    pts[-1][1] - rr*math.sin(math.radians(a))))
    b = [L(ox - 40, oy, ox + 130, oy, 0.8, LIGHT, dash="4,3"),
         L(ox, oy - 130, ox, oy + 40, 0.8, LIGHT, dash="4,3")]
    for i, (m, r, a) in enumerate(data):
        p1, p2 = pts[i], pts[i+1]
        b.append(Arrow(p1[0], p1[1], p2[0], p2[1], 1.7, INK))
        b.append(T(p2[0] + 5, p2[1] - 2, chr(ord('a') + i), 9, INK, anchor="start"))
    b.append(Arrow(pts[-1][0], pts[-1][1], ox, oy, 1.8, RED))
    b.append(T((pts[-1][0] + ox)/2 - 6, (pts[-1][1] + oy)/2, "closing side R", 8.5, RED, anchor="end"))
    b.append(T(ox - 8, oy + 12, "o", 9, INK, anchor="end"))
    b.append(T(300, 70, "R = closing side =", 9, INK2, anchor="start"))
    b.append(T(300, 86, "unbalanced m r", 9, INK2, anchor="start"))
    b.append(T(300, 112, "m_b = R / r_b", 9, INK2, anchor="start"))
    b.append(T(300, 128, "placed at angle of R", 9, INK2, anchor="start"))
    b.append(T(300, 144, "+ 180 deg", 9, INK2, anchor="start"))
    b.append(T(W/2, 22, "Balancing of several masses in one plane - vector polygon of m r", 9.5, INK2, italic=True))
    b.append(T(W/2, 288, "the polygon closes when the balancing mass is correct (sum m r = 0)", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def two_plane():
    W, H = 460, 260
    b = []
    b.append(L(40, 130, 420, 130, 2.0))
    b.append(Hatch(60, 108, 100, 152, 8))
    b.append(Hatch(340, 108, 380, 152, 8))
    for x, lab, rr in ((150, "plane 1 : m$_1$", 34), (280, "plane 2 : m$_2$", 26)):
        b.append(Ci(x, 130 - rr, rr, 1.4, RED, dash="4,3"))
        b.append(L(x, 130 - 2*rr, x, 130, 1.0, LIGHT, dash="3,3"))
        b.append(T(x, 130 - 2*rr - 8, lab, 9, RED))
    b.append(T(80, 100, "bearing", 8.5, INK2)); b.append(T(360, 100, "bearing", 8.5, INK2))
    b.append(T(W/2, 22, "Single mass balanced by two masses in different planes", 9.5, INK2, italic=True))
    b.append(T(W/2, 200, "ΣF = 0 (i)  અને  ΣM = 0 (ii)  — બંને શરતો પૂરી કરવી પડે", 9, INK2, italic=True))
    b.append(T(W/2, 222, "m$_1$r$_1$l$_1$ = m$_2$r$_2$l$_2$ (couple balance)", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def vib_long_trans():
    W, H = 470, 230
    b = []
    # longitudinal: spring-mass
    b.append(L(60, 40, 60, 150, 1.4)); b.append(L(60, 40, 200, 40, 1.4))
    b.append(spring(72, 40, 150, 40, 8, 6))
    b.append(P([(150, 22), (186, 22), (186, 58), (150, 58)], 1.6, close=True, fill="#eef3f8"))
    b.append(Arrow(196, 40, 232, 40, 1.1, BLUE))
    b.append(T(120, 76, "spring (k)", 9, INK2)); b.append(T(168, 76, "mass m", 9, INK2))
    b.append(T(120, 128, "Longitudinal vibration", 9, INK2))
    b.append(T(120, 142, "(along the axis of the spring)", 8.5, INK2))
    # transverse: beam with mass
    b.append(Hatch(250, 120, 300, 132, 7))
    b.append(Hatch(420, 120, 460, 132, 7))
    pts = [(250 + i*3, 126 + 22*math.sin(math.pi*i/70)) for i in range(71)]
    b.append(P(pts, 2.0, INK))
    mid = pts[35]
    b.append(P([(mid[0]-10, mid[1]), (mid[0]+10, mid[1]), (mid[0]+10, mid[1]+26), (mid[0]-10, mid[1]+26)], 1.5, close=True, fill="#eef3f8"))
    b.append(Arrow(mid[0], mid[1] + 34, mid[0], mid[1] + 54, 1.1, BLUE))
    b.append(T(355, 108, "mass", 8.5, INK2))
    b.append(T(355, 178, "Transverse vibration", 9, INK2))
    b.append(T(355, 192, "(perpendicular to the axis)", 8.5, INK2))
    b.append(T(W/2, 20, "Longitudinal and transverse vibration", 9.5, INK2, italic=True))
    return svg(W, H, "".join(b))

def vib_types():
    W, H = 470, 240
    b = []
    ox, oy, wid = 40, 90, 120
    for i, (lab1, lab2) in enumerate([("free", "amplitude constant"), ("forced", "external periodic force"), ("damped", "amplitude decays")]):
        x0 = ox + i*145
        pts = []
        for t in range(0, 121):
            xx = x0 + wid*t/120
            if i == 0:
                y = oy - 34*math.sin(2*math.pi*2*t/120)
            elif i == 1:
                y = oy - 34*math.sin(2*math.pi*3*t/120)
            else:
                y = oy - 34*math.exp(-0.028*t)*math.sin(2*math.pi*2.4*t/120)
            pts.append((xx, y))
        b.append(L(x0, oy, x0 + wid + 6, oy, 0.9, INK2))
        b.append(P(pts, 1.6, INK))
        b.append(T(x0 + wid/2, oy + 22, lab1, 9, RED))
        b.append(T(x0 + wid/2, oy + 36, lab2, 8, INK2))
    b.append(T(W/2, 20, "Free / forced / damped vibration", 9.5, INK2, italic=True))
    b.append(T(W/2, 200, "resonance : forcing frequency = natural frequency → amplitude maximum", 9, INK2, italic=True))
    b.append(T(W/2, 218, "f$_n$ = (1/2π)√(k/m) ,  damping થી amplitude ઘટે છે", 9, INK2, italic=True))
    return svg(W, H, "".join(b))
