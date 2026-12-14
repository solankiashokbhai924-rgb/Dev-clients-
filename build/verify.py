import math
PI = math.pi
def w(N): return 2*PI*N/60
R = lambda x, n=2: round(x, n)
def P(*a): print(*a)

print("=== P1 (W-2024) ===")
T = (2/3)*0.05*10000*0.045
P("Q2c flat footstep UPT: T=", R(T), "P kW=", R(T*w(600)/1000))
T1 = 0.5*0.06*20000*(0.10+0.08)
P("Q2cOR 6 collar UW: T/collar=", R(T1), "total=", R(6*T1), "P kW=", R(6*T1*w(600)/1000))
v = PI*1.5*300/60; th = 2*PI*11/24; e = math.exp(0.3*th)
d = 35000/v; T2 = d/(e-1)
P("Q4cOR belt v=", R(v,3), "theta deg=", R(math.degrees(th),2), "e=", R(e,4), "T1=", R(T2+d), "T2=", R(T2))

print("=== P2 (4331901 W-2025 OLD) ===")
NF = 975*(20/50)*(25/75)*(26/65)
P("Q4b compound N_F=", R(NF,3), "speed ratio=", R(975/NF,3))
v = PI*0.6*200/60; e = math.exp(0.25*math.radians(160)); T2 = 2500/e
P("Q4bOR belt v=", R(v,3), "e=", R(e,4), "T2=", R(T2), "P kW=", R((2500-T2)*v/1000))

print("=== P3 (W-2022) ===")
sa = math.sin(math.radians(60))
Tp = (2/3)*0.05*20000*0.15/sa; Tw = 0.5*0.05*20000*0.15/sa
P("Q3c conical pivot UPT T=", R(Tp), "P kW=", R(Tp*w(210)/1000), "| UW T=", R(Tw), "P kW=", R(Tw*w(210)/1000))
ro = 80/0.7; ro_m = ro/1000; ri_m = 0.08; T = 55000/w(1800)
Wp = 160000*PI*(ro_m**2-ri_m**2)
Tpair = (2/3)*0.1*Wp*(ro_m**3-ri_m**3)/(ro_m**2-ri_m**2)
P("Q3cOR multiplate T=", R(T), "ro mm=", R(ro), "W=", R(Wp,1), "T/pair=", R(Tpair,3), "n=", R(T/Tpair,2), "plates=", math.ceil(T/Tpair)+1)
m = 3000/9.81; I = m*1.6**2; E = 0.5*I*(w(340)**2-w(315)**2)
P("Q4b flywheel m=", R(m,1), "I=", R(I,1), "E kJ=", R(E/1000,2))
I = 6500*1.8**2; Cs = 56000/(I*w(120)**2)
P("Q4bOR I=", R(I), "Cs=", R(Cs,5), "dN=", R(Cs*120,3), "N1=", R(120*(1+Cs/2),3), "N2=", R(120*(1-Cs/2),3))
v = PI*0.6*240/60; D = 0.6*240/160
al = math.asin((D-0.6)/(2*5)); th = PI-2*al; e = math.exp(0.25*th)
d = 8000/v; T2 = d/(e-1); T1 = T2+d
P("Q5c belt v=", R(v,3), "D=", R(D,3), "theta deg=", R(math.degrees(th),2), "e=", R(e,4), "T1=", R(T1), "T2=", R(T2), "b mm=", R(T1/(3*8),2))
v = PI*0.25*600/60; D = 0.25*600/220
al = math.asin((D-0.25)/2.5); th = PI-2*al; e = math.exp(0.25*th)
d = 10000/v; T2 = d/(e-1); T1 = T2+d
P("Q5cOR v=", R(v,3), "D=", R(D,3), "theta deg=", R(math.degrees(th),2), "e=", R(e,4), "T1eff=", R(T1), "T2eff=", R(T2))
sig = 2.5e6; t = 0.012; rho = 1000; b = 1e-6
for _ in range(400):
    Tc = rho*b*t*v*v
    bn = (T1+Tc)/(sig*t)
    if abs(bn-b) < 1e-12: break
    b = bn
