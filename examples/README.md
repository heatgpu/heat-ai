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

Try the background remover in the browser (20 images a day, free, login required) / ブラウザで試す（1日20枚まで無料・ログインが必要）:

- https://heatgpu.com/heat-ai/en/make/?utm_source=github&utm_medium=listing&utm_campaign=mau_gh_1230
- https://heatgpu.com/heat-ai/ja/make/?utm_source=github&utm_medium=listing&utm_campaign=mau_gh_1230
