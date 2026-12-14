# -*- coding: utf-8 -*-
"""Correct cam-profile figure builder (v2).

Geometry (verified, textbook construction):
  * follower axis is a straight line; for offset followers it is at distance e from O
  * knife edge contact point, follower frame : (e, y0 + s),  y0 = sqrt(rb^2 - e^2)
  * roller follower  : roller centre (e, y0 + s), y0 = sqrt((rb+rr)^2 - e^2);
                       profile = inner envelope of circles of radius rr
  * flat face        : contact point (rb + s) + tangential term ds/dtheta
  * in the cam-fixed frame the axis appears rotated by +theta (CW cam) / -theta (CCW cam)
"""
import math
import figlib as F
from figlib import svg, L, P, Ci, T, Arc, Arrow, INK, INK2, LIGHT, RED, BLUE


def lift(theta, segs, h):
    return F.lift_at(theta, segs, h)[0]


def _dshape(kind, u, h):
    return F._shape(kind, u, h)


def cam_profile_pts(segs, h, rb, roller=0.0, flat=0.0, offset=0.0, cw=True, n=720):
    sgn = 1.0 if cw else -1.0
    e = float(offset)
    if roller:
        Rp = rb + roller
        y0 = math.sqrt(max(Rp*Rp - e*e, 1e-6))
        kindsel = "roller"
    elif flat:
        y0 = None
        kindsel = "flat"
    else:
        y0 = math.sqrt(max(rb*rb - e*e, 1e-6))
        kindsel = "knife"

    pts = []
    for i in range(n + 1):
        th = 360.0 * i / n
        s = lift(th, segs, h)
        phi = math.radians(sgn * th)
        c, sn = math.cos(phi), math.sin(phi)
        if kindsel == "flat":
            # flat face: contact point = (perpendicular offset ds/dtheta , radial distance rb+s)
            d = rb + s
            s2 = lift(min(th + 0.25, 360.0), segs, h)
            ds = (s2 - s) / 0.25
            u = sgn * ds
            pts.append((u*c - d*sn, u*sn + d*c))
            continue
        y = y0 + s
        rx = e*c - y*sn
        ry = e*sn + y*c
        pts.append((rx, ry))

    if kindsel == "roller":
        prof = []
        rad = roller
        for i in range(len(pts)):
            x0, y0p = pts[i]
            xm, ym = pts[i - 1]
            x1, y1 = pts[(i + 1) % len(pts)]
            tx, ty = x1 - xm, y1 - ym
            tl = math.hypot(tx, ty) or 1.0
            nx, ny = -ty/tl, tx/tl
            if x0*nx + y0p*ny > 0:          # normal must point inward (towards O)
                nx, ny = -nx, -ny
            prof.append((x0 + nx*rad, y0p + ny*rad))
        return prof, pts, kindsel, y0
    return pts, pts, kindsel, y0


