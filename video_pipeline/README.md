# video_pipeline

`video_pipeline/` 是 vedioauto 当前的主程序代码包。

它不是另一个工作流文档，也不是历史实验目录。正式 CLI `scripts/run_agent.py` 会调用这里的模块来执行主流程。

## 模块说明

| 模块 | 职责 |
| --- | --- |
| `domain/` | 定义稳定工作流契约，例如固定阶段、默认语速、标准项目目录。 |
| `workflow/` | 编排主流程，负责调用脚本、检查输入、执行审核闸门和发布闸门。 |
| `renderers/html/` | HTML 画面渲染系统，包括主题、布局、动效、模板路由和文本工具。 |
| `quality/` | 工作流体检、发布质量报告、视觉和动效质量汇总。 |
| `adapters/` | 外部资源适配层，例如查找品牌头像素材。 |

## 当前主流程入口

不要直接运行这里的内部模块。统一从根目录执行：

```powershell
python scripts\run_agent.py <command> <args>
```

## 关键规则

- `workflow/pipeline.py` 是主流程编排层，不应放复杂 HTML/CSS。
- `renderers/html/` 只负责画面表达，不负责飞书审核、TTS 或视频合成。
- `quality/` 负责把稳定性和质量规则变成可检查的报告。
- `domain/workflow_contract.py` 是工作流阶段和项目目录的来源。
- `scripts/legacy/` 里的脚本不得被主流程 import。

## 测试

修改这里的代码后至少运行：

```powershell
python -m pytest tests -q
python scripts\run_agent.py validate-workflow
python -m py_compile scripts\run_agent.py scripts\render_html_frames.py
```
