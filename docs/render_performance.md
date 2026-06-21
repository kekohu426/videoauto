# 视频生成性能说明

当前最耗时的阶段是 `scripts/render_motion_scenes.py`，不是字幕，也不是最终音视频合成。

## 为什么慢

动态 PPT 的实现方式是：

1. 用 Playwright 打开每页 HTML。
2. 按时间轴推进 `window.setProgress(progress)`。
3. 对每一帧截取 1080x1920 PNG。
4. 用 ffmpeg 把这些 PNG 编成每页 motion mp4。
5. 最后再和口播音频、SRT 字幕合成成片。

一条 117 秒的视频，如果用 24fps，大约会生成 2800 多张全高清 PNG。这个阶段既吃 CPU，也吃磁盘写入，所以会显得“卡”。

## 已固化的优化

- `render_motion_scenes.py` 现在复用同一个浏览器实例，不再每页重启浏览器。
- 默认 motion fps 由 `AGENT_MOTION_FPS` 控制，发布默认是 `18`。
- 编码完成后默认只保留首/中/尾三张审查帧，避免 `motion_frames` 堆到 GB 级。
- 每次 motion 渲染会输出：

```text
projects/<project>/working/motion_render_report.json
```

里面包含每页：

- `frame_count`
- `screenshot_sec`
- `encode_sec`
- `total_sec`
- `pruned_frames`

## 可调参数

发布默认值适合知识类动态 PPT：

```powershell
$env:AGENT_MOTION_FPS = "18"
$env:AGENT_KEEP_MOTION_FRAMES = "0"
```

如果需要最高平滑度，可以临时改成：

```powershell
$env:AGENT_MOTION_FPS = "24"
```

如果需要调试每一帧，临时保留全部 PNG：

```powershell
$env:AGENT_KEEP_MOTION_FRAMES = "1"
```

注意：保留全部帧会让项目目录快速膨胀到数 GB。

## 同步判断

`scripts/review_motion_scenes.py` 会检查 motion clip 和对应音频的时长差异。差异超过 `0.18s` 会成为 blocker。

当前能力是“页级同步”：每页动态片段长度与这一页口播音频对齐。它不是逐字级口型同步，也不是每个视觉元素都按某个词精确出现。
