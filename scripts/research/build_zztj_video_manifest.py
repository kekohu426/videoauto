#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path


SIGNATURE = "娇姐玩AI视频号出品"
PUBLIC_ACCOUNT = "娇姐话AI圈"


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: build_zztj_video_manifest.py <project_dir>")
        raise SystemExit(1)
    project = Path(sys.argv[1]).resolve()
    frame_manifest = json.loads((project / "working/frame_render_manifest.json").read_text(encoding="utf-8"))
    scenes = []
    for frame in frame_manifest["frames"]:
        sid = int(frame["scene_id"])
        image = project / "images/html_frames" / f"scene{sid:02d}.png"
        motion = project / "video/motion_scenes" / f"scene{sid:02d}_motion.mp4"
        if not image.exists():
            raise FileNotFoundError(image)
        voiceover = frame.get("voiceover", "")
        scenes.append(
            {
                "scene_id": sid,
                "title": frame.get("scene_title", f"Scene {sid:02d}"),
                "voiceover": voiceover,
                "visual_goal": frame.get("visual_task", ""),
                "frame_role": frame.get("scene_intent", frame.get("template_family", "")),
                "core_idea": frame.get("screen_text", ""),
                "composition": f"{frame.get('template_family')} / {frame.get('template_variant')}",
                "labels": frame.get("must_show_text", [])[:6],
                "subtitle_text": voiceover,
                "estimated_duration_sec": None,
                "must_keep_info": frame.get("must_show_text", [])[:4],
                "must_show_text": frame.get("must_show_text", []),
                "screenshot_reason": "关键画面适合截图收藏",
                "visual_task": frame.get("visual_task", ""),
                "layout": frame.get("render_strategy", ""),
                "image": os.path.relpath(image, project / "working").replace("\\", "/"),
                "motion_video": os.path.relpath(motion, project / "working").replace("\\", "/") if motion.exists() else None,
                "audio": None,
                "overlay_texts": [],
            }
        )
    manifest = {
        "project_title": frame_manifest["project_title"],
        "article_type": "open_source_project_explainer",
        "signature": SIGNATURE,
        "public_account": PUBLIC_ACCOUNT,
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": scenes[0]["voiceover"] if scenes else "",
        "ending_cta": scenes[-1]["voiceover"] if scenes else "",
        "cover": {
            "cover_title": "294卷《资治通鉴》",
            "cover_subtitle": "被 AI 拆成 720 个点和 1812 条线",
            "final_cover_image": None,
        },
        "source_visual_manifest": str(project / "working/frame_render_manifest.json"),
        "scenes": scenes,
    }
    out = project / "working/html_frame_video_manifest.json"
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(out)
    print(f"scenes={len(scenes)}")
    print(f"voiceover_chars={sum(len(s['voiceover']) for s in scenes)}")


if __name__ == "__main__":
    main()
