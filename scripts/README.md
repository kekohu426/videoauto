# scripts

`scripts/` 只保留当前正式工作流会直接调用的脚本。

正式入口仍然只有：

```powershell
python scripts\run_agent.py <command>
```

## 子目录

| 路径 | 说明 |
| --- | --- |
| `legacy/` | 历史一次性视频脚本，不参与主流程。 |
| `research/` | 视觉探索、样片、实验脚本。只有人工调研时使用。 |
| `maintenance/` | 清理、审计等维护脚本。不要在生产视频流程中调用。 |

## 判断规则

- 主流程脚本可以被 `run_agent.py` 或 `video_pipeline/workflow/pipeline.py` 调用。
- `research/` 里的脚本只能输出样片或实验报告，不能直接生成正式发布视频。
- `legacy/` 和 `maintenance/` 不得被主流程 import。
