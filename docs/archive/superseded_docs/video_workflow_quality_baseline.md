# Video Workflow Quality Baseline

This baseline records the production rules validated by the approved
`ai_video_agent_workflow_article` video. Future publish-grade videos should use
these defaults unless the user explicitly asks for a different direction.

## Approved Visual DNA

- Default visual world: `Avocado Cream Field Manual`.
- Palette: avocado green, warm cream, milk-yellow, dark readable ink.
- Avoid: dark blue tech dashboards, generic AI gradients, tiny low-contrast text,
  decorative clutter, old cyber UI styling.
- Account IP: keep `娇姐姐玩AI` visible in the upper-left area.
- Right-top page indicator may stay; remove unexplained role labels and filler
  metadata.

## Mobile-First Page Rules

- Render at 1080x1920, with high-resolution screenshots via
  `AGENT_SCREENSHOT_SCALE=3` by default.
- Use large body text and short content blocks.
- Reserve bottom subtitle/UI safety space; do not place key content at the
  bottom.
- Use high contrast between text and background.
- Each page should carry one clear viewing reason and be understandable as a
  screenshot.

## Motion Rules

- Motion is not decorative webpage looping. It must behave like a narrated PPT.
- Scene motion duration is paced to the scene voiceover duration.
- Unspoken content starts hidden, not blurred or greyed.
- Elements reveal once, in sequence, then settle into a stable hold frame.
- Motion clips are preferred in final render; static image fallback should be
  visible in render logs and treated as a quality issue for publish-grade work.

## Formal Publish Workflow

Use:

```powershell
python scripts\run_agent.py full-from-plan <project_dir>
```

The formal path now runs:

```text
build-scenes
-> design-visuals
-> render-html-frames
-> build-frame-contact-sheet
-> review-frames
-> generate-audio
-> build-subtitles
-> render-motion-scenes
-> review-motion
-> render-publish
```

Keep `full` only as a quick draft path.

## Human Review Gate

When a Feishu/Lark storyboard table is configured, audio, subtitles, and final
render require review pass before continuing.

The user should be shown:

- static frame contact sheet
- rendered PNGs if needed
- motion mobile contact sheet
- motion clips for uncertain pages

## Required Quality Signals

- `working/visual_review.json` exists and has no blockers.
- `working/motion_review.json` exists and has no blockers.
- `delivery/frame_contact_sheet.png` exists for page review.
- `delivery/motion_mobile_contact_sheet.jpg` exists for phone-style motion review.
- Final render log should report all or nearly all scenes using motion clips.
- Publish version should be generated through `render-publish` for sharper upload.
