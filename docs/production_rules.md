# Production Rules

本文件是当前视频生产工作流的统一规则入口。历史碎片文档只保留为参考，不再作为执行依据。

## 品牌与账号

- 视频号 IP：`娇姐姐玩AI`
- 公众号 CTA：`娇姐话AI圈`
- 正文页面左上角保留 IP 标识。
- 片尾必须出现：`更多 AI 干货，关注公众号：娇姐话AI圈。`

## 视觉 DNA

- 默认视觉世界：`Avocado Cream Field Manual`
- 主色：牛油果绿、奶黄、米白、深墨绿文字。
- 禁止默认使用：深蓝科技风、黑底控制台、紫蓝 AI 渐变、低对比小字。
- 页面必须手机端优先：大正文、少小字、高对比、底部字幕安全区不放核心信息。

## 片头片尾

- 片头片尾是正式 scene，不是元数据。
- 第一页必须是 `scene_kind=intro`。
- 最后一页必须是 `scene_kind=outro`。
- `build-scenes` 会自动运行 intro/outro 补齐逻辑。
- 重复执行不得重复添加片头片尾。

默认文案：

```text
片头：今天娇姐和你聊聊：<视频主题>。
片尾：更多 AI 干货，关注公众号：娇姐话AI圈。
```

## 音频与字幕

- 发布级视频默认使用 `1.5x` 口播。
- 原始 TTS 输出到 `audio/`。
- 加速后音频输出到 `audio_fast/`，并作为字幕和视频渲染的最终音频来源。
- 字幕必须单行优先，短句切分，不允许整段长句挂屏。
- 字幕样式默认：白字、玻璃/深色底条、非粗体、底部安全区内。

## 动效

- 动效是动态 PPT 式一次性时间轴，不是网页循环动画。
- 禁止正文、标题、截图主体使用 `infinite` 循环。
- 首帧必须可读，中段必须稳定，最后 35%-40% 必须 hold 完整画面。
- 列表、数字、流程节点、截图高亮可以按口播节奏逐步出现。

## 封面

- 封面是独立入口图，不直接截正文帧。
- 目标：手机端 1 秒看懂主题，3 秒产生点击意愿。
- 默认结构：IP/品牌识别 + 强结论标题 + 少量关键信息。
- 标题建议 8-16 字，最多两行。
- 不放完整长 URL。

## 信息保留

必须保留：

- 项目名
- 产品名
- GitHub repo 名
- 可搜索关键词
- 关键入口或极重要 URL

处理原则：

- 口播优先保留项目名、趋势名、关键判断。
- 画面优先展示 repo 名、搜索关键词、短入口。
- 特别重要的信息要口播和画面双重保留。

## 审核与发布闸门

- 飞书审核未全部通过，不允许生成音频、字幕和最终发布视频。
- 本地 `working/review_feedback.json` 已全部通过时，可作为审核通过依据。
- `review-frames` 和 `review-motion` 会生成质量报告。
- `render-publish` 前会检查 `publish_quality_report`，有 blocker 时禁止发布渲染。

## 当前正式命令顺序

```powershell
python scripts\run_agent.py plan <topic_or_article.md> <project_dir>
python scripts\run_agent.py build-scenes <project_dir>
python scripts\run_agent.py design-visuals <project_dir>
python scripts\run_agent.py render-html-frames <project_dir>
python scripts\run_agent.py build-frame-contact-sheet <project_dir>
python scripts\run_agent.py submit-review <project_dir> <base_token> [table_id]
python scripts\run_agent.py require-lark-review-pass <project_dir>
python scripts\run_agent.py generate-audio <project_dir>
python scripts\run_agent.py build-subtitles <project_dir>
python scripts\run_agent.py render-motion-scenes <project_dir>
python scripts\run_agent.py review-motion <project_dir>
python scripts\run_agent.py render-publish <project_dir>
```

废弃命令：`full`、`full-local-draft`、`demo`、`generate-images`、`review-visuals`、`render-final`。
