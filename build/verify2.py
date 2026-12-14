"""Independent verification pass (v2) — every numerical answer in the 10-paper document.

Each check recomputes the value from the ORIGINAL problem data using an
independent code path / alternative algebraic form, then compares it with the
value printed in public/exam-prep/tom-di03000141-10-papers-solved.html.
PASS if |computed - stated| <= 0.6 % (or exact for integer counts).
"""
import math

PI = math.pi
rows = []


def chk(tag, computed, stated, tol=0.006):
    if isinstance(stated, str):
        ok = "PASS" if computed == stated else "FAIL"
        rows.append((tag, computed, stated, ok))
        return
    ok = abs(computed - stated) <= abs(stated) * tol + 1e-9
    rows.append((tag, round(computed, 3), stated, "PASS" if ok else "FAIL"))


def T_from_P(P_kW, N):
    return P_kW * 1000 * 60 / (2 * PI * N)


def omega(N):
    return 2 * PI * N / 60


# ---------------------------------------------------------------- PAPER 1
# Q3(c) multi-plate, uniform wear
Tq = T_from_P(100, 3000)
ri, ro = 0.075, 0.15
C = 300e3 * ri
W = 2 * PI * C * (ro - ri)
Tpair = 0.5 * 0.18 * W * (ro + ri)
n_pairs = math.ceil(Tq / Tpair)
chk("P1 Q3c torque N.m", Tq, 318.31)
chk("P1 Q3c axial force N", W, 10602.9)
chk("P1 Q3c torque/pair N.m", Tpair, 214.71)
chk("P1 Q3c plates", n_pairs + 1, 3)

# Q3(c) OR — 5 collars, 400/200 mm, 75 kN, mu .1, 150 rpm
r1, r2, Wc = 0.2, 0.1, 75000
Tup = (2 / 3) * 0.1 * Wc * (r1**3 - r2**3) / (r1**2 - r2**2)
Tuw = 0.5 * 0.1 * Wc * (r1 + r2)
chk("P1 Q3cOR Torque/collar UP", Tup, 1166.67)
chk("P1 Q3cOR total UP N.m", 5 * Tup, 5833.3)
chk("P1 Q3cOR power UP kW", 5 * Tup * omega(150) / 1000, 91.63)
chk("P1 Q3cOR Torque/collar UW", Tuw, 1125.0)
chk("P1 Q3cOR power UW kW", 5 * Tuw * omega(150) / 1000, 88.36)

# Q4(b) rim flywheel 120 kW, 240 rpm, Cs .02, rho 7800, sigma 4
Wcyc = 120000 * (2 * 60 / 240)
dE = 0.25 * Wcyc
I = dE / (omega(240) ** 2 * 0.02)
v = math.sqrt(4e6 / 7800)
D = 60 * v / (PI * 240)
m = 4 * I / D**2
t = math.sqrt(m / (4 * PI * D * 7800))
chk("P1 Q4b dE J", dE, 15000.0)
chk("P1 Q4b I kg.m2", I, 1187.4)
chk("P1 Q4b hoop v m/s", v, 22.65)
chk("P1 Q4b D m", D, 1.802)
chk("P1 Q4b mass kg", m, 1462.5)
chk("P1 Q4b thickness mm", t * 1000, 91.0)

# Q5(c) belt 3 kW, v 3, lap 160, mu .2, T0 +10 %
th = math.radians(160)
ratio = math.exp(0.2 * th)
dT = 3000 / 3
T2 = dT / (ratio - 1)
T1 = ratio * T2
T0 = (T1 + T2) / 2
T0b = 1.1 * T0
T2b = 2 * T0b / (ratio + 1)
T1b = ratio * T2b
Pb = (T1b - T2b) * 3 / 1000
chk("P1 Q5c T1 N", T1, 2336.8)
chk("P1 Q5c T2 N", T2, 1336.8)
chk("P1 Q5c T0 N", T0, 1836.8)
chk("P1 Q5c new power kW", Pb, 3.30)