P("Q5cOR width mm=", R(b*1000,1), "Tc=", R(rho*b*t*v*v,1), "T1 total=", R(sig*b*t,1))

print("=== P4 (S-2023) ===")
P("Q2c v max power m/s=", R(math.sqrt(1.4e6/(3*1000)),2))
P("Q2cOR P kW=", R((2500-2500/2.78)*12/1000,2))
TF = (80/40)*(50/25)*50/(400/40)
P("Q4c T_F=", R(TF,2))
TA = 500*2/8/5
P("Q4cOR T_A=", R(TA), "T_B=", R(5*TA), "exact C=", 8*(TA+5*TA)/2)

print("=== P5 (S-2024) ===")
c = 0.127*75; W = 2*PI*c*(125-75); T = 4*0.35*W*(125+75)/2/1000
P("Q3c multiplete W=", R(W,1), "T=", R(T,2), "P kW=", R(T*w(600)/1000,2))
T1 = 0.5*0.06*20000*0.18
P("Q3cOR 6 collar T=", R(6*T1), "P kW=", R(6*T1*w(600)/1000,2))
v = PI*0.45*200/60; e = math.exp(0.25*math.radians(170)); T2 = 1000/e
P("Q4c belt v=", R(v,3), "e=", R(e,4), "T2=", R(T2), "P kW=", R((1000-T2)*v/1000,2))
TA = 600*2/8/4
P("Q4cOR T_A=", R(TA,2), "with 37/111 C=", 8*(37+111)/2)

print("=== P6 (S-2025) ===")
T1 = 0.5*0.05*10000*(0.04+0.03)
P("Q3cOR collar T/collar=", R(T1), "T5=", R(5*T1), "P kW=", R(5*T1*w(600)/1000,2))

print("=== P7 (W-2023) ===")
P("Q2c v=", R(math.sqrt(1.4e6/3000),2))
P("Q4c T_F=", R((80/40)*(50/25)*50/(300/30),2))

print("=== P8 (4331901 S-2026) ===")
T = 100000/w(3000)
C = 300000*0.075; W = 2*PI*C*(0.15-0.075); Tpair = 0.18*W*(0.15+0.075)/2
P("Q3c T=", R(T,2), "C=", R(C), "W=", R(W,1), "T/pair=", R(Tpair,2), "n=", R(T/Tpair,2), "plates=", math.ceil(T/Tpair)+1)
R1, R2 = 0.2, 0.1
Tp = 5*(2/3)*0.1*75000*(R1**3-R2**3)/(R1**2-R2**2); Tw = 5*0.5*0.1*75000*(R1+R2)
P("Q3cOR UPT T=", R(Tp,1), "P kW=", R(Tp*w(150)/1000,2), "| UW T=", R(Tw,1), "P kW=", R(Tw*w(150)/1000,2))
Wc = 120000*60/(240/2); dE = 0.25*Wc; I = dE/(w(240)**2*0.02)
vv = math.sqrt(4e6/7800); D = vv*60/(PI*240); m = 4*I/D**2; vol = m/7800
tt = math.sqrt(vol/(2*PI*D*2))
P("Q4b Wcycle=", R(Wc), "dE=", R(dE), "I=", R(I,1), "v hoop=", R(vv,2), "D m=", R(D,3), "m=", R(m,1), "t mm=", R(tt*1000,1), "b mm=", R(2*tt*1000,1))
v = 3; e = math.exp(0.2*math.radians(160)); d = 3000/v; T2 = d/(e-1); T1 = T2+d; T0 = (T1+T2)/2
T0n = T0*1.1; dd = 2*T0n*(e-1)/(e+1)
P("Q5c e=", R(e,4), "d=", R(d), "T1=", R(T1), "T2=", R(T2), "T0=", R(T0), "T0'=", R(T0n), "d'=", R(dd), "P kW=", R(dd*v/1000,3))
v = PI*0.25*500/60; D = 0.5; al = math.asin((D-0.25)/10); th = PI-2*al; e = math.exp(0.2*th)
d = 15000/v; T2 = d/(e-1); T1 = T2+d
sig = 3e6; t = 0.01; rho = 1100; b = 1e-6
for _ in range(400):
    Tc = rho*b*t*v*v
    bn = (T1+Tc)/(sig*t)
    if abs(bn-b) < 1e-12: break
    b = bn
