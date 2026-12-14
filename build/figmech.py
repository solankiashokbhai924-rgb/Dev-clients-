"""Mechanism / gear / belt / balancing / vibration sketches."""
import math
from figlib import (svg, L, P, Ci, Arc, T, Arrow, Hatch, pivot, spring, screw,
                    INK, INK2, LIGHT, RED, BLUE)

def _ground(x1, x2, y, step=9):
    out = [L(x1, y, x2, y, 1.5)]
    x = x1
    while x < x2:
        out.append(L(x, y, x + step*0.75, y + step*0.75, 0.8, INK2))
        x += step
    return "".join(out)

# ---------------- slider crank ----------------
def slider_crank():
    W, H = 480, 250
    cx, cy = 110, 170          # crank centre
    r, l = 58, 150
    th = math.radians(40)
    ax, ay = cx + r*math.cos(-th), cy + r*math.sin(-th)
    # slider x
    sx = cx + r*math.cos(-th) + math.sqrt(l*l - (r*math.sin(th))**2)
    b = []
    b.append(_ground(60, 430, 214))
    # guides
    b.append(L(200, 138, 430, 138, 1.2)); b.append(L(200, 136, 200, 140, 1.0))
    b.append(L(sx - 22, 138, sx + 22, 138, 2.0))
    b.append(L(sx - 22, 168, sx + 22, 168, 2.0))
    b.append(P([(sx - 16, 138), (sx + 16, 138), (sx + 16, 168), (sx - 16, 168)], 1.8, close=True))
    # crank
    b.append(Ci(cx, cy, r, 1.6, INK))
    b.append(L(cx, cy, ax, ay, 2.2, INK))
    b.append(pivot(cx, cy, 4))
    b.append(pivot(ax, ay, 3.4))
    # connecting rod
    b.append(L(ax, ay, sx, 152, 2.2, INK))
    b.append(pivot(sx, 152, 3.2))
    # crank angle
    b.append(Arc(cx, cy, 30, 0, 40, 1.0, RED))
    b.append(T(cx + 40, cy - 12, "θ", 11, RED, italic=True))
    b.append(L(cx, cy, cx + r + 26, cy, 0.7, LIGHT, dash="4,3"))
    # labels
    b.append(T(cx, cy + 26, "O", 10, INK))
    b.append(T(ax + 8, ay - 8, "A", 11, INK, anchor="start"))
    b.append(T(sx, 128, "B", 11, INK))
    b.append(T((ax + sx)/2 + 4, (ay + 152)/2 - 6, "l", 11, INK2, italic=True))
    b.append(T((cx + ax)/2, (cy + ay)/2 + 16, "r", 11, INK2, italic=True))
    b.append(T(cx, cy + r + 26, "crank", 9, INK2))
    b.append(T(sx + 40, 158, "slider", 9, INK2))
    b.append(T(sx + 40, 172, "(piston)", 9, INK2))
    b.append(T(180, 128, "guide / cylinder", 9, INK2))
    b.append(T(250, 232, "single slider crank chain : 4 links, 4 lower pairs, F = 1", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def vel_slider_crank():
    W, H = 470, 250
    cx, cy = 100, 160; r, l = 55, 140
    th = math.radians(45)
    ax, ay = cx + r*math.cos(-th), cy + r*math.sin(-th)
    sx = cx + r*math.cos(-th) + math.sqrt(l*l - (r*math.sin(th))**2)
    b = [_ground(70, 240, 205)]
    b.append(L(cx, cy, ax, ay, 2.0)); b.append(pivot(cx, cy)); b.append(pivot(ax, ay, 3))
    b.append(Ci(cx, cy, r, 0.7, LIGHT, dash="3,3"))
    b.append(L(ax, ay, sx, 150, 2.0)); b.append(pivot(sx, 150, 3))
    b.append(P([(sx - 16, 136), (sx + 16, 136), (sx + 16, 164), (sx - 16, 164)], 1.6, close=True))
    b.append(T(cx - 14, cy + 4, "O", 10)); b.append(T(ax + 6, ay - 8, "A", 10, INK, anchor="start"))
    b.append(T(sx + 22, 145, "B", 10, INK, anchor="start"))
    b.append(T(cx, 232, "mechanism (configuration diagram)", 9, INK2))
    # velocity diagram
    ox, oy = 300, 200
    vA = 62.0
    angA = math.radians(-th + 90)
    a1 = (ox + vA*math.cos(angA), oy - vA*math.sin(angA))
    b.append(Arrow(ox, oy, a1[0], a1[1], 2.0, BLUE))
    b.append(Arrow(ox, oy, ox + vA*1.9, oy, 1.4, BLUE))
    b.append(T(ox + vA*1.9 + 6, oy + 4, "b", 10, BLUE, anchor="start"))
    b.append(T(a1[0] + 5, a1[1] - 5, "a", 10, BLUE, anchor="start"))
    b.append(T(ox - 6, oy + 14, "o", 10, BLUE, anchor="end"))
    b.append(T(ox + vA*0.5, oy - 8, "v", 10, BLUE, italic=True))
    b.append(L(a1[0], a1[1], ox + vA*1.9, oy, 1.0, LIGHT, dash="3,3"))
    b.append(T(ox + 10, 232, "velocity diagram", 9, INK2))
    b.append(T(W/2, 20, "relative velocity method — v$_B$ = v$_A$ + v$_{BA}$,  v$_{BA}$ ⊥ AB", 9.5, INK2, italic=True))
    return svg(W, H, "".join(b))

def klein():
    W, H = 430, 300
    cx, cy = 120, 200; r, l = 55, 165
    th = math.radians(50)
    ax, ay = cx + r*math.cos(-th), cy + r*math.sin(-th)
    sx = cx + r*math.cos(-th) + math.sqrt(l*l - (r*math.sin(th))**2)
    b = [_ground(60, 330, 250)]
    b.append(Ci(cx, cy, r, 1.7, INK)); b.append(pivot(cx, cy))
    b.append(L(cx, cy, ax, ay, 2.0)); b.append(pivot(ax, ay, 3))
    b.append(L(ax, ay, sx, 200, 2.0)); b.append(pivot(sx, 200, 3))
    b.append(P([(sx - 16, 186), (sx + 16, 186), (sx + 16, 214), (sx - 16, 214)], 1.5, close=True))
    b.append(L(cx, cy, sx, 200, 0.9, LIGHT, dash="4,3"))
    # line through A parallel to OB and perpendicular to AB
    b.append(L(ax, ay, ax, 200, 1.0, RED, dash="4,3"))
    b.append(L(ax, ay, ax + 120*math.cos(math.radians(60)), ay - 120*math.sin(math.radians(60)), 1.0, RED, dash="4,3"))
    b.append(T(ax - 6, ay - 10, "A", 10, INK, anchor="end"))
    b.append(T(sx, 182, "B", 10, INK))
    b.append(T(cx - 14, cy + 4, "O", 10, INK))
    b.append(T(ax + 4, 214, "C", 10, RED, anchor="start"))
    b.append(Arc(cx, cy, 24, 0, 50, 0.9, INK2)); b.append(T(cx + 30, cy - 10, "θ", 10, INK2, italic=True))
    b.append(T(W/2, 20, "Klein's construction: draw AC ⊥ AB and line through A ∥ OB", 9.5, INK2, italic=True))
    b.append(T(W/2, 276, "v$_{slider}$ = ω·OC  (OC માપીને લેવાય)", 9.5, INK2, italic=True))
    return svg(W, H, "".join(b))

def fourbar_vel():
    W, H = 470, 260
    o1, o2 = (90, 190), (330, 190)
    a = (150, 108); bpt = (250, 120)
    v = [_ground(60, 380, 205)]
    v.append(L(o1[0], o1[1], a[0], a[1], 2.0)); v.append(L(a[0], a[1], bpt[0], bpt[1], 2.0))
    v.append(L(bpt[0], bpt[1], o2[0], o2[1], 2.0)); v.append(L(o1[0], o1[1], o2[0], o2[1], 1.6, INK2))
    for pt in (o1, o2): v.append(pivot(*pt))
    v.append(pivot(*a, 3)); v.append(pivot(*bpt, 3))
    v.append(T(o1[0] - 10, o1[1] + 4, "O$_1$", 10)); v.append(T(o2[0] + 12, o2[1] + 4, "O$_2$", 10))
    v.append(T(a[0] - 10, a[1] - 6, "A", 10)); v.append(T(bpt[0] + 4, bpt[1] - 8, "B", 10))
    v.append(T(210, 232, "four-bar chain (mechanism)", 9, INK2))
    # velocity diagram
    ox, oy = 400, 80
    v.append(T(410, 40, "velocity diagram", 9, INK2))
    v.append(Arrow(200, 70, 260, 70, 1.6, BLUE)); v.append(T(200, 62, "o", 9, BLUE))
    v.append(Arrow(260, 70, 300, 110, 1.4, BLUE)); v.append(T(303, 112, "b", 9, BLUE, anchor="start"))
    v.append(T(230, 64, "v$_A$", 9, BLUE))
    v.append(T(W/2, 20, "velocity of each link ∝ corresponding side of the velocity polygon", 9.5, INK2, italic=True))
    return svg(W, H, "".join(v))

def scotch_yoke():
    W, H = 420, 250
    cx, cy = 110, 165; r = 55
    b = [_ground(50, 380, 216)]
    b.append(Ci(cx, cy, r, 1.7, INK)); b.append(pivot(cx, cy))
    ax, ay = cx + r*math.cos(math.radians(35)), cy - r*math.sin(math.radians(35))
    b.append(L(cx, cy, ax, ay, 2.1)); b.append(pivot(ax, ay, 3.6))
    # yoke
    yw, yh = 150, 104
    b.append(P([(ax - 14, ay - 20), (cx + yw, ay - 20), (cx + yw, ay + 20), (ax - 14, ay + 20)], 2.0, close=True))
    b.append(P([(cx + yw, cy - yh/2), (cx + yw + 22, cy - yh/2), (cx + yw + 22, cy + yh/2), (cx + yw, cy + yh/2)], 1.6, close=True))
    b.append(L(cx + yw + 10, cy - yh/2, cx + yw + 10, cy - yh/2 - 26, 1.4))
    b.append(L(cx + yw + 22, cy - yh/2, cx + yw + 22, cy - yh/2 - 26, 1.4))
    b.append(L(cx + yw + 4, cy - yh/2 - 26, cx + yw + 28, cy - yh/2 - 26, 1.4))
    b.append(T(ax + 14, ay - 26, "crank pin in slot", 9, INK2, anchor="start"))
    b.append(T(cx - 4, cy + r + 22, "crank disc", 9, INK2))
    b.append(T(cx + yw + 12, cy + yh/2 + 18, "yoke + ram", 9, INK2))
    b.append(Arc(cx, cy, 26, 0, 35, 0.9, RED)); b.append(T(cx + 32, cy - 12, "θ", 10, RED, italic=True))
    b.append(T(W/2, 20, "Scotch yoke mechanism — rotary motion → reciprocating SHM", 9.5, INK2, italic=True))
    return svg(W, H, "".join(b))

def trammel():
    W, H = 420, 290
    ox, oy = 200, 168
    Lr = 150.0
    th = math.radians(28)
    f = 0.42
    a = Lr*(1 - f); bb = Lr*f
    b = []
    b.append(L(40, oy, 372, oy, 1.5)); b.append(L(ox, 30, ox, oy + 96, 1.5))
    b.append(L(40, oy - 13, 372, oy - 13, 1.0)); b.append(L(ox - 13, 30, ox - 13, oy + 96, 1.0))
    A = (ox + Lr*math.cos(th), oy); Bp = (ox, oy - Lr*math.sin(th))
    b.append(L(A[0], A[1], Bp[0], Bp[1], 2.2))
    b.append(P([(A[0]-9, A[1]-6), (A[0]+9, A[1]-6), (A[0]+9, A[1]+6), (A[0]-9, A[1]+6)], 1.5, close=True))
    b.append(P([(Bp[0]-6, Bp[1]-9), (Bp[0]+6, Bp[1]-9), (Bp[0]+6, Bp[1]+9), (Bp[0]-6, Bp[1]+9)], 1.5, close=True))
    Pnt = (A[0]*(1-f) + Bp[0]*f, A[1]*(1-f) + Bp[1]*f)
    b.append(Ci(Pnt[0], Pnt[1], 4, 1.7, RED, fill="#fff"))
    b.append(T(Pnt[0] + 8, Pnt[1] - 6, "P", 10, RED, anchor="start"))
    pts = [(ox + a*math.cos(t/30), oy - bb*math.sin(t/30)) for t in range(0, 189)]
    b.append(P(pts, 1.0, LIGHT, dash="4,3"))
    b.append(T(ox - 26, oy + 18, "O", 10, INK, anchor="end"))
    b.append(T(A[0], A[1] + 22, "A (slider in x-groove)", 8.5, INK2))
    b.append(T(Bp[0] - 10, Bp[1] - 6, "B", 9, INK2, anchor="end"))
    b.append(T(W/2, 20, "Elliptical trammel - inversion of double slider crank chain", 9.5, INK2, italic=True))
    b.append(T(W/2, 252, "P traces an ellipse :  x2/a2 + y2/b2 = 1", 10, INK, italic=True))
    b.append(T(W/2, 272, "two perpendicular grooves + one connecting rod", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def oldham():
    W, H = 440, 278
    cy = 128
    cx, cx2 = 120, 310
    b = []
    b.append(Ci(cx, cy, 66, 1.6)); b.append(Ci(cx, cy, 40, 1.3, INK2))
    b.append(Ci(cx2, cy, 66, 1.6)); b.append(Ci(cx2, cy, 40, 1.3, INK2))
    # driving flange : ONE diametral slot
    b.append(P([(cx - 5, cy - 62), (cx + 5, cy - 62), (cx + 5, cy + 62), (cx - 5, cy + 62)], 1.2, close=True, fill="#fdeee4"))
    # floating disc : two slots at 90 deg (one on each face)
    b.append(P([(cx2 - 5, cy - 62), (cx2 + 5, cy - 62), (cx2 + 5, cy + 62), (cx2 - 5, cy + 62)], 1.2, close=True, fill="#fdeee4"))
    b.append(P([(cx2 - 62, cy - 5), (cx2 + 62, cy - 5), (cx2 + 62, cy + 5), (cx2 - 62, cy + 5)], 1.2, close=True, fill="#e8f0f8"))
    b.append(Ci(cx, cy, 4, 1.0, INK)); b.append(Ci(cx2, cy, 4, 1.0, INK))
    b.append(L(cx + 66, cy, cx2 - 66, cy, 0.9, LIGHT, dash="4,3"))
    b.append(T(cx, cy + 82, "driving flange", 9, INK2))
    b.append(T(cx2, cy + 82, "floating disc", 9, INK2))
    b.append(T(cx - 10, cy - 74, "slot (one)", 8.5, RED, anchor="end"))
    b.append(T(cx2 + 66, cy + 40, "two slots at 90\u00b0", 8, RED, anchor="start"))
    b.append(T((cx + cx2)/2, cy - 12, "offset", 8.5, INK2))
    b.append(T(W/2, 22, "Oldham's coupling - parallel shafts with small offset", 9.5, INK2, italic=True))
    b.append(T(W/2, 234, "two flanges with slots at 90 deg + floating disc : velocity ratio 1 : 1", 9, INK2, italic=True))
    b.append(T(W/2, 252, "used to connect two parallel shafts having a small offset", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def beam_engine():
    W, H = 470, 280
    b = [_ground(60, 400, 246)]
    f1, f2 = (300, 246), (170, 246)
    b.append(pivot(*f1, 4)); b.append(pivot(*f2, 4))
    top = (190, 120)
    b.append(L(f1[0], f1[1], top[0], top[1], 2.4))
    b.append(L(f2[0], f2[1], top[0], top[1], 2.4))
    b.append(L(90, 120, 330, 120, 3.0))      # beam
    b.append(pivot(*top, 4.5))
    b.append(Ci(120, 120, 8, 1.6, INK))       # crank pin end
    b.append(L(90, 112, 350, 112, 0.0, "none"))
    # cylinder
    b.append(P([(80, 96), (160, 96), (160, 200), (80, 200)], 1.8, close=True))
    b.append(L(80, 96, 150, 96, 3.0))
    b.append(L(80, 130, 150, 130, 2.2))
    b.append(L(150, 130, 150, 96, 1.4))
    b.append(T(120, 118, "piston", 9, INK2))
    # connecting rod from beam end to crank
    crankc = (300, 200)
    b.append(Ci(*crankc, 40, 1.6, INK)); b.append(pivot(*crankc))
    b.append(L(320, 120, crankc[0] + 40*math.cos(math.radians(60)), crankc[1] - 40*math.sin(math.radians(60)), 2.0))
    b.append(T(360, 150, "crank", 9, INK2))
    b.append(T(150, 108, "beam", 9, INK2))
    b.append(T(190, 250, "fixed link O$_1$O$_2$", 9, INK2))
    b.append(T(W/2, 22, "Beam engine — double crank inversion of four-bar chain", 9.5, INK2, italic=True))
    b.append(T(W/2, 272, "crank rotates fully, beam oscillates, piston reciprocates", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def quick_return():
    W, H = 460, 270
    O = (250, 130)
    b = []
    b.append(_ground(150, 380, 224))
    b.append(L(250, 224, 250, 130, 1.2))
    b.append(pivot(*O, 4))
    b.append(Ci(*O, 62, 0.8, LIGHT, dash="4,3"))
    # crank
    crank_ang = 60
    A = (O[0] + 62*math.cos(math.radians(crank_ang)), O[1] - 62*math.sin(math.radians(crank_ang)))
    b.append(L(O[0], O[1], A[0], A[1], 2.2)); b.append(pivot(*A, 3.4))
    # slotted lever
    fixed = (250, 224)
    B = (fixed[0] - 150, fixed[1] - 96)
    b.append(L(*fixed, *B, 2.4, INK))
    b.append(P([(fixed[0] - 12, fixed[1] - 8), (fixed[0] + 12, fixed[1] - 8), (fixed[0] + 12, fixed[1] + 8), (fixed[0] - 12, fixed[1] + 8)], 1.4, close=True))
    b.append(pivot(*fixed, 4))
    b.append(L(A[0], A[1], A[0], A[1], 1.0))
    b.append(Ci(A[0], A[1], 5, 1.4, RED, fill="#fff"))
    # ram
    b.append(P([(B[0] - 76, B[1] - 12), (B[0] + 6, B[1] - 12), (B[0] + 6, B[1] + 12), (B[0] - 76, B[1] + 12)], 1.6, close=True))
    b.append(T(B[0] - 40, B[1] - 18, "ram / tool", 9, INK2))
    b.append(T(B[0] - 4, B[1] + 26, "slotted lever", 9, INK2, anchor="start"))
    b.append(T(O[0] + 6, O[1] - 66, "crank", 9, INK2, anchor="start"))
    b.append(T(fixed[0] + 8, fixed[1] - 4, "O$_2$", 9, INK2, anchor="start"))
    b.append(T(W/2, 22, "Crank and slotted lever quick-return mechanism (shaper)", 9.5, INK2, italic=True))
    b.append(T(W/2, 256, "cutting stroke slow, return stroke fast : Q = (360° − 2α)/2α", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def qr_fourbar():
    W, H = 430, 250
    b = [_ground(60, 380, 214)]
    O1, O2 = (110, 214), (300, 214)
    A = (150, 120)
    b.append(pivot(*O1, 4)); b.append(pivot(*O2, 4))
    b.append(L(*O1, *A, 2.2))
    b.append(L(A[0], A[1], 280, 96, 2.2))
    b.append(L(280, 96, *O2, 2.2))
    b.append(pivot(280, 96, 3))
    b.append(Ci(*O1, 60, 0.7, LIGHT, dash="3,3"))
    b.append(T(A[0] - 12, A[1] - 4, "A", 10, anchor="end")); b.append(T(292, 90, "B", 10, anchor="start"))
    b.append(T(O1[0] - 12, O1[1] + 14, "O$_1$", 9)); b.append(T(O2[0] + 12, O2[1] + 14, "O$_2$", 9))
    b.append(T(W/2, 22, "Quick-return mechanism using four-bar chain (Whitworth)", 9.5, INK2, italic=True))
    b.append(T(W/2, 236, "crank O1-A rotates uniformly; lever O2-B oscillates with unequal times", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def constrained_types():
    W, H = 470, 250
    b = []
    # completely constrained: piston in cylinder
    b.append(P([(50, 80), (150, 80), (150, 140), (50, 140)], 1.6, close=True))
    b.append(P([(70, 88), (130, 88), (130, 132), (70, 132)], 1.8, close=True, fill="#eef3f8"))
    b.append(Arrow(100, 126, 100, 96, 1.2, BLUE))
    b.append(T(100, 156, "completely", 8.5, INK2)); b.append(T(100, 168, "constrained", 8.5, INK2))
    # incompletely: shaft in bore (rotate + slide)
    b.append(P([(200, 84), (290, 84), (290, 136), (200, 136)], 1.6, close=True))
    b.append(P([(225, 96), (265, 96), (265, 124), (225, 124)], 1.6, close=True, fill="#eef3f8"))
    b.append(Arc(245, 110, 20, 200, 340, 1.0, BLUE)); b.append(Arrow(245, 124, 245, 140, 1.1, BLUE))
    b.append(T(245, 160, "incompletely", 8.5, INK2)); b.append(T(245, 172, "constrained", 8.5, INK2))
    # successfully: roller on inclined plane
    b.append(L(330, 150, 440, 110, 1.6))
    b.append(Ci(390, 116, 20, 1.6, INK, fill="#eef3f8"))
    b.append(Arrow(390, 96, 430, 80, 1.1, BLUE))
    b.append(Arrow(390, 96, 390, 60, 0.9, LIGHT, rid="ah"))
    b.append(T(388, 166, "successfully", 8.5, INK2)); b.append(T(388, 178, "constrained", 8.5, INK2))
    b.append(T(W/2, 22, "Types of constrained motion", 9.5, INK2, italic=True))
    b.append(T(520/2, 210, "weight of the roller makes the motion unique", 9, INK2, italic=True))
    return svg(W, H, "".join(b))

def double_slider_explain():
    W, H = 450, 250
    b = []
    ox, oy = 130, 150
    Lr = 104.0                       # length of the connecting rod AB
    # guides
    b.append(L(20, oy, 250, oy, 1.4)); b.append(L(20, oy + 6, 250, oy + 6, 1.4))
    b.append(L(ox - 6, 40, ox - 6, 236, 1.4)); b.append(L(ox, 40, ox, 236, 1.4))
    # slider A on the horizontal guide (at distance d from O) and slider B on the vertical guide
    d = 62.0
    A = (ox + d, oy + 3)
    B = (ox - 3, oy - math.sqrt(Lr*Lr - d*d))
    b.append(P([(A[0] - 14, oy - 8), (A[0] + 14, oy - 8), (A[0] + 14, oy + 14), (A[0] - 14, oy + 14)], 1.5, close=True, fill="#f2f5f8"))
    b.append(P([(ox - 15, B[1] - 13), (ox + 9, B[1] - 13), (ox + 9, B[1] + 13), (ox - 15, B[1] + 13)], 1.5, close=True, fill="#f2f5f8"))
    b.append(L(A[0], A[1], B[0], B[1], 2.6))
    b.append(pivot(A[0], A[1], 3.4)); b.append(pivot(B[0], B[1], 3.4))
    # midpoint P of AB traces an ellipse
    Px, Py = (A[0] + B[0]) / 2.0, (A[1] + B[1]) / 2.0
    b.append(Ci(Px, Py, 3.2, 1.2, RED))
    ell = []
    for k in range(0, 361, 4):
        t = math.radians(k)
        ex = ox + (Lr/2.0)*math.cos(t); ey = oy + 3 - (Lr/2.0)*math.sin(t)
        ell.append((ex, ey))
    b.append(P(ell, 0.9, RED, dash="4,3"))
    b.append(pivot(ox, oy + 3, 3.0)); b.append(T(ox + 10, oy + 20, "O", 9, INK))
    b.append(T(A[0] + 6, A[1] + 22, "A (slider 1)", 8.5, INK2, anchor="start"))
    b.append(T(ox + 14, B[1] + 4, "B (slider 2)", 8.5, INK2, anchor="start"))
    b.append(T(Px - 6, Py - 10, "P", 9, RED, anchor="end"))
    b.append(T(30, 46, "horizontal guide", 8, INK2, anchor="start"))
    b.append(T(ox + 12, 226, "vertical guide", 8, INK2, anchor="start"))
    b.append(T(W/2, 22, "Double slider crank chain (elliptical trammel)", 9.5, INK2, italic=True))
    b.append(T(W/2, 240, "AB constant; A slides along one guide, B along the other - midpoint P traces an ellipse", 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))
