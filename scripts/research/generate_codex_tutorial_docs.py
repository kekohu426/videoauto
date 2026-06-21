#!/usr/bin/env python3
from pathlib import Path
import sys


TUTORIAL_MD = """# Codex 高阶使用完整指南

## 这期视频要解决什么问题

很多人把 Codex 当成一个更会写代码的聊天框：问一个问题、贴一段报错、让它写一个函数。这样当然有用，但只用了很小一部分能力。

Codex 更值得学习的地方是：它可以作为一个 Agent 工作台，帮助你管理任务、理解项目、执行修改、验证结果、沉淀流程，并在需要时并行推进多个工作。

这期视频的核心观点：

```text
Codex 高阶使用，不是会更多 prompt。
而是会管理任务、上下文、权限、分支、自动化和验证流程。
```

## 1. Codex 的正确心智模型

不要把 Codex 只理解成“能聊天的代码助手”。更准确的理解是：

```text
Codex = 能读项目、能执行命令、能改文件、能验证结果的 coding agent。
```

普通用法：

```text
帮我写一个函数。
```

高阶用法：

```text
先阅读这个项目，不要修改代码。
输出项目结构、关键入口、测试命令、风险点。
然后给出最小修改计划，等我确认后再执行。
```

区别在于：前者是在要答案，后者是在启动一个工程流程。

## 2. Codex App 是 Agent 工作台

Codex App 左侧的“新对话、搜索、插件、自动化、项目”，不是普通导航栏，而是任务管理入口。

### 新对话

一个明确目标开一个新 thread。不要把所有任务塞进同一个长对话。

适合：

- 新功能
- 新 bug
- 新选题
- 新实验方向

### 搜索

搜索过去的 thread、任务、关键词。thread 命名越清楚，搜索越有价值。

适合搜索：

- 项目名
- bug 名
- 功能名
- 关键文件名
- 交付物名

### 插件

插件用于扩展 Codex 的能力，比如浏览器、自动化、特定工作流、MCP 工具等。

理解方式：

```text
Prompt 解决一次表达。
Skill 解决一类流程。
Plugin 解决一组能力。
```

### 自动化

自动化适合把稳定、重复、可描述的任务交给 Codex 定时执行。

适合：

- 每天收集 AI 工具更新
- 每周生成选题池
- 定期检查项目 TODO
- 定期生成开发周报

不适合：

- 还没跑通的临时任务
- 需要大量即时判断的任务
- 高风险修改代码任务

## 3. Thread 管理：重命名、置顶、归档

### 重命名

重命名不是美化标题，而是知识管理。

推荐格式：

```text
项目名 - 任务 - 状态
```

例子：

```text
video-agent - Codex教程资料 - 审核中
video-agent - 截图动效渲染 - 待实现
```

### 置顶

置顶当前真正驱动项目进展的主线 thread。

不要置顶太多，否则置顶也会变成噪音。

### 归档

归档不是删除，而是把已经完成、不再活跃的任务收起来。

建议：

```text
完成交付后归档。
当前工作区只保留少量活跃 thread。
```

## 4. 正确启动一个 Codex 任务

最重要的一句话：

```text
先读项目，不要直接改代码。
```

可复制 prompt：

```text
请先阅读这个项目，不要修改代码。
输出：
1. 项目技术栈
2. 主要目录结构
3. 启动命令
4. 测试命令
5. 关键业务模块
6. 修改前必须确认的风险点
```

如果是修 bug：

```text
请先定位这个 bug 可能涉及的文件。
不要改代码。
先输出排查路径、相关文件、可能原因和验证方式。
```

## 5. Plan -> Execute -> Verify

高阶使用 Codex，一定要把任务分成三段：

```text
Plan：先计划
Execute：再执行
Verify：最后验证
```

可复制 prompt：

```text
请按三步执行：

第一步：Plan
先给出修改计划，包括会改哪些文件、为什么改、风险是什么。

第二步：Execute
等我确认后再改代码。

第三步：Verify
修改后运行测试或最小验证命令，并告诉我结果。
```

再加边界：

```text
只做最小必要修改。
不要做无关重构。
如果发现额外问题，先记录，不要顺手修。
```

## 6. 权限、审批和 Git checkpoint

Codex 能修改文件、运行命令，所以要把权限和 Git 当安全带。

任务开始前：

```text
git status
```

任务完成后：

```text
git diff
测试结果
修改摘要
剩余风险
```

可复制 prompt：

```text
开始前先检查 git status。
如果工作区有未提交变更，先告诉我，不要覆盖。
完成后输出 git diff 摘要。
不要使用 git reset --hard。
```

## 7. Codex App 三点菜单详解

### 置顶对话

适合长期主线任务和当前重点项目。

### 重命名对话

适合把 thread 变成可搜索、可管理的任务记录。

### 归档对话

适合任务完成后清理当前工作区。

### 打开侧边聊天

适合临时提问，不污染主线任务。

主 thread 做执行，侧边聊天做解释、临时思考、局部问题。

### 复制

适合复制 prompt、工作流清单、修改摘要、测试命令、风险列表。

### 分支

适合同一个问题有两种方案时，从当前状态分出一条探索路线。

推荐用法：

```text
主线保守推进。
分支探索激进方案。
```

### 添加自动化

适合把已经跑通的重复任务变成定时执行。

不要一上来就自动化，先在普通 thread 里跑通。

### 在新窗口中打开

适合多屏工作、常驻参考、一个窗口执行任务，一个窗口看资料。

## 8. 高级能力

### Slash Commands

Slash Commands 是 Codex CLI 的控制台。常见用途：

- 切模型
- 看状态
- 调权限
- 处理审批
- 管理当前 agent 行为

### Skills

普通人收藏 prompt，高阶用户沉淀 skill。

Skill 适合封装：

- code review 流程
- 测试流程
- 视频生产流程
- 文档生成流程
- 前端检查流程

### Worktree 和多线程

多个任务并行时，不要让它们都挤在同一个目录里改。

适合并行：

- 写文档
- 补测试
- 修不同模块 bug
- 做 UI 检查

不适合并行：

- 多个 agent 同时改核心配置
- 多个 agent 同时改数据库迁移
- 多个 agent 同时改设计系统底层

### Browser 验证

前端任务不要只让 Codex 看代码。

更好的流程：

```text
启动本地服务
打开 localhost
复现问题
截图或读取 console
修改代码
再次验证
```

### Cloud 和 PR

本地 Codex 适合即时调试，Cloud Codex 适合后台长任务和 PR 型任务。

## 9. 完整实战流程

一套可以照抄的高阶工作流：

```text
1. 新建 thread
2. 重命名任务
3. 先读项目
4. 输出计划
5. 确认权限
6. 执行修改
7. 运行验证
8. 总结 diff
9. 必要时分支
10. 跑通后沉淀成 skill 或 automation
11. 完成后归档
```

## 10. 新手到高手路线图

新手：

```text
会问问题，会让 Codex 解释代码。
```

进阶：

```text
会让 Codex 读项目、做计划、执行修改、跑验证。
```

高阶：

```text
会管理 thread、权限、分支、自动化、skills、worktree 和验证闭环。
```

最后一句：

```text
别把 Codex 当聊天框。
把它当一个可管理、可验证、可复用的 Agent 工作台。
```
"""


