# Audio Speed Standard

## Hard Rule

All publish-grade videos use `1.5x` voiceover speed by default.

The workflow must treat the sped-up audio as the final source of truth:

1. Generate raw TTS audio into `audio/`.
2. Speed every scene audio to `1.5x` into `audio_fast/`.
3. Rewrite `working/scene_manifest.json` so each scene points to `audio_fast/`.
4. Build subtitles from the sped-up audio durations.
5. Render motion scenes from the sped-up audio durations.
6. Render the final video from the sped-up audio.

Do not build subtitles or motion clips from raw unsped audio for a publish-grade video.

## Code Defaults

`scripts/run_agent.py generate-audio <project_dir>` automatically runs:

```powershell
python scripts\generate_tts.py ...
python scripts\speed_audio_manifest.py ... 1.5
```

The default speed is controlled by:

```text
AGENT_AUDIO_SPEED=1.5
```

Temporary override:

```text
AGENT_AUDIO_SPEED=1.35
```

Emergency disable only:

```text
AGENT_DISABLE_AUDIO_SPEEDUP=1
```

Disabling speed-up is not allowed for normal video-channel publishing unless the user explicitly asks for slower narration.

## Quality Gate

After audio generation:

- `scene.audio` must point to `../audio_fast/sceneXX_x1_5.mp3`.
- `scene.audio_speed` must be `1.5`.
- `build-subtitles` must be run after `generate-audio`.
- `render-motion-scenes` must be run after `generate-audio`.
- `review-motion` must pass with no duration mismatch blockers.

