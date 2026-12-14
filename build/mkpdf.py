# -*- coding: utf-8 -*-
"""Build a print-ready PDF from one of the HTML deliverables.

No browser is available in this container, so the PDF is produced with MuPDF's
layout engine (PyMuPDF Story).  Everything the browser would have to lay out is
handled here:

* every inline <svg> figure is rasterised once (cached) and embedded as a PNG,
* the page CSS is replaced by a simple print stylesheet (fonts, spacing, tables),
* Gujarati text is set in Noto Sans Gujarati (bundled in build/fonts/), which
  MuPDF shapes correctly (conjuncts + matras verified by eye).

usage:  python3 mkpdf.py <input.html> <output.pdf> [title]
"""
import base64
import hashlib
import io
import os
import re
import sys

import pymupdf
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
REG = "NotoSansGujarati-Regular.ttf"
BOLD = "NotoSansGujarati-Bold.ttf"

# ---- which characters can the Gujarati face draw?  everything else goes to DejaVu ----
def _cmap(path):
    f = TTFont(path)
    cps = set()
    for t in f["cmap"].tables:
        cps |= set(t.cmap.keys())
    return cps

GU_CPS = _cmap(os.path.join(FONT_DIR, REG))

def split_runs(htm: str) -> str:
    """Wrap every run of characters the Gujarati face cannot draw in <span class=lat>."""
    import html as _h
    parts = re.split(r"(<[^>]*>)", htm)
    for i, part in enumerate(parts):
        if part.startswith("<"):
            continue
        txt = _h.unescape(part)
        if not txt:
            continue
        out, run, cur = [], "", None
        for ch in txt:
            kind = "gu" if ord(ch) in GU_CPS else "lat"
            if cur is None or kind == cur:
                run += ch
            else:
                out.append(run if cur == "gu" else '<span class="lat">%s</span>' % _h.escape(run, quote=False))
                run = ch
            cur = kind
        if run:
            out.append(run if cur == "gu" else '<span class="lat">%s</span>' % _h.escape(run, quote=False))
        parts[i] = "".join(out)
    return "".join(parts)


CSS = """
@font-face {font-family: gu;  src: url(%s);}
@font-face {font-family: gub; src: url(%s);}
@font-face {font-family: dv;  src: url(DejaVuSans.ttf);}
.lat {font-family: dv;}
body      {font-family: gu; font-size: 9.6pt; line-height: 1.5; color: #16202b;}
h1        {font-family: gub; font-size: 15pt; margin: 0 0 6pt 0; color: #0b3d2e;}
h2        {font-family: gub; font-size: 11.5pt; margin: 12pt 0 4pt 0; color: #0f4c81;
           border-bottom: 1.2pt solid #b9c9d8; padding-bottom: 2pt;}
h3        {font-family: gub; font-size: 10pt; margin: 8pt 0 3pt 0; color: #12303f;}
p         {margin: 3pt 0;}
ul, ol    {margin: 3pt 0 3pt 14pt;}
li        {margin: 1.5pt 0;}
b, strong {font-family: gub;}
b .lat, strong .lat {font-family: dv;}
table     {border-collapse: collapse; width: 100%%; font-size: 8.6pt; margin: 5pt 0;}
th        {background-color: #eef3f8; border: 0.6pt solid #c9d6e2; padding: 2.5pt; text-align: left;}
td        {border: 0.6pt solid #c9d6e2; padding: 2.5pt; vertical-align: top;}
.card, .qcard {border: 0.7pt solid #dfe6ee; background-color: #fbfdff;
           padding: 5pt 7pt; margin: 6pt 0;}
.qhead span {margin-right: 7pt;}
.qhead    {font-family: gub; font-size: 9.4pt; color: #12303f; background-color: #eef3f8;
           border-left: 3pt solid #0f4c81; padding: 3pt 5pt; margin: 8pt 0 3pt 0;}
.qn       {font-family: gub; color: #0b6b50;}
.qm       {font-family: gub; color: #b45309;}
.lbl      {font-family: gub; color: #0b6b50;}
.qtext    {font-size: 8.8pt; color: #34495e; border-left: 2pt solid #cfdae6; padding-left: 5pt; margin: 3pt 0;}
.where, .dup, .badge, .freq, .rank {font-size: 8.2pt; color: #5b6b7c;}
.note     {font-size: 8.6pt; background-color: #fff8e6; padding: 4pt 6pt;}
.ok       {font-size: 8.6pt; background-color: #eef8f3; padding: 4pt 6pt;}
figure    {margin: 4pt 0; text-align: center;}
img       {margin: 1pt 0;}
a         {color: #0f4c81;}
.badge    {font-size: 8pt; color: #33475b; margin-right: 8pt;}
figcaption{font-size: 7.8pt; color: #5b6b7c; margin-top: 1pt;}
svg       {display: none;}
""" % (REG, BOLD)

_cache = {}