# Q5(c) OR open belt 15 kW, 500 rpm, d .25, D .5, C 5, mu .2, sigma 3, t 10mm
v = PI * 0.25 * 500 / 60
th = math.pi - 2 * math.asin(0.25 / 10)
e = math.exp(0.2 * th)
T2 = (15000 / v) / (e - 1)
T1 = e * T2
b = T1 / ((3e6 - 1100 * v**2) * 0.01)
chk("P1 Q5cOR v m/s", v, 6.545)
chk("P1 Q5cOR theta rad", th, 3.0917)
chk("P1 Q5cOR T1 N", T1, 4969.8)
chk("P1 Q5cOR width mm", b * 1000, 168.3)

# ---------------------------------------------------------------- PAPER 2
T = (2 / 3) * 0.05 * 10000 * 0.045
chk("P2 Q2c footstep T N.m", T, 15.0)
chk("P2 Q2c power kW", T * omega(600) / 1000, 0.94)
Tc6 = 0.5 * 0.06 * 20000 * (0.1 + 0.08)
chk("P2 Q2cOR torque/collar", Tc6, 108.0)
chk("P2 Q2cOR power kW", 6 * Tc6 * omega(600) / 1000, 40.72)

# Q5(c) flywheel 295 kW, 90 rpm, Ce .1, +-5 %, k 2 (4-stroke: W = T*4pi)
Wcyc = T_from_P(295, 90) * 4 * PI
dE = 0.1 * Wcyc
I = dE / (omega(90) ** 2 * 0.10)
chk("P2 Q5c dE J", dE, 39336.0)
chk("P2 Q5c I kg.m2", I, 4428.5)
chk("P2 Q5c mass kg", I / 4, 1107.0)

# ---------------------------------------------------------------- PAPER 3
v = math.sqrt(1.4e6 / (3 * 1000))
chk("P3 Q2c v_max m/s", v, 21.6)
P = (2500 - 2500 / 2.78) * (720 / 60) / 1000
chk("P3 Q2cOR power kW", P, 19.21)
chk("P3 Q4c T_F", 200 / (300 / 30), 20)
# P3 Q4c OR two shafts 120/480, C~500, m 8
sum_t = 2 * 500 / 8
TB = sum_t / (4 + 1)
chk("P3 Q4cOR T_A", 4 * TB, 100.0)
chk("P3 Q4cOR T_B", TB, 25.0)
chk("P3 Q4cOR exact C mm", 8 * (100 + 25) / 2, 500.0)

# ---------------------------------------------------------------- PAPER 4
NF = 975 * (20 / 50) * (25 / 75) * (26 / 65)
chk("P4 Q4b N_F rpm", NF, 52.0)
chk("P4 Q4b ratio", 975 / NF, 18.75)
v = PI * 0.6 * 200 / 60
e = math.exp(0.25 * math.radians(160))
chk("P4 Q4bOR v", v, 6.283)
chk("P4 Q4bOR powr kW", (2500 - 2500 / e) * v / 1000, 7.89)
# balancing 200/0.2, 300/0.15 @45, 240/0.25 @120, 260/0.3 @255 ; rb .2
ms = [(200, 0.2, 0), (300, 0.15, 45), (240, 0.25, 120), (260, 0.3, 255)]
X = sum(m * r * math.cos(math.radians(a)) for m, r, a in ms)
Y = sum(m * r * math.sin(math.radians(a)) for m, r, a in ms)
R = math.hypot(X, Y)
ang = math.degrees(math.atan2(Y, X)) % 360
chk("P4 Q5b R kg.m", R, 23.22)
chk("P4 Q5b mass kg", R / 0.2, 116.1)
chk("P4 Q5b angle deg", ang + 180, 201.31)

# ---------------------------------------------------------------- PAPER 5
W = 2 * PI * (0.127e6 * 0.075) * (0.125 - 0.075)
Tp = 0.5 * 0.35 * W * (0.125 + 0.075)
chk("P5 Q3c W N", W, 2992.4)
chk("P5 Q3c torque/pair", Tp, 104.73)
chk("P5 Q3c power kW", 4 * Tp * omega(600) / 1000, 26.32)
v = PI * 0.45 * 200 / 60
e = math.exp(0.25 * math.radians(170))
chk("P5 Q4c v", v, 4.712)
chk("P5 Q4c power kW", (1000 - 1000 / e) * v / 1000, 2.47)
# Q4c OR shafts 150/450, C 600, m 8
TB = (2 * 600 / 8) / 4
chk("P5 Q4cOR T_B raw", TB, 37.5)
chk("P5 Q4cOR exact C mm", 8 * (111 + 37) / 2, 592.0)
chk("P5 Q4cOR train value", 111 / 37, 3.0)

