"""Bearings, clutches, brakes, dynamometers, governors, turning-moment diagrams."""
import math
from figlib import (svg, L, P, Ci, Arc, T, Arrow, Hatch, pivot, spring, screw,
                    INK, INK2, LIGHT, RED, BLUE)

# ---------------- bearings ----------------
def pivot_flat():
    W, H = 400, 250
    b = [L(200, 20, 200, 96, 3.0)]
    b.append(Hatch(140, 96, 260, 110, 8))
    b.append(T(200, 76, "shaft W", 9, INK2))
    b.append(L(258, 100, 258, 60, 1.0, INK2, dash="3,2"))
    b.append(T(266, 66, "R", 10, INK2, anchor="start", italic=True))
    b.append(L(200, 100, 258, 100, 0.8, RED))
    b.append(T(210, 116, "r", 9, RED, anchor="start", italic=True))
    b.append(Arrow(200, 30, 200, 78, 1.2, RED)); b.append(T(210, 40, "W", 10, RED, anchor="start"))
    b.append(Arc(200, 100, 30, 200, 340, 1.0, BLUE))
    b.append(T(200, 140, "uniform pressure p = W / (πR²)", 9, INK2))
    b.append(T(200, 158, "T = (2/3)·μWR", 10, INK, italic=True))
    b.append(T(W/2, 22, "Flat (foot-step) pivot bearing", 9.5, INK2, italic=True))
    b.append(T(W/2, 194, "dT = μ p (2πr dr) r , integrate r = 0 to R", 9, INK2, italic=True))
    b.append(T(W/2, 214, "power lost = T·ω = 2πNT/60", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def pivot_conical():
    W, H = 400, 260
    b = []
    b.append(P([(200, 30), (200, 150)], 0.0, "none"))
    b.append(L(200, 24, 200, 78, 3.0))
    # cone
    b.append(P([(160, 82), (240, 82), (200, 176)], 1.8, close=True))
    b.append(Hatch(160, 82, 240, 92, 8))
    b.append(L(200, 176, 200, 196, 0.8, INK2, dash="3,2"))
    # angle
    b.append(L(200, 150, 246, 150, 0.8, LIGHT, dash="3,3"))
    b.append(T(232, 144, "R", 9, INK2, italic=True))
    b.append(T(214, 168, "α", 10, RED, anchor="start"))
    b.append(Arc(200, 176, 34, 60, 90, 0.9, RED))
    b.append(Arrow(200, 34, 200, 70, 1.2, RED)); b.append(T(210, 46, "W", 10, RED, anchor="start"))
    b.append(T(W/2, 20, "Conical pivot bearing", 9.5, INK2, italic=True))
    b.append(T(W/2, 220, "U.P. : T = (2/3)μWR / sinα     U.W. : T = (1/2)μWR / sinα", 9.5, INK, italic=True))
    b.append(T(W/2, 240, "2α = cone angle ;  R = shaft radius", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def collar_bearing():
    W, H = 420, 250
    b = [L(210, 20, 210, 70, 3.0)]
    b.append(P([(150, 70), (270, 70), (270, 112), (150, 112)], 1.8, close=True))
    b.append(P([(150, 112), (270, 112), (270, 132), (150, 132)], 1.4, close=True, fill="#f2f6fa"))
    b.append(P([(150, 132), (270, 132), (270, 172), (150, 172)], 1.8, close=True))
    b.append(L(150, 96, 270, 96, 0.7, LIGHT, dash="3,3"))
    b.append(L(150, 148, 270, 148, 0.7, LIGHT, dash="3,3"))
    b.append(T(276, 90, "collar", 8.5, INK2, anchor="start"))
    b.append(T(276, 158, "collar", 8.5, INK2, anchor="start"))
    b.append(Arrow(210, 74, 210, 30, 0.01, RED))
    b.append(T(280, 66, "R$_1$", 9, INK2, anchor="start")); b.append(T(280, 118, "R$_2$", 9, INK2, anchor="start"))
    b.append(T(W/2, 22, "Collar (thrust) bearing — n collars", 9.5, INK2, italic=True))
    b.append(T(W/2, 200, "U.P.: T = n·(2/3)μW(R$_1$³−R$_2$³)/(R$_1$²−R$_2$²)", 9.5, INK, italic=True))
    b.append(T(W/2, 220, "U.W.: T = n·(1/2)μW(R$_1$+R$_2$)", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

# ---------------- clutches ----------------
def clutch_single():
    W, H = 470, 270
    b = [L(30, 135, 440, 135, 1.6)]
    # flywheel
    b.append(P([(120, 66), (150, 66), (150, 204), (120, 204)], 1.8, close=True))
    b.append(Hatch(126, 70, 144, 76, 6))
    b.append(T(96, 60, "flywheel (driving member)", 8.5, INK2))
    # friction plate
    b.append(P([(190, 74), (204, 74), (204, 196), (190, 196)], 1.8, close=True, fill="#fdeee4"))
    b.append(T(197, 218, "friction plate", 8, RED))
    # pressure plate
    b.append(P([(214, 74), (228, 74), (228, 196), (214, 196)], 1.8, close=True))
    b.append(T(232, 60, "pressure plate", 8.5, INK2, anchor="start"))
    # springs
    for yy in (96, 135, 174):
        b.append(spring(228, yy, 274, yy, 6, 4))
    b.append(T(250, 78, "springs", 8.5, INK2))
    # cover
    b.append(P([(274, 66), (300, 66), (300, 204), (274, 204)], 1.8, close=True))
    b.append(T(287, 220, "cover", 8.5, INK2))
    # shaft & splines
    b.append(L(300, 135, 420, 135, 2.6)); b.append(L(30, 135, 120, 135, 2.6))
    b.append(T(390, 124, "driven shaft", 8.5, INK2))
    b.append(T(60, 124, "driving shaft", 8.5, INK2))
    # R1 R2 dims
    # r1 = outer radius, r2 = inner radius of the friction lining (vertical dimensions)
    b.append(Arrow(184, 135, 184, 74, 0.9, RED)); b.append(T(180, 98, "r1", 9, RED, anchor="end"))
    b.append(Arrow(184, 135, 184, 116, 0.9, RED)); b.append(T(180, 128, "r2", 9, RED, anchor="end"))
    b.append(L(184, 135, 204, 135, 0.8, RED, dash="3,2"))
    b.append(T(W/2, 22, "Single plate clutch (with notation)", 9.5, INK2, italic=True))
    b.append(T(W/2, 40, "uniform pressure : T = (2/3) μW (r1³−r2³)/(r1²−r2²)      uniform wear : T = ½ μW (r1+r2)", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))

def clutch_multi():
    W, H = 450, 240
    b = [L(30, 120, 420, 120, 2.2)]
    x = 110
    for i in range(7):
        kind = i % 2
        if kind == 0:
            b.append(P([(x, 60), (x + 10, 60), (x + 10, 180), (x, 180)], 1.6, close=True, fill="#e8eef5"))
        else:
            b.append(P([(x, 66), (x + 10, 66), (x + 10, 174), (x, 174)], 1.6, close=True, fill="#fdeee4"))
        x += 34
    b.append(T(140, 44, "driving plates (outer splines)", 8.5, INK2))
    b.append(T(300, 200, "driven plates (inner splines)", 8.5, RED))
    b.append(T(W/2, 20, "Multi-plate clutch — n pairs of contact surfaces", 9.5, INK2, italic=True))
    b.append(T(W/2, 220, "T = n·μW·R$_m$   (R$_m$ = (R$_1$+R$_2$)/2) ;  plates = n + 1", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

def clutch_cone():
    W, H = 440, 250
    b = [L(30, 128, 410, 128, 1.8)]
    b.append(P([(120, 60), (150, 60), (196, 84), (196, 172), (150, 196), (120, 196)], 1.8, close=True))
    b.append(P([(200, 78), (230, 78), (272, 100), (272, 156), (230, 178), (200, 178)], 1.6, close=True, fill="#fdeee4"))
    b.append(T(160, 50, "inner cone (driving)", 8.5, INK2))
    b.append(T(280, 92, "outer cone", 8.5, RED, anchor="start"))
    b.append(T(280, 106, "(driven)", 8.5, RED, anchor="start"))
    b.append(L(196, 168, 244, 148, 1.0, RED))
    b.append(T(206, 186, "α", 10, RED, anchor="start"))
    b.append(Arc(196, 128, 40, 220, 250, 0.9, RED))
    b.append(T(W/2, 22, "Cone clutch — friction surfaces are conical", 9.5, INK2, italic=True))
    b.append(T(W/2, 216, "T = μW·R$_m$ / sinα  (α = semi-cone angle)", 9.5, INK, italic=True))
    b.append(T(W/2, 236, "more torque than a flat plate for the same axial force", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def clutch_centrifugal():
    W, H = 430, 260
    cx, cy = 200, 130
    b = [Ci(cx, cy, 96, 1.6)]
    b.append(Ci(cx, cy, 26, 1.6))
    b.append(pivot(cx, cy))
    for ang in (40, 140, 250):
        a = math.radians(ang)
        x1, y1 = cx + 30*math.cos(a), cy - 30*math.sin(a)
        x2, y2 = cx + 72*math.cos(a), cy - 72*math.sin(a)
        b.append(L(x1, y1, x2, y2, 1.4, INK2))
        b.append(P([(x2 - 10, y2 - 9), (x2 + 10, y2 - 9), (x2 + 10, y2 + 9), (x2 - 10, y2 + 9)], 1.6, close=True, fill="#fdeee4"))
        b.append(Arrow(x2, y2, x2 + 20*math.cos(a), y2 - 20*math.sin(a), 1.0, RED))
    b.append(T(cx, cy + 118, "drum", 9, INK2))
    b.append(T(cx - 70, cy - 60, "shoe", 8.5, RED))
    b.append(T(cx + 34, cy + 48, "spring", 8.5, INK2, anchor="start"))
    b.append(spring(cx + 18, cy + 22, cx + 60, cy + 22, 5, 4))
    b.append(T(W/2, 22, "Centrifugal clutch — automatic engagement with speed", 9.5, INK2, italic=True))
    b.append(T(W/2, 244, "T = z·μ(mω²r − S)·R  ;  engagement ω$_1$ = √(S/mr)", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

# ---------------- brakes ----------------
def brake_block():
    W, H = 430, 260
    b = [Ci(150, 130, 70, 1.8)]
    b.append(pivot(150, 130))
    b.append(P([(150 - 56, 130 - 96), (150 + 56, 130 - 96), (150 + 56, 130 - 40), (150 - 56, 130 - 40)], 1.8, close=True, fill="#fdeee4"))
    b.append(L(150, 34, 400, 34, 2.4)); b.append(L(150, 34, 150, 56, 2.4))
    b.append(L(400, 34, 400, 60, 2.0)); b.append(Arrow(400, 60, 400, 92, 1.4, RED))
    b.append(T(410, 76, "P", 10, RED, anchor="start"))
    b.append(pivot(400, 60, 3.4))
    b.append(T(110, 176, "drum", 9, INK2))
    b.append(T(150, 20, "lever", 9, INK2))
    b.append(Arrow(150, 78, 150, 112, 1.0, BLUE)); b.append(T(160, 96, "N", 9, BLUE, anchor="start"))
    b.append(T(120, 118, "F = μN", 9, BLUE, anchor="end"))
    b.append(Arc(150, 130, 86, 250, 300, 0.9, RED))
    b.append(T(W/2, 232, "T$_B$ = μ·N·r ;  self-locking if μ·x ≥ a", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

def brake_band():
    W, H = 420, 260
    c = (170, 130)
    b = [Ci(*c, 74, 1.8), pivot(*c)]
    a1, a2 = 20, 320
    b.append(Arc(c[0], c[1], 82, a1, a2, 2.0, INK))
    # band ends
    p1 = (c[0] + 82*math.cos(math.radians(a1)), c[1] - 82*math.sin(math.radians(a1)))
    p2 = (c[0] + 82*math.cos(math.radians(a2)), c[1] - 82*math.sin(math.radians(a2)))
    b.append(L(p1[0], p1[1], p1[0] + 90, p1[1] - 30, 1.8))
    b.append(L(p2[0], p2[1], p2[0] + 90, p2[1] + 30, 1.8))
    b.append(pivot(p2[0] + 90, p2[1] + 30, 3.2))
    b.append(Arrow(p1[0] + 90, p1[1] - 30, p1[0] + 120, p1[1] - 40, 1.2, RED))
    b.append(T(p1[0] + 126, p1[1] - 44, "T$_1$", 10, RED, anchor="start"))
    b.append(T(p2[0] + 100, p2[1] + 40, "T$_2$ (fulcrum)", 9, INK2, anchor="start"))
    b.append(Arc(c[0], c[1], 46, 20, 320, 0.8, LIGHT, dash="3,3"))
    b.append(T(c[0], c[1] + 96, "drum", 9, INK2))
    b.append(T(W/2, 22, "Simple band brake", 9.5, INK2, italic=True))
    b.append(T(W/2, 238, "T$_1$/T$_2$ = e$^{μθ}$ ;  T$_B$ = (T$_1$ − T$_2$)r", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

def brake_diff_band():
    W, H = 450, 310
    cx, cy, rd, rb = 200, 104, 54, 60
    b = [Ci(cx, cy, rd, 1.8), pivot(cx, cy)]
    band = [(cx + rb*math.cos(math.radians(a)), cy - rb*math.sin(math.radians(a)))
            for a in range(200, -21, -4)]
    b.append(P(band, 2.4, INK))
    A = band[0]; Bp = band[-1]
    lv_y = 214
    lx1, fx, ex = 120, 216, 336
    b.append(L(lx1, lv_y, ex, lv_y, 2.6))
    b.append(pivot(fx, lv_y, 3.4))
    b.append(L(A[0], A[1], lx1, lv_y, 1.6))
    b.append(L(Bp[0], Bp[1], ex, lv_y, 1.6))
    b.append(T(lx1 - 6, lv_y + 24, "T1", 9.5, RED, anchor="end"))
    b.append(T(ex + 6, lv_y + 24, "T2", 9.5, RED, anchor="start"))
    b.append(T(fx, lv_y + 24, "fulcrum", 8.5, INK2))
    b.append(Arrow(ex - 24, lv_y, ex - 24, lv_y + 44, 1.5, RED))
    b.append(T(ex - 18, lv_y + 36, "P", 10, RED, anchor="start"))
    b.append(T((lx1 + fx)/2, lv_y + 44, "x", 9, INK2))
    b.append(T((fx + ex - 24)/2, lv_y + 44, "y", 9, INK2))
    b.append(T(cx, cy - rb - 14, "band", 8.5, INK2))
    b.append(T(W/2, 22, "Differential band brake", 9.5, INK2, italic=True))
    b.append(T(W/2, 288, "P a = T1 x - T2 y   (moments about the fulcrum)", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

def brake_band_block():
    W, H = 430, 270
    c = (180, 130)
    b = [Ci(*c, 72, 1.6), pivot(*c)]
    n = 6
    for i in range(n):
        a = 30 + i*54
        x = c[0] + 80*math.cos(math.radians(a)); y = c[1] - 80*math.sin(math.radians(a))
        b.append(P([(x - 9, y - 9), (x + 9, y - 9), (x + 9, y + 9), (x - 9, y + 9)], 1.5, close=True, fill="#fdeee4"))
    for i in range(n + 1):
        a1 = 30 + i*54 - 27; a2 = 30 + i*54 + 27
        b.append(Arc(c[0], c[1], 80, a1, min(a2, 355), 1.2, INK2))
    b.append(Arc(c[0], c[1], 96, 30, 84, 0.8, RED, dash="3,3"))
    b.append(T(c[0] + 96*math.cos(math.radians(58)), c[1] - 96*math.sin(math.radians(58)), "θ", 10, RED))
    b.append(T(c[0], c[1] + 96, "drum", 9, INK2))
    b.append(T(W/2, 22, "Band and block brake — 6 blocks", 9.5, INK2, italic=True))
    b.append(T(W/2, 244, "T$_1$/T$_2$ = [(1 + μtanθ)/(1 − μtanθ)]$^n$  (2θ = block angle)", 9, INK, italic=True))
    return svg(W, H, "".join(b))

def brake_internal():
    W, H = 420, 260
    c = (200, 120)
    b = [Ci(*c, 84, 1.6), pivot(*c)]
    b.append(Arc(c[0], c[1], 70, 200, 340, 5.0, INK2))
    b.append(Arc(c[0], c[1], 70, 20, 160, 5.0, INK2))
    b.append(L(c[0] - 70, c[1] + 24, c[0] - 30, c[1] + 52, 1.2, RED))
    b.append(L(c[0] + 70, c[1] + 24, c[0] + 30, c[1] + 52, 1.2, RED))
    b.append(Ci(c[0], c[1] + 58, 8, 1.4, RED))
    b.append(T(c[0], c[1] + 78, "cam / expander", 8.5, RED))
    b.append(pivot(c[0] - 70, c[1] + 24, 3))
    b.append(T(c[0] - 84, c[1] + 20, "pivot", 8.5, INK2, anchor="end"))
    b.append(T(c[0] + 62, c[1] - 58, "drum", 9, INK2))
    b.append(T(W/2, 22, "Internal expanding shoe brake", 9.5, INK2, italic=True))
    b.append(T(W/2, 224, "shoes press the drum from inside → self-energizing effect", 9, INK2, italic=True))
    b.append(T(W/2, 242, "T$_B$ = μ·N·r (per shoe)", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

# ---------------- dynamometers ----------------
def rope_brake():
    W, H = 430, 280
    c = (180, 130)
    b = [Ci(*c, 60, 1.8), pivot(*c)]
    for rr, off in ((68, 0), (74, 6)):
        b.append(Arc(c[0], c[1], rr, 200, 520, 1.6, INK))
    b.append(L(c[0] - 62, c[1] + 40, c[0] - 62, c[1] + 96, 1.4))
    b.append(P([(c[0] - 78, c[1] + 96), (c[0] - 46, c[1] + 96), (c[0] - 46, c[1] + 124), (c[0] - 78, c[1] + 124)], 1.6, close=True, fill="#eef3f8"))
    b.append(T(c[0] - 62, c[1] + 140, "W", 11, INK, italic=True))
    b.append(L(c[0] + 62, c[1] + 40, c[0] + 62, c[1] + 96, 1.4))
    b.append(L(c[0] + 46, c[1] + 96, c[0] + 78, c[1] + 96, 1.6))
    b.append(Ci(c[0] + 62, c[1] + 106, 9, 1.4, INK))
    b.append(T(c[0] + 62, c[1] + 134, "S", 11, INK, italic=True))
    b.append(T(c[0] + 62, c[1] + 148, "(spring balance)", 7.5, INK2))
    b.append(T(c[0], c[1] - 74, "drum + rope", 8.5, INK2))
    b.append(T(W/2, 22, "Rope brake dynamometer", 9.5, INK2, italic=True))
    b.append(T(W/2, 250, "T = (W − S)·R ,  R = (D + d)/2", 9.5, INK, italic=True))
    b.append(T(W/2, 268, "P = 2πN(W − S)R / 60  (kW માં /1000)", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def prony_brake():
    W, H = 430, 260
    c = (180, 120)
    b = [Ci(*c, 58, 1.8), pivot(*c)]
    b.append(Arc(c[0], c[1], 66, 200, 520, 3.0, INK2))
    b.append(L(c[0] + 66, c[1] + 6, c[0] + 140, c[1] + 6, 2.0))
    b.append(L(c[0] + 66, c[1] - 6, c[0] + 140, c[1] - 6, 2.0))
    b.append(L(c[0] + 140, c[1] - 6, c[0] + 140, c[1] - 70, 1.4))
    b.append(P([(c[0] + 124, c[1] - 70), (c[0] + 156, c[1] - 70), (c[0] + 156, c[1] - 96), (c[0] + 124, c[1] - 96)], 1.5, close=True))
    b.append(T(c[0] + 140, c[1] - 104, "W", 11, INK2, italic=True))
    b.append(T(c[0] + 148, c[1] - 2, "lever", 8.5, INK2, anchor="start"))
    b.append(T(c[0], c[1] + 84, "brake drum", 9, INK2))
    b.append(T(W/2, 22, "Prony brake dynamometer", 9.5, INK2, italic=True))
    b.append(T(W/2, 226, "T = (W − S)·L  (L = lever arm)  ;  P = 2πNT/60", 9.5, INK, italic=True))
    b.append(T(W/2, 244, "simple, but heat must be removed : for small powers", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

# ---------------- governors ----------------
def watt_governor():
    W, H = 400, 290
    cx, top = 200, 46
    b = [L(cx, 30, cx, 250, 2.0)]
    b.append(pivot(cx, top, 3.4))
    arms = 108
    sleeve = top + 150
    for s in (-1, 1):
        a = math.radians(35)
        bx = cx + s*arms*math.sin(a); by = top + arms*math.cos(a)
        b.append(L(cx, top, bx, by, 2.0))
        b.append(L(bx, by, cx + s*3, sleeve, 1.8, INK2))
        b.append(Ci(bx, by, 21, 1.8, INK, fill="#eef3f8"))
        b.append(T(bx + s*30, by + 4, "ball", 8.5, INK2))
        b.append(L(bx, by, cx, by, 0.7, LIGHT, dash="3,3"))
        b.append(T((cx + bx)/2, by - 5, "r", 9, INK2, italic=True))
    b.append(P([(cx - 15, sleeve), (cx + 15, sleeve), (cx + 15, sleeve + 24), (cx - 15, sleeve + 24)], 1.7, close=True, fill="#eef3f8"))
    b.append(T(cx + 22, sleeve + 20, "sleeve", 8.5, INK2, anchor="start"))
    b.append(L(cx, top, cx, top + arms*math.cos(math.radians(35)), 0.8, LIGHT, dash="3,3"))
    b.append(T(cx + 6, top + 56, "h", 10, RED, anchor="start", italic=True))
    b.append(T(W/2, 20, "Watt governor", 9.5, INK2, italic=True))
    b.append(T(W/2, 268, "h = g/ω² = 895/N²  (m, N in rpm)", 9.5, INK, italic=True))
    b.append(T(W/2, 286, "simple, low sensitiveness : suitable for low speeds", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def porter_governor():
    W, H = 400, 300
    cx, top = 200, 44
    b = [L(cx, 28, cx, 268, 2.0)]
    b.append(pivot(cx, top, 3.4))
    arms = 100
    a = math.radians(34)
    for s in (-1, 1):
        bx = cx + s*arms*math.sin(a); by = top + arms*math.cos(a)
        b.append(L(cx, top, bx, by, 1.8))
        b.append(L(bx, by, cx, by + 62, 1.8))
        b.append(Ci(bx, by, 19, 1.8, INK, fill="#eef3f8"))
    sl = top + arms*math.cos(a) + 62
    b.append(P([(cx - 22, sl), (cx + 22, sl), (cx + 22, sl + 26), (cx - 22, sl + 26)], 1.8, close=True, fill="#eef3f8"))
    b.append(T(cx, sl + 46, "central load W", 8.5, INK2))
    b.append(T(cx + 8, top + 48, "h", 10, RED, anchor="start", italic=True))
    b.append(T(W/2, 20, "Porter governor (Watt + central sleeve load)", 9.5, INK2, italic=True))
    b.append(T(W/2, 286, "h = (W + q)/W · 895/N²  (q = friction force)", 9.5, INK, italic=True))
    return svg(W, H, "".join(b))

def proell_governor():
    W, H = 400, 300
    cx, top = 200, 44
    b = [L(cx, 28, cx, 268, 2.0)]
    b.append(pivot(cx, top, 3.4))
    arms = 92
    a = math.radians(36)
    for s in (-1, 1):
        bx = cx + s*arms*math.sin(a); by = top + arms*math.cos(a)
        b.append(L(cx, top, bx, by, 1.8))
        b.append(L(bx, by, cx, by + 58, 1.8))
        # extended arm
        ex = bx + s*38*math.sin(a); ey = by + 38*math.cos(a)
        b.append(L(bx, by, ex, ey, 1.6, RED))
        b.append(Ci(ex, ey, 17, 1.8, RED, fill="#fdeee4"))
    b.append(T(200 + 120, 150, "ball on", 8, RED, anchor="start"))
    b.append(T(200 + 120, 162, "extended arm", 8, RED, anchor="start"))
    sl = top + arms*math.cos(a) + 58
    b.append(P([(cx - 20, sl), (cx + 20, sl), (cx + 20, sl + 24), (cx - 20, sl + 24)], 1.8, close=True, fill="#eef3f8"))
    b.append(T(W/2, 20, "Proell governor", 9.5, INK2, italic=True))
    b.append(T(W/2, 286, "more lift and more sensitiveness for the same height", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def hartnell_governor():
    W, H = 420, 290
    cx, top = 210, 52
    b = [L(cx, 30, cx, 250, 2.2)]
    b.append(pivot(cx, top, 3.4))
    arms = 84
    for s in (-1, 1):
        a = math.radians(40)
        bx = cx + s*arms*math.sin(a); by = top + arms*math.cos(a)
        b.append(L(cx, top, bx, by, 1.8))
        b.append(L(bx, by, cx, by + 46, 1.8))
        b.append(Ci(bx, by, 18, 1.8, INK, fill="#eef3f8"))
        b.append(spring(bx, by, bx, by + 46, 6, 4))
        b.append(L(bx, by + 46, cx, by + 46, 0.0, "none"))
    sl = top + arms*math.cos(math.radians(40)) + 46
    b.append(P([(cx - 20, sl), (cx + 20, sl), (cx + 20, sl + 22), (cx - 20, sl + 22)], 1.8, close=True, fill="#eef3f8"))
    b.append(L(cx, sl + 22, cx + 70, sl + 22, 2.0))
    b.append(pivot(cx + 70, sl + 22, 3))
    b.append(Arrow(cx + 70, sl + 60, cx + 70, sl + 30, 1.2, RED))
    b.append(T(cx + 78, sl + 50, "throttle", 8.5, RED, anchor="start"))
    b.append(T(cx - 96, 120, "spring", 8.5, INK2, anchor="end"))
    b.append(T(W/2, 20, "Hartnell (spring-loaded) governor", 9.5, INK2, italic=True))
    b.append(T(W/2, 272, "spring force balances centrifugal force → sleeve position", 9, INK2, italic=True))
    b.append(T(W/2, 288, "S = 2 (mω²r − W) x / y  (equilibrium)", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

# ---------------- turning moment diagrams ----------------
def tmd_4stroke():
    W, H = 520, 250
    ox, oy = 46, 170
    Wid, Ht = 430, 120
    b = [L(ox, oy, ox + Wid, oy, 1.3), L(ox, oy, ox, oy - Ht - 14, 1.3)]
    b.append(Arrow(ox + Wid - 4, oy, ox + Wid + 12, oy, 1.0))
    b.append(T(ox + Wid + 4, oy + 16, "720°", 9, INK2, anchor="start"))
    b.append(T(ox - 20, oy - Ht + 4, "T", 10, INK2, italic=True))
    # mean torque line
    b.append(L(ox, oy - 34, ox + Wid, oy - 34, 0.9, RED, dash="5,3"))
    b.append(T(ox + Wid - 6, oy - 38, "T$_{mean}$", 9, RED, anchor="end"))
    def seg(x0, x1, curve):
        pts = []
        for i in range(0, 41):
            t = i/40
            x = x0 + (x1 - x0)*t
            y = oy - 34 - curve(t)
            pts.append((x, y))
        return P(pts, 1.7, INK)
    b.append(seg(ox, ox + Wid/4, lambda t: -14*math.sin(math.pi*t)))
    b.append(seg(ox + Wid/4, ox + Wid/2, lambda t: -30*math.sin(math.pi*t)))
    b.append(seg(ox + Wid/2, ox + 3*Wid/4, lambda t: 62*math.sin(math.pi*t)**0.6))
    b.append(seg(ox + 3*Wid/4, ox + Wid, lambda t: -12*math.sin(math.pi*t)))
    for i, lab in enumerate(("suction", "compression", "expansion", "exhaust")):
        b.append(T(ox + Wid*(i + 0.5)/4, oy + 16, lab, 8.5, INK2))
    b.append(T(W/2, 22, "Turning moment diagram — single cylinder 4-stroke engine", 9.5, INK2, italic=True))
    b.append(T(W/2, 236, "one cycle = 2 revolutions (720°) : big positive torque only in the power stroke", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def tmd_steam():
    W, H = 500, 240
    ox, oy = 46, 160
    Wid, Ht = 410, 110
    b = [L(ox, oy, ox + Wid, oy, 1.3), L(ox, oy, ox, oy - Ht - 14, 1.3)]
    b.append(T(ox - 20, oy - Ht + 4, "T", 10, INK2, italic=True))
    b.append(L(ox, oy - 40, ox + Wid, oy - 40, 0.9, RED, dash="5,3"))
    b.append(T(ox + Wid - 4, oy - 44, "T$_{mean}$", 9, RED, anchor="end"))
    pts = []
    for i in range(0, 101):
        t = i/100
        th = 2*math.pi*t
        y = 46 + 26*math.sin(th + 0.6)
        pts.append((ox + Wid*t, oy - 40 - (y - 40)))
    b.append(P(pts, 1.8, INK))
    b.append(Arc(ox + Wid/2, oy + 40, 90, 200, 340, 0.0, "none"))
    for i, lab in enumerate(("360°", "720°")):
        b.append(T(ox + Wid*(i+1)/2, oy + 16, lab, 8.5, INK2))
    b.append(T(W/2, 22, "Turning moment diagram — single cylinder double acting steam engine", 9.5, INK2, italic=True))
    b.append(T(W/2, 226, "power stroke every 180° : torque is more uniform, smaller flywheel", 9, INK2, italic=True))
    return svg(W, H, "".join(b))
