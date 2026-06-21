#!/usr/bin/env python3
import json
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path


def resolve_media_path(raw_path: str, manifest_path: Path) -> Path:
    path = Path(raw_path)
    if path.is_absolute():
        return path
    return (manifest_path.parent / path).resolve()


def probe_duration(path: Path) -> float:
    ffprobe = shutil.which("ffprobe")
    if ffprobe:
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

    if path.suffix.lower() == ".wav":
        with wave.open(str(path), "rb") as wf:
            return wf.getnframes() / float(wf.getframerate())

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        proc = subprocess.run(
            [ffmpeg, "-i", str(path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="ignore",
        )
        marker = "Duration: "
        idx = proc.stderr.find(marker)
        if idx != -1:
            raw = proc.stderr[idx + len(marker) : idx + len(marker) + 11]
            h, m, s = raw.split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)

    raise RuntimeError(f"Cannot determine duration for {path}. Install ffprobe or use wav audio.")


def fmt(ts: float) -> str:
    ms = int(round(ts * 1000))
    h = ms // 3_600_000
    ms %= 3_600_000
    m = ms // 60_000
    ms %= 60_000
    s = ms // 1000
    ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def split_long_clause(clause: str, max_chars: int) -> list[str]:
    chunks: list[str] = []
    clause = clause.strip()
    while len(clause) > max_chars:
        cut = max(
            clause.rfind("，", 0, max_chars + 1),
            clause.rfind("、", 0, max_chars + 1),
            clause.rfind("；", 0, max_chars + 1),
            clause.rfind("：", 0, max_chars + 1),
            clause.rfind(",", 0, max_chars + 1),
        )
        if cut < max_chars // 2:
            cut = max_chars
            if cut < len(clause) and clause[cut - 1].isdigit() and clause[cut] in "卷册个条点线年月页倍":
                cut += 1
            if cut < len(clause) and clause[cut - 1] == " " and clause[cut] in "卷册个条点线年月页倍":
                cut += 1
        chunks.append(clause[:cut].strip(" ，、；：,.。！？"))
        clause = clause[cut:].strip(" ，、；：,.。！？")
    if clause:
        chunks.append(clause)
    return chunks


def wrap_subtitle_lines(text: str, line_limit: int = 22) -> str:
    """Keep subtitles single-line for video-channel publishing."""
    return text.strip()


def split_subtitle_text(text: str, max_chars: int = 24) -> list[str]:
    """Split subtitles into readable semantic units for short-video playback."""
    cleaned = re.sub(r"\s+", " ", text.strip())
    if not cleaned:
        return []

    sentence_parts = re.split(r"(?<=[。！？!?])\s*", cleaned)
    clauses: list[str] = []
    for sentence in sentence_parts:
        sentence = sentence.strip()
        if not sentence:
            continue
        if len(sentence) <= max_chars:
            clauses.append(sentence)
            continue

        buffer = ""
        for piece in re.split(r"(?<=[，、；：,])\s*", sentence):
            piece = piece.strip()
            if not piece:
                continue
            if buffer and len(buffer) + len(piece) <= max_chars:
                buffer += piece
            elif not buffer and len(piece) <= max_chars:
                buffer = piece
            else:
                if buffer:
                    clauses.append(buffer)
                if len(piece) <= max_chars:
                    buffer = piece
                else:
                    clauses.extend(split_long_clause(piece, max_chars))
                    buffer = ""
        if buffer:
            clauses.append(buffer)

    chunks: list[str] = []
    for clause in clauses:
        if len(clause) <= max_chars:
            chunks.append(clause)
        else:
            chunks.extend(split_long_clause(clause, max_chars))
    return [wrap_subtitle_lines(chunk) for chunk in chunks] or [cleaned]


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: build_srt.py manifest.json output.srt")
        raise SystemExit(1)

    manifest_path = Path(sys.argv[1]).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    out_path = Path(sys.argv[2])

    lines: list[str] = []
    cursor = 0.0
    idx = 1
    for scene in manifest["scenes"]:
        audio = scene.get("audio")
        if not audio:
            raise RuntimeError(f"scene {scene.get('scene_id')} missing audio path")
        dur = probe_duration(resolve_media_path(audio, manifest_path))
        start = cursor
        end = cursor + dur
        text = scene.get("subtitle_text") or scene.get("subtitle") or scene.get("voiceover", "")
        chunks = split_subtitle_text(text)
        weights = [max(len(chunk), 6) for chunk in chunks]
        total_weight = sum(weights)
        local_cursor = start
        for i, (chunk, weight) in enumerate(zip(chunks, weights)):
            chunk_duration = dur * weight / total_weight
            chunk_end = end if i == len(chunks) - 1 else local_cursor + chunk_duration
            lines.extend([str(idx), f"{fmt(local_cursor)} --> {fmt(chunk_end)}", chunk, ""])
            local_cursor = chunk_end
            idx += 1
        cursor = end

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(str(out_path))


if __name__ == "__main__":
    main()
