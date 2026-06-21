#!/usr/bin/env python3
"""Remove files/directories that are not needed to operate the main workflow.

This is more aggressive than conservative_cleanup.py, but still preserves:
- workflow source code/config/schemas/prompts/templates/skills
- formal project inputs, working manifests, frames, audio, subtitles, covers
- final/reviewable delivery videos
"""

from __future__ import annotations

import csv
import shutil
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CLEANUP_DIR = ROOT / "cleanup"

DELETE_PATHS = [
    "output",
    "demo",
    "tech-article-video-frames (1).skill",
    "projects/avocado_template_system_samples",
    "projects/design_direction_samples",
    "projects/visual_system_tests",
    "projects/visual_system_tests_ascii",
    "projects/full_pipeline_demo",
    "projects/final_agent_demo",
    "projects/xiaohei_style_demo",
    "projects/model_imagegen_full_demo",
    "projects/codex_imagegen_demo",
    "projects/codex_imagegen_demo2",
    "projects/plan_smoke_loop",
    "projects/loop_engineering_video",
    "projects/visual_enhancement_samples",
    "projects/lark_cli_agent_video",
]

DELETE_GLOBS = [
    "projects/*/working/template_gallery",
    "projects/*/working/html_style_trials",
    "projects/*/working/distinctive_style_trials",
    "projects/*/working/skill_prompt_pack_all",
    "projects/*/working/skill_prompt_pack_sample",
    "projects/*/style_samples",
    "projects/*/html_frames_journal",
    "projects/*/delivery/creative_samples",
    "projects/*/video/tutorial_preview_temp",
    "projects/*/working/encoding_test.txt",
]

PROTECTED_TOP_LEVEL = {
    "scripts",
    "schemas",
    "skills",
    "prompts",
    "templates",
    "config",
    "bindings",
    "assets",
    "projects/ai_originality_replicated",
    "projects/ai_video_agent_workflow_article",
    "projects/codex_advanced_tutorial",
    "projects/sovereign_child_book",
    "projects/zizhitongjian_ai_visualized",
    "projects/agent_token_bill_60s",
    "projects/agent_token_bill_avocado",
}


@dataclass
class Candidate:
    path: Path
    size: int
    count: int
    reason: str


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT)).replace("/", "\\")


def dir_size(path: Path) -> tuple[int, int]:
    if path.is_file():
        return path.stat().st_size, 1
    size = 0
    count = 0
    for file in path.rglob("*"):
        if file.is_file():
            try:
                size += file.stat().st_size
                count += 1
            except OSError:
                pass
    return size, count


def is_under(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def is_protected(path: Path) -> bool:
    resolved = path.resolve()
    for item in PROTECTED_TOP_LEVEL:
        protected = (ROOT / item).resolve()
        if resolved == protected:
            # Explicit cleanup globs are allowed inside protected projects.
            continue
        if is_under(resolved, protected):
            rel_text = rel(path).lower()
            allowed_inside = [
                r"\working\template_gallery",
                r"\working\html_style_trials",
                r"\working\distinctive_style_trials",
                r"\working\skill_prompt_pack_all",
                r"\working\skill_prompt_pack_sample",
                r"\style_samples",
                r"\html_frames_journal",
                r"\delivery\creative_samples",
                r"\video\tutorial_preview_temp",
                r"\working\encoding_test.txt",
            ]
            return not any(marker in rel_text for marker in allowed_inside)
    return False


def collect() -> list[Candidate]:
    found: dict[Path, Candidate] = {}
    for item in DELETE_PATHS:
        path = ROOT / item
        if path.exists() and not is_protected(path):
            size, count = dir_size(path)
            found[path] = Candidate(path, size, count, "Historical demo/research/sample artifact not required by main workflow.")
    for pattern in DELETE_GLOBS:
        for path in ROOT.glob(pattern):
            if not path.exists() or is_protected(path):
                continue
            if any(is_under(path, existing) for existing in found):
                continue
            size, count = dir_size(path)
            found[path] = Candidate(path, size, count, "Project-local visual trial/sample/prompt-pack artifact not required by main workflow.")
    return sorted(found.values(), key=lambda c: rel(c.path).lower())


def write_manifest(candidates: list[Candidate]) -> Path:
    CLEANUP_DIR.mkdir(parents=True, exist_ok=True)
    path = CLEANUP_DIR / "delete_manifest_non_workflow.csv"
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "path",
            "type",
            "size_mb",
            "file_count",
            "reason",
            "risk_level",
            "deleted_at",
        ])
        writer.writeheader()
        for c in candidates:
            writer.writerow({
                "path": rel(c.path),
                "type": "file" if c.path.is_file() else "directory",
                "size_mb": f"{c.size / 1024 / 1024:.3f}",
                "file_count": c.count,
                "reason": c.reason,
                "risk_level": "medium" if rel(c.path).startswith("projects\\") else "low",
                "deleted_at": datetime.now().isoformat(timespec="seconds"),
            })
    return path


def delete(candidates: list[Candidate]) -> int:
    released = 0
    for c in candidates:
        if not c.path.exists() or is_protected(c.path):
            continue
        if c.path.is_dir():
            shutil.rmtree(c.path)
        else:
            c.path.unlink()
        released += c.size
    return released


def main() -> None:
    candidates = collect()
    manifest = write_manifest(candidates)
    released = delete(candidates)
    print(f"manifest={manifest}")
    print(f"deleted={len(candidates)}")
    print(f"released_mb={released / 1024 / 1024:.1f}")


if __name__ == "__main__":
    main()
