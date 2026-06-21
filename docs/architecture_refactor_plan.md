# Architecture Refactor Plan

## Current Problem

The project works, but its architecture still feels unstable because production workflow code, legacy one-off scripts, research experiments, generated artifacts, and documentation are mixed together.

The biggest risks are:

- Too many runnable scripts in `scripts/` with unclear status.
- Some legacy scripts contain garbled Chinese text and should not be treated as source of truth.
- `render_html_frames.py` is too large and mixes visual DNA, template CSS, data mapping, HTML generation, and screenshot export.
- Workflow rules exist in documents and conversation history, but only part of them is enforced by code.
- Project folders were understandable to the agent but not self-explanatory to a human user.

## Target Architecture

The stable system should follow this shape:

```text
video_pipeline/
  domain/          # data contracts: scene, frame, review, visual strategy
  workflow/        # use cases: plan, build scenes, design visuals, render, review
  renderers/       # html frames, motion clips, video assembly
  adapters/        # lark, tts, image providers, filesystem
  quality/         # visual, motion, subtitle, mobile checks
  legacy/          # historical one-off scripts, not part of main flow
```

For now, this repository keeps the current `scripts/` entrypoints, but adds a workflow contract so the stable path is machine-checkable.

## Stable Boundary

Publishable videos must use:

```text
plan
build-scenes
design-visuals
render-html-frames
build-frame-contact-sheet
submit-review
require-lark-review-pass
generate-audio
build-subtitles
render-publish
```

Legacy shortcuts are deprecated and should not produce publishable videos:

```text
full
full-local-draft
demo
generate-images
review-visuals
render-final
```

## Project Directory Contract

Every project folder is initialized with the same directories and a README:

- `input`: original topic/article inputs
- `working`: planning, manifests, review state, metadata
- `raw`: raw user assets
- `raw/screenshots`: real UI screenshots
- `brand`: project-specific avatar/IP assets
- `docs`: project notes
- `html_frames`: deterministic HTML pages
- `images/html_frames`: PNG exports
- `audio`: raw TTS
- `audio_fast`: default 1.5x audio
- `subtitles`: SRT files
- `video/motion_scenes`: per-scene motion clips
- `delivery`: final review and publish outputs

## Refactor Sequence

### Phase 1: Contract Hardening

Status: implemented.

- Add `workflow_contract.py`.
- Make `init_project.py` create the full project directory contract.
- Add `validate-workflow` command.
- Keep legacy commands disabled.
- Keep avatar lookup centralized.
- Add smoke tests for workflow contract, stage gates, and HTML visual constants.

### Phase 2: Move Legacy Scripts

Status: implemented for known one-off scripts.

Move one-off scripts into `scripts/legacy/` after confirming no main command imports them.

Candidates:

- `build_sovereign_child_video.py`
- `build_sovereign_child_journal_video.py`
- `create_zztj_project_assets.py`
- `build_avocado_bill_video.py`
- `rebuild_ai_video_workflow_storyboard.py`
- `render_ai_workflow_cover.py`

### Phase 3: Split HTML Renderer

Status: started.

Break `render_html_frames.py` into:

- `visual_theme.py`: avocado/milk-yellow visual DNA
- `creative_templates.py`: template/page-type render functions
- `html_exporter.py`: Playwright screenshot export
- `frame_layout_rules.py`: mobile safe area, typography, density rules
- `render_html_frames.py`: thin CLI wrapper

Initial modules now exist under `video_pipeline/renderers/html/` for theme, layout rules, motion, template contracts, exporter settings, and renderer wrapper placement.

Implemented so far:

- Template routing moved into `video_pipeline/renderers/html/templates.py`.
- Text cleaning/escaping/clamping helpers moved into `video_pipeline/renderers/html/text_utils.py`.
- `render_html_frames.py` still owns most CSS and template HTML functions, but now uses stable contracts from the package.
- Fast tests cover visual DNA constants, motion recipes, template routing, text utilities, and workflow gates.

### Phase 4: Replace Garbled Rules

Any content matching or visual routing rule must be UTF-8 readable Chinese or English.

No garbled keyword should drive:

- content type detection
- template matching
- visual subworld selection
- review rules

### Phase 5: Workflow Tests

Add smoke tests that do not generate full videos:

- CLI command availability
- manifest schema validation
- workflow contract validation
- visual world cannot be old dark/blue tech style
- legacy commands stay disabled

## Rule

Future experiments can exist, but they must enter the main workflow only through:

1. sample generation
2. user approval
3. contract update
4. workflow validation
