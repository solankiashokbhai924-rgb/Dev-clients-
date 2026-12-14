"""Hand-drawn style SVG figure library for the GTU TOM solutions booklet."""
import math, json, os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
os.makedirs(OUT, exist_ok=True)

INK = "#1f2d3a"; INK2 = "#4a5a6a"; LIGHT = "#8fa1b3"; RED = "#b3391c"; BLUE = "#1b5e8a"
FONT = "'Segoe Print','Bradley Hand','Comic Sans MS','Patrick Hand',cursive"
_seed = [1]
_SUB = {"1":"\u2081","2":"\u2082","3":"\u2083","4":"\u2084","5":"\u2085",
        "A":"\u1d00","a":"\u2090","e":"\u2091","m":"\u2098","n":"\u2099",
        "o":"\u2092","s":"\u209b","x":"\u2093","B":"B"}
_SUP = {"n":"\u207f","2":"\u00b2","3":"\u00b3","1":"\u00b9","-":"\u207b","0":"\u2070"}

def _plain_sub(t):
    return "".join(_SUB.get(ch, ch) for ch in t)

def _plain_sup(t):
    return "".join(_SUP.get(ch, ch) for ch in t)

def fixmath(s):
    """Turn pseudo-LaTeX like T$_1$, e$^{\u03bc\u03b8}$, $^n$ into plain SVG-safe text."""
    def sub(m):
        body = m.group(1).strip("{}")
        if len(body) == 1:
            ch = _SUB.get(body)
            if ch:
                return ch
        if body.isalnum() and len(body) <= 3:
            return "_" + body
        return "_" + body
    def sup(m):
        body = m.group(1).strip("{}")
        if all(ch in _SUP for ch in body):
            return _plain_sup(body)
        return "^(" + body + ")"
    s = re.sub(r"\$_\{([^}$]+)\}\$", sub, s)
    s = re.sub(r"\$_([A-Za-z0-9])\$", sub, s)
    s = re.sub(r"\$\^\{([^}$]+)\}\$", sup, s)
    s = re.sub(r"\$\^([A-Za-z0-9])\$", sup, s)
    s = s.replace("$", "")
    return s


def svg(w, h, body, extra=""):
    _seed[0] += 3
    rid = "r%d" % _seed[0]
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;height:auto" '
            f'xmlns="http://www.w3.org/2000/svg" role="img" {extra}>'
            f'<defs><filter id="{rid}" x="-8%" y="-8%" width="116%" height="116%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{_seed[0]}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="0.9" xChannelSelector="R" yChannelSelector="G"/>'
            f'</filter>'
            f'<marker id="ah{rid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
            f'<path d="M0,1 L9,5 L0,9" fill="none" stroke="{INK}" stroke-width="1.7"/></marker></defs>'
            f'<g filter="url(#{rid})">{fixmath(body)}</g></svg>')

# ---------------- primitives ----------------
def L(x1, y1, x2, y2, w=1.2, c=INK, dash=None, op=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"{d}/>'

def P(pts, w=1.6, c=INK, close=False, fill="none", dash=None, op=1.0):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<{tag} points="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"{da}/>'

def Ci(cx, cy, r, w=1.2, c=INK, fill="none", dash=None, op=1.0):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}" opacity="{op}"{da}/>'

def Arc(cx, cy, r, a1, a2, w=1.1, c=INK, dash=None):
    x1, y1 = cx + r*math.cos(math.radians(a1)), cy - r*math.sin(math.radians(a1))
    x2, y2 = cx + r*math.cos(math.radians(a2)), cy - r*math.sin(math.radians(a2))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 {large} {sweep} {x2:.1f},{y2:.1f}" '
            f'fill="none" stroke="{c}" stroke-width="{w}"{da}/>')

def T(x, y, s, size=11, c=INK, anchor="middle", italic=False, bold=False):
    it = ' font-style="italic"' if italic else ""
    bd = ' font-weight="700"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" fill="{c}" '
            f'text-anchor="{anchor}"{it}{bd}>{s}</text>')

def Arrow(x1, y1, x2, y2, w=1.3, c=INK, rid="ah"):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" '
            f'marker-end="url(#{rid})" stroke-linecap="round"/>')

