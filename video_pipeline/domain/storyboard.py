#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def compact_text(value: Any, limit: int = 120) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "..."


def as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(x).strip() for x in value if str(x).strip()]
    text = str(value).strip()
    return [text] if text else []


def source_candidates(project: Path) -> list[Path]:
    working = project / "working"
    return [
        working / "scene_manifest.json",
        working / "preproduction_manifest.json",
        working / "long_video_storyboard_v1.json",
        working / "visual_storyboard.json",
    ]


def find_story_source(project: Path) -> Path:
    for path in source_candidates(project):
        if path.exists():
            return path
    raise FileNotFoundError(f"No storyboard/preproduction manifest found under {project / 'working'}")


def normalize_scenes(data: dict[str, Any]) -> list[dict[str, Any]]:
    if "storyboard" in data:
        raw = data.get("storyboard") or []
    else:
        raw = data.get("scenes") or []
    scenes = []
    for idx, item in enumerate(raw, start=1):
        scene = dict(item)
        scene["scene_id"] = int(scene.get("scene_id") or idx)
        scene["scene_title"] = (
            scene.get("scene_title")
            or scene.get("title")
            or scene.get("section_title")
            or f"Scene {idx:02d}"
        )
        scene["screen_text"] = (
            scene.get("screen_text")
            or scene.get("core_idea")
            or scene.get("visual_goal")
            or scene["scene_title"]
        )
        scene["voiceover"] = scene.get("voiceover") or scene.get("voiceover_summary") or scene.get("subtitle_text") or ""
        scene["visual_task"] = scene.get("visual_task") or scene.get("visual_goal") or scene.get("layout") or scene["screen_text"]
        scene["must_show_text"] = as_list(scene.get("must_show_text") or scene.get("labels") or scene.get("must_keep_info"))
        scene["must_show_entities"] = scene.get("must_show_entities") or []
        scene["screenshot_reason"] = scene.get("screenshot_reason") or ""
        scene["visual_type"] = scene.get("visual_type") or ("screenshot" if scene.get("screenshot_asset") else "concept")
        scenes.append(scene)
    return scenes


def project_title(data: dict[str, Any], source: Path) -> str:
    if data.get("project_title"):
        return str(data["project_title"])
    if data.get("topic_card", {}).get("topic"):
        return str(data["topic_card"]["topic"])
    return source.parent.parent.name.replace("_", " ")


def extract_keywords(text: str) -> list[str]:
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9._+-]{2,}|[\u4e00-\u9fff]{2,8}", text)
    out = []
    for token in tokens:
        if token not in out:
            out.append(token)
    return out[:24]
