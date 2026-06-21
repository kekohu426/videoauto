#!/usr/bin/env python3
import json
import sys
from pathlib import Path


FRAME_TYPES = {
    1: ("hook", "Hook"),
    2: ("flow", "Flow Slice"),
    3: ("mechanism", "Core Mechanism"),
    4: ("old_way", "Before vs After"),
    10: ("flow", "Flow Slice"),
    11: ("mechanism", "Core Mechanism"),
    12: ("old_way", "Before vs After"),
    13: ("mechanism", "Core Mechanism"),
    14: ("result", "Result / Outcome"),
    15: ("flow", "Flow Slice"),
    21: ("mechanism", "Layer Stack"),
    22: ("flow", "Flow Slice"),
    23: ("flow", "Flow Slice"),
    24: ("mechanism", "Layer Stack"),
    25: ("flow", "Flow Slice"),
    26: ("result", "Result / Outcome"),
    27: ("result", "Result / Outcome"),
    28: ("result", "Result / Outcome"),
}


ELEMENT_HINTS = {
    1: "a small cramped chat box on the left, a clean agent workbench on the right, one orange transformation arrow, a calm female AI-content creator observing",
    13: "three large physical cards forming a clear loop, Plan as blueprint, Execute as tool hand, Verify as check lens, orange loop arrow",
    25: "a vertical stack of 4 large milestone blocks, each block contains 2-3 tiny step ticks, one orange path through the stack, no dense list",
}


def prompt_for(scene: dict) -> str:
    sid = int(scene["scene_id"])
    role, frame_type = FRAME_TYPES.get(sid, ("flow", "Flow Slice"))
    labels = " / ".join(scene.get("must_show_text", [])[:4])
    elements = ELEMENT_HINTS.get(
        sid,
        "one central technical metaphor, sparse orange arrows, blue secondary note, optional small female AI-content creator as guide",
    )
    return f"""Generate one standalone 9:16 vertical mobile-first illustration frame for a Chinese tech explainer short video.

Intent:
This image is one frame in a mobile video sequence adapted from a technical tutorial. It must be readable on a phone in 1 second and focus on one core idea only.

Style:
Clean minimalist hand-drawn tech explainer illustration, white or near-white background, sparse black line art, lots of negative space, restrained orange/red/blue accents, slightly absurd but rational metaphor, not cute, not a PPT slide, not a UI screenshot collage, not a formal architecture diagram.

Mobile composition constraints:
9:16 vertical composition. Put the key subject and key relationship inside the center 60% of the frame. Keep the top 12%-15% and bottom 15%-20% visually simple for UI and subtitles. No tiny details. No dense text blocks. At most 0-6 very short labels.

Frame role:
{role}

Core idea:
{scene.get("screen_text", "")}

Frame type:
{frame_type}

Composition:
{scene.get("layout", "")}

Suggested elements:
{elements}

Optional short labels to render exactly if useful:
{labels}

Color logic:
Black or dark gray for main line art and main objects. Orange for the primary path or action. Red only for conflict, breakage, warning, or key outcome. Blue only for system state, feedback, or secondary note.

Hard constraints:
One frame, one idea. Mobile readable. Do not make it horizontally composed. Do not place the key object near the very top or very bottom. Do not turn it into a slide page, courseware, dashboard, poster, or dense infographic. Do not draw real Codex UI. Avoid long paragraphs and tiny Chinese text. If exact Chinese text is hard, leave clean whitespace for post-production overlays.
"""


def main():
    if len(sys.argv) < 5:
        print("Usage: build_skill_frame_manifest.py <storyboard.json> <output_manifest.json> <project_dir> <scene_id> [<scene_id> ...]")
        raise SystemExit(1)
    storyboard_path = Path(sys.argv[1]).resolve()
    output_path = Path(sys.argv[2]).resolve()
    project_dir = Path(sys.argv[3]).resolve()
    wanted = {int(x) for x in sys.argv[4:]}
    storyboard = json.loads(storyboard_path.read_text(encoding="utf-8"))
    scenes = []
    for item in storyboard.get("scenes", []):
        sid = int(item["scene_id"])
        if sid not in wanted:
            continue
        role, frame_type = FRAME_TYPES.get(sid, ("flow", "Flow Slice"))
        voiceover = item.get("voiceover_summary") or item.get("screen_text") or item.get("scene_title")
        scenes.append(
            {
                "scene_id": sid,
                "title": item.get("scene_title", f"Scene {sid}"),
                "voiceover": voiceover,
                "visual_goal": item.get("screen_text", ""),
                "frame_role": role,
                "frame_type": frame_type,
                "core_idea": item.get("screen_text", ""),
                "composition": item.get("layout", ""),
                "labels": item.get("must_show_text", [])[:4],
                "subtitle_text": voiceover,
                "estimated_duration_sec": None,
                "must_keep_info": item.get("must_show_text", [])[:3],
                "must_show_text": item.get("must_show_text", []),
                "screenshot_reason": item.get("screenshot_reason"),
                "visual_task": item.get("callout"),
                "layout": item.get("layout"),
                "overlay_texts": item.get("must_show_text", [])[:3],
                "image_prompt": prompt_for(item),
                "image": None,
                "audio": None,
            }
        )
    if not scenes:
        raise RuntimeError("No matching concept scenes found")
    manifest = {
        "project_title": "Codex 高阶使用完整指南",
        "article_type": "tutorial",
        "signature": "媛媛姐玩AI",
        "public_account": "媛媛说AI圈",
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": scenes[0]["voiceover"],
        "ending_cta": None,
        "ip_reference_image": None,
        "cover": {"cover_title": "Codex 高阶使用指南"},
        "scenes": scenes,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(output_path))


if __name__ == "__main__":
    main()
