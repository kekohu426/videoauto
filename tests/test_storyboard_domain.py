#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from video_pipeline.domain.storyboard import (
    compact_text,
    extract_keywords,
    find_story_source,
    normalize_scenes,
    project_title,
)


def test_normalize_scenes_accepts_preproduction_storyboard() -> None:
    scenes = normalize_scenes(
        {
            "storyboard": [
                {
                    "title": "第一幕",
                    "core_idea": "核心观点",
                    "voiceover_summary": "口播内容",
                    "labels": ["观察", "判断"],
                    "screenshot_asset": "raw/screenshots/demo.png",
                }
            ]
        }
    )

    assert scenes[0]["scene_id"] == 1
    assert scenes[0]["scene_title"] == "第一幕"
    assert scenes[0]["screen_text"] == "核心观点"
    assert scenes[0]["voiceover"] == "口播内容"
    assert scenes[0]["must_show_text"] == ["观察", "判断"]
    assert scenes[0]["visual_type"] == "screenshot"


def test_storyboard_helpers_keep_project_context(tmp_path: Path) -> None:
    project = tmp_path / "demo_project"
    working = project / "working"
    working.mkdir(parents=True)
    source = working / "preproduction_manifest.json"
    source.write_text("{}", encoding="utf-8")

    assert find_story_source(project) == source
    assert project_title({"topic_card": {"topic": "AI 工作流"}}, source) == "AI 工作流"
    assert project_title({}, source) == "demo project"
    assert compact_text("一" * 130, 12) == "一" * 11 + "..."
    assert extract_keywords("Codex 工作流 视觉系统 Codex")[:3] == ["Codex", "工作流", "视觉系统"]
