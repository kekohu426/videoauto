# 当前版本验证记录

## 验证时间

2026-06-15（Asia/Shanghai）

## 本轮验证结论

当前版本已在本机完成最小闭环验证：

1. 环境校验
2. Manifest 校验
3. 字幕生成
4. 竖屏视频渲染

也就是说，**上游只要给出合规的镜头清单、图片与音频，下游执行层可以独立跑通并产出成片。**

## 已验证命令

- `python scripts/run_agent.py validate-env`
- `python scripts/run_agent.py validate-manifest demo/minimal_closed_loop/working/scene_manifest.json`
- `python scripts/run_agent.py demo demo/codex_check_output`

## 已确认结果

- `validate-env` 可执行
- `validate-manifest` 可执行
- `build-srt` 可执行
- `render` 可执行
- `run_agent.py demo` 可直接产出 `demo.srt` 与 `demo.mp4`
- `scene_manifest` 与示例数据已统一使用 `subtitle_text`
- `render_video.py` 已支持相对路径、跨平台字体探测与 Windows 可运行的 ffmpeg 调用

## Demo 产物

- 字幕文件：`D:\codexapp\vedioauto\demo\codex_check_output\demo.srt`
- 视频文件：`D:\codexapp\vedioauto\demo\codex_check_output\demo.mp4`

## 视频检查

- 分辨率：`1080 x 1920`
- 帧率：`30/1`
- 方向：`9:16` 竖屏
- 字幕样式：底部黑底白字
- 署名：右上角 `娇姐姐玩AI`

## 本次补齐内容

### 1. 对齐层

- 示例数据与 schema 字段已对齐
- 最小 demo 的 `scene_manifest.json` 已改为相对路径
- 示例图片、音频、文章已放入 `demo/minimal_closed_loop/`

### 2. 执行层

- `run_agent.py demo` 已可直接调用
- `render_video.py` 已修复语法问题并可在 Windows 下运行
- concat 与字幕路径已改为按 manifest 目录解析

## 仍需明确的边界

本次 demo **不验证** 以下内容：

- 外部生图服务接入质量
- 外部 TTS 服务接入质量
- 文章自动拆镜效果优劣
- 封面自动生成的视觉质量

因此，这一版的价值是：**证明执行闭环存在且可迁移**，而不是证明所有上游智能模块都已经达到最终商用质量。
