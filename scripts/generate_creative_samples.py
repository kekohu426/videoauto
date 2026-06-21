#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from video_pipeline.domain.visual_matching import (
    content_type_for_intent,
    creative_page_type_for_intent,
    motion_recipe_for_page_type,
)
from video_pipeline.renderers.html.exporter import render_png, screenshot_scale
from video_pipeline.renderers.html.page_templates import body_for, shell


BASE = Path(__file__).resolve().parent.parent


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def select_sample_frames(frames: list[dict], count: int) -> list[dict]:
    if len(frames) <= count:
        return frames
    selected: list[dict] = []
    used_types: set[str] = set()
    for frame in frames:
        page_type = str(frame.get("creative_page_type") or frame.get("template_family") or "")
        if page_type not in used_types:
            selected.append(frame)
            used_types.add(page_type)
        if len(selected) >= count:
            return selected
    for frame in frames:
        if frame not in selected:
            selected.append(frame)
        if len(selected) >= count:
            break
    return selected


def ensure_creative_fields(frame: dict) -> dict:
    item = dict(frame)
    intent = str(item.get("scene_intent") or item.get("template_family") or "explain").lower().replace(" ", "_")
    if not item.get("content_type"):
        item["content_type"] = content_type_for_intent(intent, item)
    if not item.get("creative_page_type"):
        item["creative_page_type"] = creative_page_type_for_intent(intent, item)
    if not item.get("motion_recipe"):
        item["motion_recipe"] = motion_recipe_for_page_type(str(item.get("creative_page_type") or "Method Notebook"))
    return item


def copy_motion_clip(project: Path, scene_id: int, out_dir: Path) -> str | None:
    src = project / "video" / "motion_scenes" / f"scene{scene_id:02d}_motion.mp4"
    if not src.exists():
        return None
    dst = out_dir / f"scene{scene_id:02d}_motion.mp4"
    shutil.copy2(src, dst)
    return str(dst)


def make_contact_sheet(images: list[Path], output: Path) -> None:
    from PIL import Image, ImageDraw, ImageOps

    thumbs = []
    for image in images:
        img = Image.open(image).convert("RGB")
        img = ImageOps.contain(img, (252, 448))
        canvas = Image.new("RGB", (292, 526), (251, 248, 239))
        canvas.paste(img, ((292 - img.width) // 2, 18))
        ImageDraw.Draw(canvas).text((18, 484), image.stem, fill=(47, 118, 84))
        thumbs.append(canvas)
    cols = min(3, max(1, len(thumbs)))
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 292, rows * 526), (246, 235, 203))
    for i, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((i % cols) * 292, (i // cols) * 526))
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output, quality=95)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--count", type=int, default=5)
    parser.add_argument("--motion", action="store_true")
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    manifest_path = project / "working" / "frame_render_manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Missing frame_render_manifest.json: {manifest_path}")
    manifest = read_json(manifest_path)
    frames = [ensure_creative_fields(frame) for frame in manifest.get("frames", [])]
    frames = select_sample_frames(frames, max(1, args.count))
    out_dir = project / "delivery" / "creative_samples"
    html_dir = out_dir / "html"
    png_dir = out_dir / "png"
    html_dir.mkdir(parents=True, exist_ok=True)
    screenshot_dir = project / "raw" / "screenshots"

    html_paths = []
    records = []
    total_frames = len(manifest.get("frames", []))
    for frame in frames:
        sid = int(frame["scene_id"])
        body = body_for(frame, screenshot_dir)
        html_text = shell(frame, body, total_frames, project)
        html_path = html_dir / f"scene{sid:02d}_{str(frame.get('creative_page_type') or frame.get('template_family')).lower().replace(' ', '_')}.html"
        html_path.write_text(html_text, encoding="utf-8")
        html_paths.append(html_path)
        records.append({
            "scene_id": sid,
            "creative_page_type": frame.get("creative_page_type"),
            "content_type": frame.get("content_type"),
            "template_family": frame.get("template_family"),
            "template_variant": frame.get("template_variant"),
            "motion_recipe": frame.get("motion_recipe"),
            "html": str(html_path),
        })

    pngs = render_png(html_paths, png_dir, screenshot_scale(os.getenv("AGENT_SCREENSHOT_SCALE")))
    for record, png in zip(records, pngs):
        record["png_first_frame"] = str(png)

    if args.motion:
        scene_args = []
        for frame in frames:
            scene_args.extend(["--scene", str(frame["scene_id"])])
        subprocess.run(
            [sys.executable, str(BASE / "scripts" / "render_motion_scenes.py"), str(project), "--duration", "3", *scene_args],
            check=True,
        )
        for record in records:
            record["motion_clip"] = copy_motion_clip(project, int(record["scene_id"]), out_dir)

    contact_sheet = out_dir / "creative_samples_contact_sheet.png"
    make_contact_sheet(pngs, contact_sheet)
    review = {
        "project_dir": str(project),
        "sample_count": len(records),
        "contact_sheet": str(contact_sheet),
        "samples": records,
        "review_gate": "user_confirm_before_batch_render",
    }
    write_json(out_dir / "creative_samples.json", review)
    print(json.dumps(review, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