def Hatch(x1, y1, x2, y2, step=7, w=0.8, c=INK2):
    out = [L(x1, y1, x2, y2, 1.5, c)]
    n = max(1, int((x2 - x1)//step))
    for i in range(n):
        xx = x1 + i*step + step*0.4
        out.append(L(xx, y2, min(xx + (y2 - y1)*0.55, x2), y1, w, c))
    return "".join(out)

def pivot(x, y, r=3.0):
    return Ci(x, y, r, 1.2, INK, fill="#ffffff") + Ci(x, y, r*0.42, 0.9, INK, fill=INK)

def spring(x1, y1, x2, y2, coils=7, amp=5, w=1.2):
    pts = []
    n = coils*2
    for i in range(n + 1):
        t = i/n
        x = x1 + (x2 - x1)*t; y = y1 + (y2 - y1)*t
        nx, ny = -(y2 - y1), (x2 - x1)
        ln = math.hypot(nx, ny) or 1
        s = amp if i % 2 else -amp
        if i in (0, n): s = 0
        pts.append((x + nx/ln*s, y + ny/ln*s))
    return P(pts, w)

def screw(x1, y1, x2, y2, steps=10, amp=3.2, w=1.0):
    pts = []
    for i in range(steps*4 + 1):
        t = i/(steps*4)
        x = x1 + (x2 - x1)*t; y = y1 + (y2 - y1)*t
        nx, ny = -(y2 - y1), (x2 - x1)
        ln = math.hypot(nx, ny) or 1
        s = amp*math.sin(i*math.pi/2)
        pts.append((x + nx/ln*s, y + ny/ln*s))
    return P(pts, w, INK2)

# ---------------- follower motion ----------------
def _shape(kind, u, h):
    k = kind[4:] if kind.startswith("down") else kind
    if k == "shm":
        return h/2*(1 - math.cos(math.pi*u))
    if k == "uv":
        return h*u
    if k == "uarm":
        return 2*h*u*u if u <= 0.5 else h*(1 - 2*(1 - u)**2)
    if k == "retard":
        return h*(2*u - u*u)
    return h*u

def lift_at(theta, segs, h):
    th = theta % 360.0
    acc = 0.0; s = 0.0
    for ang, kind in segs:
        if kind == "dwell":
            if th < acc + ang:
                return s, kind
            acc += ang; continue
        down = kind.startswith("down")
        if th <= acc + ang:
            u = (th - acc)/ang if ang else 1.0
            v = _shape(kind, u, h)
            return (s - v if down else s + v), kind
        acc += ang
        s = s - h if down else s + h
        s = max(0.0, min(h, s))
    return s, "dwell"

SEG_LBL = {"dwell": "dwell", "shm": "SHM", "uv": "U.V.", "uarm": "U.A.R.", "retard": "retard.",
           "downshm": "SHM", "downuv": "U.V.", "downuarm": "U.A.R.", "downretard": "retard."}

# ---------------- displacement diagram (as <g>, origin top-left) ----------------
def disp_at(x0, y0, w, hgt, segs, h_lift, title="", show_lift=True):
    ox, oy = x0 + 30, y0 + hgt - 46
    Wd, Hd = w - 46, hgt - 76
    b = [L(ox, oy, ox + Wd, oy, 1.2), L(ox, oy, ox, oy - Hd, 1.2)]
    b.append(Arrow(ox + Wd, oy, ox + Wd + 12, oy, 1.1))
    b.append(Arrow(ox, oy - Hd, ox, oy - Hd - 10, 1.1))
    b.append(T(ox + Wd + 4, oy + 25, "360\u00b0", 7.5, INK2, anchor="start"))
    b.append(T(ox - 10, oy + 3, "0", 8, INK2))
    if show_lift:
        b.append(T(ox - 16, oy - Hd + 4, "h", 11, INK, italic=True))
        b.append(L(ox - 7, oy - Hd, ox, oy - Hd, 0.9, LIGHT, dash="3,2"))
    pts = []
    for i in range(0, 361):
        s, _ = lift_at(i, segs, h_lift)
        pts.append((ox + Wd*i/360.0, oy - Hd*s/h_lift))
    b.append(P(pts, 1.9, INK))
    acc = 0
    for ang, kind in segs:
        acc += ang
        x = ox + Wd*acc/360.0
        if acc < 359:
            b.append(L(x, oy, x, oy - Hd, 0.7, LIGHT, dash="3,3"))
        mid = ox + Wd*(acc - ang/2)/360.0
        b.append(L(mid, oy + 3, mid, oy + 8, 0.8, RED))
        b.append(T(mid, oy + 18, f"{SEG_LBL.get(kind, kind)}", 8, RED))
        b.append(T(mid, oy + 29, f"{ang}\u00b0", 8, INK2))
    b.append(T(ox + Wd/2, y0 + hgt - 6, "cam rotation \u03b8 \u2192", 9, INK2, italic=True))
    if title:
        b.append(T(x0 + w/2, y0 + 10, title, 9.5, INK2, italic=True))
    return "".join(b)

def disp_diagram(segs, h_lift, title="", w=260, hgt=200):
    return svg(w, hgt, disp_at(0, 0, w, hgt, segs, h_lift, title))

# ---------------- cam profile figure ----------------
def cam_figure(segs, h_lift, rb, roller=0.0, flat=0.0, offset=0.0, cw=True,
               note="", W=600, H=336, title=""):
    b = [disp_at(4, 26, 240, 216, segs, h_lift, title or "displacement diagram", True)]
    b.append(L(250, 34, 250, H - 34, 0.8, LIGHT, dash="5,4"))
    rmax = rb + (roller if roller else 0) + h_lift + abs(offset)
    cx, cy = 408, 176
    sc = 132.0/rmax

    g = []
    # construction lines every 30°
    for a in range(0, 360, 30):
        ang = math.radians(-90 + a)
        rr = (rmax + 12)*sc
        g.append(L(cx, cy, cx + rr*math.cos(ang), cy + rr*math.sin(ang), 0.5, LIGHT, dash="2,4"))
    g.append(Ci(cx, cy, rb*sc, 0.85, LIGHT, dash="4,3"))
    if roller:
        g.append(Ci(cx, cy, (rb + roller)*sc, 0.85, LIGHT, dash="2,3"))
    g.append(Ci(cx, cy, 2.4, 1.0, INK, fill=INK))
    g.append(T(cx + 5, cy + 12, "O", 9.5, INK, anchor="start"))

    sgn = 1.0 if cw else -1.0

    def pitch_pt(th):
        s, _ = lift_at(th, segs, h_lift)
        rr = rb + (roller if roller else 0) + s
        ang = math.radians(-90 + sgn*th)
        return (cx + rr*sc*math.cos(ang), cy + rr*sc*math.sin(ang)), s, rr

    if flat:
        env = []
        for i in range(0, 361, 2):
            s, _ = lift_at(i, segs, h_lift)
            s2, _ = lift_at(i + 0.4, segs, h_lift)
            ds = (s2 - s)/0.4
            d = rb + s
            psi = math.radians(-90 + sgn*i)
            nx, ny = math.cos(psi), math.sin(psi)
            ux, uy = -math.sin(psi), math.cos(psi)
            px = d*nx + sgn*ds*ux
            py = d*ny + sgn*ds*uy
            env.append((cx + px*sc, cy + py*sc))
        g.append(P(env, 2.0, INK))
        for th0 in (0, 20, 200):
            s0, _ = lift_at(th0, segs, h_lift)
            y = cy - (rb + s0)*sc
            g.append(L(cx - 30, y, cx + 30, y, 1.5, INK))
            g.append(L(cx, y, cx, y - 30, 1.0, INK2, dash="3,2"))
        g.append(T(cx + 34, cy - (rb + h_lift)*sc, "flat face", 8, INK2, anchor="start"))
        g.append(T(cx + 34, cy - (rb)*sc, "= base", 8, INK2, anchor="start"))
    elif roller:
        pk = []
        for i in range(0, 361, 2):
            p, s, rr = pitch_pt(i)
            pk.append(p)
        prof = []
        n = len(pk)
        for i in range(n):
            x0p, y0p = pk[i]
            xm, ym = pk[(i - 1) % n]
            x1p, y1p = pk[(i + 1) % n]
            tx, ty = x1p - xm, y1p - ym
            tl = math.hypot(tx, ty) or 1
            nx, ny = -ty/tl, tx/tl
            if (x0p - cx)*nx + (y0p - cy)*ny < 0:
                nx, ny = -nx, -ny
            prof.append((x0p - nx*roller*sc, y0p - ny*roller*sc))
        g.append(P(pk, 0.85, LIGHT, dash="3,3"))
        g.append(P(prof, 1.95, INK))
        p0 = pk[0]
        g.append(Ci(p0[0], p0[1], roller*sc, 1.3, INK))
        g.append(L(cx, cy, p0[0], p0[1], 1.0, INK2))
        g.append(L(p0[0], p0[1], p0[0], p0[1] - 26, 1.1, INK2, dash="3,2"))
        g.append(T(p0[0] + roller*sc + 5, p0[1] - 3, "roller", 8, INK2, anchor="start"))
        g.append(T(cx + 6, cy - (rb + roller)*sc - 4, "pitch curve", 7.5, INK2, anchor="start"))
    else:
        pk = [pitch_pt(i)[0] for i in range(0, 361, 2)]
        g.append(P(pk, 1.95, INK))
        p0 = pk[0]
        g.append(L(p0[0], p0[1], p0[0], p0[1] - 34, 1.7, INK))
        g.append(T(p0[0] + 8, p0[1] - 34, "follower", 8, INK2, anchor="start"))

    # follower positions at important angles
    accs = []; a2 = 0
    for ang, kind in segs:
        a2 += ang; accs.append(a2)
    if roller:
        g.append(Ci(cx, cy - (rb + roller + h_lift)*sc, roller*sc, 0.8, LIGHT, dash="2,3"))
        g.append(L(cx, cy - (rb + roller + h_lift)*sc + roller*sc,
                   cx, cy - (rb + roller + h_lift)*sc + roller*sc - 20, 0.8, LIGHT, dash="3,2"))
    elif not flat:
        for th in [0] + accs[:-1]:
            s_, _ = lift_at(th, segs, h_lift)
            rr = (rb + s_)*sc
            ang = math.radians(-90 + sgn*th)
            px, py = cx + rr*math.cos(ang), cy + rr*math.sin(ang)
            g.append(Ci(px, py, 1.5, 0.8, LIGHT, fill=LIGHT))
    # rotation arrow
    g.append(Arc(cx, cy, rb*sc*0.55, 150, 210, 1.4, RED))
    g.append(T(cx - rb*sc*0.55 - 6, cy + 46, ("CW" if cw else "CCW"), 9.5, RED, anchor="end"))
    # lift dimension (left of the vertical axis)
    g.append(L(cx, cy - rb*sc, cx, cy - (rb + h_lift)*sc, 0.8, INK2, dash="2,2"))
    g.append(T(cx - 10, cy - (rb + h_lift*0.45)*sc, f"h = {h_lift:g}", 8.5, INK2, anchor="end", italic=True))
    g.append(T(cx - rb*sc*0.35, cy + rb*sc + 22, f"base circle R{rb:g}", 8.5, INK2, anchor="middle", italic=True))
    if roller:
        g.append(T(cx + rb*sc*0.5, cy + rb*sc + 34, f"roller r{roller:g}", 8.5, INK2, anchor="middle", italic=True))
    if flat:
        g.append(T(cx + rb*sc*0.5, cy + rb*sc + 34, "flat-faced follower", 8.5, INK2, anchor="middle", italic=True))
    if offset:
        g.append(L(cx, cy - offset*sc, cx + (rmax)*sc, cy - offset*sc, 0.9, RED, dash="4,3"))
        g.append(L(cx, cy - offset*sc, cx, cy, 0.9, RED, dash="4,3"))
        g.append(T(cx + 6, cy - offset*sc + 12, f"offset e = {offset:g}", 8, RED, anchor="start", italic=True))
    b.append("".join(g))
    if note:
        b.append(T(W/2, H - 6, note, 8.5, INK2, italic=True))
    return svg(W, H, "".join(b))
