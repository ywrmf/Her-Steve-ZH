# 最后一段奔跑

区间为源片 [74.400, 80.000)，即原帧 2232 至 2399。工程 60 fps 输出时另算每个半帧。最后一帧按 2398、2399 的运动趋势推到 2399.5。工程渲染不读取原片。

在工程根目录配置好随项目说明列出的 Python 环境后，可单独出一张图。

```sh
python -c "from scenes import run; from gfx import writepic; writepic('run-2357.png',run.render(2357,2))"
```

主入口是 `scenes/run.py` 的 `render(n,s)`。n 为原帧，可以是半整数。s 为 1 时出 720 方形预览，2 时出 1440 正式画面。完整导出沿用工程统一入口。

- `run_cast.py` 和 `tracks/run/` 保存背面双人模型、头和腰的投影、双臂和鞋底轮廓、25 相步态、相位调整和光色。左右均以屏幕方向为准。肩、手、袖口和鞋底数据都是相对髋部的控制点。`pose_trim.csv` 记录每次摆动相对基础步态的细调值，先左人后右人。横向为正时远离身体，手臂纵向为正时上抬，脚部纵向为正时下降。
- `run_land.py` 是画笔与透视工具。`run.py` 调用 `typeworld.rain` 取得雨景，`run_grove.py` 负责雾、林道和光斑。`run_sunset.py` 负责木屋、山谷、麦地和树冠的像素变化。`run_wind.py` 内的 `_HUB`、`_ROT` 调整风机位置、三叶角度和投影。`run_alps.py` 画雪峰、多层牧场与马匹。`run_avenue.py` 组合白桦、城市和泛白。`run_plaza.py` 单独调整广场建筑、树冠透光、砖缝和路沿。脚下投影见 `run.py` 中的 `_PLAZA_LIFT`。
- `run_letter.py` 逐套手画 Her，`_FORMS` 可改轮廓，`_TIMES` 控制换字，`_MAP` 控制透视、大小与位置。`run_player.py` 画末尾播放器界面和像素时间码，四角跟随 `tracks/run/player.csv`。
- 画面完全由自绘矢量和固定随机种子的程序画笔构造。无外部素材、字体、网络请求、原片图层或图像生成模型输出。原片只用于观察、计时和测量投影与颜色。修改静态笔触后重新启动渲染进程即可刷新画层缓存。
