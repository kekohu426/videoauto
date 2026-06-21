# RUNBOOK｜文章转视频 Agent 实际运行手册

## 运行目标

把一篇中文文章自动转成一条可发布的 9:16 手机端短视频。

---

## Phase 1：读取配置

依次读取：

1. `AGENT_SYSTEM_PROMPT.md`
2. `WORKFLOW.md`
3. `BRAND_AND_INFO_RULES.md`
4. `SUBTITLE_STYLE_SPEC.md`
5. `COVER_STYLE_SPEC.md`
6. `IP_CHARACTER_SPEC.md`（如果本次有 IP 图）
7. `image_skill_binding.md`

---

## Phase 2：文章理解

输入文章后，先判断文章类型：

- 单项目 / 单工具解读
- 多项目盘点 / 周报
- 趋势解读
- 教程 / 方法型文章

然后提炼：
- 核心判断
- 冲突点
- 关键机制
- 具体案例
- 最终价值
- 必须保留的信息（项目名 / repo 名 / 搜索词 / 关键入口）

---

## Phase 3：脚本生成

根据文章类型生成 6-10 段脚本。

必须遵守：
- 固定开头按文章类型变化
- 固定结尾 CTA 带公众号 `娇姐话AI圈`
- 重要信息不能丢

输出一个结构化 `scene manifest`，字段必须符合 `schemas/scene_manifest.schema.json`。

---

## Phase 4：生成画面

此阶段**必须调用**：
- `skills/tech-article-video-frames.skill`

按 scene manifest 逐镜头生成：
- 9:16 竖屏画面
- 画面 prompt
- 镜头用途说明

如果本次有 IP 图：
- 传入 `ip_reference`
- 画面人物按 `IP_CHARACTER_SPEC.md` 约束

---

## Phase 5：生成音频

每个 scene 的 `voiceover` 单独生成音频文件。

要求：
- 中文女声
- 自然、清晰、适合短视频
- 长文本分段，不要整篇一次性生成

---

## Phase 6：生成字幕

根据 scene audio 时长生成 SRT。

规则：
- 黑底白字
- 底部安全区
- 短句动态分段
- 不能整段长句挂屏

如果要提升同步精度：
- 优先按 scene 时长切分
- 再按短句比例分配
- 更高级版本可升级到逐短句强对齐

---

## Phase 7：生成封面

封面必须独立生成，不可直接截视频正文。

规则：
- IP人物 + 标题信息型
- 强结论短标题
- 人物占比中等（约三分之一）
- 栏目条固定显示 `娇姐姐玩AI`
- 配色：浅底高级感

输出：
- cover_title
- cover_prompt
- final_cover_image

---

## Phase 8：合成视频

每个 scene：
- 1 张图
- 1 段音频

先合成 scene mp4，再顺序拼接。

最终视频要求：
- 9:16，推荐 1080x1920
- 带字幕
- 带品牌露出策略
- 片尾 CTA

---

## Phase 9：最终交付

至少交付：
- final_video.mp4
- cover_image.png
- script.md
- subtitles.srt
- scene_manifest.json
- all scene images
- all scene audios

---

## 迁移到别的平台时的最低要求

目标平台至少要支持：
- 图片生成/编辑
- TTS
- 文件读写
- 视频合成（或可运行 ffmpeg 类脚本）

如果没有 ffmpeg，则需要用目标平台自己的视频拼接能力替代本包中的脚本。

## Windows / PowerShell 注意事项

- 所有文档默认使用 UTF-8 编码；在 PowerShell 中请用 UTF-8 方式读取。
- 优先确保 `ffmpeg` 和 `ffprobe` 在 PATH 中；如果没有 `ffprobe`，`build_srt.py` 会优先尝试 wav 原生时长或 `ffmpeg -i` 回退解析。
- 若平台不支持 `.skill`，请使用 `skills/tech-article-video-frames_unpacked/`。
