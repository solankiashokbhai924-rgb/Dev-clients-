# -*- coding: utf-8 -*-
"""Post-pass: make sure every important figure actually appears in the 10-paper
solved document.  assmeble.py only fills {{FIG:...}} markers that were written
into the static p1..p10.html files, so here we insert the remaining figures by
matching the *question text* and dropping the <figure> into that answer block.
"""
import io
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_figs

DOC = "/home/user/Dev-clients-/public/exam-prep/tom-di03000141-10-papers-solved.html"

# question-text pattern -> figure keys (first matching question wins)
RULES = [
    (r"internal expanding", ["brake_internal"]),
    (r"band (and|&) block", ["brake_band_block"]),
    (r"differential band", ["brake_diff_band"]),
    (r"types of brake|classif\w* of brake|state the types of brake", ["brake_block", "brake_band"]),
    (r"follower motion|motion of the follower|S\.?H\.?M|simple harmonic", ["disp_shm"]),
    (r"uniform velocity|uniform acceleration", ["disp_uv", "disp_uarm"]),
    (r"double slider|elliptical trammel", ["double_slider"]),
    (r"flywheel", ["flywheel_rim"]),
    (r"define friction|friction and (list|state)", ["friction_block"]),
    (r"types of cam|classif\w* of cam|according to (the )?(shape|motion)", ["cam_types"]),
    (r"chain drive", ["chain_drive"]),
    (r"classif\w* of dynamometer|types of dynamometer", ["dyn_class_tree"]),
    (r"structure and (a )?machine|difference between structure", ["structure_vs_machine"]),
    (r"flywheel and (the )?governor|function of flywheel", ["fly_vs_gov"]),
    (r"porter governor", ["porter_governor"]),
    (r"cross(ed)? belt|ratio of (the )?tension", ["belt_crossed"]),
]

# second pass: append these even when the answer already carries one figure
MANUAL = [
    ("double slider crank mechanism", ["double_slider"]),
    ("describe any one type of follower motion", ["disp_uv", "disp_uarm"]),
    ("types of brake", ["brake_internal"]),
    ("classification of mechanical power transmission", ["belt_crossed"]),
    ("list types of governor", ["porter_governor"]),
]


def main():
    html = io.open(DOC, encoding="utf-8").read()
    FIGS = build_figs.FIGS

    # which figures are already in the document?
    present = {k for k, v in FIGS.items() if v in html}
    added = []

    chunks = re.split(r'(?=<div class="qhead")', html)
    out = [chunks[0]]
    for ch in chunks[1:]:
        if "<svg" in ch:
            out.append(ch)
            continue
        m = re.search(r'<div class="qhead">.*?<span>(.*?)</span><span class="qm">', ch, re.S)
        qtext = re.sub(r"<[^>]+>", "", m.group(1)) if m else ""
        low = qtext.lower()
        for pat, keys in RULES:
            pick = [k for k in keys if k not in present and k in FIGS]
            if pick and re.search(pat, low):
                figs = "".join(
                    '<figure class="fig">%s<figcaption>આકૃતિ — %s</figcaption></figure>' % (FIGS[k], k)
                    for k in pick)
                ch = ch.replace('<div class="sol"><span class="lbl">જવાબ</span>',
                                '<div class="sol"><span class="lbl">જવાબ</span>' + figs, 1)
                present.update(pick)
                added.extend(pick)
                break
        out.append(ch)
    html = "".join(out)

    # ---- second pass: answers that already had a figure but still deserve these ----
    chunks = re.split(r'(?=<div class="qhead")', html)
    out = [chunks[0]]
    for ch in chunks[1:]:
        m = re.search(r'<div class="qhead">.*?<span>(.*?)</span><span class="qm">', ch, re.S)
        qtext = re.sub(r"<[^>]+>", "", m.group(1)).lower() if m else ""
        for pat, keys in MANUAL:
            pick = [k for k in keys if k not in present and k in FIGS]
            if pick and pat in qtext:
                figs = "".join(
                    '<figure class="fig">%s<figcaption>આકૃતિ — %s</figcaption></figure>' % (FIGS[k], k)
                    for k in pick)
                cut = ch.rfind("</div>")
                ch = ch[:cut] + figs + ch[cut:]
                present.update(pick)
                added.extend(pick)
                break
        out.append(ch)
    html = "".join(out)

    # keep the "figure checked" number in the verification table truthful
    html = re.sub(r"\d+ આકૃતિ દસ્તાવેજમાં જ દોરેલી",
                  "%d આકૃતિ દસ્તાવેજમાં જ દોરેલી" % len(used0 := {k for k, v in FIGS.items() if v in html}),
                  html)
    # de-duplicate the supplementary figure number: keep captions simple
    io.open(DOC, "w", encoding="utf-8").write(html)
    used = {k for k, v in FIGS.items() if v in html}
    print("added figures:", added)
    print("figures in document:", len(used), "| still unused:", sorted(set(FIGS) - used))


if __name__ == "__main__":
    main()
