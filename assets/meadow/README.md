# FOUND、花田与 I

这个场景覆盖源帧 1628 到 1827.5。工程帧等于源帧减 840。画面的坐标以 720 × 720 为准，左上角为原点。成片以两倍尺寸绘制，每半个源帧算一次姿态和镜头。

## 单帧检查

在工程目录、并已启用工程运行环境时执行下列命令。输出的 PNG 是 RGB 图像。

```bash
python -c "from scenes.meadow import render; from gfx import writepic; writepic('meadow-check.png',render(1714.5,2))"
```

时间参数可取整数和半整数。最后一个参数取 1 可以快速看 720 预览。修改场景后请重新启动进程，以便重建缓存的画层。

## 画面编辑

| 要修改的内容 | 对应文件 |
| --- | --- |
| 字、人物和花朵的遮挡顺序，最后的色彩扩散和颗粒 | `scenes/meadow.py` |
| 人物从侧面转正的头部与身体轮廓，眼睛、辫子、胳膊和衣服，皮肤和衣服随光线变化的颜色 | `scenes/meadow_actor.py` 中的 `HEAD`、`TURN` 和 `PALETTE` |
| 正面人物的双眼位置、头部单位格宽、肩位、身体尺寸和左右手摆幅 | `tracks/meadow/body.csv` |
| FOUND 与 her 的字形、切换、叠字和变焦 | `scenes/meadow_type.py` 中的 `FOUND`、`HER`、`REPRISE`、`MIDDLE` 和 `letter_mask` |
| 单独调 h 和 r 的位置、线条粗细、宽高 | `scenes/meadow_type.py` 的 `OPTICS`。每个切换点有左右两组值，每组为水平偏移、垂直偏移、笔画外扩半径、宽度和高度的增减百分比 |
| 近景、卷纹和天空各自的镜头缩放及偏移 | `tracks/meadow/push.csv` |
| 天空、远山、花地、蓝花、近景花、腰际花苞及四角卷纹 | `scenes/meadow_paint.py` 中的各画层、`HEADS`、`BUDS` 和 `RIDGES` |
| 三朵前景红花的轮廓、花心和折边 | `scenes/meadow_poppy.py` 中的 `COROLLAS`。三朵花分别为 east、middle 与 west，`meadow_paint.py` 的 `front` 调用它们 |
| 笔触、花穗、地平线、草叶和花瓣的折边 | `scenes/meadow_brush.py` 和 `scenes/meadow_detail.py` |
| 暗场初亮的色斑、显影速度 | `scenes/meadow_reveal.py` |
| 各层的景深、投影和各朵花的褪色时间 | `scenes/meadow_canvas.py` |
| 画面上的黑色裂口、像素字 I 的形状和折射色 | `scenes/meadow_exit.py` |
| 隐没的天光、蓝色花穗与暗绿草叶。下一场还会使用这一层 | `scenes/meadow_echo.py` |

## 素材与字形

`flowers.png` 是用内置图像生成工具从文字生成的一张透明花头图集。完整提示保存在 `flowers.prompt.txt`。图为 3 × 3 格，每格 418 × 418 像素。渲染时按格号选择花头，单独调整位置、角度、色彩、花心、卷边、遮挡和消退时间。没有向图像生成工具提供参考片画面。

天空、花田、草木、卷纹、人物、消散和残影都在场景代码中独立绘制。种子固定，运行时在内存中重建。FOUND、35 套 her 字形与后续复用的 7 次形变使用手画矢量路径。I 使用几何轮廓。场景无外部字体依赖，也无需读取参考视频或测试图。

## 检查切点

- 第 1628 帧黑底 FOUND 入场，第 1651 帧换成 her。若要调整亮起时的快慢，请先对照第 1654 到 1658 帧的花田和人影，以免误动切字时间。
- 第 1709、1714 和 1718 帧能看到两套字形重叠。第 1779 帧可以检查人物双臂压住花丛的边缘。
- 第 1808 帧像素字 I 出现，人物和花田的颜色留在字内。下一个场景从第 1828 帧继续调用 `meadow_echo.echo`，修改最后的暗蓝花影时请同时看交界两侧。
