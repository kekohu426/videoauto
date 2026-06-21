#!/usr/bin/env python3
import json
import sys
from pathlib import Path


STORYBOARD = [
    {
        "scene_id": 1,
        "section": "基础工作台",
        "title": "左侧栏不是导航，是任务入口",
        "voiceover": "先看左侧栏。新对话、搜索、插件、自动化和项目，不是普通导航，它们对应的是 Codex 里的任务入口、历史入口、能力入口和复用入口。",
        "screenshot_asset": "sidebar_home.png",
        "highlight": {"label": "新对话 / 搜索 / 插件 / 自动化 / 项目", "box": "auto"},
        "zoom": {"enabled": True, "focus": "left_sidebar"},
        "callout": {
            "headline": "一个入口，一类任务",
            "body": "新对话开新任务，搜索找历史，插件扩能力，自动化跑重复流程，项目管理长期上下文。",
        },
        "frame_role": "mechanism",
        "visual_type": "screenshot",
        "core_idea": "Codex App 是 Agent 工作台",
        "labels": ["新对话", "搜索", "插件", "自动化"],
        "must_show_text": ["Codex App", "新对话", "搜索", "插件", "自动化"],
        "screenshot_reason": "左侧栏是用户最容易忽略但最基础的工作台入口。",
    },
    {
        "scene_id": 2,
        "section": "Thread 管理",
        "title": "三点菜单管理一个任务的生命周期",
        "voiceover": "再看 thread 的三点菜单。置顶、重命名、归档这几个动作，解决的不是界面整理，而是让一个任务能被找回、能被继续、能被收尾。",
        "screenshot_asset": "thread_more_menu.png",
        "highlight": {"label": "置顶 / 重命名 / 归档", "box": "auto"},
        "zoom": {"enabled": True, "focus": "menu_top"},
        "callout": {
            "headline": "任务要能找回",
            "body": "重命名让任务可搜索，置顶保留主线，归档收起完成任务。",
        },
        "frame_role": "flow",
        "visual_type": "screenshot",
        "core_idea": "Thread 要像项目任务一样管理",
        "labels": ["重命名", "置顶", "归档"],
        "must_show_text": ["置顶", "重命名", "归档"],
        "screenshot_reason": "适合截图保存成 Codex App 菜单速查图。",
    },
    {
        "scene_id": 3,
        "section": "高级菜单",
        "title": "侧边聊天、分支、自动化，是高级工作流入口",
        "voiceover": "真正高级的用法在下面这些菜单。侧边聊天适合不打断主线地问问题，分支适合探索另一种方案，添加自动化适合把稳定流程沉淀下来。",
        "screenshot_asset": "thread_more_menu.png",
        "highlight": {"label": "侧边聊天 / 分支 / 添加自动化", "box": "auto"},
        "zoom": {"enabled": True, "focus": "menu_middle"},
        "callout": {
            "headline": "主线、探索、复用分开",
            "body": "侧边聊天不污染主线，分支探索方案，自动化沉淀重复流程。",
        },
        "frame_role": "mechanism",
        "visual_type": "screenshot",
        "core_idea": "高级用户管理上下文和分叉路线",
        "labels": ["侧边聊天", "分支", "自动化"],
        "must_show_text": ["侧边聊天", "分支", "添加自动化"],
        "screenshot_reason": "把高级菜单和真实使用场景放在同一屏，方便理解。",
    },
]


def main():
    if len(sys.argv) != 2:
        print("Usage: generate_screenshot_storyboard.py <project_dir>")
        raise SystemExit(1)
    project = Path(sys.argv[1]).resolve()
    out = project / "working" / "screenshot_storyboard.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"scenes": STORYBOARD}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(out))


if __name__ == "__main__":
    main()
