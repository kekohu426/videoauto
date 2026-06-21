#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from video_pipeline.domain.visual_config import (
    CREATIVE_PAGE_TYPES,
    MOTION_RECIPES,
    VISUAL_SUBWORLDS,
    VISUAL_WORLDS,
)
from video_pipeline.domain.visual_matching import choose_visual_subworld


DESIGN_DNA_VERSION = "v1"
STABLE_DNA_NAME = "Jiaojiejie Avocado Manual"
STABLE_VISUAL_WORLD = "Avocado Cream Field Manual"


def design_dna_path(project: Path) -> Path:
    return project / "working" / "design_dna.json"


def design_dna_approval_path(project: Path) -> Path:
    return project / "working" / "design_dna_approval.json"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def project_scenes(project: Path) -> tuple[str, list[dict[str, Any]]]:
    manifest_path = project / "working" / "scene_manifest.json"
    if not manifest_path.exists():
        return project.name.replace("_", " "), []
    data = read_json(manifest_path)
    scenes = data.get("scenes") or []
    title = str(data.get("project_title") or project.name.replace("_", " "))
    normalized = []
    for scene in scenes:
        normalized.append(
            {
                "scene_id": scene.get("scene_id"),
                "scene_title": scene.get("scene_title") or scene.get("title") or "",
                "screen_text": scene.get("screen_text") or scene.get("core_idea") or "",
                "voiceover": scene.get("voiceover") or "",
                "must_show_text": scene.get("must_show_text") or scene.get("labels") or [],
                "visual_type": scene.get("visual_type"),
                "screenshot_asset": scene.get("screenshot_asset"),
            }
        )
    return title, normalized


def infer_content_density(scenes: list[dict[str, Any]]) -> str:
    if not scenes:
        return "medium"
    total = 0
    for scene in scenes:
        total += len(str(scene.get("screen_text") or ""))
        total += sum(len(str(item)) for item in scene.get("must_show_text") or [])
    avg = total / max(len(scenes), 1)
    if avg >= 95:
        return "high"
    if avg >= 45:
        return "medium"
    return "low"


