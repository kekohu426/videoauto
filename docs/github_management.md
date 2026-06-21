# GitHub 管理与发布边界

本仓库建议只管理主流程能力，不管理每条视频的生成产物。

## 应提交的内容

- `scripts/`：主流程脚本。
- `video_pipeline/`：工作流编排、设计系统、HTML renderer、质检逻辑。
- `schemas/`：manifest 结构约束。
- `tests/`：防止工作流退化的自动化测试。
- `prompts/`、`skills/`：稳定可复用的提示词与本地能力。
- `docs/`：当前有效文档。
- `examples/`：轻量示例输入或示例 manifest。

## 不应提交的内容

- `projects/`：单条视频项目、临时目录、交付视频、音频、字幕、HTML 渲染结果。
- `motion_frames/`：逐帧截图，体积最大，可随时重算。
- `tools/*/node_modules/`：本地工具依赖。
- `_backup_before_*/`：迁移前文件级备份。
- `.pytest_cache/`、`__pycache__/` 等缓存。

## 首次接 GitHub

```powershell
git init
git add .gitignore scripts video_pipeline schemas tests prompts skills docs examples START_HERE.md PROJECT_STRUCTURE.md
git status
git commit -m "Stabilize AI video workflow"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

如果需要把某个样例项目也放进仓库，建议只复制精简后的 `input/` 和必要 manifest 到 `examples/`，不要直接提交 `projects/<project>/`。

## 当前视频工作流入口

正式入口仍然是：

```powershell
python scripts\run_agent.py <command> <project_dir>
```

发布链路会调用：

```text
render-html-frames
build-frame-contact-sheet
generate-audio
build-subtitles
render-motion-scenes
review-motion
render-publish
```

其中 `projects/<project>/` 只作为输入、过程文件和输出目录，不承载长期能力。
