#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from video_pipeline.domain.workflow_contract import (
    DEFAULT_AUDIO_SPEED,
    DEPRECATED_COMMANDS,
    PROJECT_DIRS,
    STABLE_STAGES,
    STABLE_VISUAL_WORLD,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
MOJIBAKE_MARKERS = (
    "\ufffd",
    "\u6fde\u56e7",
    "\u6fef\u6d98",
    "\u9366\u6d98",
    "\u9438\u751f",
    "\u59af\u00a7\u6f98",
    "\u9225\uff1f",
    "\u9242\uff1f",
    "\u9241\uff1f",
    "\u9983",
)
OLD_STYLE_MARKERS = ("Agent Control Room", "dark tech", "blue cyber", "blue tech dashboard", "generic AI gradient")
INTERNAL_NOTE_MARKERS = (
    "Quote Editorial",
    "Data Poster",
    "Method Notebook",
    "Relationship Map",
    "Before / After",
    "用 data",
    "用 method",
    "用 quote",
    "模板",
)
LEGACY_SCRIPT_NAMES = (
    "build_avocado_bill_video",
    "build_sovereign_child_video",
    "build_sovereign_child_journal_video",
    "create_zztj_project_assets",
    "rebuild_ai_video_workflow_storyboard",
    "render_ai_workflow_cover",
    "run_loop_experiments",
)
COMPATIBILITY_MODULES = ("visual_system_lib",)
CLI_ONLY_SCRIPT_MODULES = ("render_html_frames",)
MOJIBAKE_COMPAT_ALLOWLIST = (
    "LEGACY_FIELD_ALIASES",
    "LEGACY_STATUS_ALIASES",
    "MOJIBAKE_MARKERS",
)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def iter_python_files(paths: tuple[Path, ...]) -> list[Path]:
    files: list[Path] = []
    for root in paths:
        if root.exists():
            files.extend(
                p
                for p in root.rglob("*.py")
                if "__pycache__" not in p.parts
                and "legacy" not in p.parts
                and "research" not in p.parts
                and "maintenance" not in p.parts
            )
    return files


def searchable_source_text(text: str) -> str:
    return "\n".join(
        line
        for line in text.splitlines()
        if not any(token in line for token in MOJIBAKE_COMPAT_ALLOWLIST)
    )


def old_style_marker_allowed_context(text: str, marker: str) -> bool:
    pos = text.lower().find(marker.lower())
    if pos < 0:
        return True
    context = text[max(0, pos - 500): pos + 220].lower()
    return (
        "avoid" in context
        or "forbidden" in context
        or "forbidden_default_styles" in context
        or "old_style_markers" in context
    )


def scan_source_contract() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    files = iter_python_files((REPO_ROOT / "scripts", REPO_ROOT / "video_pipeline", REPO_ROOT / "tests"))
    for path in files:
        rel = path.relative_to(REPO_ROOT)
        rel_posix = rel.as_posix()
        text = path.read_text(encoding="utf-8", errors="ignore")
        if rel_posix.startswith("scripts/_tmp"):
            errors.append(f"{rel}: temporary rewrite script must not live in active scripts root")
        for name in LEGACY_SCRIPT_NAMES:
            if re.search(rf"\b(import|from)\s+{re.escape(name)}\b", text):
                errors.append(f"{rel}: imports legacy script {name}")
        if rel_posix.startswith(("scripts/", "video_pipeline/")) and rel_posix != "scripts/visual_system_lib.py":
            for name in COMPATIBILITY_MODULES:
                if re.search(rf"\b(import|from)\s+{re.escape(name)}\b", text):
                    errors.append(f"{rel}: imports compatibility module {name}; use video_pipeline domain modules instead")
        if rel_posix.startswith("scripts/") and rel_posix != "scripts/render_html_frames.py":
            for name in CLI_ONLY_SCRIPT_MODULES:
                if re.search(rf"\bfrom\s+{re.escape(name)}\s+import\b", text):
                    errors.append(f"{rel}: imports CLI-only script {name}; use video_pipeline renderer modules instead")
        source_for_mojibake = searchable_source_text(text)
        for marker in MOJIBAKE_MARKERS:
            if marker in source_for_mojibake:
                errors.append(f"{rel}: contains mojibake marker {marker!r}")
                break
        if rel_posix == "scripts/render_html_frames.py" or rel_posix.startswith("video_pipeline/renderers/html/"):
            for marker in OLD_STYLE_MARKERS:
                if marker.lower() in text.lower() and not old_style_marker_allowed_context(text, marker):
                    warnings.append(f"{rel}: old visual style marker present: {marker}")
    return errors, warnings


