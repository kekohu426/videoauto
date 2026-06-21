# Motion Rendering Standard

Date: 2026-06-17

This standard is now part of the production video workflow.

## Core Rule

```text
HTML page = final stable layout
Static PNG = complete hold frame
Motion MP4 = renderer drives setProgress(0..1)
```

## Deprecated

The old CSS self-running animation model is deprecated.

Do not use:

- infinite whole-page drift
- looping body text animation
- flashing or pulsing main content
- `document.getAnimations()` as the motion sampling mechanism
- HTML pages that loop through states by themselves

## Approved Motion Model

Motion is timeline-driven by the renderer.

Required behavior:

- First frame must contain the title and at least the first meaningful point.
- Rows, evidence cards, steps, and callouts reveal once.
- The final 35%-40% of the scene holds the complete readable frame.
- Core text must stay outside the subtitle safe zone.
- Motion must support phone-first readability on 1080x1920 vertical video.

## Production Integration

`render_html_frames.py` now emits:

- `prepareStaticFrame()`
- `prepareMotionTimeline()`
- `setProgress(progress)`

`render_motion_scenes.py` now samples the HTML by calling:

```js
prepareMotionTimeline()
setProgress(0..1)
```

`render-final` and `render-publish` automatically generate motion clips when:

```text
html_frames/index.json
```

exists in the project.

## Approved Template Patterns

Checklist:

```text
first row visible -> later rows reveal one by one -> all rows hold
```

Data Story:

```text
big number visible -> evidence cards reveal -> conclusion holds
```

Inspection:

```text
screenshot stays stable -> focus layer appears -> one annotation or magnifier appears -> complete frame holds
```

Approved Inspection variants:

- A Stable Screenshot Spotlight: keep the real screenshot fixed and reveal the focus tag, highlight box, and one short explanation.
- B Magnifier Callout: keep the real screenshot fixed, reveal one highlight box, then reveal one enlarged detail window and one explanation card.
- C Annotation Layer Reveal: keep the real screenshot fixed and reveal numbered annotation chips one by one.

Inspection quality rules:

- Never animate the screenshot body itself in production.
- Do not loop highlights, scanlines, or text after the first reveal.
- One screenshot scene should explain one menu area or one UI idea only.
- Private paths, personal project names, taskbar content, and unreadable desktop clutter must be cropped, blurred, or avoided before production.
- Final hold frame must still be clear on a phone screen after video platform compression.

## Quality Gate

Before a motion pattern becomes a reusable workflow default, it must pass:

- no flashing
- no looping main content
- no text unreadable on first frame
- final hold frame is screenshot-worthy
- subtitle safe area is preserved
- mobile screenshot review passes
