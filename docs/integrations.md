# Integrations

本文档说明当前工作流依赖的外部能力，以及它们如何接入。

## 当前已有能力

- 工作流 CLI：`scripts/run_agent.py`
- 主流程代码：`video_pipeline/`
- HTML 画面渲染：`scripts/render_html_frames.py` + `video_pipeline/renderers/html/`
- 视频合成：`scripts/render_video.py`
- 字幕生成：`scripts/build_srt.py`
- 飞书审核同步：`scripts/export_storyboard_to_lark_base.py`、`scripts/sync_lark_review_feedback.py`

## Skill

本项目保留历史 skill 包：

```text
skills/tech-article-video-frames.skill
skills/tech-article-video-frames_unpacked/
```

当前主渲染路径已经转向 HTML/CSS + Playwright。这个 skill 主要作为视觉方法和历史参考，不再替代真实 HTML 文字渲染。

如果后续迁移到其他平台，可以继续参考展开目录中的：

- `SKILL.md`
- `references/style-dna.md`
- `references/frame-patterns.md`
- `references/qa-checklist.md`

## 图片/画面能力

正式路径：

```text
frame_render_manifest.json
-> HTML/CSS
-> PNG
-> motion clip
```

AI 生图只作为概念图、视觉探索或辅助素材，不负责关键菜单文字和关键正文。

## TTS

TTS 由 `scripts/generate_tts.py` 负责调用本地或平台能力。

发布级硬规则：

- 原始音频：`audio/`
- 1.5x 音频：`audio_fast/`
- 字幕和视频使用 `audio_fast/`

## 飞书审核

飞书审核用于逐分镜确认：

- 口播稿
- 画面图片
- 画面动效视频
- 审核状态
- 修改意见

本地同步结果写入：

```text
working/review_feedback.json
```

如果本地反馈全部通过，主流程可直接使用该文件作为审核通过依据。

## 配置

当前没有正式启用的 provider 配置文件。历史 `providers.example.json` 已归档，后续如果要做多 provider 抽象，再重新设计正式 schema。
