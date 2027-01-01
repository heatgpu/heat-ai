import sys
import numpy as np
from collections import Counter
from PIL import Image

def runs(row):
    cut = np.flatnonzero(np.diff(row)) + 1
    return np.diff(np.concatenate([[0], cut, [len(row)]]))

def checkerboard(rgb):
    """True if a row near the top alternates between two greys in equal steps."""
    row = (rgb[2].astype(int) + 4) // 8
    top = Counter(map(tuple, row)).most_common(2)
    if len(top) < 2 or sum(n for _, n in top) < len(row) * 0.9:
        return False
    a, b = (np.array(c) for c, _ in top)
    if max(np.ptp(a), np.ptp(b)) > 1:
        return False
    near_b = np.abs(row - b).sum(1) < np.abs(row - a).sum(1)
    inner = runs(near_b.astype(int))[1:-1]
    return len(inner) >= 4 and np.ptp(inner) <= 2

def diagnose(path):
    im = Image.open(path)
    rgba = np.array(im.convert("RGBA"))
    alpha, rgb = rgba[..., 3], rgba[..., :3]
    clear = (alpha < 128).mean() * 100
    if clear > 0:
        return f"transparent: {clear:.0f}% of pixels are see-through"
    if checkerboard(rgb):
        return "NOT transparent: the checkerboard is painted into the picture"
    edge = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    if edge.std(0).max() < 3:
        return f"NOT transparent: solid background, about {tuple(int(v) for v in np.median(edge, 0))}"
    return "NOT transparent: no see-through pixels"

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(f"{p}: {diagnose(p)}")
