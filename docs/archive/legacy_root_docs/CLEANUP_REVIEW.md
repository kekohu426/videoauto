# vedioauto 项目清理复盘

生成时间：2026-06-17

范围：`D:\codexapp\vedioauto`

本次只做只读审计，没有删除任何文件。

## 总览

- 文件总数：约 2502 个
- 总体积：约 1.66 GB
- 最大目录：`projects`，约 1683.79 MB
- 最大文件类型：
  - `.png`：约 854.29 MB
  - `.mp4`：约 801.05 MB
  - `.mp3`：约 17.37 MB
  - `.wav`：约 14.69 MB
  - `.jpg`：约 7.37 MB

结论：空间主要消耗来自历史渲染图片、视频版本、motion 帧、临时合成目录。代码、配置、schema、prompt、文档本身体积很小，不是清理重点。

## 必须保留

这些是当前视频工作流的核心，不建议删除。

- `scripts/*.py`
- `schemas/*`
- `skills/*`
- `prompts/*`
- `templates/*`
- `config/*`
- `bindings/*`
- 顶层工作流说明文档：
  - `START_HERE.md`
  - `WORKFLOW.md`
  - `ARCHITECTURE.md`
  - `RUNBOOK.md`
  - `WORKFLOW_CONFIRMATION.md`
  - `BRAND_AND_INFO_RULES.md`
  - `SUBTITLE_STYLE_SPEC.md`
  - `COVER_STYLE_SPEC.md`
  - `IP_CHARACTER_SPEC.md`
  - `image_skill_binding.md`

当前最重要的工程文件：

- `scripts/render_html_frames.py`
- `scripts/render_video.py`
- `scripts/run_agent.py`
- `scripts/build_srt.py`
- `scripts/design_visual_strategy.py`
- `scripts/match_visual_templates.py`
- `scripts/review_rendered_frames.py`
- `scripts/visual_system_lib.py`

当前最重要的视频项目：

- `projects/zizhitongjian_ai_visualized`
- `projects/agent_token_bill_60s`
- `projects/agent_token_bill_avocado`
- `projects/codex_advanced_tutorial`

## 可以直接删除

这些是典型缓存或调试日志，删除不会影响源码与最终视频。

- `debug.log`
- `scripts/__pycache__/`

预计释放空间：约 0.5 MB。

## 建议确认后删除

这些是临时渲染目录、合成缓存、旧版中间产物。最终视频已确认后可以删除，但如果还想回看历史版本或复盘生成过程，建议先归档。

### Codex 长教程临时渲染缓存

占用较大：

- `projects/codex_advanced_tutorial/video/html_frame_temp`，约 80.73 MB
- `projects/codex_advanced_tutorial/video/html_frame_temp_fast`，约 62.52 MB
- `projects/codex_advanced_tutorial/video/html_frame_temp_fast_sub_low`，约 62.36 MB
- `projects/codex_advanced_tutorial/video/html_frame_temp_fast_synced_glass_bold`，约 59.28 MB

这些目录主要是 scene mp4、merged mp4 和临时合成文件。若不再重剪 Codex 长教程，可以删除。

### 资治通鉴视频临时渲染缓存

- `projects/zizhitongjian_ai_visualized/video/temp_v2`，约 12.23 MB
- `projects/zizhitongjian_ai_visualized/video/temp_fast`，约 12.16 MB
- `projects/zizhitongjian_ai_visualized/video/temp_avocado_v5`，约 10.76 MB
- `projects/zizhitongjian_ai_visualized/video/temp_avocado_v6`，约 10.89 MB
- `projects/zizhitongjian_ai_visualized/video/temp_avocado_v7`，约 10.90 MB
- `projects/zizhitongjian_ai_visualized/video/temp_avocado_v8`，约 10.94 MB
- `projects/zizhitongjian_ai_visualized/video/temp_avocado_v9`，约 10.94 MB
- `projects/zizhitongjian_ai_visualized/video/temp_avocado_v10`，约 11.00 MB

建议保留 `temp_avocado_v10` 一小段时间，方便排查最终版；其他旧版临时目录可删除。

### Token 账单视频临时渲染缓存

- `projects/agent_token_bill_60s/video/temp`，约 12.19 MB
- `projects/agent_token_bill_avocado/video/temp`，约 5.07 MB

如果最终视频已经发布或确认，可以删除。

### 早期 demo 的临时目录

- `projects/loop_engineering_video/video/temp`
- `projects/model_imagegen_full_demo/video/temp`
- `projects/plan_smoke_loop/video/temp`
- `projects/full_pipeline_demo/video/temp`
- `projects/final_agent_demo/video/temp`
- `projects/xiaohei_style_demo/video/temp`

这些属于早期流程验证产物，若不再回看，可以删除。

## 建议归档而不是删除

这些文件对复盘设计演进有价值，但不是当前工作流运行必需。

### 风格样片与模板图库

- `projects/codex_advanced_tutorial/working/template_gallery`，约 66.26 MB
- `projects/avocado_template_system_samples`
- `projects/design_direction_samples`
- `projects/visual_system_tests`
- `projects/visual_system_tests_ascii`

建议：如果想保留设计资产，就压缩归档；如果只保留最终确定的牛油果奶黄色系统，可以删除早期样片。

### Loop 5 次实验

- `projects/loop_iteration_tests`，约 217.54 MB

其中 `loop_01_openclaw_agent_workspace/motion_frames` 占用很大，主要是动画逐帧 PNG。建议保留最终报告和最终 mp4，删除 motion frame 缓存。

