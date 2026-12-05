# datavil palette record (December 2026)

The org logos (datavil, framex, cellestial, ggtui, ggrust) share one orange and one blue.
This folder holds the study that replaced the first pair.

## Why it changed

Measured in OKLCH, the old pair `#f26b43` / `#3e95fe` had identical luminance (contrast
1.00:1) and hues 142 degrees apart. With no lightness difference neither color led, and
the pair read as flat.

## Candidates (`pairs.png`, `pairs.py`)

| Pair | Idea | Verdict |
| --- | --- | --- |
| p0 current | 142 degrees apart, same lightness | flat |
| p1 true complement | hue + 180, same lightness | vibrates, too cyan |
| p2 complement + value | hue + 180, darker teal | muddy, weak on dark |
| p3 painter's ultramarine | burnt orange against ultramarine | strongest, dark on dark |
| p4 vivid cobalt | both at full chroma, blue darker | chosen |
| p5 navy anchor | near-ink blue | blue vanishes on dark |

## Chosen: p4 (`p4.py`)

| Role | Light pages | Dark pages |
| --- | --- | --- |
| orange | `#ef6505` | `#ff772f` |
| blue | `#0161bd` | `#047df1` |

The dark-page blue is a step lighter than p4's `#026fd7` so it reads on `#161513`.
ggrust's darker orange steps became `#ca5404` and `#89411c` (same lightness, new hue).
`beforeafter.png` shows every logo before and after. `apply.py` swapped the hex codes in
the SVGs and build scripts (each repo's `design/logo/final/build.py` then reproduced its
files exactly); `recolor_png.py` recolored the PNGs while keeping anti-aliased edges.
