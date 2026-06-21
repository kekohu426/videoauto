#!/usr/bin/env python3
import json
import os
import re
import sys
from pathlib import Path


SIGNATURE = "娇姐姐玩AI视频号出品"
PUBLIC_ACCOUNT = "娇姐话AI圈"
INTRO_LINE = "今天娇姐带你把 Codex 从聊天框，用成真正的 Agent 工作台。"
OUTRO_LINE = "更多 AI 干货，关注公众号：娇姐话 AI 圈。"


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def compact(value: str, limit: int = 36) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def chapter_key(value: str) -> str | None:
    match = re.search(r"(\d{2})", str(value or ""))
    return match.group(1) if match else None


def parse_voiceover_script(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"(?m)^##\s+(\d{2})[\.．、\s]", text))
    chapters: dict[str, str] = {}
    for i, match in enumerate(matches):
        key = match.group(1)
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        voice = extract_voiceover_block(block)
        if voice:
            chapters[key] = voice
    return chapters


def extract_voiceover_block(block: str) -> str:
    marker = re.search(r"(?m)^###\s+口播\s*$", block)
    if not marker:
        return ""
    start = marker.end()
    next_heading = re.search(r"(?m)^###\s+", block[start:])
    end = start + next_heading.start() if next_heading else len(block)
    raw = block[start:end]
    lines = []
    in_fence = False
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if not stripped:
            lines.append("")
            continue
        if stripped.startswith(("#", "-", "|")):
            continue
        lines.append(stripped)
    return "\n".join(lines).strip()


def split_units(text: str) -> list[str]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    units: list[str] = []
    for paragraph in paragraphs:
        if len(paragraph) <= 120:
            units.append(paragraph)
            continue
        parts = re.split(r"(?<=[。！？!?])\s*", paragraph)
        buffer = ""
        for part in parts:
            part = part.strip()
            if not part:
                continue
            if len(buffer) + len(part) <= 140:
                buffer = (buffer + part).strip()
            else:
                if buffer:
                    units.append(buffer)
                buffer = part
        if buffer:
            units.append(buffer)
    return units or ([text.strip()] if text.strip() else [])


def distribute_text(text: str, count: int) -> list[str]:
    units = split_units(text)
    if count <= 1:
        return ["\n".join(units).strip()]
    buckets = ["" for _ in range(count)]
    lengths = [0 for _ in range(count)]
    target = max(1, sum(len(u) for u in units) / count)
    bucket_idx = 0
    for unit in units:
        if bucket_idx < count - 1 and lengths[bucket_idx] >= target * 0.82:
            bucket_idx += 1
        buckets[bucket_idx] = (buckets[bucket_idx] + "\n" + unit).strip()
        lengths[bucket_idx] += len(unit)
    return buckets


def build_manifest(project: Path) -> dict:
    frame_manifest = read_json(project / "working" / "frame_render_manifest.json")
    voiceovers = parse_voiceover_script(project / "docs" / "voiceover_script_v1.md")
    frames = frame_manifest.get("frames", [])
    frames_by_chapter: dict[str, list[dict]] = {}
    for frame in frames:
        key = chapter_key(frame.get("chapter")) or "misc"
        frames_by_chapter.setdefault(key, []).append(frame)

    allocated_voice: dict[int, str] = {}
    for key, group in frames_by_chapter.items():
        chapter_voice = voiceovers.get(key, "")
        if chapter_voice:
            pieces = distribute_text(chapter_voice, len(group))
            for frame, piece in zip(group, pieces):
                allocated_voice[int(frame["scene_id"])] = piece

    scenes = []
    missing_images = []
    for frame in frames:
        sid = int(frame["scene_id"])
        image = project / "images" / "html_frames" / f"scene{sid:02d}.png"
        motion = project / "video" / "motion_scenes" / f"scene{sid:02d}_motion.mp4"
        if not image.exists():
            missing_images.append(str(image))
            continue
        voiceover = allocated_voice.get(sid) or frame.get("voiceover") or frame.get("callout") or frame.get("screen_text") or ""
        labels = [str(x) for x in frame.get("must_show_text", []) if str(x).strip()]
        scene = {
            "scene_id": sid,
            "title": frame.get("scene_title") or frame.get("screen_text") or f"Scene {sid}",
            "voiceover": voiceover,
            "visual_goal": frame.get("visual_task") or frame.get("screen_text") or "",
            "frame_role": frame.get("scene_intent") or frame.get("template_family", "flow"),
            "core_idea": frame.get("screen_text") or frame.get("scene_title") or "",
            "composition": f"{frame.get('template_family')} / {frame.get('template_variant')} HTML frame in {frame_manifest.get('visual_seed', {}).get('visual_world', 'visual system')}",
            "labels": labels[:6],
            "subtitle_text": voiceover,
            "estimated_duration_sec": None,
            "must_keep_info": labels[:4],
            "must_show_text": labels,
            "screenshot_reason": frame.get("screenshot_reason"),
            "visual_task": frame.get("visual_task"),
            "layout": frame.get("render_strategy"),
            "image": os.path.relpath(image, project / "working").replace("\\", "/"),
            "motion_video": os.path.relpath(motion, project / "working").replace("\\", "/") if motion.exists() else None,
            "audio": None,
            "overlay_texts": [],
        }
        scenes.append(scene)
    if missing_images:
        raise FileNotFoundError("Missing rendered frame images:\n" + "\n".join(missing_images))

    if scenes:
        scenes[0]["voiceover"] = f"{INTRO_LINE}\n{scenes[0]['voiceover']}".strip()
        scenes[0]["subtitle_text"] = scenes[0]["voiceover"]
        scenes[-1]["voiceover"] = f"{scenes[-1]['voiceover']}\n{OUTRO_LINE}".strip()
        scenes[-1]["subtitle_text"] = scenes[-1]["voiceover"]

    title = "Codex 高阶使用完整指南：别再把它当聊天框了"
    return {
        "project_title": title,
        "article_type": "tutorial",
        "signature": SIGNATURE,
        "public_account": PUBLIC_ACCOUNT,
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": scenes[0]["voiceover"] if scenes else None,
        "ending_cta": "别把 Codex 当聊天框，把它当成可管理、可验证、可复用的 Agent 工作台。",
        "ip_reference_image": None,
        "cover": {
            "cover_title": "Codex 高阶使用指南",
            "cover_subtitle": "别再把它当聊天框了",
            "cover_prompt": None,
            "final_cover_image": None,
        },
        "source_visual_manifest": str(project / "working" / "frame_render_manifest.json"),
        "source_voiceover_script": str(project / "docs" / "voiceover_script_v1.md"),
        "scenes": scenes,
    }


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: build_html_frame_video_manifest.py <project_dir>")
        raise SystemExit(1)
    project = Path(sys.argv[1]).resolve()
    manifest = build_manifest(project)
    out = project / "working" / "html_frame_video_manifest.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(out))
    print(f"scenes={len(manifest['scenes'])}")
    print(f"voiceover_chars={sum(len(s['voiceover']) for s in manifest['scenes'])}")
    print("sample_titles=" + ", ".join(compact(s["title"], 14) for s in manifest["scenes"][:5]))


if __name__ == "__main__":
    main()
