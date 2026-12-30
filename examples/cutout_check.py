"""Check a cutout for vanished parts, and prepare white-on-white art before background removal.
白地に白い絵の背景透過で、絵そのものが消えていないかを数える / 消す前に地を緑に塗る

  pip install pillow numpy
  python cutout_check.py paint  original.png  painted.png     # paint the outer white area green / 外側の白だけを緑に
  python cutout_check.py lost   original.png  cutout.png      # % of the drawing that became transparent / 絵の何%が消えたか

Both need closed outlines: a gap lets the fill leak into the drawing.
どちらも線が閉じている絵だけ。途切れていると、塗りが絵の中に入る。
"""
import sys
import numpy as np
from PIL import Image, ImageDraw

GREEN = (0, 255, 0)


def paint(img, tol=20):
    img = img.convert("RGB")
    w, h = img.size
    for corner in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        ImageDraw.floodfill(img, corner, GREEN, thresh=tol)
    return img


def lost(original, cutout):
    drawing = ~(np.array(paint(original)) == GREEN).all(axis=2)
    alpha = np.array(cutout.convert("RGBA").resize(original.size).getchannel("A"))
    if not drawing.any():
        sys.exit("The fill covered everything: the outline is open. / 線が途切れていて、全部塗られました")
    return (drawing & (alpha < 128)).sum() / drawing.sum() * 100


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("paint", "lost"):
        sys.exit(__doc__)
    mode, a, b = sys.argv[1:]
    if mode == "paint":
        paint(Image.open(a)).save(b)
        print("saved / 保存:", b)
    else:
        print(f"{lost(Image.open(a), Image.open(b)):.0f}% of the drawing is transparent / 絵の中で透明になった割合")
