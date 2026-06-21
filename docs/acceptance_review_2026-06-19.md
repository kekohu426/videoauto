# Acceptance Review - 2026-06-19

## Verdict

The project is now stable enough to be used as a fixed video workflow.

The official path is:

```text
plan
-> build-scenes
-> design-visuals
-> render-html-frames
-> build-frame-contact-sheet
-> submit-review
-> require-lark-review-pass
-> generate-audio
-> build-subtitles
-> render-motion-scenes
-> review-motion
-> render-publish
```

Deprecated shortcuts are blocked:

```text
full
full-local-draft
demo
generate-images
review-visuals
render-final
```

## Validation Results

```text
python -m pytest tests -q
22 passed

python scripts\run_agent.py validate-workflow
Workflow contract: OK

python scripts\run_agent.py validate-env
OK with warning: ffprobe missing, ffmpeg fallback enabled.

python -m py_compile scripts\run_agent.py scripts\render_html_frames.py scripts\export_storyboard_to_lark_base.py video_pipeline\workflow\pipeline.py video_pipeline\quality\publish_quality.py
OK
```

## Remaining Root Structure

```text
START_HERE.md
PROJECT_STRUCTURE.md
docs/
examples/
projects/
prompts/
schemas/
scripts/
skills/
tests/
video_pipeline/
```

This root structure is intentional:

- `START_HERE.md`: human entry point.
- `PROJECT_STRUCTURE.md`: directory map.
- `docs/`: current rules plus archived historical material.
- `examples/`: small input examples for workflow tests.
- `projects/`: user video projects.
- `prompts/`: prompt references.
- `schemas/`: JSON contracts.
- `scripts/`: formal CLI scripts plus isolated legacy/research/maintenance subfolders.
- `skills/`: local skill reference.
- `tests/`: automated workflow and visual contract tests.
- `video_pipeline/`: stable package for domain, workflow, renderers, adapters, and quality gates.

## File Content Review Notes

Current source of truth:

- `scripts/run_agent.py`: the only public CLI entry.
- `video_pipeline/workflow/pipeline.py`: stable workflow orchestration.
- `video_pipeline/domain/workflow_contract.py`: fixed stage order, default visual world, default audio speed, deprecated commands.
- `video_pipeline/quality/workflow_contract_check.py`: validates hard workflow rules.
- `video_pipeline/quality/publish_quality.py`: publish quality checks.
- `scripts/render_html_frames.py`: still the main HTML renderer, partially modularized.
- `video_pipeline/renderers/html/*`: extracted HTML theme, layout, motion, text, and template helpers.

Files intentionally kept in `scripts/`:

- `brand_assets.py`: compatibility wrapper used by active render scripts.
- `visual_system_lib.py`: active shared visual strategy and template matching library.
- `export_storyboard_to_lark_base.py`: active Feishu review table exporter.
- generation, render, review, subtitle, TTS, motion, screenshot, and validation scripts used by `run_agent.py` or `pipeline.py`.

Files intentionally isolated:

- `scripts/legacy/`: historical one-off project builders and old tutorial scripts.
- `scripts/research/`: visual exploration and sample generation scripts.
- `scripts/maintenance/`: cleanup and audit utilities.
- `docs/archive/`: old reports, superseded docs, and cleanup audit history.

## Fixes Applied During This Review

