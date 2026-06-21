#!/usr/bin/env python3
import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

GOALS = [
    {
        "name": "sequential_reveal",
        "title": "动态 PPT 式逐条出现",
        "question": "列表和步骤页如何按口播顺序一次性出现，并在最后稳定停留？",
        "motion_focus": ["one-time entry", "row-by-row reveal", "stable hold"],
        "best_for": ["教程步骤", "方法清单", "流程拆解"],
    },
    {
        "name": "spotlight_inspection",
        "title": "截图/产品页聚光检查",
        "question": "如何让真实截图稳定不动，只让高亮框、注释和放大窗服务讲解？",
        "motion_focus": ["spotlight", "magnifier", "annotation pulse"],
        "best_for": ["产品教程", "菜单讲解", "网页测评"],
    },
    {
        "name": "data_evidence_cards",
        "title": "数据证据卡片",
        "question": "如何把大数字、证据链和结论做成手机端一眼看清的高级页面？",
        "motion_focus": ["number lock", "evidence reveal", "final badge"],
        "best_for": ["数据故事", "开源项目推荐", "趋势分析"],
    },
    {
        "name": "reading_journal",
        "title": "读书/知识类温润视觉",
        "question": "如何在牛油果奶黄色系里做出读书感、收藏感，而不是普通 AI PPT？",
        "motion_focus": ["page slide", "quote underline", "paper mask"],
        "best_for": ["书籍推荐", "教育观点", "知识长文"],
    },
    {
        "name": "anti_template_variation",
        "title": "反模板化排版变体",
        "question": "同一账号视觉 DNA 下，如何让不同内容不长得一模一样？",
        "motion_focus": ["layout swap", "symbol reuse", "controlled variation"],
        "best_for": ["持续日更", "系列视频", "多题材账号"],
    },
]

OPEN_SOURCE_REFERENCES = [
    {
        "name": "reveal.js",
        "url": "https://github.com/hakimel/reveal.js",
        "why": "成熟的 HTML 演示框架，适合研究 fragment 逐项出现和演示节奏。",
    },
    {
        "name": "Slidev",
        "url": "https://github.com/slidevjs/slidev",
        "why": "Markdown 到演示页面，适合研究内容结构如何映射成视觉页。",
    },
    {
        "name": "Remotion",
        "url": "https://github.com/remotion-dev/remotion",
        "why": "React 生成视频，适合研究按时间轴寻址的组件动画。",
    },
    {
        "name": "Motion Canvas",
        "url": "https://github.com/motion-canvas/motion-canvas",
        "why": "程序化动态图形，适合研究讲解型动画、路径绘制和节点激活。",
    },
    {
        "name": "Marp",
        "url": "https://github.com/marp-team/marp",
        "why": "Markdown 演示生态，适合研究简洁版式和稳定导出。",
    },
]


def select_goal(now: datetime) -> dict:
    return GOALS[(now.toordinal() * 24 + now.hour) % len(GOALS)]


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def run_samples(output_dir: Path) -> dict:
    sample_dir = output_dir / "samples"
    cmd = [sys.executable, str(BASE / "scripts" / "explore_visual_directions.py"), str(sample_dir)]
    result = subprocess.run(cmd, text=True, capture_output=True)
    info = {
        "command": " ".join(cmd),
        "returncode": result.returncode,
        "stdout": result.stdout.strip(),
        "stderr": result.stderr.strip(),
        "sample_dir": str(sample_dir),
    }
    sheet = sample_dir / "visual_direction_contact_sheet.png"
    if sheet.exists():
        info["contact_sheet"] = str(sheet)
        shutil.copy2(sheet, output_dir / "contact_sheet.png")
        info["root_contact_sheet"] = str(output_dir / "contact_sheet.png")
    return info


def template_candidates(goal: dict) -> list[dict]:
    base = [
        {
            "template_family": "Checklist",
            "variant": "large_rows_reveal",
            "concept": "一屏 3-4 行，每行一个行动点；按口播逐条点亮，最后全部保持。",
            "mobile_readability": 9,
            "screenshot_value": 8,
            "visual_freshness": 7,
            "implementation_difficulty": 3,
            "ai_template_risk": 4,
            "animation_usefulness": 9,
        },
        {
            "template_family": "Inspection",
            "variant": "stable_screenshot_spotlight",
            "concept": "截图主体完全静止，外层高亮框、箭头和放大窗按讲解节奏出现。",
            "mobile_readability": 8,
            "screenshot_value": 8,
            "visual_freshness": 7,
            "implementation_difficulty": 5,
            "ai_template_risk": 3,
            "animation_usefulness": 9,
        },
        {
            "template_family": "Data Story",
            "variant": "number_first_evidence_second",
            "concept": "先出现一个超大数字，再出现 2-3 个证据卡，最后落到一句结论。",
            "mobile_readability": 9,
            "screenshot_value": 9,
            "visual_freshness": 8,
            "implementation_difficulty": 4,
            "ai_template_risk": 3,
            "animation_usefulness": 8,
        },
    ]
    if goal["name"] == "reading_journal":
        base.append(
            {
                "template_family": "Reading Journal",
                "variant": "quote_margin_notes",
                "concept": "大标题像书页题签，正文只保留一句金句，旁边用手写批注式小标签。",
                "mobile_readability": 8,
                "screenshot_value": 9,
                "visual_freshness": 9,
                "implementation_difficulty": 4,
                "ai_template_risk": 2,
                "animation_usefulness": 6,
            }
        )
    if goal["name"] == "anti_template_variation":
        base.append(
            {
                "template_family": "Editorial System",
                "variant": "asymmetric_manifesto",
                "concept": "同色系下切换非居中构图、边栏编号、斜线分割，保留品牌但换节奏。",
                "mobile_readability": 8,
                "screenshot_value": 8,
                "visual_freshness": 9,
                "implementation_difficulty": 5,
                "ai_template_risk": 2,
                "animation_usefulness": 6,
            }
        )
    return base


