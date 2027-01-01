# Examples / 例

## `cutout_check.py`: did the background remover eat the drawing? / 絵まで消えていないか数える

White-on-white art is hard for background removal: the white body can be treated as background. On a white page you will not notice.

白地に白い絵の背景を消すと、体まで背景として消える事があります。白い画面では気づけません。

| Drawing / 絵 | As is / そのまま | White ground painted green first / 先に地を緑に塗る |
|---|---|---|
| Rabbit / うさぎ | 69% lost | 1% lost |
| Penguin / ペンギン | 39% lost | 1% lost |
| Panda / パンダ | 17% lost | not tested / 未測定 |
| Snowman / 雪だるま | 2% lost | not tested / 未測定 |

"Lost" = pixels inside the drawing with alpha below 128. One run each, on AI-generated drawings, with the `remove_background` tool (IS-Net). Your images will differ.

「消えた」は、絵の中で不透明度が128未満の画素の割合です。AIで作った絵で各1回、`remove_background`（IS-Net）の結果です。別の絵では変わります。

```
pip install pillow numpy
python cutout_check.py paint original.png painted.png
python cutout_check.py lost  original.png cutout.png
```

It needs closed outlines and a plain background: a gap lets the fill leak into the drawing. If the drawing uses green, change `GREEN`.

線が閉じていて、地が無地の絵だけで使えます。緑を使っている絵なら、`GREEN` を別の色にしてください。

## `check_transparent.py`: is that PNG really transparent? / その PNG、本当に透明？

Image models can return a white box, or a checkerboard painted into the picture, when asked for a "transparent background". This script tells the cases apart.

画像 AI に「背景は透明で」と頼むと、白い四角や、市松模様を描いた絵が返る事があります。本当に透明かを見分けます。

```
pip install pillow numpy
python check_transparent.py picture.png
```

| File / ファイル | Output / 出力 |
|---|---|
| Real cutout / 透過 PNG | `transparent: 98% of pixels are see-through` |
| Saved on white / 白で保存 | `NOT transparent: solid background, about (255, 255, 255)` |
| Painted checkerboard / 描かれた市松模様 | `NOT transparent: the checkerboard is painted into the picture` |

Limits: the checkerboard test misses a board that was resized or drawn in perspective. It still says "NOT transparent", just without the reason. Tested on 7 sample files.

限界：縮小した市松模様や、斜めに描かれた市松模様は、市松とは見分けられません（「透明ではない」とは出ます）。見本の7ファイルで確かめました。

Try the background remover in the browser (20 images a day, free, login required) / ブラウザで試す（1日20枚まで無料・ログインが必要）:

- https://heatgpu.com/heat-ai/en/make/?utm_source=github&utm_medium=listing&utm_campaign=mau_gh_1230
- https://heatgpu.com/heat-ai/ja/make/?utm_source=github&utm_medium=listing&utm_campaign=mau_gh_1230
