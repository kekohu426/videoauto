#!/usr/bin/env python3
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import time
from pathlib import Path


W, H = 1080, 1920


def ffmpeg_path() -> str:
    exe = shutil.which("ffmpeg")
    if not exe:
        raise RuntimeError("ffmpeg not found in PATH")
    return exe


def bundled_ffprobe_path() -> str | None:
    bundled = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "ffprobe-static"
        / "node_modules"
        / "ffprobe-static"
        / "bin"
        / "win32"
        / "x64"
        / "ffprobe.exe"
    )
    return str(bundled) if bundled.exists() else None


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def resolve_media_path(raw_path: str, manifest_path: Path) -> Path:
    path = Path(raw_path)
    if path.is_absolute():
        return path
    return (manifest_path.parent / path).resolve()


def probe_duration(path: Path) -> float | None:
    ffprobe = shutil.which("ffprobe") or bundled_ffprobe_path()
    if ffprobe:
        try:
            out = subprocess.check_output(
                [
                    ffprobe,
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "default=noprint_wrappers=1:nokey=1",
                    str(path),
                ],
                text=True,
            ).strip()
            return float(out)
        except Exception:
            pass
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        try:
            proc = subprocess.run([ffmpeg, "-i", str(path)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            marker = "Duration: "
            idx = proc.stderr.find(marker)
            if idx != -1:
                raw = proc.stderr[idx + len(marker): idx + len(marker) + 11]
                h, m, s = raw.split(":")
                return int(h) * 3600 + int(m) * 60 + float(s)
        except Exception:
            pass
    return None


def env_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def frame_format() -> str:
    raw = os.getenv("AGENT_MOTION_FRAME_FORMAT", "jpeg").strip().lower()
    if raw in {"jpg", "jpeg"}:
        return "jpeg"
    return "png"


def frame_extension(fmt: str) -> str:
    return "jpg" if fmt == "jpeg" else "png"


def frame_globs(frame_dir: Path) -> list[Path]:
    frames: list[Path] = []
    for pattern in ("frame_*.png", "frame_*.jpg", "frame_*.jpeg"):
        frames.extend(frame_dir.glob(pattern))
    return sorted(frames)


def jpeg_quality() -> int:
    return max(70, min(100, env_int("AGENT_MOTION_JPEG_QUALITY", 92)))


def old_motion_records(project: Path) -> dict[int, dict]:
    index_path = project / "video" / "motion_scenes" / "index.json"
    if not index_path.exists():
        return {}
    try:
        data = json.loads(index_path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return {int(item["scene_id"]): item for item in data.get("rendered", [])}


def scene_audio_durations(project: Path) -> dict[int, float]:
    durations: dict[int, float] = {}
    for manifest_path in [
        project / "working" / "scene_manifest.json",
        project / "working" / "html_frame_video_manifest.json",
    ]:
        if not manifest_path.exists():
            continue
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        for scene in manifest.get("scenes", []):
            audio = scene.get("audio")
            if not audio:
                continue
            audio_path = resolve_media_path(str(audio), manifest_path)
            if not audio_path.exists():
                continue
            duration = probe_duration(audio_path)
            if duration:
                durations[int(scene["scene_id"])] = duration
        if durations:
            break
    return durations


def motion_is_reusable(
    record: dict | None,
    html_path: Path,
    expected_duration: float | None,
    dependency_paths: list[Path],
    tolerance: float = 0.18,
) -> bool:
    if not record:
        return False
    video = Path(str(record.get("motion_video") or ""))
    if not video.exists() or video.stat().st_size < 50_000:
        return False
    video_mtime = video.stat().st_mtime
    if html_path.exists() and html_path.stat().st_mtime > video_mtime:
        return False
    for path in dependency_paths:
        if path.exists() and path.stat().st_mtime > video_mtime:
            return False
    if expected_duration:
        motion_duration = probe_duration(video)
        if not motion_duration or abs(motion_duration - expected_duration) > tolerance:
            return False
    return True


def render_scene_frames(
    page,
    html_path: Path,
    out_dir: Path,
    duration: float,
    fps: int,
    freeze_after: float | None,
    fmt: str,
    quality: int,
) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    ext = frame_extension(fmt)
    for old in frame_globs(out_dir):
        old.unlink()
    frame_count = max(1, math.ceil(duration * fps))
    step_ms = 1000 / fps
    # Video motion is paced in real seconds against the voiceover duration.
    # HTML still exposes setProgress for compatibility, but the main path
    # passes elapsed/total seconds so short voiceovers reveal faster and long
    # voiceovers breathe across the spoken section before the final hold.
    if freeze_after is None:
        progress_duration = max(duration, 0.65)
    else:
        progress_duration = min(max(0.65, freeze_after), max(duration, 0.65))
    page.goto(html_path.resolve().as_uri(), wait_until="load")
    page.evaluate("document.fonts && document.fonts.ready")
    page.evaluate("window.prepareMotionTimeline && window.prepareMotionTimeline()")
    page.evaluate(
        "(duration) => window.setMotionTimelineDuration && window.setMotionTimelineDuration(duration)",
        progress_duration,
    )
    for idx in range(frame_count):
        elapsed = idx * step_ms / 1000
        progress = min(1, elapsed / progress_duration)
        page.evaluate(
            """({ elapsed, duration, progress }) => {
                if (window.setTimelineTime) {
                    window.setTimelineTime(elapsed, duration);
                } else if (window.setProgress) {
                    window.setProgress(progress);
                }
            }""",
            {"elapsed": elapsed, "duration": progress_duration, "progress": progress},
        )
        screenshot = {
            "path": str(out_dir / f"frame_{idx:04d}.{ext}"),
            "full_page": False,
            "type": fmt,
        }
        if fmt == "jpeg":
            screenshot["quality"] = quality
        page.screenshot(**screenshot)
    return frame_count


def prune_frame_dir(frame_dir: Path) -> int:
    if os.getenv("AGENT_KEEP_MOTION_FRAMES", "").lower() in {"1", "true", "yes", "on"}:
        return 0
    frames = frame_globs(frame_dir)
    if len(frames) <= 3:
        return 0
    keep = {frames[0], frames[len(frames) // 2], frames[-1]}
    removed = 0
    for frame in frames:
        if frame in keep:
            continue
        frame.unlink(missing_ok=True)
        removed += 1
    return removed


def encode_video(frame_dir: Path, output: Path, fps: int, ext: str) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    run([
        ffmpeg_path(), "-y",
        "-loglevel", "error",
        "-framerate", str(fps),
        "-i", str(frame_dir / f"frame_%04d.{ext}"),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-r", str(fps),
        "-crf", "20",
        str(output),
    ])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--duration", type=float)
    parser.add_argument("--freeze-after", type=float)
    parser.add_argument("--fps", type=int, default=env_int("AGENT_MOTION_FPS", 18))
    parser.add_argument("--scene", type=int, action="append", default=[])
    parser.add_argument("--skip-existing", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    fmt = frame_format()
    ext = frame_extension(fmt)
    quality = jpeg_quality()

    project = Path(args.project_dir).resolve()
    index_path = project / "html_frames" / "index.json"
    if not index_path.exists():
        raise FileNotFoundError(f"Missing html frame index. Run render_html_frames.py first: {index_path}")
    index = json.loads(index_path.read_text(encoding="utf-8"))
    manifest_path = project / "working" / "frame_render_manifest.json"
    frame_meta = {}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        frame_meta = {int(item["scene_id"]): item for item in manifest.get("frames", [])}
    rendered = index.get("rendered", [])
    scene_filter = set(args.scene)
    audio_durations = scene_audio_durations(project)
    existing_records = old_motion_records(project)
    dependency_paths = [
        project / "working" / "scene_manifest.json",
        project / "working" / "html_frame_video_manifest.json",
        manifest_path,
    ]
    records = []
    perf_records = []
    skipped_disabled = []
    skipped_missing_html = []
    skipped_existing = []
    frame_work_root = project / "motion_frames" / f"_render_{os.getpid()}"
    browser = None
    page = None
    playwright_ctx = None
    try:
        for item in rendered:
            sid = int(item["scene_id"])
            if scene_filter and sid not in scene_filter:
                continue
            meta = frame_meta.get(sid, {})
            if meta.get("motion_enabled") is False:
                skipped_disabled.append(sid)
                continue
            html_path = Path(item["html"])
            if not html_path.exists():
                skipped_missing_html.append(sid)
                continue
            duration = args.duration or audio_durations.get(sid) or 3.0
            old_record = existing_records.get(sid)
            if (
                args.skip_existing
                and not args.force
                and motion_is_reusable(old_record, html_path, audio_durations.get(sid), dependency_paths)
            ):
                skipped_existing.append(sid)
                records.append(old_record)
                continue
            if page is None:
                from playwright.sync_api import sync_playwright

                playwright_ctx = sync_playwright().start()
                browser = playwright_ctx.chromium.launch()
                page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            work_dir = frame_work_root / f"scene{sid:02d}"
            out = project / "video" / "motion_scenes" / f"scene{sid:02d}_motion.mp4"
            scene_started = time.perf_counter()
            screenshot_started = time.perf_counter()
            count = render_scene_frames(
                page,
                html_path,
                work_dir,
                duration,
                args.fps,
                args.freeze_after,
                fmt,
                quality,
            )
            screenshot_sec = time.perf_counter() - screenshot_started
            encode_started = time.perf_counter()
            encode_video(work_dir, out, args.fps, ext)
            encode_sec = time.perf_counter() - encode_started
            pruned_frames = prune_frame_dir(work_dir)
            total_sec = time.perf_counter() - scene_started
            perf_records.append({
                "scene_id": sid,
                "duration_sec": round(duration, 3),
                "fps": args.fps,
                "frame_count": count,
                "frame_format": fmt,
                "frame_ext": ext,
                "screenshot_sec": round(screenshot_sec, 3),
                "encode_sec": round(encode_sec, 3),
                "total_sec": round(total_sec, 3),
                "pruned_frames": pruned_frames,
                "frame_dir": str(work_dir),
            })
            records.append({
                "scene_id": sid,
                "html": str(html_path),
                "motion_video": str(out),
                "frame_dir": str(work_dir),
                "duration_sec": duration,
                "freeze_after_sec": args.freeze_after,
                "fps": args.fps,
                "frame_count": count,
                "frame_format": fmt,
                "frame_ext": ext,
                "motion_profile": meta.get("motion_profile", "subtle"),
                "motion_family": meta.get("motion_family", meta.get("template_family")),
                "enter_phase": meta.get("enter_phase"),
                "hold_phase": meta.get("hold_phase"),
                "accent_phase": meta.get("accent_phase"),
                "idle_phase": meta.get("idle_phase"),
            })
    finally:
        if browser is not None:
            browser.close()
        if playwright_ctx is not None:
            playwright_ctx.stop()

    updated_count = len(perf_records)
    out_index = project / "video" / "motion_scenes" / "index.json"
    if out_index.exists():
        by_scene = dict(existing_records)
        for record in records:
            by_scene[int(record["scene_id"])] = record
        if scene_filter:
            records = [by_scene[sid] for sid in sorted(by_scene)]
        else:
            rendered_ids = {int(item["scene_id"]) for item in rendered}
            records = [by_scene[sid] for sid in sorted(by_scene) if sid in rendered_ids]
    out_index.parent.mkdir(parents=True, exist_ok=True)
    out_index.write_text(json.dumps({"project_dir": str(project), "rendered": records}, ensure_ascii=False, indent=2), encoding="utf-8")
    perf_report = {
        "project_dir": str(project),
        "fps": args.fps,
        "frame_format": fmt,
        "jpeg_quality": quality if fmt == "jpeg" else None,
        "keep_motion_frames": os.getenv("AGENT_KEEP_MOTION_FRAMES", "").lower() in {"1", "true", "yes", "on"},
        "summary": {
            "updated_rendered": updated_count,
            "skipped_existing": len(skipped_existing),
            "total_frames": sum(item["frame_count"] for item in perf_records),
            "total_screenshot_sec": round(sum(item["screenshot_sec"] for item in perf_records), 3),
            "total_encode_sec": round(sum(item["encode_sec"] for item in perf_records), 3),
            "total_render_sec": round(sum(item["total_sec"] for item in perf_records), 3),
            "pruned_frames": sum(item["pruned_frames"] for item in perf_records),
        },
        "scenes": perf_records,
    }
    perf_path = project / "working" / "motion_render_report.json"
    perf_path.parent.mkdir(parents=True, exist_ok=True)
    perf_path.write_text(json.dumps(perf_report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "updated_rendered": updated_count,
        "index_rendered": len(records),
        "skipped_existing": skipped_existing,
        "skipped_disabled": skipped_disabled,
        "skipped_missing_html": skipped_missing_html,
        "index": str(out_index),
        "performance_report": str(perf_path),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
