import math
def lin(c): return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
def gam(c): return 12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4)-0.055
def to_oklch(hexcolor):
    r, g, b = (lin(int(hexcolor[i:i+2], 16)/255) for i in (1, 3, 5))
    l = (0.4122214708*r+0.5363325363*g+0.0514459929*b)**(1/3); m = (0.2119034982*r+0.6806995451*g+0.1073969566*b)**(1/3); s = (0.0883024619*r+0.2817188376*g+0.6299787005*b)**(1/3)
    L = 0.2104542553*l+0.7936177850*m-0.0040720468*s; a = 1.9779984951*l-2.4285922050*m+0.4505937099*s; bb = 0.0259040371*l+0.7827717662*m-0.8086757660*s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360
def raw(L, C, h):
    a, b = C*math.cos(math.radians(h)), C*math.sin(math.radians(h))
    l, m, s = (L+0.3963377774*a+0.2158037573*b)**3, (L-0.1055613458*a-0.0638541728*b)**3, (L-0.0894841775*a-1.2914855480*b)**3
    return (4.0767416621*l-3.3077115913*m+0.2309699292*s, -1.2684380046*l+2.6097574011*m-0.3413193965*s, -0.0041960863*l-0.7034186147*m+1.7076147010*s)
def from_oklch(L, C, h):
    while any(v < -1e-4 or v > 1+1e-4 for v in raw(L, C, h)): C -= 0.002   # clip chroma into sRGB
    return "#" + "".join(f"{round(255*gam(min(max(v, 0), 1))):02x}" for v in raw(L, C, h))
def luminance(hexcolor): return sum(w*lin(int(hexcolor[i:i+2], 16)/255) for w, i in ((0.2126, 1), (0.7152, 3), (0.0722, 5)))
def contrast(x, y): a, b = sorted((luminance(x), luminance(y))); return (b+0.05)/(a+0.05)
