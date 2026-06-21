#!/usr/bin/env python3
import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageChops, ImageStat


MOBILE_W, MOBILE_H = 180, 320


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def file_fingerprint(paths: list[Path]) -> list[dict]:
    items = []
    for path in paths:
        if not path.exists():
            items.append({"path": str(path), "missing": True})
            continue
        stat = path.stat()
        items.append({"path": str(path), "size": stat.st_size, "mtime_ns": stat.st_mtime_ns})
    return items


def maybe_use_cached_review(project: Path, fingerprint: list[dict]) -> bool:
    out = project / "working" / "motion_review.json"
    if not out.exists():
        return False
    try:
        review = read_json(out)
    except Exception:
        return False
    if review.get("input_fingerprint") != fingerprint:
        return False
    print(json.dumps(review.get("summary", {}) | {"decision": review.get("decision"), "out": str(out), "cached": True}, ensure_ascii=False, indent=2))
    return True


def ffprobe_duration(path: Path) -> float | None:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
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
        if bundled.exists():
            ffprobe = str(bundled)
    if not ffprobe:
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            return None
        try:
            proc = subprocess.run([ffmpeg, "-i", str(path)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", proc.stderr)
            if not match:
                return None
            hours, minutes, seconds = match.groups()
            return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
        except Exception:
            return None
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
        return None


def resolve_media_path(raw_path: str, manifest_path: Path) -> Path:
    path = Path(raw_path)
    if path.is_absolute():
        return path
    return (manifest_path.parent / path).resolve()


def scene_audio_durations(project: Path) -> dict[int, float]:
    durations: dict[int, float] = {}
    for manifest_path in [
        project / "working" / "scene_manifest.json",
        project / "working" / "html_frame_video_manifest.json",
    ]:
        if not manifest_path.exists():
            continue
        try:
            manifest = read_json(manifest_path)
        except Exception:
            continue
        for scene in manifest.get("scenes", []):
            audio = scene.get("audio")
            if not audio:
                continue
            audio_path = resolve_media_path(str(audio), manifest_path)
            if not audio_path.exists():
                continue
            duration = ffprobe_duration(audio_path)
            if duration:
                durations[int(scene["scene_id"])] = duration
        if durations:
            break
    return durations


def rms_delta(a: Path, b: Path) -> float:
    with Image.open(a) as img_a, Image.open(b) as img_b:
        aa = img_a.convert("RGB").resize((270, 480))
        bb = img_b.convert("RGB").resize((270, 480))
        diff = ImageChops.difference(aa, bb)
        stat = ImageStat.Stat(diff)
        return sum(v * v for v in stat.rms) ** 0.5 / len(stat.rms)


def sampled_frames(frame_dir: Path) -> list[Path]:
    frames = []
    for pattern in ("frame_*.png", "frame_*.jpg", "frame_*.jpeg"):
        frames.extend(frame_dir.glob(pattern))
    frames = sorted(frames)
    if not frames:
        return []
    return [frames[0], frames[len(frames) // 2], frames[-1]]


def frame_dir_for_record(project: Path, sid: int, record: dict) -> Path:
    raw = record.get("frame_dir")
    if raw:
        path = Path(str(raw))
        if path.exists():
            return path
    legacy = project / "motion_frames" / f"scene{sid:02d}"
    if legacy.exists():
        return legacy
    candidates = sorted(
        (project / "motion_frames").glob(f"_render_*/scene{sid:02d}"),
        key=lambda path: path.stat().st_mtime if path.exists() else 0,
        reverse=True,
    )
    return candidates[0] if candidates else legacy


def build_contact_sheet(samples: list[tuple[int, list[Path]]], out: Path) -> None:
    if not samples:
        return
    rows = []
    for sid, paths in samples:
        row = Image.new("RGB", (MOBILE_W * 3, MOBILE_H), (12, 16, 20))
        for idx, path in enumerate(paths[:3]):
            with Image.open(path) as img:
                thumb = img.convert("RGB").resize((MOBILE_W, MOBILE_H))
            row.paste(thumb, (idx * MOBILE_W, 0))
        rows.append(row)
    sheet = Image.new("RGB", (MOBILE_W * 3, MOBILE_H * len(rows)), (12, 16, 20))
    for idx, row in enumerate(rows):
        sheet.paste(row, (0, idx * MOBILE_H))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=92)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--scene", type=int, action="append", default=[])
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    motion_index_path = project / "video" / "motion_scenes" / "index.json"
    frame_manifest_path = project / "working" / "frame_render_manifest.json"
    if not motion_index_path.exists():
        raise FileNotFoundError(f"Missing motion scene index. Run render-motion-scenes first: {motion_index_path}")

    motion_index = read_json(motion_index_path)
    frame_manifest = read_json(frame_manifest_path) if frame_manifest_path.exists() else {"frames": []}
    fingerprint_paths = [motion_index_path, frame_manifest_path, project / "working" / "scene_manifest.json"]
    for item in motion_index.get("rendered", []):
        video = Path(str(item.get("motion_video") or ""))
        if video.exists():
            fingerprint_paths.append(video)
        frame_dir = frame_dir_for_record(project, int(item["scene_id"]), item)
        fingerprint_paths.extend(sampled_frames(frame_dir))
    fingerprint = file_fingerprint(fingerprint_paths)
    if not args.scene and maybe_use_cached_review(project, fingerprint):
        return
    scene_filter = set(args.scene)
    expected_motion_ids = [
        int(frame["scene_id"])
        for frame in frame_manifest.get("frames", [])
        if frame.get("motion_enabled") is not False
    ]
    if scene_filter:
        expected_motion_ids = [sid for sid in expected_motion_ids if sid in scene_filter]
    records = {int(item["scene_id"]): item for item in motion_index.get("rendered", [])}
    audio_durations = scene_audio_durations(project)
    issues = []
    reviewed = []
    sample_rows = []

    for sid in expected_motion_ids:
        record = records.get(sid)
        if not record:
            issues.append({
                "scene_id": sid,
                "severity": "warning",
                "code": "missing_motion_clip",
                "message": "No motion clip was rendered; final video will fall back to static image.",
            })
            continue
        video = Path(record.get("motion_video", ""))
        frame_dir = frame_dir_for_record(project, sid, record)
        samples = sampled_frames(frame_dir)
        motion_duration = ffprobe_duration(video) if video.exists() else None
        audio_duration = audio_durations.get(sid)
        if not video.exists() or video.stat().st_size < 50_000:
            issues.append({
                "scene_id": sid,
                "severity": "blocker",
                "code": "tiny_or_missing_motion_video",
                "message": str(video),
            })
            continue
        if audio_duration and motion_duration and abs(motion_duration - audio_duration) > 0.18:
            issues.append({
                "scene_id": sid,
                "severity": "blocker",
                "code": "motion_audio_duration_mismatch",
                "message": (
                    f"motion={motion_duration:.3f}s audio={audio_duration:.3f}s. "
                    "Re-run render-motion-scenes after generate-audio."
                ),
            })
        if len(samples) < 3:
            issues.append({
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_motion_frames",
                "message": str(frame_dir),
            })
            continue
        first_mid = rms_delta(samples[0], samples[1])
        mid_last = rms_delta(samples[1], samples[2])
        if first_mid < 0.35 and mid_last < 0.35:
            issues.append({
                "scene_id": sid,
                "severity": "warning",
                "code": "motion_too_static",
                "message": f"frame delta too low: first_mid={first_mid:.2f}, mid_last={mid_last:.2f}",
            })
        if first_mid > 38 or mid_last > 38:
            issues.append({
                "scene_id": sid,
                "severity": "warning",
                "code": "motion_may_be_too_large",
                "message": f"frame delta high for phone viewing: first_mid={first_mid:.2f}, mid_last={mid_last:.2f}",
            })
        sample_rows.append((sid, samples))
        reviewed.append({
            "scene_id": sid,
            "motion_video": str(video),
            "duration_sec": motion_duration,
            "audio_duration_sec": audio_duration,
            "duration_delta_sec": round(abs(motion_duration - audio_duration), 3)
            if motion_duration and audio_duration
            else None,
            "frame_count": record.get("frame_count"),
            "fps": record.get("fps"),
            "motion_profile": record.get("motion_profile"),
            "motion_family": record.get("motion_family"),
            "first_mid_delta": round(first_mid, 3),
            "mid_last_delta": round(mid_last, 3),
            "sample_frames": [str(path) for path in samples],
        })

    if scene_filter:
        suffix = "_".join(f"scene{sid:02d}" for sid in sorted(scene_filter))
        contact_sheet = project / "delivery" / f"motion_mobile_contact_sheet_{suffix}.jpg"
    else:
        contact_sheet = project / "delivery" / "motion_mobile_contact_sheet.jpg"
    build_contact_sheet(sample_rows, contact_sheet)
    blockers = [item for item in issues if item["severity"] == "blocker"]
    review = {
        "version": "motion-v1",
        "project_dir": str(project),
        "decision": "pass" if not blockers else "needs_motion_fix",
        "summary": {
            "expected_motion_scenes": len(expected_motion_ids),
            "reviewed_motion_scenes": len(reviewed),
            "blockers": len(blockers),
            "warnings": len([item for item in issues if item["severity"] == "warning"]),
            "mobile_contact_sheet": str(contact_sheet) if contact_sheet.exists() else None,
        },
        "quality_gates": {
            "phone_first": "first/mid/end frames are sampled into 180x320 review contact sheet",
            "not_static": "frame deltas should show visible but controlled motion",
            "not_overanimated": "large frame deltas are flagged for manual phone review",
            "fallback_safe": "missing clips are warnings unless rendered files are broken; final render can still use static frames",
        },
        "reviewed": reviewed,
        "issues": issues,
        "input_fingerprint": fingerprint,
    }
    delivery = project / "delivery"
    if scene_filter:
        suffix = "_".join(f"scene{sid:02d}" for sid in sorted(scene_filter))
        out = project / "working" / f"motion_review_{suffix}.json"
        delivery_out = delivery / f"motion_review_{suffix}.json"
    else:
        out = project / "working" / "motion_review.json"
        delivery_out = delivery / "motion_review.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(review, ensure_ascii=False, indent=2), encoding="utf-8")
    delivery.mkdir(parents=True, exist_ok=True)
    delivery_out.write_text(json.dumps(review, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(review["summary"] | {"decision": review["decision"], "out": str(out)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
