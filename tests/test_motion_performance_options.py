#!/usr/bin/env python3
from __future__ import annotations

import importlib
from pathlib import Path

from scripts import render_motion_scenes
from scripts.maintenance import prune_motion_frames


def test_motion_frame_format_defaults_to_png(monkeypatch) -> None:
    monkeypatch.delenv("AGENT_MOTION_FRAME_FORMAT", raising=False)
    assert render_motion_scenes.frame_format() == "png"
    assert render_motion_scenes.frame_extension("png") == "png"


def test_motion_frame_format_accepts_jpeg(monkeypatch) -> None:
    monkeypatch.setenv("AGENT_MOTION_FRAME_FORMAT", "jpeg")
    assert render_motion_scenes.frame_format() == "jpeg"
    assert render_motion_scenes.frame_extension("jpeg") == "jpg"

    monkeypatch.setenv("AGENT_MOTION_FRAME_FORMAT", "jpg")
    assert render_motion_scenes.frame_format() == "jpeg"


def test_motion_jpeg_quality_is_bounded(monkeypatch) -> None:
    monkeypatch.setenv("AGENT_MOTION_JPEG_QUALITY", "30")
    assert render_motion_scenes.jpeg_quality() == 70

    monkeypatch.setenv("AGENT_MOTION_JPEG_QUALITY", "99")
    assert render_motion_scenes.jpeg_quality() == 99

    monkeypatch.setenv("AGENT_MOTION_JPEG_QUALITY", "120")
    assert render_motion_scenes.jpeg_quality() == 100


def test_prune_motion_frames_handles_png_and_jpeg(tmp_path: Path) -> None:
    scene_dir = tmp_path / "scene01"
    scene_dir.mkdir()
    for idx in range(5):
        (scene_dir / f"frame_{idx:04d}.jpg").write_bytes(b"jpg")
    for idx in range(5, 8):
        (scene_dir / f"frame_{idx:04d}.png").write_bytes(b"png")

    total, removed = prune_motion_frames.prune_dir(scene_dir, dry_run=False)
    remaining = sorted(path.name for path in scene_dir.glob("frame_*.*"))

    assert total == 8
    assert removed == 5
    assert len(remaining) == 3