- Moved `scripts/build_tutorial_preview_manifest.py` to `scripts/legacy/` because it is an old Codex tutorial script with mojibake and is not part of the current formal workflow.
- Removed stale `render-final` from Feishu review gate metadata in `scripts/export_storyboard_to_lark_base.py`.
- Cleared `__pycache__` and `.pytest_cache`.
- Extracted reusable HTML content helpers into `video_pipeline/renderers/html/content_blocks.py`.
- Added tests for content block helpers and active-source mojibake guards.
- Narrowed workflow mojibake scanning so it catches real corrupted text without flagging normal source code, tests, regexes, or type hints.
- Excluded `scripts/research` and `scripts/maintenance` from formal workflow source scanning because they are not publish-path code.
- Extracted visual system constants into `video_pipeline/domain/visual_config.py`.
- Updated active design/matching scripts to read visual constants from the domain module instead of the legacy helper file.
- Added visual configuration tests to lock the avocado cream DNA, creative page types, motion recipes, and subworld parent contract.
- Extracted storyboard/manifest helper functions into `video_pipeline/domain/storyboard.py`.
- Updated active design/matching scripts to use the storyboard domain module for manifest IO, scene normalization, title extraction, keyword extraction, and compact text.
- Added storyboard domain tests for preproduction storyboard normalization and project context helpers.
- Extracted visual matching logic into `video_pipeline/domain/visual_matching.py`.
- Updated active design, matching, creative sample, and HTML render scripts to use `visual_matching.py` directly.
- Reduced `scripts/visual_system_lib.py` to a small compatibility wrapper.
- Added visual matching tests for world/subworld selection, intent inference, template family mapping, motion recipe mapping, variants, and template-system contract.
- Split the main HTML renderer into `branding.py`, `page_templates.py`, `cover.py`, and `exporter.py`.
- Reduced `scripts/render_html_frames.py` to a thin CLI wrapper.
- Rebuilt cover defaults around the current IP and avocado cream visual DNA, removing old fixed Codex tutorial cover copy.
- Added a workflow contract guard that blocks active scripts or package code from importing the `visual_system_lib.py` compatibility wrapper.
- Fixed corrupted default TTS instructions in `scripts/generate_tts.py`.
- Split `page_templates.py` into `template_common.py`, `template_shell.py`, `template_core.py`, `template_inspection.py`, `template_content.py`, and `template_data.py`.
- Kept `page_templates.py` as a small aggregation and routing module.
- Updated creative sample and template gallery scripts to import renderer APIs from `video_pipeline.renderers.html` instead of the CLI script.
- Added a workflow contract guard that blocks active scripts from importing `render_html_frames.py` as a library.
- Extracted the large template CSS string into `template_styles.py`, reducing `template_shell.py` to the page shell only.
- Rewrote remaining test text examples and rendered-frame mojibake markers with Unicode escapes so source files stay stable on Windows consoles.

## Stability Rules Confirmed

- Default visual world is fixed to `Avocado Cream Field Manual`.
- Default audio speed is fixed to `1.5x`.
- Feishu review pass is required before audio, subtitles, and publish rendering.
- Deprecated commands are blocked.
- Main workflow does not depend on legacy scripts.
- Old dark/blue tech styles are treated as forbidden markers in the quality contract, not as approved styles.

## Remaining Risks

1. `scripts/render_html_frames.py` is now a thin CLI wrapper.
2. `scripts/visual_system_lib.py` is now only a compatibility wrapper. It can stay briefly for legacy scripts, but active workflow code is blocked from importing it.
3. `video_pipeline/renderers/html/template_styles.py` still contains all template-family CSS and can be split by CSS family later.
4. Some template modules still contain legacy fallback Chinese copy and should be cleaned carefully with screenshot review because text changes can affect output.
5. `ffprobe` is missing. Current fallback works, but installing ffprobe would improve duration and motion/audio checks.
6. Some historical references remain inside `docs/archive/`, which is acceptable because archive is not a live workflow source.

## Next Recommended Hardening

1. Continue splitting `render_html_frames.py` into `video_pipeline/renderers/html/`.
2. Move visual intent matching out of `scripts/visual_system_lib.py` into a clean package module with UTF-8 readable Chinese rules.
3. Add a script registry so every root `scripts/*.py` has an explicit status: active, wrapper, research, maintenance, or legacy.
4. Add a tiny end-to-end mock project test that runs all stages up to review gate without generating a final video.
