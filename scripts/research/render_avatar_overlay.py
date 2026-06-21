#!/usr/bin/env python3
import argparse
import math
import shutil
import subprocess
import sys
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


def ffmpeg_path() -> str:
    exe = shutil.which("ffmpeg")
    if not exe:
        raise RuntimeError("ffmpeg not found in PATH")
    return exe


def run(cmd: list[str]):
    subprocess.run(cmd, check=True)


def filter_path(path: Path) -> str:
    s = str(path.resolve()).replace("\\", "/")
    return s.replace(":", "\\:").replace("'", r"\'")


def decode_audio_to_wav(audio: Path, wav_path: Path):
    run([
        ffmpeg_path(), "-y", "-i", str(audio),
        "-ac", "1", "-ar", "16000", "-f", "wav", str(wav_path)
    ])


def read_rms_by_frame(wav_path: Path, fps: int, frame_count: int) -> list[float]:
    with wave.open(str(wav_path), "rb") as wf:
        rate = wf.getframerate()
        width = wf.getsampwidth()
        if width != 2:
            raise RuntimeError("Expected 16-bit PCM wav")
        samples_per_frame = max(1, int(rate / fps))
        values = []
        for _ in range(frame_count):
            raw = wf.readframes(samples_per_frame)
            if not raw:
                values.append(0.0)
                continue
            total = 0
            count = len(raw) // 2
            for i in range(0, len(raw) - 1, 2):
                sample = int.from_bytes(raw[i:i + 2], "little", signed=True)
                total += sample * sample
            rms = math.sqrt(total / max(1, count)) / 32768.0
            values.append(rms)
    if not values:
        return [0.0] * frame_count
    peak = sorted(values)[max(0, int(len(values) * 0.90) - 1)] or max(values) or 1.0
    smoothed = []
    last = 0.0
    for v in values:
        normalized = min(1.0, v / max(0.02, peak))
        last = last * 0.55 + normalized * 0.45
        smoothed.append(last)
    return smoothed[:frame_count] + [0.0] * max(0, frame_count - len(smoothed))


def crop_avatar_source(raw: Image.Image, crop_mode: str) -> Image.Image:
    w, h = raw.size
    if crop_mode == "head":
        # The Jiiejie IP avatar is a half-body illustration. For a presenter badge,
        # crop toward the head so the face remains readable on mobile video.
        left = int(w * 0.36)
        top = int(h * 0.04)
        right = int(w * 0.96)
        bottom = int(h * 0.64)
        side = min(right - left, bottom - top)
        return raw.crop((left, top, left + side, top + side))

    side = min(w, h)
    return raw.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))