P("Q5cOR v=", R(v,3), "theta=", R(math.degrees(th),2), "e=", R(e,4), "T1eff=", R(T1), "T2eff=", R(T2), "b mm=", R(b*1000,1), "Tc=", R(rho*b*t*v*v,1))

print("=== P9 (DI03000141 W-2025) ===")
p = 0.35e6; R2 = math.sqrt(15000/(p*PI*8)); R1 = 3*R2
T = (2/3)*0.05*15000*(R1**3-R2**3)/((R1**2-R2**2)*math.sin(math.radians(60)))
P("Q3c R2 mm=", R(R2*1000,2), "R1 mm=", R(R1*1000,2), "T=", R(T,2), "P kW=", R(T*w(120)/1000,2))
ro, ri = 0.065, 0.0455; W = p*PI*(ro**2-ri**2)
Tpair = (2/3)*0.1*W*(ro**3-ri**3)/(ro**2-ri**2); T = 55000/w(1800)
P("Q3cOR W=", R(W,1), "T/pair=", R(Tpair,3), "n=", R(T/Tpair,1), "plates=", math.ceil(T/Tpair)+1)
v = PI*2.0*250/60; th = 2*PI*11/24; e = math.exp(0.3*th); d = 40000/v; T2 = d/(e-1)
P("Q4c v=", R(v,3), "e=", R(e,4), "T1=", R(T2+d), "T2=", R(T2))
Wc = 300000*60/(120/2); dE = 0.1*Wc; I = dE/(w(120)**2*0.1)
P("Q4cOR Wcycle=", R(Wc), "dE=", R(dE), "I=", R(I,1), "m kg=", R(I/4,1))

print("=== P10 (DI03000141 S-2026) ===")
c = 0.35*50; W = 2*PI*c*(80-50); T = 4*0.06*W*0.065
P("Q3c W=", R(W,1), "T=", R(T,2), "P kW=", R(T*w(400)/1000,2))
T1 = 0.5*0.06*80000*(0.16+0.10)
P("Q3cOR T/collar=", R(T1), "T5=", R(5*T1), "P kW=", R(5*T1*w(400)/1000,2))
P("Q4c T2=", R(2780/2.78), "P kW=", R((2780-2780/2.78)*(100/60)/1000,2))
NF = 800*(25/60)*(30/100)*(32/84)
P("Q4cOR N_F=", R(NF,2), "train value=", R(800/NF,2))

print("=== Balancing ===")
def bal(ms):
    H = V = 0.0
    for m, r, a in ms:
        H += m*r*math.cos(math.radians(a)); V += m*r*math.sin(math.radians(a))
    Rr = math.hypot(H, V); ang = math.degrees(math.atan2(V, H)) % 360
    return H, V, Rr, ang, (ang+180) % 360
H, V, Rr, ang, ba = bal([(12, 40, 0), (10, 50, 60), (18, 60, 135), (15, 30, 270)])
P("P10 Q5c H=", R(H,2), "V=", R(V,2), "R=", R(Rr,2), "angle=", R(ang,2), "mbal=", R(Rr/100,3), "at", R(ba,2))
H, V, Rr, ang, ba = bal([(200, 0.2, 0), (300, 0.15, 45), (240, 0.25, 120), (260, 0.3, 255)])
P("P2 Q5b H=", R(H,3), "V=", R(V,3), "R=", R(Rr,3), "angle=", R(ang,2), "mbal=", R(Rr/0.2,2), "at", R(ba,2))
