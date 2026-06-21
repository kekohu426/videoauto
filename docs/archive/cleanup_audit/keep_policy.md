# vedioauto Keep Policy

## Always Keep
- Source workflow code: `scripts/`, `schemas/`, `skills/`, `prompts/`, `templates/`, `config/`, `bindings/`, `assets/`.
- Original project inputs: `input/`, `raw/`, `brand/`.
- Reproducibility files: `working/*.json`, `html_frames/`, `images/html_frames/`.
- Publishing files: `delivery/*.mp4`, `cover/`, `audio/`, `subtitles/`.

## Safe To Regenerate And Clean
- `motion_frames/`: sampled PNG frames from motion rendering.
- `video/temp*` and `video/html_frame_temp*`: scene-level temporary MP4/concat directories.
- `delivery/qc_frames/` and delivery `*_qc` folders: extracted QC frames.
- `scripts/__pycache__/`: Python bytecode cache.

## Review Before Deleting
- Old final videos in `delivery/`.
- Historical demo projects.
- Visual research reports and sample packs.
- Any file marked `unknown_review_needed` in `file_inventory_full.csv`.
