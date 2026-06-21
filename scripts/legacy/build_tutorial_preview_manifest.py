#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path


SIGNATURE = "媛媛姐玩AI"
PUBLIC_ACCOUNT = "媛媛说AI圈"


def main():
    if len(sys.argv) != 2:
        print("Usage: build_tutorial_preview_manifest.py <project_dir>")
        raise SystemExit(1)

    project = Path(sys.argv[1]).resolve()
    storyboard_path = project / "working" / "screenshot_storyboard.json"
    if not storyboard_path.exists():
        raise FileNotFoundError(f"Missing screenshot storyboard: {storyboard_path}")

    storyboard = json.loads(storyboard_path.read_text(encoding="utf-8"))
    scenes = []
    missing_images = []

    for item in storyboard.get("scenes", []):
        sid = int(item["scene_id"])
        image_path = project / "images" / f"screenshot_scene{sid:02d}.png"
        if not image_path.exists():
            missing_images.append(str(image_path))
            continue

        voiceover = item.get("voiceover") or item.get("core_idea") or item.get("title", "")
        scene = {
            "scene_id": sid,
            "title": item.get("title", f"Scene {sid}"),
            "voiceover": voiceover,
            "visual_goal": item.get("core_idea", item.get("title", "")),
            "frame_role": item.get("frame_role", "flow"),
            "core_idea": item.get("core_idea", item.get("title", "")),
            "composition": "真实 Codex App 截图 + 橙色高亮 + 局部放大 + 蓝色解释卡片",
            "labels": item.get("labels", []),
            "subtitle_text": voiceover,
            "estimated_duration_sec": None,
            "must_keep_info": item.get("must_show_text", [])[:3],
            "must_show_text": item.get("must_show_text", []),
            "screenshot_reason": item.get("screenshot_reason"),
            "visual_type": "screenshot",
            "screenshot_asset": item.get("screenshot_asset"),
            "image": os.path.relpath(image_path, project / "working").replace("\\", "/"),
            "audio": None,
            "overlay_texts": [],
        }
        scenes.append(scene)

    if missing_images:
        print("Missing rendered screenshot scenes:", file=sys.stderr)
        for path in missing_images:
            print(f"  {path}", file=sys.stderr)
        raise SystemExit(2)

    manifest = {
        "project_title": "Codex 高阶使用完整指南",
        "article_type": "tutorial",
        "signature": SIGNATURE,
        "public_account": PUBLIC_ACCOUNT,
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": scenes[0]["voiceover"] if scenes else None,
        "ending_cta": "把 Codex 当成 Agent 工作台，而不是聊天框，你的工作流会完全不一样。",
        "ip_reference_image": None,
        "cover": {
            "cover_title": "Codex 高阶使用指南",
            "cover_subtitle": "别再把它当聊天框了",
            "cover_prompt": None,
            "final_cover_image": None,
        },
        "scenes": scenes,
    }

    out = project / "working" / "tutorial_preview_manifest.json"
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(out))


if __name__ == "__main__":
    main()
