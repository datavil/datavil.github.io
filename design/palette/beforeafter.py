import re
from p4 import MAP
D = "/Users/zaf4/datavil/"
rows = [("datavil", "datavil.github.io/datavil-logo.svg", "datavil.github.io/datavil-logo-dark.svg"),
        ("framex", "framex/.github/framex-logo-light.svg", "framex/.github/framex-logo-dark.svg"),
        ("cellestial", "cellestial/assets/cellestial-logo-light.svg", "cellestial/assets/cellestial-logo-dark.svg"),
        ("ggtui", "ggtui/design/logo/final/ggtui-logo-light.svg", "ggtui/design/logo/final/ggtui-logo-dark.svg"),
        ("ggrust", "ggrust/assets/logo/ggrust-logo-light.svg", "ggrust/assets/logo/ggrust-logo-dark.svg"),
        ("ggrust favicon", "ggrust/assets/logo/ggrust-favicon.svg", "ggrust/assets/logo/ggrust-favicon.svg")]
def recolor(svg):
    return re.sub("#[0-9a-fA-F]{6}", lambda m: MAP.get(m.group(0).lower(), m.group(0)), svg)
def place(svg, x, y, height):
    w, h = map(float, re.search(r'viewBox="[\d.\- ]+? [\d.\- ]+? ([\d.]+) ([\d.]+)"', svg).groups())
    return re.sub(r"<svg ", f'<svg x="{x}" y="{y}" height="{height}" width="{height * w / h:.0f}" ', svg, count=1)
ROW, TOP = 150, 110
out = f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1600" font-family="Helvetica"><rect width="800" height="1600" fill="#f7f5f0"/><rect x="800" width="800" height="1600" fill="#161513"/>'
for x, ink, mode in ((0, "#1c1b19", "light page"), (800, "#f7f5f0", "dark page")):
    out += f'<text x="{x+150}" y="60" font-size="26" font-weight="bold" fill="{ink}">Before</text><text x="{x+500}" y="60" font-size="26" font-weight="bold" fill="{ink}">After (p4)</text>'
    out += f'<text x="{x+150}" y="88" font-size="16" fill="#8f8b85">{mode}</text>'
for i, (name, light, dark) in enumerate(rows):
    y = TOP + i * ROW
    height = 56 if "favicon" in name else 90 if name in ("datavil", "ggrust") else 64
    for x, path, ink in ((0, light, "#55524d"), (800, dark, "#8f8b85")):
        svg = open(D + path).read()
        if name == "datavil" and x == 0:
            svg = re.sub(r"@media[^{]*\{[^}]*\{[^}]*\}[^}]*\}", "", svg)  # show the light rendering
        out += f'<text x="{x+20}" y="{y+height/2+6}" font-size="17" fill="{ink}">{name}</text>'
        out += place(svg, x + 150, y, height) + place(recolor(svg), x + 470, y, height)
open("beforeafter.svg", "w").write(out + "</svg>")
