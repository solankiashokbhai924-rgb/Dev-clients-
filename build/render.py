import re, sys, pymupdf, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def render(svg, out_png, w=900):
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    W, H = float(m.group(1)), float(m.group(2))
    s = svg.replace(f'width="100%" style="max-width:{W:g}px;height:auto"',
                    f'width="{W:g}" height="{H:g}"')
    tmp = "/tmp/_render.svg"
    open(tmp, "w", encoding="utf-8").write(s)
    d = pymupdf.open(tmp)
    pg = d[0]
    zoom = w / W
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
    pix.save(out_png)
    return out_png, pix.width, pix.height
