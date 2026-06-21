# 项目目录说明

## 最重要的目录

| 路径 | 作用 | 是否主流程必需 |
| --- | --- | --- |
| `scripts/run_agent.py` | 唯一 CLI 入口。所有正式命令从这里走。 | 是 |
| `video_pipeline/` | 当前主流程 Python 代码包。不是文档，也不是另一个项目。 | 是 |
| `tests/` | 自动测试。用于防止工作流规则和视觉规则被改坏。 | 是 |
| `schemas/` | JSON schema，约束 manifest 结构。 | 是 |
| `projects/` | 每条视频的项目目录。输入、中间产物、交付物都在这里。 | 是 |

## 主程序代码

`video_pipeline/` 是当前长期维护的核心代码包：

| 子目录 | 作用 |
| --- | --- |
| `video_pipeline/domain/` | 工作流契约、固定阶段、默认规则。 |
| `video_pipeline/workflow/` | 主流程编排。`run_agent.py` 会调用这里。 |
| `video_pipeline/renderers/` | 画面渲染相关代码，当前重点是 HTML 渲染。 |
| `video_pipeline/quality/` | 工作流体检、视觉质量和发布质量报告。 |
| `video_pipeline/adapters/` | 外部资源适配，例如品牌头像。 |

## 资源和配置

| 路径 | 作用 |
| --- | --- |
| `prompts/` | 内容策划、画面、TTS 等提示词模板。 |
| `skills/` | 本地 skill 包和展开内容。 |
| `examples/` | 示例输入和示例 manifest。 |

## 脚本目录

| 路径 | 作用 |
| --- | --- |
| `scripts/` | 当前正式工作流脚本。 |
| `scripts/legacy/` | 历史一次性视频脚本。 |
| `scripts/research/` | 视觉探索、样片、实验脚本。 |
| `scripts/maintenance/` | 清理和审计脚本。 |

## 文档

| 路径 | 作用 |
| --- | --- |
| `START_HERE.md` | 当前入口说明。 |
| `PROJECT_STRUCTURE.md` | 当前目录说明，也就是本文档。 |
| `docs/production_rules.md` | 当前生产规则，合并品牌、字幕、封面、动效、审核规则。 |
| `docs/integrations.md` | 外部能力、skill、TTS、飞书审核集成说明。 |
| `docs/manual_templates.md` | 人工整理和沟通用模板。 |
| `docs/workflow_test_plan.md` | 测试计划。 |
| `docs/archive/cleanup_audit/` | 历史清理审计报告。 |
| `docs/archive/superseded_docs/` | 已合并到当前文档的旧规范。 |
| `docs/archive/legacy_root_docs/` | 历史文档归档，不作为当前依据。 |

## 生成产物

| 路径 | 作用 |
| --- | --- |
| `projects/<project>/input/` | 原文、素材、用户输入。 |
| `projects/<project>/working/` | 机器可读中间 JSON 和审核反馈。 |
| `projects/<project>/html_frames/` | 每个分镜的 HTML 页面。 |
| `projects/<project>/images/html_frames/` | HTML 页面导出的 PNG 首帧。 |
| `projects/<project>/audio/` | 原始口播音频。 |
| `projects/<project>/audio_fast/` | 默认 1.5x 口播音频。 |
| `projects/<project>/subtitles/` | 字幕文件。 |
| `projects/<project>/video/motion_scenes/` | 每个分镜的动效视频片段。 |
| `projects/<project>/delivery/` | 最终交付物和审核图。 |

## 不再放在根目录的内容

| 内容 | 现在位置 |
| --- | --- |
| 历史清理报告 | `docs/archive/cleanup_audit/` |
| 旧根目录说明文档 | `docs/archive/legacy_root_docs/` |
| 被合并的旧规范文档 | `docs/archive/superseded_docs/` |
| 人工薄模板 | 已合并为 `docs/manual_templates.md` |
| 临时 demo/output 目录 | 如为空则删除；如再次生成，也不作为正式交付入口。 |

## 判断一个文件是否重要

优先级从高到低：

1. 被 `scripts/run_agent.py` 或 `video_pipeline/` 使用的代码。
2. `schemas/`、`tests/`、`prompts/`、`skills/` 里的工作流依赖。
3. `docs/` 里的当前说明文档。
4. `docs/archive/` 里的历史参考。

如果一个文件只在归档目录里出现，不要把它当成当前规则。