SHOT_LIST_MD = """# Codex App 截图 Shot List

请把截图放到：

```text
projects/codex_advanced_tutorial/raw/screenshots/
```

## 必需截图

1. `sidebar_home.png`
   - 左侧栏完整截图
   - 包含：新对话、搜索、插件、自动化、项目

2. `thread_more_menu.png`
   - 对话右上角三点菜单
   - 包含：置顶、重命名、归档、侧边聊天、复制、分支、添加自动化、新窗口

3. `search_panel.png`
   - 搜索面板
   - 展示搜索入口和搜索结果列表

4. `plugins_panel.png`
   - 插件页面
   - 展示插件入口或插件列表

5. `automations_panel.png`
   - 自动化页面
   - 展示自动化入口或创建页面

6. `side_chat.png`
   - 打开侧边聊天后的截图

7. `branch_menu.png`
   - 分支菜单展开截图

8. `project_thread_list.png`
   - 某个项目下多个 thread 列表

## 可选截图

9. `new_window_example.png`
   - 在新窗口中打开后的效果

## 截图要求

- 不露 API key。
- 不露私人聊天内容。
- 不露敏感路径。
- 菜单文字要清晰。
- 截图不要裁太窄，尽量保留上下文。
"""


def main():
    if len(sys.argv) != 2:
        print('Usage: generate_codex_tutorial_docs.py <project_dir>')
        raise SystemExit(1)
    project = Path(sys.argv[1]).resolve()
    docs = project / 'docs'
    docs.mkdir(parents=True, exist_ok=True)
    (docs / 'codex_advanced_tutorial.md').write_text(TUTORIAL_MD, encoding='utf-8')
    (docs / 'screenshot_shot_list.md').write_text(SHOT_LIST_MD, encoding='utf-8')
    print(str(docs / 'codex_advanced_tutorial.md'))


if __name__ == '__main__':
    main()