def build_design_dna(project: Path) -> dict[str, Any]:
    title, scenes = project_scenes(project)
    world = VISUAL_WORLDS[STABLE_VISUAL_WORLD]
    subworld_name = choose_visual_subworld(title, scenes, STABLE_VISUAL_WORLD)
    subworld = VISUAL_SUBWORLDS.get(subworld_name, VISUAL_SUBWORLDS["Avocado Tech Manual"])
    palette = world["palette"]
    return {
        "version": DESIGN_DNA_VERSION,
        "name": STABLE_DNA_NAME,
        "project_title": title,
        "visual_world": STABLE_VISUAL_WORLD,
        "visual_subworld": subworld_name,
        "brand_identity": {
            "account_name": "娇姐姐玩AI",
            "tone": subworld.get("tone") or world["tone"],
            "audience_feeling": "高级内容手册感，温和、实用、有判断力，不做紫蓝科技炫技。",
        },
        "content_understanding": {
            "content_density": infer_content_density(scenes),
            "scene_count": len(scenes),
            "requires_real_screenshots": any(
                scene.get("visual_type") == "screenshot" or scene.get("screenshot_asset")
                for scene in scenes
            ),
        },
        "palette": {
            "background": palette["bg"],
            "paper": "#fffdf3",
            "paper_alt": palette["panel2"],
            "ink": "#162116",
            "muted": palette["muted"],
            "avocado": palette["accent"],
            "cream_green": palette["accent2"],
            "warm_orange": "#c6863e",
            "warning": palette["danger"],
        },
        "typography": {
            "headline": "large Chinese editorial headline",
            "body": "phone-first Chinese sans",
            "number": "large readable number",
            "min_body_size_px": 28,
            "avoid": ["tiny captions", "dense paragraph blocks", "negative letter spacing"],
        },
        "layout_grammar": {
            "safe_area_top_px": 220,
            "safe_area_bottom_px": 390,
            "core_left_px": 72,
            "core_right_px": 72,
            "main_content_min_y": 240,
            "main_content_max_y": 1420,
            "rules": [
                "一屏只承担一个观看任务。",
                "口播里的关键数字、URL、产品名、方法论名必须由 HTML 呈现。",
                "核心信息不放在底部字幕安全区。",
                "标题、证据、结论必须有清晰层级。",
            ],
        },
        "reference_sample_floor": {
            "source": "2026-06-18 AI视频工作流最低可用样片",
            "positioning": "minimum usable level, not a final ceiling",
            "visual_principles": [
                "每页先给一个强标题，观众一眼知道这一页在讲什么。",
                "标题下方保留一句短解释，承接口播，不写长段落。",
                "主体只放一个主视觉模块：方法面板、对比面板、流程面板或矩阵面板。",
                "底部字幕条固定留白，画面正文不压到字幕区。",
                "同一条视频保持牛油果绿、奶油纸底、黑色粗描边和柔和投影。",
                "不要把页面拆成很多平均小卡片；先有主次，再有细节。",
            ],
            "page_anatomy": {
                "brand": "top-left avatar + account name",
                "progress": "top-right page count",
                "headline": "large left-aligned Chinese headline",
                "micro_note": "one short explanatory line under headline",
                "main_module": "one screenshot-worthy information module",
                "subtitle_band": "bottom green subtitle/caption band",
            },
            "minimum_page_requirements": {
                "must_have_headline": True,
                "must_have_micro_note": True,
                "must_have_main_module": True,
                "max_primary_modules": 1,
                "min_visible_evidence_items": 3,
                "preferred_scene_count_range": [12, 20],
            },
            "motion_floor": [
                "headline appears first",
                "main module enters second",
                "rows/chips reveal one by one",
                "bottom caption stays readable",
                "last 30%-40% remains stable for comprehension",
            ],
        },
        "subworld": {
            "name": subworld_name,
            "layout_language": subworld.get("layout_language", []),
            "template_mix": subworld.get("template_mix", world.get("template_mix", [])),
            "avoid": list(dict.fromkeys((world.get("avoid") or []) + (subworld.get("avoid") or []))),
        },
        "template_policy": {
            "required_min_template_families": 4,
            "required_min_creative_page_types": 3,
            "max_same_family_run": 2,
            "max_same_variant_run": 2,
            "variants": {
                "A": "信息最清楚",
                "B": "视觉冲击最强",
                "C": "最适合截图收藏",
            },
            "page_type_library": list(CREATIVE_PAGE_TYPES.keys()),
        },
        "motion_language": {
            "principle": "动效服务理解，不做循环炫技。",
            "timeline": [
                "标题先出现。",
                "重点逐条出现。",
                "结论高亮。",
                "最后 30%-40% 稳定 hold。",
            ],
            "recipes": MOTION_RECIPES,
            "avoid": world.get("motion_avoid", []),
        },
        "mobile_quality": {
            "priority": "phone-first",
            "rules": [
                "正文要足够大。",
                "小字要少。",
                "对比度要高。",
                "字幕不要抢正文。",
                "封面和前 3 秒要一眼看懂。",
            ],
        },
        "forbidden": [
            "purple AI gradient",
            "dark blue tech dashboard",
            "blue cyber UI",
            "random icon scatter",
            "generic card pile without hierarchy",
            "text inside subtitle safe area",
        ],
    }


def load_design_dna(project: Path) -> dict[str, Any]:
    path = design_dna_path(project)
    if path.exists():
        return read_json(path)
    return build_design_dna(project)


def ensure_design_dna(project: Path) -> dict[str, Any]:
    dna = build_design_dna(project)
    write_json(design_dna_path(project), dna)
    return dna
