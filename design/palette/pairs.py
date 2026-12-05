import math
exec(open("oklch.py").read())
O = lambda L, C, h: from_oklch(L, C, h)
pairs = {
 "p0 current":                 ("#f26b43", "#3e95fe", "hues 142 apart, identical luminance"),
 "p1 true complement":         (O(.70, .19, 40), O(.70, .25, 220), "hue + 180, same lightness: maximum vibration"),
 "p2 complement + value":      (O(.70, .19, 40), O(.48, .25, 225), "hue + 180, blue darker: orange leads"),
 "p3 painter's ultramarine":   (O(.70, .20, 42), O(.45, .25, 264), "RYB complement: burnt orange vs ultramarine"),
 "p4 vivid cobalt":            (O(.72, .21, 45), O(.55, .25, 255), "both at max chroma, 0.17 lightness gap"),
 "p5 navy anchor":             (O(.68, .20, 38), O(.33, .14, 255), "near-ink blue: orange is the only color"),
}
def hexbin(x0, y0, orange, blue):
    out = ""
    for q in range(-4, 5):
        for s in range(-4, 5):
            x, y = x0 + math.sqrt(3) * 9 * (q + s / 2), y0 + 13.5 * s
            d = math.hypot(x - x0 - 8, y - y0 + 6)
            if math.hypot(x - x0, y - y0) > 46: continue
            color = orange if d < 16 else blue if d < 36 else "#8f8b85"
            out += f'<polygon points="{" ".join(f"{x+8.2*math.cos(math.radians(a)):.1f},{y+8.2*math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 60))}" fill="{color}"/>'
    return out
def bars(x0, y0, orange, blue):
    out = ""
    for i, (a, b) in enumerate(((30, 50), (55, 40), (70, 62), (45, 80))):
        out += f'<rect x="{x0+i*34}" y="{y0-a}" width="14" height="{a}" fill="{orange}"/><rect x="{x0+i*34+15}" y="{y0-b}" width="14" height="{b}" fill="{blue}"/>'
    return out
W, H = 1400, 180
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" font-family="Helvetica"><rect width="{W}" height="{W}" fill="#ffffff"/>'
for i, (name, (orange, blue, note)) in enumerate(pairs.items()):
    y = 20 + i * H
    lo, co, ho = to_oklch(orange); lb, cb, hb = to_oklch(blue)
    gap = abs((ho - hb + 180) % 360 - 180)
    svg += f'<rect x="0" y="{y}" width="700" height="{H-10}" fill="#f7f5f0"/><rect x="700" y="{y}" width="{W-700}" height="{H-10}" fill="#161513"/>'
    svg += f'<text x="20" y="{y+30}" font-size="22" font-weight="bold" fill="#1c1b19">{name}</text><text x="20" y="{y+56}" font-size="15" fill="#55524d">{note}</text>'
    svg += f'<rect x="20" y="{y+72}" width="70" height="70" fill="{orange}"/><rect x="90" y="{y+72}" width="70" height="70" fill="{blue}"/>'
    svg += f'<text x="175" y="{y+92}" font-size="14" fill="#1c1b19">{orange}  L {lo:.2f}  C {co:.2f}  h {ho:.0f}</text>'
    svg += f'<text x="175" y="{y+112}" font-size="14" fill="#1c1b19">{blue}  L {lb:.2f}  C {cb:.2f}  h {hb:.0f}</text>'
    svg += f'<text x="175" y="{y+132}" font-size="14" fill="#1c1b19">hue gap {gap:.0f}°   lightness gap {abs(lo-lb):.2f}   contrast {contrast(orange, blue):.2f}:1</text>'
    for x0, bg in ((540, 0), (790, 1)):
        svg += hexbin(x0 + 40, y + 85, orange, blue) if True else ""
    svg += bars(950, y + 150, orange, blue) + f'<text x="1110" y="{y+92}" font-size="40" font-weight="bold" fill="{orange}">data</text><text x="1210" y="{y+92}" font-size="40" font-weight="bold" fill="{blue}">vil</text>'
    svg += f'<text x="1110" y="{y+140}" font-size="40" font-weight="bold" fill="{blue}">data</text><text x="1210" y="{y+140}" font-size="40" font-weight="bold" fill="{orange}">vil</text>'
open("pairs.svg", "w").write(svg + "</svg>")
for name, (o, b, _) in pairs.items(): print(name, o, b)
