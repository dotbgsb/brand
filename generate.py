import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

font_path, out_dir = sys.argv[1], sys.argv[2]
TEXT = ".bgsb"
FG = "#E1AD01"
BG = "#000000"

font = TTFont(font_path)
gs = font.getGlyphSet()
cmap = font.getBestCmap()
upm = font["head"].unitsPerEm


def text_path():
    pen = SVGPathPen(gs)
    bounds = BoundsPen(gs)
    x = 0
    for ch in TEXT:
        name = cmap[ord(ch)]
        t = (1, 0, 0, -1, x, 0)
        gs[name].draw(TransformPen(pen, t))
        gs[name].draw(TransformPen(bounds, t))
        x += gs[name].width
    return pen.getCommands(), bounds.bounds


d, (xmin, ymin, xmax, ymax) = text_path()
tw, th = xmax - xmin, ymax - ymin


def svg(w, h, text_width, bg=True):
    s = text_width / tw
    tx = (w - tw * s) / 2 - xmin * s
    ty = (h - th * s) / 2 - ymin * s
    rect = f'<rect width="{w}" height="{h}" fill="{BG}"/>' if bg else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'{rect}<path fill="{FG}" transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f})" d="{d}"/></svg>\n'
    )


variants = {
    "logo-square.svg": svg(1024, 1024, 800),
    "logo-banner.svg": svg(1280, 640, 760),
    "wordmark.svg": svg(round(tw / th * 200) + 40, 240, round(tw / th * 200), bg=False),
}
for name, content in variants.items():
    with open(f"{out_dir}/{name}", "w") as f:
        f.write(content)
print("ok", tw, th)
