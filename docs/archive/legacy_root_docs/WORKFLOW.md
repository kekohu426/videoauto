# 文章转视频工作流

## Step 1：文章理解

输入一篇文章后，先提炼：
- 核心判断
- 冲突点
- 关键机制
- 一个具体案例
- 最终价值结论

## Step 2：脚本压缩

将文章压缩成 6-10 段短视频口播：
- 固定开头（根据文章类型自动变化）
- 开场钩子
- 问题/痛点
- 旧方式为什么不够
- 新方式/新机制
- 案例
- 总结/升华
- 固定结尾 CTA

### 开头规则

- 单项目 / 单工具解读：`今天娇姐带你看一个值得关注的 AI 新东西。`
- 周报 / 盘点 / 多项目文章：`今天娇姐带你看这周最值得关注的 AI 新东西。`

### 固定结尾 CTA

- `想看更完整的拆解和实操，欢迎关注公众号：娇姐话AI圈。`

## Step 3：镜头拆解

每段口播对应一个画面，字段包括：
- scene_id
- title
- voiceover
- visual_goal
- image_prompt
- subtitle_text
- estimated_duration_sec
- must_keep_info（必须保留的信息点）

## Step 4：图片生成（必须调用指定 skill）

这一层不能临时裸写 prompt 生图，必须调用已经调试好的画面生成 skill：

**skill 名称：`tech-article-video-frames`**

### 调用目标

把文章里的每个 scene，转换成适合手机端短视频的 9:16 竖屏画面。

### 这个 skill 负责什么

- 把文章内容压成适合视频的镜头任务
- 判断每个镜头属于什么类型（hook / pain / compare / mechanism / case / result）
- 生成适合手机端观看的竖屏画面 prompt
- 约束中心焦点、安全区、文字密度、信息层级
- 避免把画面做成 PPT、流程图或大段说明书

### 输入

每个镜头至少要给 skill 这些字段：
- `scene_id`
- `frame_role`
- `core_idea`
- `composition`
- `labels`
- `ip_reference`（可选，有人物 IP 图时传入）

### 输出

每个镜头输出：
- 1 张 9:16 竖屏图
- 对应镜头用途说明
- 可复用的 image prompt（便于复刻）

### 执行约束

每张图必须：
- 9:16 竖屏
- 手机端一眼看懂
- 关键主体在中间安全区
- 风格统一
- 默认复用 `tech-article-video-frames` skill 的镜头逻辑：先定镜头任务，再生成画面
- 如果存在人物 IP 图，优先锁定人物气质与角色设定，再做镜头变化
- 不允许跳过 skill 直接用随意 prompt 出图，除非用户明确要求试验风格

## Step 5：音频生成

每段口播单独生成 wav 或 mp3。
建议逐段生成，避免超长文本影响表现。

### 重要信息保留规则

当文章中出现以下内容时，不允许在压缩过程中完全丢失：
- 项目名
- 产品名
- GitHub repo 名
- 可搜索关键词
- 极重要的网址/入口信息

处理方式：
- 优先保留在口播里
- 如果链接太长，不逐字朗读完整 URL，而是在画面中展示 repo 名或可搜索名称
- 必要时在画面和口播中双重保留

## Step 6：字幕生成

根据 voiceover 和音频时长生成 SRT。
字幕应切成短句，不要一条过长。
默认样式为：黑底白字、底部安全区、短句动态分段显示。

## Step 7：生成视频封面

封面必须独立生成，不能直接截正文视频帧。

默认封面规则：
- 类型：IP人物 + 标题信息型
- 标题风格：强结论短标题
- 人物占比：中等，占画面约三分之一
- 固定栏目条：`娇姐姐玩AI`
- 配色：浅底高级感

封面输出至少包括：
- cover_title
- cover_subtitle（可选）
- cover_prompt
- final_cover_image

## Step 8：合成视频

每个镜头：1 张图 + 1 段音频 → 一个 scene mp4
最后按顺序拼接。

品牌露出默认方案：
- 片头：可根据文章类型加入轻量栏目开头
- 正文：不强制平淡右上角角标
- 片尾：固定公众号 CTA

## Step 9：最终包装

输出：
- 成片 mp4
- 视频封面图
- 脚本 md
- 字幕 srt
- 所有镜头图
- 所有音频
- scene manifest.json
- subtitle style spec.md
- cover style spec.md
- image skill binding（明确当前项目绑定 `tech-article-video-frames`）
