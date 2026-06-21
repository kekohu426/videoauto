#!/usr/bin/env python3
from __future__ import annotations

import importlib
from pathlib import Path

from scripts import render_motion_scenes
from scripts.maintenance import prune_motion_frames


def test_motion_frame_format_defaults_to_jpeg(monkeypatch) -> None:
    monkeypatch.delenv("AGENT_MOTION_FRAME_FORMAT", raising=False)
    assert render_motion_scenes.frame_format() == "jpeg"
    assert render_motion_scenes.frame_extension("jpeg") == "jpg"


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


def test_motion_reuse_rejects_stale_html(tmp_path: Path) -> None:
    html = tmp_path / "scene01.html"
    video = tmp_path / "scene01_motion.mp4"
    html.write_text("newer", encoding="utf-8")
    video.write_bytes(b"x" * 60_000)
    import os

    new = video.stat().st_mtime + 10
    os.utime(html, (new, new))

    assert not render_motion_scenes.motion_is_reusable(
        {"motion_video": str(video)},
        html,
        None,
        [],
    )


def test_motion_reuse_accepts_existing_clip_without_duration(tmp_path: Path) -> None:
    html = tmp_path / "scene01.html"
    video = tmp_path / "scene01_motion.mp4"
    html.write_text("older", encoding="utf-8")
    video.write_bytes(b"x" * 60_000)
    old = video.stat().st_mtime + 10
    import os

    os.utime(video, (old, old))

    assert render_motion_scenes.motion_is_reusable(
        {"motion_video": str(video)},
        html,
        None,
        [],
    )


def test_render_scene_frames_passes_audio_seconds_to_html_timeline(tmp_path: Path) -> None:
    class FakePage:
        def __init__(self) -> None:
            self.evaluations = []

        def goto(self, *_args, **_kwargs) -> None:
            return None

        def evaluate(self, expression, arg=None):
            self.evaluations.append((expression, arg))
            return None

        def screenshot(self, **kwargs) -> None:
            Path(kwargs["path"]).write_bytes(b"jpg")

    html = tmp_path / "scene01.html"
    html.write_text("<html></html>", encoding="utf-8")
    page = FakePage()

    count = render_motion_scenes.render_scene_frames(
        page,
        html,
        tmp_path / "frames",
        duration=2.0,
        fps=2,
        freeze_after=None,
        fmt="jpeg",
        quality=92,
    )

    assert count == 4
    assert any("setMotionTimelineDuration" in str(expr) and arg == 2.0 for expr, arg in page.evaluations)
    timeline_calls = [
        arg
        for expr, arg in page.evaluations
        if "setTimelineTime" in str(expr) and isinstance(arg, dict)
    ]
    assert timeline_calls
    assert timeline_calls[0]["duration"] == 2.0
    assert timeline_calls[-1]["elapsed"] > timeline_calls[0]["elapsed"]
