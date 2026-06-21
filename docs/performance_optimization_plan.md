# Motion Render Performance Plan

This note records the first safe optimization layer after the workflow was stabilized and pushed to GitHub.

## Current Bottleneck

The slow path is `scripts/render_motion_scenes.py`.

For every HTML scene it:

1. Opens the rendered HTML in Playwright.
2. Drives `window.setProgress(progress)` frame by frame.
3. Screenshots every 1080x1920 frame to disk.
4. Encodes those frames into a motion MP4.

The expensive part is browser screenshot capture plus disk IO. Encoding is much smaller.

## Measured Baseline

On `_tmp_visual_metaphor_migration`, scene 1 at 18fps:

| Mode | Frames | Screenshot | Encode | Total | Frame bytes | Review |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| PNG | 121 | 20.955s | 1.789s | 22.744s | 37.6MB | pass |
| JPEG 92 | 121 | 6.856s | 1.227s | 8.083s | 12.5MB | pass |
| JPEG 92 + prune | 3 kept | 7.069s | 1.328s | 8.467s | 0.31MB kept | pass |

Visual diff at sampled frames had RMS around `1.1-1.5 / 255`, which is not visible at mobile review size.

## Safe Optimization Layer

Add an optional frame format switch:

```powershell
$env:AGENT_MOTION_FRAME_FORMAT = "jpeg"
$env:AGENT_MOTION_JPEG_QUALITY = "92"
```

Fallback:

```powershell
$env:AGENT_MOTION_FRAME_FORMAT = "png"
```

Review and cleanup scripts must support both PNG and JPEG frames.

## Rollout Rule

- Keep the stable branch intact.
- Implement on `perf/motion-render-io`.
- Validate on one scene first.
- Then validate a full 18-scene motion render before merging.
- Do not touch TTS, subtitles, scene manifest generation, HTML renderer semantics, or final video composition in this optimization.