def motion_experiments(goal: dict) -> str:
    return f"""# Motion Experiments

## 本轮目标

{goal["title"]}: {goal["question"]}

## 推荐实验

1. 一次性进场，不循环：每个元素只在自己的时间点出现一次，随后保持最终状态。
2. 首帧可读：0 秒画面也必须能看懂主标题，不能先空白再跳出。
3. 口播锚点：每个 reveal 节点绑定 `start_ms/end_ms`，而不是在单页里自己循环播放。
4. 最终停留：每页最后 30%-40% 时间保持完整信息，方便手机端读完和截图。
5. 字幕避让：所有动效元素不得进入底部字幕安全区。

## CSS/时间轴实现建议

- CSS 只定义 `enter`, `active`, `hold` 状态。
- 渲染器按时间采样时给页面加 `data-phase` 或 `data-step`。
- 列表页使用 `.row[data-step="1"]` 到 `.row[data-step="4"]` 控制透明度、位移和强调色。
- 禁止 `animation-iteration-count: infinite` 用在正文、标题、截图主体。
- 允许极轻微背景纹理呼吸，但透明度变化必须低于 4%。

## 本轮重点观察

{", ".join(goal["motion_focus"])}
"""


def research_report(goal: dict, sample_info: dict, output_dir: Path) -> str:
    refs = "\n".join(f"- [{r['name']}]({r['url']}): {r['why']}" for r in OPEN_SOURCE_REFERENCES)
    return f"""# Visual Research Run

运行时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## 本轮探索目标

**{goal["title"]}**

{goal["question"]}

适合内容：{", ".join(goal["best_for"])}

## 参考方向

{refs}

## 本轮产物

- `design_ideas.json`
- `template_candidates.json`
- `motion_experiments.md`
- `contact_sheet.png`
- `samples/visual_direction_contact_sheet.png`

## 样片生成状态

- returncode: `{sample_info["returncode"]}`
- sample_dir: `{sample_info["sample_dir"]}`
- contact_sheet: `{sample_info.get("contact_sheet", "未生成")}`
- root_contact_sheet: `{sample_info.get("root_contact_sheet", "未生成")}`

## 进入主工作流前的判断

本轮输出只作为研发候选，不自动覆盖生产模板。进入主流程前必须再过三关：

1. 手机端 1080x1920 截图检查，正文是否一眼看清。
2. 字幕安全区检查，底部字幕不遮挡核心内容。
3. 反模板感检查，是否和上一条视频明显区分，但仍保留账号识别。

## 推荐下一步

优先把 “一次性进场 + 最终稳定停留” 加到 Track、Checklist、Data Story 三类模板。它最贴近用户说的“像动态 PPT 一样按列展示”，也最不容易把视频做闪。

输出目录：`{output_dir}`
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-root", default=str(BASE / "output" / "visual_research_runs"))
    parser.add_argument("--goal", choices=[g["name"] for g in GOALS], default=None)
    args = parser.parse_args()

    now = datetime.now()
    goal = next((g for g in GOALS if g["name"] == args.goal), None) if args.goal else select_goal(now)
    stamp = now.strftime("%Y%m%d_%H%M")
    output_dir = Path(args.output_root).resolve() / stamp
    output_dir.mkdir(parents=True, exist_ok=True)

    candidates = template_candidates(goal)
    design_ideas = {
        "goal": goal,
        "account_style": {
            "palette": "avocado green + warm cream + readable dark text",
            "must_keep": ["large phone-first type", "IP avatar top-left", "subtitle safe area", "low clutter"],
            "avoid": ["dark low-contrast pages", "tiny labels", "whole-page flashing", "generic AI gradient"],
        },
        "promotion_candidates": [c for c in candidates if c["mobile_readability"] >= 8 and c["ai_template_risk"] <= 4],
        "open_source_references": OPEN_SOURCE_REFERENCES,
    }
    write_json(output_dir / "design_ideas.json", design_ideas)
    write_json(output_dir / "template_candidates.json", candidates)
    (output_dir / "motion_experiments.md").write_text(motion_experiments(goal), encoding="utf-8")

    sample_info = run_samples(output_dir)
    write_json(output_dir / "sample_generation.json", sample_info)
    (output_dir / "research_report.md").write_text(research_report(goal, sample_info, output_dir), encoding="utf-8")

    print(output_dir)
    if sample_info.get("contact_sheet"):
        print(sample_info["contact_sheet"])


if __name__ == "__main__":
    main()
