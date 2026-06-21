#!/usr/bin/env python3
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run_cmd(args: list[str], check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        [PYTHON, *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=check,
    )


def fresh_project(name: str) -> Path:
    project = ROOT / "projects" / name
    if project.exists():
        shutil.rmtree(project)
    run_cmd(["scripts/run_agent.py", "init", str(project)], check=True)
    return project


def cleanup(project: Path) -> None:
    if project.exists():
        shutil.rmtree(project)


def write_minimal_preproduction(project: Path) -> None:
    manifest = {
        "project_title": "Workflow Test",
        "source": {"kind": "topic", "text": "workflow test"},
        "topic_card": {
            "topic": "workflow test",
            "target_audience": "AI creators",
            "viral_angle": "stable pipeline",
            "core_conflict": "ad hoc vs stable",
            "one_sentence_opinion": "stable workflow beats ad hoc generation",
            "why_watch": "learn the process",
            "why_share": "useful checklist",
            "risk_points": ["too generic"],
            "title_candidates": ["A", "B", "C"],
            "opening_candidates": ["A", "B", "C"],
        },
        "voiceover_script": {
            "target_duration_sec": 45,
            "sections": [
                {"time_range": "0-5", "role": "hook", "text": "hook"},
                {"time_range": "5-10", "role": "problem", "text": "problem"},
                {"time_range": "10-20", "role": "method", "text": "method"},
                {"time_range": "20-35", "role": "proof", "text": "proof"},
                {"time_range": "35-45", "role": "close", "text": "close"},
            ],
            "full_text": "hook problem method proof close",
        },
        "storyboard": [
            {
                "scene_id": 1,
                "frame_role": "hook",
                "voiceover": "This is the core voiceover.",
                "visual_task": "Show one stable workflow.",
                "layout": "large headline",
                "screen_text": "Stable workflow",
                "must_show_text": ["Stable workflow"],
                "must_show_entities": [{"type": "keyword", "value": "workflow", "render_strategy": "post_overlay"}],
                "screenshot_reason": "not needed",
                "image_prompt_brief": "workflow frame",
            }
        ],
        "visual_facts": [{"type": "keyword", "value": "workflow", "required_scene_ids": [1]}],
        "review_scores": {
            "freshness": 8,
            "controversy": 6,
            "audience_pain": 8,
            "visualization": 8,
            "share_value": 8,
            "account_fit": 8,
            "topic_heat": 7,
            "hook_strength": 8,
            "conflict_strength": 8,
            "visual_information_completeness": 8,
            "decision": "pass",
        },
    }
    path = project / "working" / "preproduction_manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")


def write_minimal_scene_manifest(project: Path) -> None:
    manifest = {
        "project_title": "Gate Test",
        "article_type": "other",
        "signature": "娇姐姐玩AI",
        "public_account": "娇姐话AI圈",
        "aspect_ratio": "9:16",
        "resolution": {"width": 1080, "height": 1920},
        "scenes": [
            {
                "scene_id": 1,
                "scene_kind": "intro",
                "title": "Intro",
                "voiceover": "今天娇姐和你聊聊测试。",
                "subtitle_text": "今天娇姐和你聊聊测试。",
                "screen_text": "测试",
                "visual_goal": "test",
                "frame_role": "hook",
                "core_idea": "test",
                "composition": "test",
                "must_keep_info": ["测试"],
                "must_show_text": ["测试"],
            }
        ],
    }
    (project / "working" / "scene_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
    (project / "subtitles" / "final.srt").write_text("1\n00:00:00,000 --> 00:00:01,000\n测试\n", encoding="utf-8")


def test_stage_gates_fail_without_required_inputs() -> None:
    project = fresh_project("_test_stage_gates")
    try:
        expectations = [
            ("build-scenes", "Missing preproduction manifest"),
            ("design-visuals", "No storyboard/preproduction manifest"),
            ("render-html-frames", "Missing frame render manifest"),
            ("render-motion-scenes", "Missing html frame index"),
            ("review-frames", "Missing frame render manifest"),
            ("review-motion", "Missing motion scene index"),
            ("generate-audio", "Missing scene manifest"),
            ("build-subtitles", "Missing scene manifest"),
            ("render-publish", "Missing scene manifest"),
        ]
        for command, expected in expectations:
            result = run_cmd(["scripts/run_agent.py", command, str(project)])
            assert result.returncode != 0, command
            assert expected in result.stdout, (command, result.stdout)
    finally:
        cleanup(project)


def test_build_scenes_adds_intro_outro_once() -> None:
    project = fresh_project("_test_build_scenes_idempotent")
    try:
        write_minimal_preproduction(project)
        first = run_cmd(["scripts/run_agent.py", "build-scenes", str(project)])
        assert first.returncode == 0, first.stdout
        scene_manifest = project / "working" / "scene_manifest.json"
        data = json.loads(scene_manifest.read_text(encoding="utf-8"))
        first_count = len(data["scenes"])
        assert data["scenes"][0]["scene_kind"] == "intro"
        assert data["scenes"][-1]["scene_kind"] == "outro"

        second = run_cmd(["scripts/run_agent.py", "build-scenes", str(project)])
        assert second.returncode == 0, second.stdout
        data = json.loads(scene_manifest.read_text(encoding="utf-8"))
        assert len(data["scenes"]) == first_count
        assert sum(1 for scene in data["scenes"] if scene.get("scene_kind") == "intro") == 1
        assert sum(1 for scene in data["scenes"] if scene.get("scene_kind") == "outro") == 1
    finally:
        cleanup(project)


def test_audio_subtitle_publish_block_without_lark_review_config() -> None:
    project = fresh_project("_test_review_gate")
    try:
        write_minimal_scene_manifest(project)
        for command in ("generate-audio", "build-subtitles", "render-publish"):
            result = run_cmd(["scripts/run_agent.py", command, str(project)])
            assert result.returncode == 3, (command, result.stdout)
            assert "Lark review gate blocked" in result.stdout
    finally:
        cleanup(project)


def test_render_publish_blocks_on_quality_report_blockers() -> None:
    project = fresh_project("_test_publish_quality_gate")
    try:
        write_minimal_scene_manifest(project)
        (project / "working" / "lark_storyboard_table.json").write_text(
            json.dumps({"base_token": "mock", "table_id": "mock"}),
            encoding="utf-8",
        )
        (project / "working" / "review_feedback.json").write_text(
            json.dumps({"all_passed": True, "records": [{"scene_id": 1, "status": "已通过"}]}, ensure_ascii=False),
            encoding="utf-8",
        )
        (project / "working" / "frame_render_manifest.json").write_text(
            json.dumps({"frames": [{"scene_id": 1}]}),
            encoding="utf-8",
        )
        (project / "working" / "visual_review.json").write_text(
            json.dumps({"issues": [{"scene_id": 1, "severity": "blocker", "code": "tiny_text", "message": "too small"}]}),
            encoding="utf-8",
        )
        result = run_cmd(["scripts/run_agent.py", "render-publish", str(project)])
        assert result.returncode == 4, result.stdout
        assert "Publish quality gate blocked" in result.stdout
        assert (project / "working" / "publish_quality_report.json").exists()
    finally:
        cleanup(project)


def test_status_reports_empty_project() -> None:
    project = fresh_project("_test_status")
    try:
        result = run_cmd(["scripts/run_agent.py", "status", str(project)])
        assert result.returncode == 0
        assert "preproduction: MISSING" in result.stdout
        assert "html frames: 0 files" in result.stdout
        assert "motion scenes: 0 files" in result.stdout
    finally:
        cleanup(project)
