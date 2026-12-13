# Her · Steve 中文版

一段用 Python 绘制的方块动画。Steve 从花树下的长椅走进落日和玻璃回廊，中文歌词跟着镜头移动，有时藏在树枝后面，有时映在玻璃上。花田中央的“她”随节拍轮换十种字形。

| 花树 | 花田 | 日落 | 奔跑 |
| --- | --- | --- | --- |
| ![长椅与花树](docs/444.png) | ![花田中的她](docs/840.png) | ![落日下的两人](docs/1159.png) | ![山野奔跑](docs/1450.png) |

**52 秒 · 1440 × 1440 · 60 fps · 3120 帧**。画面由场景脚本、运动轨迹、字体和花朵图集生成。渲染无需原视频，也无需单独安装字体。

## 快速开始

准备 Python 3.12 和带 libx264、AAC 编码器的 FFmpeg。以下命令适用于 Linux 和 macOS。

```bash
git clone https://github.com/ywrmf/Her-Steve-ZH.git
cd Her-Steve-ZH
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

先试渲染花田的一帧。输出的 `meadow.png` 对应成片第 28 秒。

```bash
python render.py --still 840 --scale 1 -o meadow.png
```

导出完整视频，内存紧张时可以把 `--jobs` 调低到 2。

```bash
python render.py --jobs 5 --preset fast --crf 12 -o Her-Steve-ZH.mp4
```

## 改一段再看效果

工程时间轴每秒 30 帧，导出时每隔半帧重新计算一次画面。把秒数乘以 30 就得到命令行使用的工程帧号。`--end` 指定的帧不计入输出。

```bash
# 只渲染花田段，输出 720 × 720 的带声音预览
python render.py --start 788 --end 988 --scale 1 --jobs 3 -o meadow.mp4
```

| 想修改的内容 | 从这里开始 |
| --- | --- |
| 镜头的切换时刻 | [场景入口](scenes/__init__.py) 和 [镜头表](shots.tsv) |
| 中文像素字 | [zh.py](zh.py) 使用 GNU Unifont 16.0.04 |
| 花田里“她”的字体和位置 | [meadow_type.py](scenes/meadow_type.py) 里的 `STARTS` 控制切换时间，`STYLES` 决定顺序，`outlines` 控制大小和居中 |
| Steve 的动作 | [拥抱](scenes/hug.py)、[长椅](scenes/bench.py)、[转身](scenes/typeworld_rear.py)、[奔跑](scenes/run_cast.py) |
| 玻璃回廊里的歌词 | [typeworld_letters.py](scenes/typeworld_letters.py) 的 `TRANSLATE` |
| 镜头运动和人物轨迹 | [tracks](tracks/) 和 [motion.py](motion.py) |

场景代码里的源帧号比工程帧号多 840。例如第 28 秒对应工程帧 840、源帧 1680。部分轨迹和镜头名称保留英文，方便对照。[checks](checks/) 记录了原版工程的对照结果，中文排版和构图会产生额外差异。

## 素材说明

[fonts](fonts/) 包含 Unifont、Noto CJK 和四款中文手写字体及各自的许可文件。音轨位于 `assets/sound.wav`。本项目为非官方同人作品，音乐、角色及其他第三方素材的权利归各自权利人所有。
