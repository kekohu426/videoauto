#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


STABLE_VISUAL_WORLD = "Avocado Cream Field Manual"
DEFAULT_AUDIO_SPEED = 1.5


@dataclass(frozen=True)
class ProjectDirSpec:
    path: str
    role: str
    keep_policy: str


PROJECT_DIRS: tuple[ProjectDirSpec, ...] = (
    ProjectDirSpec("input", "Original topic/article inputs copied into the project.", "Keep."),
    ProjectDirSpec("working", "Machine-readable planning, manifests, review state, and workflow metadata.", "Keep."),
    ProjectDirSpec("raw", "Raw user-provided assets before processing.", "Keep."),
    ProjectDirSpec("raw/screenshots", "Real screenshots used for UI/tutorial scenes.", "Keep."),
    ProjectDirSpec("brand", "Project-specific IP/avatar/brand assets.", "Keep if customized."),
    ProjectDirSpec("docs", "Project-specific notes, scripts, and audit comments.", "Keep."),
    ProjectDirSpec("html_frames", "Deterministic HTML scene pages used to render PNG and motion clips.", "Regenerable, but keep during review."),
    ProjectDirSpec("images", "Rendered PNG frames and supporting image outputs.", "Regenerable from HTML/manifests."),
    ProjectDirSpec("images/html_frames", "PNG exports of HTML scene pages.", "Regenerable from html_frames."),
    ProjectDirSpec("audio", "Raw generated voiceover files.", "Regenerable but useful for audit."),
    ProjectDirSpec("audio_fast", "Speed-adjusted voiceover files, default 1.5x.", "Regenerable from audio."),
    ProjectDirSpec("subtitles", "SRT subtitle outputs aligned to audio.", "Regenerable from manifest/audio."),
    ProjectDirSpec("video", "Intermediate and final local video assembly outputs.", "Temp files are deletable."),
    ProjectDirSpec("video/motion_scenes", "Per-scene motion clips sampled from HTML animation.", "Regenerable from HTML/audio."),
    ProjectDirSpec("delivery", "Final review and publish artifacts.", "Keep."),
)


STABLE_STAGES: tuple[str, ...] = (
    "plan",
    "build-scenes",
    "design-visuals",
    "render-html-frames",
    "build-frame-contact-sheet",
    "submit-review",
    "require-lark-review-pass",
    "generate-audio",
    "build-subtitles",
    "render-motion-scenes",
    "review-motion",
    "render-publish",
)


AUXILIARY_COMMANDS: tuple[str, ...] = (
    "init",
    "status",
    "validate-env",
    "validate-workflow",
    "validate-manifest",
    "build-srt",
    "build-cover",
    "render",
    "design-samples",
    "generate-template-gallery",
    "render-motion-scenes",
    "review-frames",
    "review-motion",
    "sync-lark-review",
    "export-lark-storyboard",
    "visual-research-loop",
)


DEPRECATED_COMMANDS: tuple[str, ...] = (
    "full",
    "full-local-draft",
    "demo",
    "generate-images",
    "review-visuals",
    "render-final",
)


REQUIRED_WORKING_FILES_BY_STAGE: dict[str, tuple[str, ...]] = {
    "build-scenes": ("working/preproduction_manifest.json",),
    "design-visuals": ("working/scene_manifest.json",),
    "render-html-frames": ("working/frame_render_manifest.json",),
    "build-frame-contact-sheet": ("images/html_frames",),
    "submit-review": ("working/scene_manifest.json", "html_frames/index.json"),
    "generate-audio": ("working/scene_manifest.json",),
    "build-subtitles": ("working/scene_manifest.json",),
    "render-publish": ("working/scene_manifest.json", "subtitles/final.srt"),
}


def ensure_project_dirs(project: Path) -> None:
    for spec in PROJECT_DIRS:
        (project / spec.path).mkdir(parents=True, exist_ok=True)


def write_project_readme(project: Path) -> None:
    readme = project / "README.md"
    if readme.exists():
        return
    lines = [
        "# Video Project Workspace",
        "",
        "This folder follows the fixed vedioauto workflow contract.",
        "",
        "## Directories",
        "",
    ]
    for spec in PROJECT_DIRS:
        lines.append(f"- `{spec.path}`: {spec.role} Policy: {spec.keep_policy}")
    lines.extend(["", "## Stable Publish Flow", ""])
    for idx, stage in enumerate(STABLE_STAGES, start=1):
        lines.append(f"{idx}. `{stage}`")
    lines.extend(["", "Final publish artifacts are written to `delivery/`."])
    readme.write_text("\n".join(lines) + "\n", encoding="utf-8")
