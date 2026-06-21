#!/usr/bin/env python3
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def ffmpeg_path() -> str:
    exe = shutil.which("ffmpeg")
    if not exe:
        raise RuntimeError("ffmpeg not found in PATH")
    return exe


def resolve_media_path(raw_path: str, manifest_path: Path) -> Path:
    path = Path(raw_path)
    if path.is_absolute():
        return path
    return (manifest_path.parent / path).resolve()


def atempo_chain(speed: float) -> str:
    factors = []
    remaining = speed
    while remaining > 2.0:
        factors.append(2.0)
        remaining /= 2.0
    while remaining < 0.5:
        factors.append(0.5)
        remaining /= 0.5
    factors.append(remaining)
    return ",".join(f"atempo={factor:.6g}" for factor in factors)


def main() -> None:
    if len(sys.argv) != 5:
        print("Usage: speed_audio_manifest.py <manifest.json> <audio_dir> <output_manifest.json> <speed>")
        raise SystemExit(1)

    manifest_path = Path(sys.argv[1]).resolve()
    audio_dir = Path(sys.argv[2]).resolve()
    output_manifest = Path(sys.argv[3]).resolve()
    speed = float(sys.argv[4])
    if speed <= 0:
        raise ValueError("speed must be positive")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    audio_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg = ffmpeg_path()
    filt = atempo_chain(speed)

    for scene in manifest["scenes"]:
        raw_audio = scene.get("audio")
        if not raw_audio:
            raise RuntimeError(f"scene {scene.get('scene_id')} missing audio")
        src = resolve_media_path(raw_audio, manifest_path)
        sid = int(scene["scene_id"])
        out = audio_dir / f"scene{sid:02d}_x{str(speed).replace('.', '_')}.mp3"
        subprocess.run(
            [
                ffmpeg,
                "-y",
                "-i",
                str(src),
                "-filter:a",
                filt,
                "-vn",
                "-c:a",
                "libmp3lame",
                "-q:a",
                "3",
                str(out),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        scene["audio"] = Path(os.path.relpath(out, output_manifest.parent)).as_posix()
        scene["audio_speed"] = speed

    output_manifest.parent.mkdir(parents=True, exist_ok=True)
    output_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(output_manifest))


if __name__ == "__main__":
    main()