def svg_to_png_data_uri(svg: str):
    """Rasterise an inline SVG once (cropped to its ink) and return a PNG data URI."""
    h = hashlib.md5(svg.encode("utf-8")).hexdigest()
    if h in _cache:
        return _cache[h]
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    vw, vh = (float(m.group(1)), float(m.group(2))) if m else (430.0, 250.0)
    # the html sets width="100%" on the root svg which makes MuPDF open it as a
    # page-sized canvas -> force the real viewBox size before rasterising
    svg2 = re.sub(r'width="100%"', 'width="%g"' % vw, svg, count=1)
    svg2 = svg2.replace('<svg ', '<svg height="%g" ' % vh, 1)
    doc = pymupdf.open(stream=svg2.encode("utf-8"), filetype="svg")
    page = doc[0]
    sc = min(3.0, 760.0 / max(vw, 1.0))
    pix = page.get_pixmap(matrix=pymupdf.Matrix(sc, sc), alpha=False)
    # crop away the surrounding white space
    w, hgt, comp, stride = pix.width, pix.height, pix.n, pix.stride
    samp = pix.samples
    minx, miny, maxx, maxy = w, hgt, -1, -1
    for y in range(hgt):
        row = y * stride
        for x in range(0, w):
            i = row + x * comp
            if samp[i] < 246 or samp[i + 1] < 246 or samp[i + 2] < 246:
                if x < minx: minx = x
                if x > maxx: maxx = x
                if y < miny: miny = y
                if y > maxy: maxy = y
    if maxx < 0:
        minx, miny, maxx, maxy = 0, 0, w - 1, hgt - 1
    pad = 4
    # pixel bbox -> unscaled page rectangle (the pixmap was rendered with scale sc)
    clip = pymupdf.Rect(max(0, minx - pad) / sc, max(0, miny - pad) / sc,
                        min(w, maxx + pad) / sc, min(hgt, maxy + pad) / sc)
    pix2 = page.get_pixmap(matrix=pymupdf.Matrix(sc, sc), clip=clip, alpha=False)
    png = pix2.tobytes("png")
    uri = "data:image/png;base64," + base64.b64encode(png).decode("ascii")
    _cache[h] = (uri, pix2.width, pix2.height)
    return _cache[h]


def build(src_html: str, out_pdf: str, title: str = ""):
    html = io.open(src_html, encoding="utf-8").read()
    body = html.split("<body>", 1)[-1].rsplit("</body>", 1)[0]
    body = re.sub(r"<style.*?</style>", "", body, flags=re.S)
    body = re.sub(r"<script.*?</script>", "", body, flags=re.S)
    body = re.sub(r"<button.*?</button>", "", body, flags=re.S)

    # inline SVG -> centred PNG
    def repl(m):
        svg = m.group(0)
        mm = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
        w, h = (float(mm.group(1)), float(mm.group(2))) if mm else (430.0, 250.0)
        uri, pw, ph = svg_to_png_data_uri(svg)
        width = min(232.0, (w / h) * 160.0 if h else 232.0)
        height = width * ph / pw
        return ('<img src="%s" width="%.0f" height="%.0f"/>' % (uri, width, height))

    body = re.sub(r"</span><span", "</span> <span", body)   # keep inline spans from running together
    body = re.sub(r"</span><br\s*/?>", "</span> ", body)
    body = re.sub(r"<svg\b.*?</svg>", repl, body, flags=re.S)
    body = split_runs(body)

    doc_html = ('<html><body>%s</body></html>' % body)
    arch = pymupdf.Archive()
    arch.add(os.path.join(FONT_DIR, REG), REG)
    arch.add(os.path.join(FONT_DIR, BOLD), BOLD)
    arch.add(os.path.join(FONT_DIR, "DejaVuSans.ttf"), "DejaVuSans.ttf")

    story = pymupdf.Story(html=doc_html, user_css=CSS, archive=arch)
    mb = pymupdf.paper_rect("a4")
    margin = 30
    where = mb + (margin, margin, -margin, -margin)

    tmp = out_pdf + ".tmp.pdf"
    writer = pymupdf.DocumentWriter(tmp)
    more, pages = 1, 0
    while more:
        dev = writer.begin_page(mb)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
        pages += 1
        if pages > 400:
            break
    writer.close()

    # page numbers + running title
    d = pymupdf.open(tmp)
    n = d.page_count
    for i, page in enumerate(d, 1):
        if title:
            page.insert_text((30, 20), title, fontsize=7, fontname="helv", color=(0.42, 0.5, 0.58))
        page.insert_text((page.rect.width - 60, page.rect.height - 16),
                         "%d / %d" % (i, n), fontsize=7.5, fontname="helv",
                         color=(0.42, 0.5, 0.58))
    d.set_metadata({"title": title or os.path.basename(out_pdf),
                    "author": "GTU TOM — Theory of Machines and Mechanisms"})
    d.save(out_pdf, garbage=4, deflate=True, clean=True)
    d.close()
    os.remove(tmp)
    d = pymupdf.open(out_pdf)
    print("%s -> %d pages, %.1f MB" % (out_pdf, d.page_count, os.path.getsize(out_pdf) / 1e6))
    return out_pdf


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    title = sys.argv[3] if len(sys.argv) > 3 else ""
    build(src, out, title)