# ---------------------------------------------------------------- PAPER 6
alpha = math.radians(60)
Tup = (2 / 3) * 0.05 * 20000 * 0.15 / math.sin(alpha)
Tuw = 0.5 * 0.05 * 20000 * 0.15 / math.sin(alpha)
chk("P6 Q3c T UP N.m", Tup, 115.47)
chk("P6 Q3c P UP kW", Tup * omega(210) / 1000, 2.54)
chk("P6 Q3c T UW N.m", Tuw, 86.60)
chk("P6 Q3c P UW kW", Tuw * omega(210) / 1000, 1.90)
# flywheel 3 kN, k 1.6, 315 -> 340 rpm
m = 3000 / 9.81
I = m * 1.6**2
dE = 0.5 * I * (omega(340) ** 2 - omega(315) ** 2)
chk("P6 Q4b mass kg", m, 305.8)
chk("P6 Q4b I", I, 782.9)
chk("P6 Q4b dE kJ", dE / 1000, 70.29)
# flywheel 6.5 t, k 1.8, dE 56 kN.m, 120 rpm
I = 6500 * 1.8**2
Cs = 56000 / (I * omega(120) ** 2)
chk("P6 Q4bOR I", I, 21060.0)
chk("P6 Q4bOR Cs", Cs, 0.01684)
chk("P6 Q4bOR Nmax", 120 + Cs * 120 / 2, 121.01)
chk("P6 Q4bOR Nmin", 120 - Cs * 120 / 2, 118.99)
# multiplate 55 kW, UP, ro = .08/.7, mu .1, p 160 kN/m2
ro = 0.08 / 0.7
W = 160e3 * PI * (ro**2 - 0.08**2)
Tp = (2 / 3) * 0.1 * W * (ro**3 - 0.08**3) / (ro**2 - 0.08**2)
n = math.ceil(T_from_P(55, 1800) / Tp)
chk("P6 Q3cOR W N", W, 3348.3)
chk("P6 Q3cOR torque/pair", Tp, 32.86)
chk("P6 Q3cOR plates", n + 1, 10)
# belts (P6 Q5c / Q5c OR)
v = PI * 0.6 * 240 / 60
D = 0.6 * 240 / 160
th = math.pi - 2 * math.asin((D - 0.6) / (2 * 5))
e = math.exp(0.25 * th)
T1 = (8000 / v) * e / (e - 1)
b = T1 / ((3e6 - 1000 * v**2) * 0.008)
chk("P6 Q5c v", v, 7.54)
chk("P6 Q5c T1 N", T1, 1975.2)
chk("P6 Q5c width mm", b * 1000, 84.0)
v = PI * 0.25 * 600 / 60
D = 0.25 * 600 / 220
th = math.pi - 2 * math.asin((D - 0.25) / (2 * 1.25))
e = math.exp(0.25 * th)
T1 = (10000 / v) * e / (e - 1)
b = T1 / ((2.5e6 - 1000 * v**2) * 0.012)
chk("P6 Q5cOR v", v, 7.854)
chk("P6 Q5cOR theta deg", math.degrees(th), 160.11)
chk("P6 Q5cOR width mm", b * 1000, 86.6)

# ---------------------------------------------------------------- PAPER 7
chk("P7 Q2c v_max", math.sqrt(1.4e6 / 3000), 21.6)
Tc5 = 0.5 * 0.05 * 10000 * (0.04 + 0.03)
chk("P7 Q3cOR torque/collar", Tc5, 17.5)
chk("P7 Q3cOR power kW", 5 * Tc5 * omega(600) / 1000, 5.5)

# ---------------------------------------------------------------- PAPER 8
chk("P8 Q2c v_max", math.sqrt(1.4e6 / 3000), 21.6)
Tm = 1.4 * 100 * 6
m_lin = 1000 * 0.1 * 0.006
vv = math.sqrt(1.4e6 / 3000)
chk("P8 Q2c Tmax N", Tm, 840.0)
chk("P8 Q2c Tc N", m_lin * vv**2, 280.0)
e = math.exp(0.3 * math.radians(120))
P = ((Tm - m_lin * vv**2) - (Tm - m_lin * vv**2) / e) * vv / 1000
chk("P8 Q2c Pmax kW", P, 5.64)
chk("P8 Q4c T_F", 200 / (300 / 30), 20)

