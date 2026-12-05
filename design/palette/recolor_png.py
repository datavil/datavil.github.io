"""Recolor a rendered PNG from the old palette to p4, keeping anti-aliased edges.

Each pixel is explained as a blend of two known colors (palette, backgrounds, inks,
greys found in the logo sources). Blends that involve an old palette color are redrawn
with the new color at the same mix; everything else is left untouched.
"""
import re, sys
from itertools import combinations
import numpy as np
from PIL import Image
sys.path.insert(0, "/Users/zaf4/datavil/logo-concepts/palette")
from p4 import MAP
rgb = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)
known = set(MAP) | {"#f7f5f0", "#161513", "#1c1b19", "#ffffff", "#000000", "#1a1a1a"}
for source in sys.argv[2:]:
    known |= {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", open(source).read())}
known = sorted(known - set(MAP.values()))
path = sys.argv[1]
image = Image.open(path); mode = image.mode
data = np.asarray(image.convert("RGBA")).astype(float); pixels = data[..., :3].reshape(-1, 3)
best = np.full(len(pixels), np.inf); new = pixels.copy()
for a, b in combinations(known, 2):
    A, B = rgb(a), rgb(b); d = B - A
    t = np.clip(((pixels - A) @ d) / (d @ d), 0, 1)
    residual = ((pixels - A - t[:, None] * d) ** 2).sum(1)
    better = residual < best; best[better] = residual[better]
    A2, B2 = rgb(MAP.get(a, a)), rgb(MAP.get(b, b))
    new[better] = (A2 + t[better, None] * (B2 - A2)) if (a in MAP or b in MAP) else pixels[better]
changed = (best < 60) & (np.abs(new - pixels).sum(1) > 0.5)
pixels[changed] = new[changed]
data[..., :3] = pixels.reshape(data.shape[:2] + (3,))
out = Image.fromarray(np.round(data).astype(np.uint8), "RGBA")
(out if mode == "RGBA" else out.convert(mode)).save(path)
print(f"{changed.mean()*100:5.1f}% recolored, {(best >= 60).mean()*100:4.1f}% unexplained  {path}")
