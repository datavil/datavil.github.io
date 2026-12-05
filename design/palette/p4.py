import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "oklch.py")).read())
O = from_oklch
def shift(old, hue=45, boost=1.15):
    """Same lightness as an old orange step, moved to the p4 hue with p4's extra chroma."""
    L, C, h = to_oklch(old); return O(L, C * boost, hue)
MAP = {  # old -> p4
    "#e4572e": O(.67, .21, 45),   # light-mode orange
    "#2485f1": O(.50, .25, 255),  # light-mode blue
    "#f26b43": O(.72, .21, 45),   # dark-mode orange (p4 as shown)
    "#3e95fe": O(.60, .25, 255),  # dark-mode blue, a step lighter than p4's #026fd7 so it reads on dark
    "#c4583a": shift("#c4583a"),  # ggrust orange steps
    "#85432f": shift("#85432f"),
}
if __name__ == "__main__":
    for old, new in MAP.items():
        print(old, "->", new, ["%.2f" % v for v in to_oklch(new)], "on paper %.2f" % contrast(new, "#f7f5f0"), "on dark %.2f" % contrast(new, "#161513"))
