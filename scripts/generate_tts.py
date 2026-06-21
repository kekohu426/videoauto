#!/usr/bin/env python3
import json
import math
import os
import asyncio
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

DEFAULT_OPENAI_MODEL = os.getenv('AGENT_TTS_MODEL', 'gpt-4o-mini-tts')
DEFAULT_OPENAI_VOICE = os.getenv('AGENT_TTS_VOICE', 'coral')
DEFAULT_EDGE_VOICE = os.getenv('AGENT_EDGE_TTS_VOICE', 'zh-CN-XiaoxiaoNeural')
DEFAULT_EDGE_RATE = os.getenv('AGENT_TTS_RATE', '+0%')
DEFAULT_EDGE_PITCH = os.getenv('AGENT_TTS_PITCH', '+0Hz')
DEFAULT_TTS_PROVIDER = os.getenv('AGENT_TTS_PROVIDER', 'auto').lower()
DEFAULT_TTS_INSTRUCTIONS = os.getenv(
    'AGENT_TTS_INSTRUCTIONS',
    '用自然、清晰、亲切的中文口播语气朗读，节奏稳定，适合视频号发布。'
)


def tts_concurrency() -> int:
    try:
        return max(1, int(os.getenv('AGENT_TTS_CONCURRENCY', '3') or '3'))
    except ValueError:
        return 3

def estimate_duration(text: str) -> float:
    chinese_chars = sum(1 for ch in text if '\u4e00' <= ch <= '\u9fff')
    other_chars = max(0, len(text) - chinese_chars)
    return max(2.4, chinese_chars / 4.8 + other_chars / 12.0)


def write_silence(path: Path, seconds: float, sample_rate: int = 24000):
    frames = int(math.ceil(seconds * sample_rate))
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(b'\x00\x00' * frames)


def openai_tts(text: str, output: Path) -> bool:
    if not os.getenv('OPENAI_API_KEY'):
        return False
    try:
        from openai import OpenAI

        output.parent.mkdir(parents=True, exist_ok=True)
        client = OpenAI()
        kwargs = {
            'model': DEFAULT_OPENAI_MODEL,
            'voice': DEFAULT_OPENAI_VOICE,
            'input': text,
        }
        try:
            response = client.audio.speech.create(
                **kwargs,
                instructions=DEFAULT_TTS_INSTRUCTIONS,
                response_format='mp3',
            )
        except TypeError:
            response = client.audio.speech.create(
                **kwargs,
                response_format='mp3',
            )
        response.stream_to_file(output)
        return output.exists() and output.stat().st_size > 1024
    except Exception as exc:
        print(f'Warning: OpenAI TTS failed for {output.name}: {exc}', file=sys.stderr)
        return False


async def _edge_tts_async(text: str, output: Path) -> bool:
    import edge_tts

    output.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(
        text,
        DEFAULT_EDGE_VOICE,
        rate=DEFAULT_EDGE_RATE,
        pitch=DEFAULT_EDGE_PITCH,
    )
    await communicate.save(str(output))
    return output.exists() and output.stat().st_size > 1024


def edge_tts(text: str, output: Path) -> bool:
    try:
        return asyncio.run(_edge_tts_async(text, output))
    except Exception as exc:
        print(f'Warning: Edge TTS failed for {output.name}: {exc}', file=sys.stderr)
        return False


def windows_tts(text: str, output: Path) -> bool:
    ps = f"""
Add-Type -AssemblyName System.Speech
$speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer
try {{
  $speaker.SelectVoice('Microsoft Huihui Desktop')
}} catch {{}}
$speaker.Rate = -1
$speaker.Volume = 100
$speaker.SetOutputToWaveFile('{str(output).replace("'", "''")}')
$speaker.Speak('{text.replace("'", "''")}')
$speaker.Dispose()
"""
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(['powershell', '-NoProfile', '-Command', ps], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return output.exists() and output.stat().st_size > 44
    except Exception:
        return False


def synthesize(text: str, audio_dir: Path, scene_id: int) -> Path:
    providers = []
    if DEFAULT_TTS_PROVIDER == 'auto':
        providers = ['openai', 'edge', 'windows']
    else:
        providers = [DEFAULT_TTS_PROVIDER]

    for provider in providers:
        if provider == 'openai':
            output = audio_dir / f'scene{scene_id:02d}.mp3'
            if openai_tts(text, output):
                return output
        elif provider == 'edge':
            output = audio_dir / f'scene{scene_id:02d}.mp3'
            if edge_tts(text, output):
                return output
        elif provider == 'windows':
            output = audio_dir / f'scene{scene_id:02d}.wav'
            if windows_tts(text, output):
                return output
        elif provider == 'silent':
            break
        else:
            print(f'Warning: unknown TTS provider {provider}; skipping', file=sys.stderr)

    output = audio_dir / f'scene{scene_id:02d}.wav'
    write_silence(output, estimate_duration(text))
    return output


def main():
    if len(sys.argv) != 4:
        print('Usage: generate_tts.py <manifest.json> <audio_dir> <output_manifest.json>')
        raise SystemExit(1)
    manifest_path = Path(sys.argv[1]).resolve()
    audio_dir = Path(sys.argv[2]).resolve()
    output_manifest = Path(sys.argv[3]).resolve()
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))

    scenes = manifest['scenes']
    max_workers = min(tts_concurrency(), max(1, len(scenes)))
    results: dict[int, Path] = {}
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = {
            pool.submit(synthesize, scene.get('voiceover', ''), audio_dir, int(scene['scene_id'])): index
            for index, scene in enumerate(scenes)
        }
        for future in as_completed(futures):
            results[futures[future]] = future.result()

    for index, scene in enumerate(scenes):
        audio = results[index]
        scene['audio'] = Path(os.path.relpath(audio, output_manifest.parent)).as_posix()

    output_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(str(output_manifest))


if __name__ == '__main__':
    main()
