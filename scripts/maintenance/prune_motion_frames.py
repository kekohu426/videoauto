#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


def frame_files(path: Path) -> list[Path]:
    frames: list[Path] = []
    for pattern in ("frame_*.png", "frame_*.jpg", "frame_*.jpeg"):
        frames.extend(path.glob(pattern))
    return sorted(frames)


def frame_dirs(root: Path) -> list[Path]:
    if not root.exists():
        return []
    dirs = []
    for path in root.rglob("*"):
        if path.is_dir() and frame_files(path):
            dirs.append(path)
    return sorted(dirs)


def prune_dir(path: Path, dry_run: bool) -> tuple[int, int]:
    frames = frame_files(path)
    if len(frames) <= 3:
        return len(frames), 0
    keep = {frames[0], frames[len(frames) // 2], frames[-1]}
    removed = 0
    for frame in frames:
        if frame in keep:
            continue
        if not dry_run:
            frame.unlink(missing_ok=True)
        removed += 1
    return len(frames), removed


def referenced_frame_dirs(project: Path) -> set[Path]:
    index = project / "video" / "motion_scenes" / "index.json"
    if not index.exists():
        return set()
    data = json.loads(index.read_text(encoding="utf-8"))
    refs = set()
    for item in data.get("rendered", []):
        raw = item.get("frame_dir")
        if raw:
            refs.add(Path(raw).resolve())
    return refs


def safe_remove_dir(path: Path, motion_root: Path, dry_run: bool) -> bool:
    resolved = path.resolve()
    root = motion_root.resolve()
    if root not in [resolved, *resolved.parents]:
        raise ValueError(f"Refusing to delete outside motion root: {resolved}")
    if not dry_run:
        shutil.rmtree(resolved)
    return True


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--delete-unreferenced", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    motion_root = project / "motion_frames"
    refs = referenced_frame_dirs(project)
    scanned = frame_dirs(motion_root)
    removed_frames = 0
    removed_dirs = 0
    kept_dirs = 0
    for directory in scanned:
        resolved = directory.resolve()
        if args.delete_unreferenced and refs and resolved not in refs:
            safe_remove_dir(resolved, motion_root, args.dry_run)
            removed_dirs += 1
            continue
        _, removed = prune_dir(resolved, args.dry_run)
        removed_frames += removed
        kept_dirs += 1
    print(json.dumps({
        "project_dir": str(project),
        "motion_root": str(motion_root),
        "dry_run": args.dry_run,
        "scanned_dirs": len(scanned),
        "kept_dirs": kept_dirs,
        "removed_dirs": removed_dirs,
        "removed_frames": removed_frames,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