def cam_figure(segs, h, rb, roller=0.0, flat=0.0, offset=0.0, cw=True, note="",
               W=610, H=340, title="displacement diagram"):
    b = [F.disp_at(6, 30, 236, 220, segs, h, title, True)]
    b.append(L(250, 30, 250, H - 26, 0.7, LIGHT, dash="5,4"))
    cx, cy = 424, 176
    rmax = rb + h + (roller if roller else 0) + abs(offset)
    sc = 122.0 / rmax

    pts, pitch, kind, y0 = cam_profile_pts(segs, h, rb, roller, flat, offset, cw)
    poly = [(cx + x*sc, cy - y*sc) for x, y in pts]
    pitchpoly = [(cx + x*sc, cy - y*sc) for x, y in pitch]

    # construction rays at segment boundaries
    acc, bnds = 0, [0]
    for ang, k in segs:
        acc += ang
        bnds.append(acc)
    sgn = 1.0 if cw else -1.0
    for th in bnds:
        phi = math.radians(sgn*th)
        rr = (rmax + 8)*sc
        b.append(L(cx, cy, cx + rr*math.sin(phi), cy - rr*math.cos(phi), 0.5, LIGHT, dash="2,4"))

    # base circle, offset circle, prime circle
    b.append(Ci(cx, cy, rb*sc, 0.85, LIGHT, dash="4,3"))
    if offset:
        b.append(Ci(cx, cy, abs(offset)*sc, 0.8, LIGHT, dash="2,3"))
    if roller:
        b.append(Ci(cx, cy, (rb + roller)*sc, 0.8, LIGHT, dash="2,3"))
        b.append(P(pitchpoly, 0.8, LIGHT, dash="3,3"))

    # dwell arcs highlighted
    acc = 0
    for ang, k in segs:
        if k == "dwell":
            a1, a2 = sgn*acc, sgn*(acc + ang)
            # radius taken from the actual profile point at this angle (exact, also for offset/flat)
            idx = int(round(len(pts) * (acc % 360.0) / 360.0)) % len(pts)
            r = math.hypot(pts[idx][0], pts[idx][1])*sc
            # blue arc along the profile for the dwell span (same mapping as the profile)
            p1a = math.radians(a1); p2a = math.radians(a2)
            x1, y1 = cx - r*math.sin(p1a), cy - r*math.cos(p1a)
            x2, y2 = cx - r*math.sin(p2a), cy - r*math.cos(p2a)
            large = 1 if ang > 180 else 0
            sweep = 0 if sgn > 0 else 1
            b.append(f'<path d="M{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 {large} {sweep} {x2:.1f},{y2:.1f}" '
                     f'fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
        acc += ang

    b.append(P(poly, 2.0, INK))
    b.append(Ci(cx, cy, 2.4, 1.0, INK, fill=INK))
    b.append(T(cx - 12, cy + 12, "O", 10, INK))

    # follower at zero lift and at max lift
    sgn_y = 1.0
    thr0 = 0.0
    p0 = poly[0]
    b.append(L(p0[0], p0[1], p0[0], p0[1] - 30, 1.6, INK))
    b.append(T(p0[0] + 7, p0[1] - 30, "follower", 8, INK2, anchor="start"))

    # roller drawn where it touches the cam now (theta = 0)
    if roller:
        pcx, pcy = cx + offset*sc, cy - y0*sc
        b.append(Ci(pcx, pcy, roller*sc, 1.3, INK))
        b.append(Ci(pcx, pcy, 1.5, 0.9, INK, fill=INK))
        b.append(L(pcx, pcy, pcx, pcy - 16, 0.9, INK2, dash="3,2"))
        b.append(T(pcx + roller*sc + 8, pcy - 6, "roller", 8, INK2, anchor="start"))

    # labels
    # base circle label with a leader line (no overlap with the profile)
    la = math.radians(205)
    lx, ly = cx + rb*sc*math.cos(la), cy + rb*sc*math.sin(la)
    b.append(L(lx, ly, lx - 16, ly + 14, 0.7, INK2, dash="2,2"))
    b.append(T(lx - 18, ly + 24, "base circle R%g" % rb, 8, INK2, anchor="end"))
    ax = cx + offset*sc
    b.append(T(ax + 9, cy - (rb + h)*sc - 12, "h = %g" % h, 9, RED, anchor="start"))
    if offset:
        b.append(T(cx + 4, cy + 22, "offset e = %g" % offset, 7.5, RED, anchor="start"))
    # rotation arrow
    Ra = 0.40*rmax*sc
    a_from, a_to = (-55.0, 12.0) if cw else (55.0, -12.0)
    p1 = (cx + Ra*math.sin(math.radians(a_from)), cy - Ra*math.cos(math.radians(a_from)))
    p2 = (cx + Ra*math.sin(math.radians(a_to)), cy - Ra*math.cos(math.radians(a_to)))
    b.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{Ra:.1f},{Ra:.1f} 0 0 {1 if cw else 0} {p2[0]:.1f},{p2[1]:.1f}" '
             f'fill="none" stroke="{RED}" stroke-width="1.5" marker-end="url(#ah)"/>')
    b.append(T(cx - 0.86*rmax*sc, cy + 0.62*rmax*sc, "CW" if cw else "CCW", 9.5, RED, bold=True))
    if note:
        b.append(T(cx, H - 8, note, 8, INK2, italic=True))
    return svg(W, H, "".join(b))


def cam_check(segs, h, rb, roller=0.0, flat=0.0, offset=0.0, cw=True):
    pts, pitch, kind, y0 = cam_profile_pts(segs, h, rb, roller, flat, offset, cw)
    rad = [math.hypot(x, y) for x, y in pts]
    out = {"kind": kind, "min_r": min(rad), "max_r": max(rad)}
    # radius at segment boundaries must equal rb + s (knife / roller path)
    acc, rows = 0, []
    for ang, k in segs:
        acc += ang
        s = lift(acc, segs, h)
        expect = rb + s
        got = math.hypot(*pts[min(range(len(pts)), key=lambda i: abs(360.0*i/len(pts) - (acc % 360)))])
        rows.append((k, ang, round(s, 3), round(expect, 3), round(got, 3)))
    out["boundaries"] = rows
    out["radial_ok"] = abs(out["max_r"] - (rb + h)) < 0.02 and abs(out["min_r"] - rb) < 0.02 if not offset else None
    return out