### 旧版成片

资治通鉴项目里有多版视频：

- `zztj_ai_visualized_v2.mp4`
- `zztj_ai_visualized_fast.mp4`
- `zztj_ai_visualized_v3_singleline.mp4`
- `zztj_ai_visualized_v4_singleline.mp4`
- `zztj_ai_visualized_avocado_v5.mp4`
- `zztj_ai_visualized_avocado_v6.mp4`
- `zztj_ai_visualized_avocado_v7.mp4`
- `zztj_ai_visualized_avocado_v8.mp4`
- `zztj_ai_visualized_avocado_v9.mp4`
- `zztj_ai_visualized_avocado_v10.mp4`

建议保留最终版：

- `projects/zizhitongjian_ai_visualized/delivery/zztj_ai_visualized_avocado_v10.mp4`

其他旧版如果不需要回看修改过程，可以删除或归档。

Codex 长教程项目也有多版大视频，占用很高：

- `codex_advanced_tutorial_full.mp4`
- `codex_advanced_tutorial_full_fast.mp4`
- `codex_advanced_tutorial_full_fast_sub_low.mp4`
- `codex_advanced_tutorial_full_fast_sub_glass_bold.mp4`
- `codex_advanced_tutorial_full_fast_synced_glass_bold.mp4`
- `codex_advanced_tutorial_full_fast_final_synced.mp4`

建议先人工确认哪一个是最终可保留版，再删除旧版。

## 可以考虑删除的旧项目

这些更像早期 demo 或实验项目，不是当前主工作流必需。

- `projects/full_pipeline_demo`
- `projects/final_agent_demo`
- `projects/xiaohei_style_demo`
- `projects/model_imagegen_full_demo`
- `projects/codex_imagegen_demo`
- `projects/codex_imagegen_demo2`
- `projects/plan_smoke_loop`
- `projects/loop_engineering_video`

建议：如果你想保留“演进历史”，就压缩归档；如果只保留当前可用系统，可以删除。

## 当前项目保留建议

### `projects/zizhitongjian_ai_visualized`

保留：

- `working/*.json`
- `html_frames/*.html`
- `images/html_frames/*.png`
- `audio_fast/*.mp3`
- `subtitles/final_fast_v4_singleline_short.srt`
- `brand/jiejie_avatar.jpg`
- `cover/*`
- `delivery/zztj_ai_visualized_avocado_v10.mp4`

可删除：

- 旧版 delivery mp4，确认不需要后删除
- `video/temp_*` 临时目录，建议先保留 `temp_avocado_v10`，其他可删

### `projects/agent_token_bill_60s`

重点检查：

- `motion_frames` 约 461.97 MB，是全项目最大缓存之一。

建议：

- 若不再测试 motion 动画，可删除 `motion_frames`。
- 保留 `delivery/final_video.mp4`、`cover/*`、`working/*.json`、`html_frames/*`、`images/*`。

### `projects/codex_advanced_tutorial`

重点检查：

- `delivery` 约 291.35 MB
- `video` 约 267.07 MB
- `working/template_gallery` 约 66.26 MB

建议：

- 先确认最终长教程版本。
- 删除旧的 `video/html_frame_temp*`。
- 归档或删除 `working/template_gallery`。
- 保留截图原始素材 `raw/screenshots`，这些是真实菜单截图，后续还可能复用。

## 建议清理优先级

### 第一阶段：安全清理

预计释放：约 0.5 MB。

- 删除 `debug.log`
- 删除 `scripts/__pycache__/`

### 第二阶段：临时渲染缓存清理

预计释放：约 300 MB 以上。

- 删除 `projects/*/video/temp*`
- 删除 `projects/codex_advanced_tutorial/video/html_frame_temp*`

前提：最终视频已经确认，不再依赖临时 scene mp4 排查问题。

### 第三阶段：动画逐帧缓存清理

预计释放：约 460 MB 以上。

- 删除 `projects/agent_token_bill_60s/motion_frames`
- 删除 `projects/loop_iteration_tests/*/motion_frames`

前提：不再调试动画逐帧问题。

### 第四阶段：旧版本成片清理

预计释放：约 100-300 MB。

- 每个项目只保留最终版 mp4
- 删除旧版 v2/v3/v4/v5/v6/v7/v8/v9

前提：最终版已发布或确认。

### 第五阶段：旧 demo 项目清理

预计释放：约 80 MB 以上。

- 删除早期 demo 项目
- 或压缩到 `archive/`

前提：不再需要回看早期工作流。

## 不建议现在做的事

- 不建议删除 `scripts` 下的实验脚本。虽然有些脚本是阶段性产物，但很多已经被主流程间接复用，应该等工作流稳定后再做代码层重构。
- 不建议删除 `raw/screenshots`、`brand`、`working`、`html_frames`、`images/html_frames`，这些是复现最终视频的重要素材。
- 不建议用一条通配命令删除所有 `delivery`，里面有最终交付视频。
- 不建议现在删除所有旧项目，先确认哪些视频已经发布，哪些还要复盘。

## 推荐执行策略

建议不要一次性大清理，而是采用：

1. 先安全清理缓存和日志。
2. 再清理临时渲染目录。
3. 每个视频项目只保留一个最终版 mp4。
4. 老 demo 项目先压缩归档，观察一周后再删。

如果要执行删除，建议先生成 dry-run 清单，只打印将删除的路径和预计释放空间，再确认执行。
