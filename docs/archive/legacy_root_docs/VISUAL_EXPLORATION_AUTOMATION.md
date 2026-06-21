# Visual Exploration Automation

## Goal

Every run acts as a small visual R&D loop for the video workflow.

The goal is not to generate a finished user video. The goal is to discover, test, and document better visual systems for future videos:

- More refined HTML/CSS frame design.
- More diverse template families.
- Better phone-first readability for 视频号.
- Experimental animation ideas that serve information.
- Reusable insights that can be folded back into the production workflow.

## Run Cadence

Recommended cadence:

```text
Every 2 hours
```

Current Codex automation:

```text
Name: 视频视觉研发探索
Cadence: every 2 hours
Workspace: D:/codexapp/vedioauto
Entry command: python scripts/run_agent.py visual-research-loop
```

Manual run:

```powershell
python scripts\run_agent.py visual-research-loop
```

Each run should create a timestamped output folder:

```text
output/visual_research_runs/YYYYMMDD_HHMM/
```

## Output Requirements

Each run should produce:

```text
research_report.md
design_ideas.json
motion_experiments.md
template_candidates.json
contact_sheet.png
```

Optional, when practical:

```text
sample01.html
sample01.png
sample02.html
sample02.png
...
```

## Research Sources

The automation may search current open-source projects, design examples, and animation libraries.

Seed references worth revisiting:

- reveal.js: HTML presentation framework.
- Slidev: Markdown/Vue presentation slides.
- Remotion: React-based programmatic video.
- Motion Canvas: programmatic motion graphics.
- Marp: Markdown presentation ecosystem.
- Spectacle: React presentation framework.
- WebSlides / Impress.js style HTML presentations.
- CSS animation pattern libraries.
- SVG / Canvas animation examples.
- Data storytelling and scrollytelling examples.

## Exploration Method

Each run should choose one narrow exploration goal, for example:

- "Can list items appear one-by-one like dynamic PPT without looping?"
- "How can a static card become a 3-phase scene: enter, reveal, hold?"
- "Can we design a product-review template that does not look like generic AI PPT?"
- "What animation language suits reading/book videos?"
- "How to use masks, crop windows, or spotlight reveals while keeping text readable?"
- "How can data pages feel premium without tiny charts?"

Then:

1. Research 2-5 references or ideas.
2. Extract concrete reusable design patterns.
3. Create 3-5 visual or motion template candidates.
4. Generate a contact sheet if possible.
5. Score each candidate:
   - mobile readability
   - screenshot value
   - visual freshness
   - implementation difficulty
   - risk of AI-template feeling
   - animation usefulness
6. Recommend what should be promoted into the main workflow.

## Animation Exploration Rules

Animation is useful only when it improves comprehension.

Preferred experimental directions:

- Sequential reveal of list rows.
- Highlight line moving to the current spoken point.
- Masked wipe for before/after comparisons.
- Spotlight zoom on one UI area while screenshot remains stable.
- Timeline node activation.
- Card stack reordering.
- Route/path drawing.
- Number counter with final hold state.
- One-time entry animation, no looping.

Avoid:

- Whole-page flashing.
- Infinite looping on all elements.
- Text moving while user needs to read it.
- Animation that hides key information in the first 0.5s.
- Tiny decorative particles.

## Promotion Criteria

A pattern can be added to the production workflow only if:

- It looks good on a 1080x1920 phone screenshot.
- It keeps subtitles clear.
- It can be rendered deterministically by HTML/CSS/Playwright/FFmpeg.
- It has a stable first frame.
- It has a readable hold state.
- It is meaningfully different from existing templates.

## Current Design Direction

The active account style favors:

- Avocado + warm cream palette.
- Phone-first large type.
- Clean editorial layouts.
- IP avatar in the top-left.
- Strong hierarchy, low clutter.
- Topic-specific subworlds:
  - Reading Journal
  - Tech Manual
  - Product Lab
  - Data Story
  - Editorial Opinion

The automation should continue expanding these subworlds, not replace them randomly.

## Promotion Gate

Exploration output is never merged into the production workflow automatically.

Hard rules:

- The automation may create reports, samples, candidate templates, and promotion proposals.
- It must not overwrite production templates, rendering scripts, subtitle logic, or the main video-generation pipeline.
- A visual idea can enter the main workflow only after the user reviews the output and explicitly confirms adoption in the active thread.
- If a run discovers a promising pattern, it should write a proposal instead of applying it.

The current approved production motion standard is documented in:

```text
MOTION_RENDERING_STANDARD.md
```

New animation ideas from exploration must compare themselves against this standard. They should not reintroduce looping page motion, flashing content, or CSS self-running animation.

## Proactive Reporting

After every scheduled run, the automation should actively report the result to the user.

The report should include:

```text
1. Timestamped output directory
2. contact_sheet.png path
3. 3-5 key design findings
4. Motion / animation findings
5. Risks or quality issues
6. Recommendation:
   - keep exploring
   - user review needed
   - proposed for adoption
```
