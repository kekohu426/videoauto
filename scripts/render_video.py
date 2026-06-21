#!/usr/bin/env python3
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

from brand_assets import find_avatar_asset

COMMON_FONT_CANDIDATES = {
    'Windows': [
        r'C:\\Windows\\Fonts\\msyh.ttc',
        r'C:\\Windows\\Fonts\\msyhbd.ttc',
        r'C:\\Windows\\Fonts\\simhei.ttf',
        r'C:\\Windows\\Fonts\\simsun.ttc'
    ],
    'Linux': [
        '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
        '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
    ],
    'Darwin': [
        '/System/Library/Fonts/PingFang.ttc',
        '/System/Library/Fonts/STHeiti Light.ttc'
    ]
}


def choose_font() -> str | None:
    env_font = os.getenv('AGENT_FONT')
    if env_font and Path(env_font).exists():
        return str(Path(env_font))
    for cand in COMMON_FONT_CANDIDATES.get(platform.system(), []):
        if Path(cand).exists():
            return cand
    return None


def ffmpeg_path() -> str:
    exe = shutil.which('ffmpeg')
    if not exe:
        raise RuntimeError('ffmpeg not found in PATH')
    return exe


def probe_duration(path: Path) -> float:
    ffprobe = shutil.which('ffprobe')
    if ffprobe:
        out = subprocess.check_output([
            ffprobe, '-v', 'error', '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1', str(path)
        ], text=True).strip()
        return float(out)

    proc = subprocess.run(
        [ffmpeg_path(), '-hide_banner', '-i', str(path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8',
        errors='ignore',
    )
    match = re.search(r'Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)', proc.stderr)
    if not match:
        raise RuntimeError(f'Cannot determine duration for {path}')
    return int(match.group(1)) * 3600 + int(match.group(2)) * 60 + float(match.group(3))


def resolve_media_path(raw_path: str, manifest_path: Path) -> Path:
    path = Path(raw_path)
    if path.is_absolute():
        return path
    return (manifest_path.parent / path).resolve()


def filter_path(path: Path) -> str:
    s = str(path.resolve()).replace('\\', '/')
    s = s.replace(':', '\\:').replace("'", r"\'")
    return s


def escape_drawtext(text: str) -> str:
    return (
        text
        .replace('\\', r'\\')
        .replace(':', r'\:')
        .replace("'", r"\'")
        .replace('%', r'\%')
        .replace('\n', ' ')
    )


def scene_filter(scene: dict, font: str | None) -> str:
    if os.getenv("AGENT_DISABLE_KEN_BURNS", "1").lower() in {"1", "true", "yes", "on"}:
        vf = "scale=1080:1920:flags=lanczos,format=yuv420p"
    else:
        vf = (
            "scale=1134:2016:force_original_aspect_ratio=increase:flags=lanczos,"
            "crop=1080:1920:"
            "x='(iw-ow)/2+sin(t*0.20)*(iw-ow)*0.20':"
            "y='(ih-oh)/2+cos(t*0.16)*(ih-oh)*0.18',"
            "format=yuv420p"
        )
    overlay_texts = [str(x).strip() for x in scene.get('overlay_texts', []) if str(x).strip()]
    if not overlay_texts or not font:
        return vf
    y = 150
    for raw in overlay_texts[:3]:
        text = escape_drawtext(raw[:56])
        vf += (
            f",drawtext=fontfile='{filter_path(Path(font))}':text='{text}':"
            "fontcolor=#222222:fontsize=30:box=1:boxcolor=white@0.82:boxborderw=14:"
            f"x=(w-text_w)/2:y={y}"
        )
        y += 62
    return vf


def motion_scene_path(scene: dict, manifest_path: Path) -> Path | None:
    if os.getenv("AGENT_DISABLE_MOTION_VIDEO", "").lower() in {"1", "true", "yes", "on"}:
        return None
    raw = scene.get("motion_video")
    if raw:
        path = resolve_media_path(str(raw), manifest_path)
        return path if path.exists() else None
    project = manifest_path.parent.parent
    sid = int(scene.get("scene_id") or 0)
    if sid:
        candidate = project / "video" / "motion_scenes" / f"scene{sid:02d}_motion.mp4"
        if candidate.exists():
            return candidate
    return None


def avatar_overlay_enabled() -> bool:
    return os.getenv("AGENT_AVATAR_OVERLAY", "").lower() in {"1", "true", "yes", "on"}


def find_avatar_path(project: Path) -> Path | None:
    return find_avatar_asset(project)


def run(cmd: list[str]):
    subprocess.run(cmd, check=True)


def try_run(cmd: list[str]) -> bool:
    return subprocess.run(cmd).returncode == 0


def env_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def env_preset(name: str, default: str) -> str:
    return os.getenv(name, default).strip() or default


def maybe_sharpen(vf: str) -> str:
    if os.getenv("AGENT_VIDEO_SHARPEN", "").lower() not in {"1", "true", "yes", "on"}:
        return vf
    return vf + ",unsharp=5:5:0.55:3:3:0.25"


def main():
    if len(sys.argv) != 5:
        print('Usage: render_video.py manifest.json subtitles.srt output.mp4 temp_dir')
        sys.exit(1)

    manifest_path = Path(sys.argv[1]).resolve()
    srt_path = Path(sys.argv[2]).resolve()
    output_path = Path(sys.argv[3]).resolve()
    temp_dir = Path(sys.argv[4]).resolve()
    temp_dir.mkdir(parents=True, exist_ok=True)

    ffmpeg = ffmpeg_path()
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    signature = manifest.get('signature', '娇姐姐玩AI')
    escaped_signature = signature.replace("'", r"\'")
    font = choose_font()
    project_dir = manifest_path.parent.parent
    avatar_path = find_avatar_path(project_dir) if avatar_overlay_enabled() else None
    scene_crf = env_int("AGENT_VIDEO_SCENE_CRF", 18)
    concat_crf = env_int("AGENT_VIDEO_CONCAT_CRF", 18)
    final_crf = env_int("AGENT_VIDEO_FINAL_CRF", 16)
    scene_preset = env_preset("AGENT_VIDEO_SCENE_PRESET", "medium")
    concat_preset = env_preset("AGENT_VIDEO_CONCAT_PRESET", "medium")
    final_preset = env_preset("AGENT_VIDEO_FINAL_PRESET", "slow")

    scene_files = []
    motion_used = 0
    static_used = 0
    static_fallback_scenes = []
    for i, scene in enumerate(manifest['scenes'], start=1):
        audio = resolve_media_path(scene['audio'], manifest_path)
        duration = probe_duration(audio)
        scene_out = temp_dir / f'scene{i:02d}.mp4'
        motion = motion_scene_path(scene, manifest_path)
        if motion:
            motion_used += 1
            vf = (
                "scale=1080:1920,"
                f"tpad=stop_mode=clone:stop_duration={max(duration, 1):.3f},"
                f"trim=duration={duration:.3f},"
                "format=yuv420p"
            )
            vf = maybe_sharpen(vf)
            run([
                ffmpeg, '-y', '-i', str(motion), '-i', str(audio),
                '-t', f'{duration:.3f}',
                '-vf', vf,
                '-c:v', 'libx264', '-preset', scene_preset, '-crf', str(scene_crf),
                '-c:a', 'aac', '-b:a', '128k', '-r', '30', str(scene_out)
            ])
        else:
            static_used += 1
            static_fallback_scenes.append(int(scene.get("scene_id") or i))
            img = resolve_media_path(scene['image'], manifest_path)
            vf = maybe_sharpen(scene_filter(scene, font))
            run([
                ffmpeg, '-y', '-loop', '1', '-i', str(img), '-i', str(audio),
                '-t', f'{duration:.3f}',
                '-c:v', 'libx264', '-tune', 'stillimage',
                '-vf', vf,
                '-preset', scene_preset, '-crf', str(scene_crf),
                '-c:a', 'aac', '-b:a', '128k', '-shortest', '-r', '30', str(scene_out)
            ])
        if avatar_path:
            avatar_out = temp_dir / f"scene{i:02d}_avatar.mp4"
            run([
                sys.executable, str(Path(__file__).resolve().parent / "render_avatar_overlay.py"),
                "--video", str(scene_out),
                "--audio", str(audio),
                "--avatar", str(avatar_path),
                "--output", str(avatar_out),
                "--temp-dir", str(temp_dir / f"scene{i:02d}_avatar_work"),
                "--duration", f"{duration:.3f}",
                "--fps", os.getenv("AGENT_AVATAR_FPS", "30"),
                "--size", os.getenv("AGENT_AVATAR_SIZE", "280"),
                "--x", os.getenv("AGENT_AVATAR_X", "740"),
                "--y", os.getenv("AGENT_AVATAR_Y", "1240"),
                "--crf", str(scene_crf),
                "--preset", scene_preset,
            ])
            scene_out = avatar_out
        scene_files.append(scene_out)

    total_scenes = motion_used + static_used
    print(
        f"render_video motion summary: motion={motion_used}/{total_scenes}, "
        f"static_fallback={static_used}"
    )
    if static_fallback_scenes:
        print("static fallback scenes: " + ", ".join(f"{sid:02d}" for sid in static_fallback_scenes))
    if avatar_overlay_enabled():
        print(f"avatar overlay: {'enabled ' + str(avatar_path) if avatar_path else 'enabled but avatar not found'}")

    concat = temp_dir / 'concat.txt'
    concat_lines = []
    for p in scene_files:
        concat_path = str(p).replace('\\', '/').replace("'", r"'\''")
        concat_lines.append(f"file '{concat_path}'\n")
    concat.write_text(''.join(concat_lines), encoding='utf-8')
    merged = temp_dir / 'merged.mp4'
    if not try_run([
        ffmpeg, '-y', '-f', 'concat', '-safe', '0', '-i', str(concat),
        '-c', 'copy',
        str(merged)
    ]):
        run([
            ffmpeg, '-y', '-f', 'concat', '-safe', '0', '-i', str(concat),
            '-c:v', 'libx264', '-preset', concat_preset, '-crf', str(concat_crf),
            '-c:a', 'aac', '-b:a', '128k',
            str(merged)
        ])

    subtitle_style = os.getenv(
        "AGENT_SUBTITLE_FORCE_STYLE",
        (
            "FontName=Microsoft YaHei,Bold=0,FontSize=8,"
            "PrimaryColour=&H00FFFFFF,"
            "BackColour=&H553F5F37,OutlineColour=&H553F5F37,"
            "BorderStyle=3,Outline=5,Shadow=0,"
            "Alignment=2,MarginV=48"
        ),
    )
    subtitle_filter = f"subtitles='{filter_path(srt_path)}':force_style='{subtitle_style}'"
    vf = maybe_sharpen(subtitle_filter)

    run([
        ffmpeg, '-y', '-i', str(merged), '-vf', vf,
        '-c:v', 'libx264', '-preset', final_preset, '-crf', str(final_crf),
        '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(output_path)
    ])
    print(str(output_path))

    upload_bitrate = os.getenv("AGENT_UPLOAD_BITRATE", "").strip()
    if os.getenv("AGENT_SKIP_UPLOAD_VARIANT", "").lower() in {"1", "true", "yes", "on"}:
        upload_bitrate = ""
    if upload_bitrate:
        upload_path = output_path.with_name(f"{output_path.stem}_upload{output_path.suffix}")
        run([
            ffmpeg, '-y', '-i', str(output_path),
            '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.2',
            '-preset', env_preset("AGENT_UPLOAD_PRESET", "slow"),
            '-b:v', upload_bitrate, '-minrate', upload_bitrate, '-maxrate', upload_bitrate,
            '-bufsize', os.getenv("AGENT_UPLOAD_BUFSIZE", "12000k"),
            '-x264-params', 'nal-hrd=cbr:force-cfr=1',
            '-pix_fmt', 'yuv420p', '-r', '30',
            '-c:a', 'aac', '-b:a', os.getenv("AGENT_UPLOAD_AUDIO_BITRATE", "192k"),
            '-movflags', '+faststart', str(upload_path)
        ])
        print(str(upload_path))


if __name__ == '__main__':
    main()