# ---------------------------------------------------------------- PAPER 9
W = 15000
d = W / (0.35e6 * PI)                      # ro^2 - ri^2
ri = math.sqrt(d / 8)
ro = 3 * ri
chk("P9 Q3c r_i mm", ri * 1000, 41.29)
chk("P9 Q3c r_o mm", ro * 1000, 123.88)
Tq = (2 / 3) * 0.05 * W * (ro**3 - ri**3) / ((ro**2 - ri**2) * math.sin(math.radians(60)))
chk("P9 Q3c T N.m", Tq, 77.48)
chk("P9 Q3c P kW", Tq * omega(120) / 1000, 0.97)
# multiplate UP, ro 65 mm, ri 45.5 mm
ro, ri = 0.065, 0.0455
W = 160e3 * PI * (ro**2 - ri**2)
Tp = (2 / 3) * 0.1 * W * (ro**3 - ri**3) / (ro**2 - ri**2)
n = math.ceil(T_from_P(55, 1800) / Tp)
chk("P9 Q3cOR W N", W, 1083.1)
chk("P9 Q3cOR torque/pair", Tp, 6.05)
chk("P9 Q3cOR plates", n + 1, 50)
# belt 2 m, 250 rpm, 40 kW, 165 deg, mu .3
v = PI * 2 * 250 / 60
e = math.exp(0.3 * math.radians(165))
T2 = (40000 / v) / (e - 1)
chk("P9 Q4c v", v, 26.18)
chk("P9 Q4c T1 N", e * T2, 2641.1)
chk("P9 Q4c T2 N", T2, 1113.2)
# flywheel 120 rpm 300 kW Ce .1 +-5 %
Wcyc = T_from_P(300, 120) * 4 * PI
I = 0.1 * Wcyc / (omega(120) ** 2 * 0.10)
chk("P9 Q4cOR I", I, 1900.0)
chk("P9 Q4cOR mass", I / 4, 475.0)

# ---------------------------------------------------------------- PAPER 10
W = 2 * PI * (0.35e6 * 0.05) * (0.08 - 0.05)
Tp = 0.5 * 0.06 * W * (0.08 + 0.05)
chk("P10 Q3c W N", W, 3298.7)
chk("P10 Q3c torque N.m", 4 * Tp, 51.46)
chk("P10 Q3c power kW", 4 * Tp * omega(400) / 1000, 2.16)
Tc = 0.5 * 0.06 * 80000 * (0.1 + 0.16)
chk("P10 Q3cOR torque/collar", Tc, 624.0)
chk("P10 Q3cOR power kW", 5 * Tc * omega(400) / 1000, 130.69)
chk("P10 Q4c power kW", (2780 - 2780 / 2.78) * (100 / 60) / 1000, 2.97)
NF = 800 * (25 / 60) * (30 / 100) * (32 / 84)
chk("P10 Q4cOR N_F rpm", NF, 38.1)
chk("P10 Q4cOR velocity ratio", 1 / ((25 * 30 * 32) / (60 * 100 * 84)), 21.0)
ms = [(12, 40, 0), (10, 50, 60), (18, 60, 135), (15, 30, 270)]
X = sum(m * r * math.cos(math.radians(a)) for m, r, a in ms)
Y = sum(m * r * math.sin(math.radians(a)) for m, r, a in ms)
chk("P10 Q5c R kg.mm", math.hypot(X, Y), 747.45)
chk("P10 Q5c mass kg", math.hypot(X, Y) / 100, 7.474)
chk("P10 Q5c angle deg", (math.degrees(math.atan2(Y, X)) + 180) % 360, 272.58)

# ---------------------------------------------------------------- report
fail = [r for r in rows if r[3] == "FAIL"]
print(f"{'check':38s} {'computed':>12s} {'in doc':>12s}  result")
print("-" * 78)
for tag, c, s, ok in rows:
    print(f"{tag:38s} {str(c):>12s} {str(s):>12s}  {ok}")
print("-" * 78)
print(f"total checks: {len(rows)}   PASS: {len(rows)-len(fail)}   FAIL: {len(fail)}")
for r in fail:
    print("  FAIL ->", r)
