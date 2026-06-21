# 文章转视频 Agent 文件夹架构设计

## 总体目标

这个目录结构服务于一条完整链路：

**文章输入 → 脚本 → 分镜 → skill 生图 → 口播 → 字幕 → 封面 → 成片**

设计原则：
- 入口清晰
- 运行顺序清晰
- 规范与执行分离
- skill 独立可替换
- 每次项目产出可归档

---

## 推荐目录结构

```text
article-to-video-agent/
├── START_HERE.md
├── AGENT_SYSTEM_PROMPT.md
├── WORKFLOW.md
├── RUNBOOK.md
├── ARCHITECTURE.md
│
├── skills/
│   └── tech-article-video-frames.skill
│
├── bindings/
│   └── image_skill_binding.md
│
├── specs/
│   ├── BRAND_AND_INFO_RULES.md
│   ├── COVER_STYLE_SPEC.md
│   ├── IP_CHARACTER_SPEC.md
│   └── SUBTITLE_STYLE_SPEC.md
│
├── prompts/
│   ├── script_prompt.md
│   ├── image_prompt.md
│   ├── cover_prompt.md
│   ├── tts_style_prompt.txt
│   └── cta_prompt.md
│
├── schemas/
│   ├── scene_manifest.schema.json
│   └── cover_manifest.schema.json
│
├── scripts/
│   ├── build_srt.py
│   ├── render_video.py
│   ├── build_cover_manifest.py
│   └── package_project.py
│
├── examples/
│   ├── scene_manifest.example.json
│   ├── scene_manifest.full.example.json
│   ├── cover_manifest.example.json
│   └── sample_project_brief.md
│
├── templates/
│   ├── article_analysis_template.md
│   ├── script_template.md
│   ├── scene_breakdown_template.md
│   └── delivery_checklist.md
│
├── projects/
│   └── <project-slug>/
│       ├── input/
│       │   ├── article.md
│       │   ├── article.txt
│       │   └── ip_reference.png
│       │
│       ├── working/
│       │   ├── article_summary.md
│       │   ├── short_script.md
│       │   ├── scene_manifest.json
│       │   ├── cover_manifest.json
│       │   └── generation_log.md
│       │
│       ├── images/
│       │   ├── cover.png
│       │   ├── scene01.png
│       │   ├── scene02.png
│       │   └── ...
│       │
│       ├── audio/
│       │   ├── scene01.wav
│       │   ├── scene02.wav
│       │   └── ...
│       │
│       ├── subtitles/
│       │   ├── final.srt
│       │   └── final.ass
│       │
│       ├── video/
│       │   ├── scene01.mp4
│       │   ├── scene02.mp4
│       │   ├── merged.mp4
│       │   └── final_video.mp4
│       │
│       └── delivery/
│           ├── final_video.mp4
│           ├── final_cover.png
│           ├── script.md
│           ├── subtitles.srt
│           └── delivery_note.md
│
└── dist/
    ├── article-video-agent-package.zip
    └── article-video-agent.skill-bundle.zip
```

---

## 顶层文件说明

### `START_HERE.md`
给接手这个 agent 的人看的第一入口。
说明：
- 这个 agent 是干什么的
- 从哪开始看
- 最简运行顺序是什么

### `AGENT_SYSTEM_PROMPT.md`
agent 的核心身份、目标、硬规则。
这是整个系统的“大脑”。

### `WORKFLOW.md`
定义从文章到成片的完整步骤。
这是业务流程主线。

### `RUNBOOK.md`
定义实际怎么执行。
这是“落地操作说明书”。

### `ARCHITECTURE.md`
也就是当前这份文件。
负责说明整个目录为什么这样设计、每一层做什么。

---

## `skills/`

这里放 agent 依赖的 skill 本体。

当前至少有：
- `tech-article-video-frames.skill`

设计原则：
- skill 必须和 agent 一起打包
- 不能只在文档里提到 skill 名称
- 后续如果新增字幕 skill、封面 skill，也继续放这里

---

## `bindings/`

这里放“agent 和 skill 怎么连接”的绑定说明。

当前：
- `image_skill_binding.md`

