#!/usr/bin/env python3
from __future__ import annotations

import shutil
import subprocess
import sys
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run_cmd(args: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        [PYTHON, *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=check,
    )


def test_validate_workflow_contract() -> None:
    result = run_cmd(["scripts/run_agent.py", "validate-workflow"])
    assert "Workflow contract: OK" in result.stdout
    assert "Avocado Cream Field Manual" in result.stdout
    assert "Default audio speed: 1.5x" in result.stdout


def test_init_project_contract_dirs() -> None:
    project = ROOT / "projects" / "_test_contract"
    if project.exists():
        shutil.rmtree(project)
    try:
        run_cmd(["scripts/run_agent.py", "init", str(project)])
        result = run_cmd(["scripts/run_agent.py", "validate-workflow", str(project)])
        assert "Workflow contract: OK" in result.stdout
        for rel in [
            "input",
            "working",
            "raw/screenshots",
            "brand",
            "html_frames",
            "images/html_frames",
            "audio",
            "audio_fast",
            "subtitles",
            "video/motion_scenes",
            "delivery",
            "README.md",
        ]:
            assert (project / rel).exists(), rel
    finally:
        if project.exists():
            shutil.rmtree(project)


def test_deprecated_full_commands_are_blocked() -> None:
    for command in ("full", "full-local-draft"):
        result = run_cmd(
            ["scripts/run_agent.py", command, "examples/full_pipeline_article.md", "projects/_test_legacy"],
            check=False,
        )
        assert result.returncode == 2
        assert "legacy full/full-local-draft shortcut is disabled" in result.stdout
        assert not (ROOT / "projects" / "_test_legacy" / "delivery" / "final_video.mp4").exists()


def test_validate_workflow_blocks_internal_visual_notes(tmp_path) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    (project / "working" / "scene_manifest.json").write_text(
        json.dumps(
            {
                "scenes": [
                    {"scene_id": 1, "scene_kind": "intro", "title": "Intro", "voiceover": "intro"},
                    {"scene_id": 2, "scene_kind": "outro", "title": "Outro", "voiceover": "outro"},
                ]
            }
        ),
        encoding="utf-8",
    )
    (project / "working" / "frame_render_manifest.json").write_text(
        json.dumps(
            {
                "visual_world": "Avocado Cream Field Manual",
                "frames": [
                    {
                        "scene_id": 1,
                        "screen_text": "Data Poster",
                        "scene_title": "Intro",
                        "must_show_text": ["Intro"],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    result = run_cmd(["scripts/run_agent.py", "validate-workflow", str(project)], check=False)
    assert result.returncode == 2
    assert "internal template/design note leaked" in result.stdout


def test_validate_workflow_blocks_single_template_manifest(tmp_path) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    (project / "working" / "scene_manifest.json").write_text(
        json.dumps(
            {
                "scenes": [
                    {"scene_id": 1, "scene_kind": "intro", "title": "Intro", "voiceover": "intro"},
                    {"scene_id": 4, "scene_kind": "outro", "title": "Outro", "voiceover": "outro"},
                ]
            }
        ),
        encoding="utf-8",
    )
    (project / "working" / "visual_strategy.json").write_text(
        json.dumps({"visual_seed": {"visual_world": "Avocado Cream Field Manual"}}),
        encoding="utf-8",
    )
    (project / "working" / "frame_render_manifest.json").write_text(
        json.dumps(
            {
                "visual_seed": {"visual_world": "Avocado Cream Field Manual"},
                "frames": [
                    {
                        "scene_id": i,
                        "screen_text": f"Scene {i}",
                        "scene_title": f"Scene {i}",
                        "must_show_text": [f"Point {i}"],
                        "template_family": "Argument Card",
                        "creative_page_type": "Method Notebook",
                    }
                    for i in range(1, 5)
                ],
            }
        ),
        encoding="utf-8",
    )
    result = run_cmd(["scripts/run_agent.py", "validate-workflow", str(project)], check=False)
    assert result.returncode == 2
    assert "one template family" in result.stdout
    assert "one creative page type" in result.stdout


def test_render_html_frames_refuses_single_template_manifest(tmp_path) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    (project / "working" / "frame_render_manifest.json").write_text(
        json.dumps(
            {
                "frames": [
                    {
                        "scene_id": i,
                        "screen_text": f"Scene {i}",
                        "scene_title": f"Scene {i}",
                        "must_show_text": [f"Point {i}"],
                        "template_family": "Argument Card",
                        "creative_page_type": "Method Notebook",
                    }
                    for i in range(1, 5)
                ]
            }
        ),
        encoding="utf-8",
    )
    result = run_cmd(["scripts/run_agent.py", "render-html-frames", str(project)], check=False)
    assert result.returncode != 0
    assert "Missing design_dna.json" in result.stdout


def test_extract_design_dna_creates_workflow_asset(tmp_path) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    result = run_cmd(["scripts/run_agent.py", "extract-design-dna", str(project)])
    assert result.returncode == 0
    dna_path = project / "working" / "design_dna.json"
    assert dna_path.exists()
    data = json.loads(dna_path.read_text(encoding="utf-8"))
    assert data["visual_world"] == "Avocado Cream Field Manual"
    assert data["template_policy"]["variants"]["C"] == "最适合截图收藏"