def make_base_avatar(avatar_path: Path, size: int, crop_mode: str) -> Image.Image:
    raw = Image.open(avatar_path).convert("RGB")
    raw = crop_avatar_source(raw, crop_mode)
    raw = raw.resize((size, size), Image.Resampling.LANCZOS)

    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    pad = max(3, size // 48)
    draw.ellipse((pad, pad, size - pad, size - pad), fill=255)

    avatar = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    avatar.paste(raw, (0, 0), mask)

    ring = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rd.ellipse((4, 4, size - 4, size - 4), outline=(79, 112, 75, 245), width=max(6, size // 22))
    rd.ellipse((12, 12, size - 12, size - 12), outline=(255, 247, 222, 220), width=max(3, size // 60))
    return Image.alpha_composite(ring, avatar)


def render_avatar_frames(
    avatar_path: Path,
    audio: Path,
    out_dir: Path,
    duration: float,
    fps: int,
    size: int,
    crop_mode: str,
    mouth_x: float,
    mouth_y: float,
    mouth_w_ratio: float,
    mouth_min_ratio: float,
    mouth_max_ratio: float,
    mouth_cover: bool,
    mouth_mode: str,
    status_dot: bool,
):
    out_dir.mkdir(parents=True, exist_ok=True)
    frame_count = max(1, int(math.ceil(duration * fps)))
    wav_path = out_dir / "_audio.wav"
    decode_audio_to_wav(audio, wav_path)
    rms = read_rms_by_frame(wav_path, fps, frame_count)
    base = make_base_avatar(avatar_path, size, crop_mode)

    for idx in range(frame_count):
        # Make mouth motion visible even when narration is fairly compressed.
        level = min(1.0, max(0.0, (rms[idx] - 0.10) / 0.72))
        level = level ** 0.62
        t = idx / fps
        breath = 1.0 + math.sin(t * math.pi * 2 / 3.8) * 0.010
        scaled_size = max(1, int(size * breath))
        pad = max(18, size // 10)
        frame = Image.new("RGBA", (size + pad * 2, size + pad * 2), (0, 0, 0, 0))

        shadow = Image.new("RGBA", frame.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        sd.ellipse((pad - 2, pad + 2, pad + size + 2, pad + size + 6), fill=(82, 98, 68, 28))
        shadow = shadow.filter(ImageFilter.GaussianBlur(max(10, size // 18)))
        frame = Image.alpha_composite(frame, shadow)

        avatar = base.resize((scaled_size, scaled_size), Image.Resampling.LANCZOS)
        x = pad + (size - scaled_size) // 2
        y = pad + (size - scaled_size) // 2
        frame.alpha_composite(avatar, (x, y))

        draw = ImageDraw.Draw(frame)
        if mouth_mode != "none":
            mx = pad + int(size * mouth_x)
            my = pad + int(size * mouth_y)
            if mouth_cover:
                cover_w = int(size * mouth_w_ratio * 1.20)
                cover_h = int(size * mouth_max_ratio * 1.05)
                draw.rounded_rectangle(
                    (
                        mx - cover_w // 2,
                        my - cover_h // 2,
                        mx + cover_w // 2,
                        my + cover_h // 2,
                    ),
                    radius=max(5, cover_h // 3),
                    fill=(247, 169, 104, 210),
                )

            mouth_w = int(size * mouth_w_ratio)
            mouth_h = int(size * (mouth_min_ratio + level * (mouth_max_ratio - mouth_min_ratio)))
            draw.ellipse(
                (mx - mouth_w // 2, my - mouth_h // 2, mx + mouth_w // 2, my + mouth_h // 2),
                fill=(70, 36, 34, int(92 + level * 72)),
            )

        if status_dot:
            pulse = int(145 + 70 * (0.5 + 0.5 * math.sin(t * 2.5)))
            draw.ellipse(
                (pad + size - 20, pad + size - 20, pad + size + 4, pad + size + 4),
                fill=(122, 157, 111, pulse),
                outline=(255, 248, 223, 230),
                width=3,
            )
        frame.save(out_dir / f"avatar_{idx:05d}.png")


def overlay_avatar(video: Path, frames_dir: Path, output: Path, fps: int, x: int, y: int, crf: int, preset: str):
    run([
        ffmpeg_path(), "-y",
        "-i", str(video),
        "-framerate", str(fps), "-i", str(frames_dir / "avatar_%05d.png"),
        "-filter_complex", f"[1:v]format=rgba[av];[0:v][av]overlay={x}:{y}:shortest=1",
        "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
        "-c:a", "copy", "-pix_fmt", "yuv420p", str(output)
    ])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True, type=Path)
    parser.add_argument("--audio", required=True, type=Path)
    parser.add_argument("--avatar", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--temp-dir", required=True, type=Path)
    parser.add_argument("--duration", required=True, type=float)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--size", type=int, default=280)
    parser.add_argument("--x", type=int, default=740)
    parser.add_argument("--y", type=int, default=1240)
    parser.add_argument("--crf", type=int, default=18)
    parser.add_argument("--preset", default="medium")
    parser.add_argument("--crop-mode", choices=["head", "full"], default="head")
    parser.add_argument("--mouth-x", type=float, default=0.49)
    parser.add_argument("--mouth-y", type=float, default=0.58)
    parser.add_argument("--mouth-w-ratio", type=float, default=0.115)
    parser.add_argument("--mouth-min-ratio", type=float, default=0.010)
    parser.add_argument("--mouth-max-ratio", type=float, default=0.065)
    parser.add_argument("--mouth-cover", action="store_true")
    parser.add_argument("--mouth-mode", choices=["none", "inner"], default="none")
    parser.add_argument("--status-dot", action="store_true")
    args = parser.parse_args()

    if not args.avatar.exists():
        raise FileNotFoundError(args.avatar)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frames_dir = args.temp_dir / "avatar_frames"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True, exist_ok=True)
    render_avatar_frames(
        args.avatar,
        args.audio,
        frames_dir,
        args.duration,
        args.fps,
        args.size,
        args.crop_mode,
        args.mouth_x,
        args.mouth_y,
        args.mouth_w_ratio,
        args.mouth_min_ratio,
        args.mouth_max_ratio,
        args.mouth_cover,
        args.mouth_mode,
        args.status_dot,
    )
    overlay_avatar(args.video, frames_dir, args.output, args.fps, args.x, args.y, args.crf, args.preset)
    print(str(args.output))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"render_avatar_overlay failed: {exc}", file=sys.stderr)
        sys.exit(1)
