#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

from scripts import generate_tts
from video_pipeline.workflow import pipeline


def test_tts_parallel_writes_audio_paths_in_scene_order(tmp_path: Path, monkeypatch) -> None:
    manifest_path = tmp_path / "scene_manifest.json"
    audio_dir = tmp_path / "audio"
    manifest_path.write_text(
        json.dumps(
            {
                "scenes": [
                    {"scene_id": 2, "voiceover": "two"},
                    {"scene_id": 1, "voiceover": "one"},
                ]
            }
        ),
        encoding="utf-8",
    )

    def fake_synthesize(text: str, out_dir: Path, scene_id: int) -> Path:
        path = out_dir / f"scene{scene_id:02d}.mp3"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        return path

    monkeypatch.setattr(generate_tts, "synthesize", fake_synthesize)
    monkeypatch.setenv("AGENT_TTS_CONCURRENCY", "2")

    generate_tts.main_args = [str(manifest_path), str(audio_dir), str(manifest_path)]
    monkeypatch.setattr("sys.argv", ["generate_tts.py", str(manifest_path), str(audio_dir), str(manifest_path)])
    generate_tts.main()

    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert data["scenes"][0]["audio"].endswith("audio/scene02.mp3")
    assert data["scenes"][1]["audio"].endswith("audio/scene01.mp3")


def test_draft_manifest_uses_static_html_pngs(tmp_path: Path) -> None:
    project = tmp_path / "project"
    working = project / "working"
    html_frames = project / "html_frames"
    image_dir = project / "images" / "html_frames"
    working.mkdir(parents=True)
    html_frames.mkdir(parents=True)
    image_dir.mkdir(parents=True)
    png = image_dir / "scene01.png"
    png.write_bytes(b"png")
    manifest = working / "scene_manifest.json"
    manifest.write_text(
        json.dumps({"scenes": [{"scene_id": 1, "audio": "../audio/scene01.mp3", "motion_video": "old.mp4"}]}),
        encoding="utf-8",
    )
    (html_frames / "index.json").write_text(
        json.dumps({"rendered": [{"scene_id": 1, "png": str(png)}]}),
        encoding="utf-8",
    )

    draft = pipeline.draft_manifest_from_html_frames(project, manifest)
    data = json.loads(draft.read_text(encoding="utf-8"))

    assert data["scenes"][0]["image"].endswith("images/html_frames/scene01.png")
    assert "motion_video" not in data["scenes"][0]
