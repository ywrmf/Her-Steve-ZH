# 相框、光门、白场和转身

这一组从源帧 1349 开始，到 1628 之前结束。对应工程帧 509–787，输出 60 fps 时最后一个采样点为工程帧 787.5。工程帧加 840 得到下面使用的源帧号。所有坐标以 720 × 720 画面为准，导出时自动放大到 1440 × 1440。

## 看一个检查点

在工程根目录并激活主工程的 Python 环境后运行下面的命令。第一行看光门和人影，第二行看完整细字，第三行看白场最后一个半帧。

```bash
python render.py --still 562 -o gateway.png
python render.py --still 717 -o words.png
python render.py --still 787.5 -o turn.png
```

整组单独导出时运行 `python render.py --start 509 --end 788 -o gateway.mp4`。需要主工程的声音文件与 FFmpeg。渲染入口为 `scenes/burn.py` 中的 `render(n, s)`，其中 `n` 为源帧号，`s=1` 预览，`s=2` 正式输出。修改带缓存的字形、图形或轨迹后重新启动渲染进程。

## 图层和控制项

| 画面 | 可编辑文件 | 调整位置 |
| --- | --- | --- |
| 画框后退、光门与地面亮带 | `scenes/burn_light.py`、`tracks/burn/door.csv`、`tracks/burn/light.csv` | 门框四角、落地点、地面光带轮廓、光晕与曝光。最后一条亮度记录用于维持白场到硬切前 |
| 相框中的树、长椅、人物与 Lonely | `scenes/burn_fade.py` | 分开控制树干、标题笔画、座椅、头发和衣物的颜色及淡出。相框起始接用前镜的 `portrait`、`autumn`、`bench` |
| 上下两行方格字 | `scenes/burn_titles.py` | `BLOCKS` 指定每个笔画，`TOP_ROW` 和 `BOTTOM_ROW` 指定字距、字高及词组。`news` 控制每个词的出现和消失 |
| 黑影靠近画框 | `scenes/burn_man.py`、`tracks/burn/man.csv` | 头顶、双肩和手的位置，衣料颜色、手臂偏转、几何切角与景深 |
| 黑影从下往上破碎 | `scenes/burn_chips.py`、`scenes/burn_erosion.py` | `DRAWINGS` 中每个时间点依次保存裂口边界、挖孔、残块与微光。各次变化间保留原节拍，附着在人物上的碎片会随投影移动。随机纹理由固定种子产生 |
| 白场细字 | `scenes/burn_pen.py`、`scenes/burn_words.py` | `ALPHABET` 是手绘的贝塞尔曲线轮廓。`WORDS` 每项保存首次可见帧、文字、每个字符的左上角、宽高和斜度。`CAMERA` 及 `FOCUS` 调节缓慢缩放、虚实和浓度 |
| TILL、I 及人影 | `scenes/burn_till.py`、`scenes/burn_turn.py` | 文字在人物后方。`APPROACH` 调整人物进入位置与大小，`HEAD` 与 `COAT` 分别控制转头和肩、腕、裤脚，`FOCUS` 调景深 |
| 四边光学偏色与底片颗粒 | `scenes/burn_stock.py` | `GATE` 控制边缘衰减，`develop` 控制不同大小颗粒的强度与变化速度 |

## 时间点

- 1349–1353 仍能看到上一行末尾的 Me。随后 Tried To Trust 逐词加深，画框退成光门。
- 1383 起出现第一处亮斑。之后由绿色转到红色，But It Burned me slowly 随时间显现。1475 时这行消失，开始显示白场文字。黑色残影还在继续破碎。
- 1475、1482、1501、1513、1518、1524、1532、1546 依次出现 I、didn’t、know、what、I、was、looking、for。
- 1563 先出现小黑点。1577 切换到 TILL，1603 保留中央 I，1625 身体转到最窄。1628 的黑底 FOUND 由下一组场景接入。

本组所有笔画、图形、人物投影、裂口、颗粒和辉光均由本工程的几何或程序绘制。字形覆盖片中使用的字符，没有外部字体、位图贴片或生成图片依赖。参考视频只用于观察、测量和比对，工程渲染不读取参考视频轨。
