#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.domain.visual_config import (
    CREATIVE_PAGE_TYPES,
    MOTION_RECIPES,
    VISUAL_SUBWORLDS,
    VISUAL_WORLDS,
)
from video_pipeline.domain.design_dna import ensure_design_dna
from video_pipeline.domain.storyboard import (
    compact_text,
    extract_keywords,
    find_story_source,
    normalize_scenes,
    project_title,
    read_json,
    write_json,
)
from video_pipeline.domain.visual_matching import (
    build_template_system,
    choose_visual_subworld,
    choose_visual_world,
)


def density_for_scenes(scenes: list[dict]) -> str:
    avg = sum(len(str(s.get("screen_text", ""))) + len(s.get("must_show_text", [])) * 8 for s in scenes) / max(len(scenes), 1)
    if avg > 70:
        return "high"
    if avg > 38:
        return "medium"
    return "low"


def screenshot_policy(scenes: list[dict]) -> dict:
    screenshot_scenes = [s for s in scenes if s.get("visual_type") == "screenshot" or s.get("screenshot_asset")]
    return {
        "requires_real_screenshots": bool(screenshot_scenes),
        "screenshot_scene_count": len(screenshot_scenes),
        "rules": [
            "Exact UI/menu text must come from real screenshots or HTML overlay, never AI-generated fake UI.",
            "Subtitle-safe bottom 390px must stay clear of screenshot core content and video-channel UI.",
            "Missing screenshot assets block screenshot-scene rendering and are reported in visual_review.json.",
        ],
    }


def build_strategy(project: Path) -> dict:
    dna = ensure_design_dna(project)
    source = find_story_source(project)
    data = read_json(source)
    scenes = normalize_scenes(data)
    title = project_title(data, source)
    world_name = dna.get("visual_world") or choose_visual_world(title, scenes)
    preset = VISUAL_WORLDS[world_name]
    subworld_name = dna.get("visual_subworld") or choose_visual_subworld(title, scenes, world_name)
    subworld = VISUAL_SUBWORLDS.get(subworld_name, {})
    all_text = " ".join(
        [title]
        + [str(s.get("scene_title", "")) for s in scenes]
        + [str(s.get("screen_text", "")) for s in scenes]
        + [str(s.get("voiceover", "")) for s in scenes[:8]]
    )
    keywords = extract_keywords(all_text)
    concept_ratio = sum(1 for s in scenes if s.get("visual_type") != "screenshot") / max(len(scenes), 1)
    template_mix = list(subworld.get("template_mix") or preset["template_mix"])
    if concept_ratio > 0.6 and "Map" not in template_mix:
        template_mix.append("Map")
    if any("vs" in str(s.get("scene_title", "")).lower() or "对比" in str(s.get("layout", "")) for s in scenes):
        if "Split" not in template_mix:
            template_mix.append("Split")
    return {
        "version": "v1",
        "project_dir": str(project),
        "source_manifest": str(source),
        "design_dna": str(project / "working" / "design_dna.json"),
        "project_title": title,
        "content_understanding": {
            "video_type": "tutorial" if any("教程" in str(s.get("chapter", "")) or "指南" in title for s in scenes) else "explainer",
            "target_audience": "advanced creators / builders / knowledge workers",
            "content_density": density_for_scenes(scenes),
            "key_entities": keywords[:16],
            "scene_count": len(scenes),
            "screenshot_scenes": [s["scene_id"] for s in scenes if s.get("visual_type") == "screenshot" or s.get("screenshot_asset")],
        },
        "visual_seed": {
            "visual_world": world_name,
            "visual_subworld": subworld_name,
            "tone": subworld.get("tone") or preset["tone"],
            "palette": dna.get("palette") or preset["palette"],
            "typography_style": dna.get("typography", {}).get("headline") or preset["typography_style"],
            "motion_language": dna.get("motion_language", {}).get("principle") or preset["motion_language"],
            "motion_profile": preset.get("motion_profile", "subtle"),
            "motion_budget": preset.get("motion_budget", "light"),
            "symbols": preset["symbols"],
            "layout_language": dna.get("subworld", {}).get("layout_language") or subworld.get("layout_language", []),
            "template_mix": template_mix,
            "avoid": list(dict.fromkeys((preset.get("avoid") or []) + (subworld.get("avoid") or []))),
            "motion_avoid": preset.get("motion_avoid", []),
            "creative_direction": "Avocado Cream editorial/manual pages with varied content-specific layouts.",
            "design_dna_version": dna.get("version"),
            "template_policy": dna.get("template_policy", {}),
            "mobile_quality": dna.get("mobile_quality", {}),
        },
        "creative_director": {
            "page_type_library": list(CREATIVE_PAGE_TYPES.keys()),
            "motion_recipe_library": list(MOTION_RECIPES.keys()),
            "design_principles": [
                "Match the page shape to the content type before rendering.",
                "Keep avocado green and warm cream as fixed DNA; vary layout, scale, rhythm, and illustration details.",
                "Use one dominant visual idea per frame and remove decorative metadata that does not help the viewer.",
                "Prioritize phone readability: large body text, strong contrast, no important text near subtitle controls.",
                "Generate sample frames before batch rendering when starting a new video direction.",
            ],
            "forbidden_visuals": [
                "dark blue tech dashboard",
                "purple AI gradient",
                "terminal-only control room",
                "tiny PPT labels",
                "generic card pile without hierarchy",
            ],
        },
        "screenshot_policy": screenshot_policy(scenes),
        "anti_generic_rules": [
            "Every frame must have one dominant information shape: rail, gate, radar, stack, map, or inspection desk.",
            "Avoid generic gradient blobs, random icon scatter, and identical card piles.",
            "Use exact text from storyboard and constrain every text block to a readable size.",
            "At least 30% of rendered scenes should be screenshot-worthy, with a complete idea visible without audio.",
            "Consecutive scenes should vary template family or variant unless the chapter is intentionally repeating a sequence.",
            "Motion should stay readable on a phone; do not hide titles or important labels during the first frame.",
        ],
        "sample_frame_policy": {
            "sample_count": min(5, len(scenes)),
            "recommended_scene_ids": [s["scene_id"] for s in scenes[:2]]
            + [s["scene_id"] for s in scenes if s.get("visual_type") == "screenshot"][:2]
            + [s["scene_id"] for s in scenes[-1:]],
            "lock_visual_seed_after_user_confirmation": True,
        },
        "notes": compact_text("Generated by content-aware visual strategy stage. Template matching happens after this file."),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    args = parser.parse_args()
    project = Path(args.project_dir).resolve()
    working = project / "working"
    strategy = build_strategy(project)
    write_json(working / "visual_strategy.json", strategy)
    write_json(working / "visual_template_system.json", build_template_system())
    print(working / "visual_strategy.json")
    print(working / "visual_template_system.json")


if __name__ == "__main__":
    main()
