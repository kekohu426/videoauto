# Adapters

这个目录用于放目标平台的实际能力适配器。

## 当前状态

本包已经具备：
- 工作流
- schema
- 运行脚本
- demo

但文章 -> 图片、文章 -> TTS 这两步仍依赖目标平台自己的能力。

## 你需要绑定的能力

- 图片生成器
- 语音生成器

## 建议做法

- 在别的平台中，把图片生成能力接到 `tech-article-video-frames.skill`
- 把 TTS 能力接到 `prompts/tts_style_prompt.txt`
