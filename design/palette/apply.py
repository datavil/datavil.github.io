"""Swap the old palette hex codes for p4 in the given text files (case-insensitive)."""
import re, sys
sys.path.insert(0, "/Users/zaf4/datavil/logo-concepts/palette")
from p4 import MAP
pattern = re.compile("|".join(MAP), re.I)
for path in sys.argv[1:]:
    text = open(path).read()
    new, n = pattern.subn(lambda m: MAP[m.group(0).lower()], text)
    if n: open(path, "w").write(new)
    print(f"{n:4d} {path}")