作用：
- 明确哪个阶段调用哪个 skill
- scene manifest 的字段如何映射到 skill 输入
- skill 输出如何回写到项目目录

---

## `specs/`

这里放所有规范文件。

建议固定拆成：
- `BRAND_AND_INFO_RULES.md`
- `COVER_STYLE_SPEC.md`
- `IP_CHARACTER_SPEC.md`
- `SUBTITLE_STYLE_SPEC.md`

作用：
- 把“风格要求”从“执行逻辑”里拆出去
- 便于单独调风格，而不破坏 workflow

---

## `prompts/`

这里放不同任务的提示模板。

建议包括：
- `script_prompt.md`：文章压缩成短视频脚本
- `image_prompt.md`：镜头画面生成
- `cover_prompt.md`：视频封面生成
- `tts_style_prompt.txt`：口播风格
- `cta_prompt.md`：结尾 CTA 变体

作用：
- 把 prompt 模板独立出来
- 便于后续做 A/B 测试

---

## `schemas/`

这里放中间数据结构定义。

建议最少两个：
- `scene_manifest.schema.json`
- `cover_manifest.schema.json`

作用：
- 让中间层结构稳定
- 方便换平台、换模型、换执行方式

---

## `scripts/`

这里放真正执行的脚本。

建议：
- `build_srt.py`：根据 scene 音频生成字幕
- `render_video.py`：拼接 scene，压字幕，导出成片
- `build_cover_manifest.py`：根据文章生成封面结构数据
- `package_project.py`：把单个项目的 delivery 重新打包

作用：
- 提高重复执行的稳定性
- 减少 agent 每次重写代码

---

## `examples/`

这里放例子。

建议：
- scene manifest 示例
- cover manifest 示例
- 一份样例项目 brief

作用：
- 让别的 AI 或协作者立刻理解格式
- 便于测试和迁移

---

## `templates/`

这里放非必须、但很实用的模板。

建议：
- `article_analysis_template.md`
- `script_template.md`
- `scene_breakdown_template.md`
- `delivery_checklist.md`

作用：
- 帮助流程标准化
- 便于人工审核

---

## `projects/`

这是最关键的一层。

每一篇文章都应该是一个独立项目目录。

### 推荐命名

```text
projects/2026-06-15-github-weekly/
projects/ai-scientist-v2-review/
projects/loop-engineer-video/
```

### 为什么要独立项目目录

因为一条视频会产生很多中间文件：
- 原文
- 提炼稿
- manifest
- 图片
- 音频
- 字幕
- scene 视频
- 最终成片

如果不分项目，很快就会乱掉。

---

## 项目子目录说明

### `input/`
原始输入材料。

包括：
- 文章文本
- 原始 md/txt
- IP 参考图

### `working/`
中间工作文件。

包括：
- 文章摘要
- 短视频脚本
- scene manifest
- cover manifest
- 生成日志

### `images/`
所有画面图。

包括：
- 封面图
- 各镜头图

### `audio/`
每段口播音频。

### `subtitles/`
字幕文件。

建议保留：
- `final.srt`
- `final.ass`（如果以后要高级字幕样式）

### `video/`
视频中间件。

包括：
- scene 级别视频
- merged 视频
- 最终输出视频

### `delivery/`
最终交付文件。

这层应尽量只放最终版，不放中间件。

---

## `dist/`

放最终打包出来的发布文件。

例如：
- agent 总包 zip
- 可分发 skill bundle

---

## 我建议你后续采用的命名规则

### 项目目录
- 用英文 slug
- 可加日期前缀

### 输出视频
- `final_video.mp4`
- `final_video_v2.mp4`

### 封面
- `cover.png`
- `cover_v2.png`

### manifest
- `scene_manifest.json`
- `cover_manifest.json`

这样最利于自动化脚本接管。

---

## 最终建议

如果你要把它做成真正长期可维护的系统，建议你以后把当前目录升级成：

- **agent 固定目录**（规则、skill、脚本）
- **projects 项目目录**（每篇文章一个项目）
- **dist 发布目录**（对外输出）

这样不会乱，也方便继续接网站、接数据库、接自动化任务。