def check_project(project: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for spec in PROJECT_DIRS:
        path = project / spec.path
        if not path.exists():
            warnings.append(f"missing project directory: {spec.path} ({spec.role})")

    scene_manifest = project / "working" / "scene_manifest.json"
    frame_manifest = project / "working" / "frame_render_manifest.json"
    visual_strategy = project / "working" / "visual_strategy.json"
    design_dna = project / "working" / "design_dna.json"
    lark_config = project / "working" / "lark_storyboard_table.json"
    review_feedback = project / "working" / "review_feedback.json"

    if scene_manifest.exists():
        data = load_json(scene_manifest)
        scenes = data.get("scenes", [])
        if not scenes:
            errors.append("scene_manifest.json has no scenes")
        kinds = [str(scene.get("scene_kind", "")).lower() for scene in scenes]
        titles = [str(scene.get("title") or scene.get("scene_title") or "").lower() for scene in scenes]
        if scenes and not (kinds[0] == "intro" or "intro" in titles[0] or "片头" in titles[0]):
            errors.append("scene_manifest.json first scene is not an intro scene")
        if scenes and not (kinds[-1] == "outro" or "outro" in titles[-1] or "片尾" in titles[-1]):
            errors.append("scene_manifest.json last scene is not an outro scene")
        for scene in scenes:
            sid = scene.get("scene_id", "?")
            if not scene.get("voiceover"):
                errors.append(f"scene {sid}: missing voiceover")
            audio = str(scene.get("audio") or "")
            if audio and "audio_fast" not in audio.replace("\\", "/"):
                errors.append(f"scene {sid}: audio path does not point to default 1.5x audio_fast output")

    if frame_manifest.exists():
        data = load_json(frame_manifest)
        dna_data = load_json(design_dna) if design_dna.exists() else {}
        template_policy = dna_data.get("template_policy") or {}
        visual_world = (
            data.get("visual_seed", {}).get("visual_world")
            or data.get("visual_world")
            or STABLE_VISUAL_WORLD
        )
        if visual_world != STABLE_VISUAL_WORLD:
            errors.append(f"unexpected visual_world={visual_world!r}; expected {STABLE_VISUAL_WORLD!r}")
        frames = data.get("frames") or data.get("scenes") or []
        if len(frames) >= 4:
            template_families = [
                str(frame.get("template_family") or "").strip()
                for frame in frames
                if str(frame.get("template_family") or "").strip()
            ]
            creative_types = [
                str(frame.get("creative_page_type") or "").strip()
                for frame in frames
                if str(frame.get("creative_page_type") or "").strip()
            ]
            required_min_families = int(template_policy.get("required_min_template_families") or 2)
            required_min_creative = int(template_policy.get("required_min_creative_page_types") or 2)
            if len(set(template_families)) <= 1:
                errors.append(
                    "frame_render_manifest uses one template family for all frames; rerun design-visuals or fix template matching"
                )
            elif len(set(template_families)) < required_min_families:
                warnings.append(
                    f"frame_render_manifest uses only {len(set(template_families))} template families; target is {required_min_families}"
                )
            if creative_types and len(set(creative_types)) <= 1:
                errors.append(
                    "frame_render_manifest uses one creative page type for all frames; rerun design-visuals or fix template matching"
                )
            elif creative_types and len(set(creative_types)) < required_min_creative:
                warnings.append(
                    f"frame_render_manifest uses only {len(set(creative_types))} creative page types; target is {required_min_creative}"
                )
        for frame in frames:
            sid = frame.get("scene_id", "?")
            text = " ".join(
                str(frame.get(key, ""))
                for key in ("screen_text", "scene_title", "visual_task", "layout", "callout", "display_note")
            )
            lower = text.lower()
            if any(marker.lower() in lower for marker in OLD_STYLE_MARKERS):
                errors.append(f"scene {sid}: old dark/blue tech style text still present")
            if any(marker in text for marker in MOJIBAKE_MARKERS):
                errors.append(f"scene {sid}: mojibake text still present")
            if any(marker.lower() in lower for marker in INTERNAL_NOTE_MARKERS):
                errors.append(f"scene {sid}: internal template/design note leaked into frame text")
            visible_texts = [
                str(frame.get("screen_text") or "").strip(),
                str(frame.get("scene_title") or "").strip(),
                *[str(x).strip() for x in frame.get("must_show_text", [])],
            ]
            repeated = [item for item in visible_texts if item and visible_texts.count(item) > 1]
            if repeated:
                warnings.append(f"scene {sid}: repeated visible text: {repeated[0]}")

    if visual_strategy.exists():
        data = load_json(visual_strategy)
        visual_world = (
            data.get("visual_seed", {}).get("visual_world")
            or data.get("visual_world")
        )
        if visual_world != STABLE_VISUAL_WORLD:
            errors.append(f"visual_strategy visual_world={visual_world!r}; expected {STABLE_VISUAL_WORLD!r}")

    if frame_manifest.exists() and not design_dna.exists():
        errors.append("design_dna.json missing; run extract-design-dna or design-visuals before rendering")
    if design_dna.exists():
        data = load_json(design_dna)
        if data.get("visual_world") != STABLE_VISUAL_WORLD:
            errors.append(f"design_dna visual_world={data.get('visual_world')!r}; expected {STABLE_VISUAL_WORLD!r}")

    if scene_manifest.exists() and not lark_config.exists():
        warnings.append("lark_storyboard_table.json missing; final publish should be blocked until review is configured")
    if lark_config.exists() and not review_feedback.exists():
        warnings.append("Lark config exists but review_feedback.json has not been synced yet")

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) > 1:
        print("Usage: validate_workflow_contract.py [project_dir]")
        return 1

    errors, warnings = scan_source_contract()

    if argv:
        project = Path(argv[0]).resolve()
        if not project.exists():
            errors.append(f"project does not exist: {project}")
        else:
            project_errors, project_warnings = check_project(project)
            errors.extend(project_errors)
            warnings.extend(project_warnings)

    print("Stable stages:")
    for idx, stage in enumerate(STABLE_STAGES, start=1):
        print(f"  {idx}. {stage}")
    print(f"Default visual world: {STABLE_VISUAL_WORLD}")
    print(f"Default audio speed: {DEFAULT_AUDIO_SPEED}x")
    print("Deprecated commands:")
    for command in DEPRECATED_COMMANDS:
        print(f"  - {command}")

    if warnings:
        print("\nWarnings:")
        for item in warnings:
            print(f"  - {item}")

    if errors:
        print("\nErrors:")
        for item in errors:
            print(f"  - {item}")
        return 2

    print("\nWorkflow contract: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
