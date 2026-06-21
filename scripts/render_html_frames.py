#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.renderers.html.cover import render_cover
from video_pipeline.renderers.html.exporter import render_png, screenshot_scale
from video_pipeline.renderers.html.page_templates import body_for, shell


SCREENSHOT_SCALE = screenshot_scale(os.getenv("AGENT_SCREENSHOT_SCALE"))


def validate_manifest_diversity(manifest: dict) -> None:
    frames = manifest.get("frames", [])
    if len(frames) < 4:
        return
    families = [
        str(frame.get("template_family") or "").strip()
        for frame in frames
        if str(frame.get("template_family") or "").strip()
    ]
    creative_types = [
        str(frame.get("creative_page_type") or "").strip()
        for frame in frames
        if str(frame.get("creative_page_type") or "").strip()
    ]
    if len(set(families)) <= 1:
        family = families[0] if families else "missing"
        raise ValueError(
            f"Refusing to render: all frames use template_family={family!r}. "
            "Run design-visuals again or fix frame_render_manifest.json."
        )
    if creative_types and len(set(creative_types)) <= 1:
        page_type = creative_types[0]
        raise ValueError(
            f"Refusing to render: all frames use creative_page_type={page_type!r}. "
            "Run design-visuals again or fix frame_render_manifest.json."
        )


def publish_cover_from_first_frame(project: Path, rendered_records: list[dict]) -> Path | None:
    if not rendered_records:
        return None
    first = min(rendered_records, key=lambda item: int(item["scene_id"]))
    png = first.get("png")
    if not png:
        return None
    source = Path(png)
    if not source.exists():
        return None
    delivery_dir = project / "delivery"
    cover_dir = project / "cover"
    delivery_dir.mkdir(parents=True, exist_ok=True)
    cover_dir.mkdir(parents=True, exist_ok=True)
    publish_cover = delivery_dir / "publish_cover.png"
    shutil.copy2(source, publish_cover)
    shutil.copy2(source, cover_dir / "cover.png")
    return publish_cover


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--scene", type=int, action="append", default=[])
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    manifest_path = project / "working" / "frame_render_manifest.json"
    dna_path = project / "working" / "design_dna.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Missing frame_render_manifest.json. Run design-visuals first: {manifest_path}")
    if not dna_path.exists():
        raise FileNotFoundError(f"Missing design_dna.json. Run extract-design-dna or design-visuals first: {dna_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    validate_manifest_diversity(manifest)
    screenshot_dir = project / "raw" / "screenshots"
    html_dir = project / "html_frames"
    image_dir = project / "images" / "html_frames"
    html_dir.mkdir(parents=True, exist_ok=True)
    scene_filter = set(args.scene)
    total_frames = len(manifest.get("frames", []))

    html_paths = []
    records = []
    for frame in manifest.get("frames", []):
        sid = int(frame["scene_id"])
        if scene_filter and sid not in scene_filter:
            continue
        meta = {
            "scene_id": sid,
            "template_family": frame.get("template_family"),
            "template_variant": frame.get("template_variant"),
            "render_strategy": frame.get("render_strategy"),
            "status": "pending",
        }
        try:
            body = body_for(frame, screenshot_dir)
            html_text = shell(frame, body, total_frames, project)
            html_path = html_dir / f"scene{sid:02d}.html"
            html_path.write_text(html_text, encoding="utf-8")
            meta["html"] = str(html_path)
            meta["status"] = "html_ready"
            html_paths.append(html_path)
        except FileNotFoundError as exc:
            meta["status"] = "skipped_missing_screenshot"
            meta["error"] = str(exc)
        (html_dir / f"scene{sid:02d}.meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        records.append(meta)

    pngs = render_png(html_paths, image_dir, SCREENSHOT_SCALE) if html_paths else []
    png_by_sid = {int(re.search(r"scene(\d+)", p.stem).group(1)): p for p in pngs}
    for record in records:
        sid = record["scene_id"]
        if sid in png_by_sid:
            record["status"] = "rendered"
            record["png"] = str(png_by_sid[sid])
            (html_dir / f"scene{sid:02d}.meta.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")

    rendered_records = [r for r in records if r["status"] == "rendered"]
    skipped_records = [r for r in records if r["status"] != "rendered"]
    updated_rendered = len(rendered_records)
    updated_skipped = len(skipped_records)
    index_path = html_dir / "index.json"
    cover_path = None
    if scene_filter and index_path.exists():
        old_index = json.loads(index_path.read_text(encoding="utf-8"))
        by_scene = {int(r["scene_id"]): r for r in old_index.get("rendered", [])}
        skipped_by_scene = {int(r["scene_id"]): r for r in old_index.get("skipped", [])}
        for record in rendered_records:
            by_scene[int(record["scene_id"])] = record
            skipped_by_scene.pop(int(record["scene_id"]), None)
        for record in skipped_records:
            sid = int(record["scene_id"])
            if sid not in by_scene:
                skipped_by_scene[sid] = record
        rendered_records = [by_scene[sid] for sid in sorted(by_scene)]
        skipped_records = [skipped_by_scene[sid] for sid in sorted(skipped_by_scene)]
        cover_path = old_index.get("cover")

    index = {
        "project_dir": str(project),
        "html_dir": str(html_dir),
        "image_dir": str(image_dir),
        "rendered": rendered_records,
        "skipped": skipped_records,
    }
    if not scene_filter:
        cover_path = publish_cover_from_first_frame(project, rendered_records) or render_cover(project)
        index["cover"] = str(cover_path)
    elif cover_path:
        index["cover"] = str(cover_path)
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "updated_rendered": updated_rendered,
        "updated_skipped": updated_skipped,
        "index_rendered": len(index["rendered"]),
        "index_skipped": len(index["skipped"]),
        "image_dir": str(image_dir),
        "cover": str(cover_path) if cover_path else None,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

