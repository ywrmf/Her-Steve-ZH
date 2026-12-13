# 转身、投影歌词和雨夜

这段从原视频 67.100 秒开始，绝对帧号用 n 表示，工程 30 帧时间轴的序号为 n 减 840。画布是 720 方形，正式渲染倍率为 2。每个原始帧间还计算 n 加 0.5 的姿态，供 60 帧输出。

| 范围，右端不含 | 画面 | 修改位置 |
|---|---|---|
| 2013–2046 | 从橙色网格门进入，人物和 With、out 转到黑房间 | scenes/typeworld_gate.py，开门底板接 rush.portal |
| 2046–2078 | 方块人从背面转向正面，Her 字墙、光框、地面反射 | scenes/typeworld_person.py、typeworld_gallery.py，前段玻璃和反射在 typeworld_chamber.py 及 typeworld_rear.py |
| 2075–2095 | 身体和背景散成有色切片 | scenes/typeworld_break.py |
| 2078–2116 | I'm a mess 的多层灯片向上擦过 | scenes/typeworld_type.py 与 typeworld_gallery.py |
| 2100–2156 | There was nothing 'bout that love that made sense 逐张翻过，心形灯穿过条带 | scenes/typeworld_verses.py 与 typeworld_windows.py |
| 2156–2232 | 灰字后退，红色人物和 I was stressed 'til I found，斜线逐条揭开窗景 | scenes/typeworld_rain.py |
| 2232–2258 | 持续提供雨夜背景、条带中的人物和歌词，接入跑者及树林 | scenes/typeworld_rain.py 的 rain，前景由 run 接手 |

在工程目录通过 Python 导入 `from scenes import typeworld`，用 `typeworld.render(2066.5, 2)` 取得 1440 方形的 uint8 RGB 图。交接时调用 `typeworld.rain(2232, 2)`。先改脚本或轨迹，再重新运行渲染进程，让缓存重建。

## 动作和文字

- 所有字形用 scenes/typeworld_letters.py 的 ALPHABET 方格指令绘制。1 为着墨，0 为留白。SETTINGS 控制单词的笔画宽度。字体由本段自绘，不依赖字体文件、系统字体或外部授权字库。
- tracks/typeworld 中多数表的第一列是 n，其余为左上、右上、右下、左下四角在 720 画布上的横纵坐标。可改一行调整某一时刻的透视。window 开头的表按顶边左右、底边左右记录条带纵坐标。中间值采用工程 motion.kf 曲线。
- typeworld_gallery.phase 保留原片 n2047 至 2077 每隔三个原始帧一次的停顿。typeworld_person 中头、手、躯干与腿有各自关键点。光框、墙面、反射以及后面的切片独立合成。
- typeworld_verses 的 _CARDS 管进入、退出和墨色，_FOCUS 管焦点与拖影。typeworld_windows 的 _HEARTS、_LIGHT、_WIPE 分别调碎心的相对间距、光色与横移遮挡。
- typeworld_rain 的 _SLATS 控制窗带上下边缘，_SHUTTERS 控制每组斜线和揭幕时间。scenery 和 girl 绘制小场景和人物。雨夜底图本身在交给跑者镜头后逐渐变暗。

## 来源和还原边界

字模、角色分面、窗景、灯光、颗粒和物体运动全部在工程内新绘或用固定种子的程序生成。只从给定原片测量时间、位置、运动和颜色，另作同帧比对。渲染无需原视频、比对图、外部网络或图片生成服务。画面中没有原片人物抠图、原片纹理或水印。方块人的局部分面、碎片轨迹、玻璃倒影、远景石块与雨中人物为近似重建，原片遮挡后的细节按周边内容补绘。
