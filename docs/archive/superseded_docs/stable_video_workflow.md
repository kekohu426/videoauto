# Stable Video Workflow

This project keeps one fixed production path for publishable videos.

## Required Path

1. `python scripts\run_agent.py plan <topic_or_article.md> <project_dir>`
2. `python scripts\run_agent.py build-scenes <project_dir>`
3. `python scripts\run_agent.py design-visuals <project_dir>`
4. `python scripts\run_agent.py render-html-frames <project_dir>`
5. `python scripts\run_agent.py build-frame-contact-sheet <project_dir>`
6. `python scripts\run_agent.py submit-review <project_dir> <base_token> [table_id]`
7. `python scripts\run_agent.py require-lark-review-pass <project_dir> [base_token table_id]`
8. `python scripts\run_agent.py generate-audio <project_dir>`
9. `python scripts\run_agent.py build-subtitles <project_dir>`
10. `python scripts\run_agent.py render-publish <project_dir>`

## Hard Rules

- Do not use legacy `full` or `full-local-draft` for publishable videos.
- Every video must pass the Feishu/Lark storyboard review gate before audio, subtitles, or final publish render.
- Default audio speed is `1.5x`; override only with explicit project need.
- Intro/outro must be present before final render.
- The default visual DNA is avocado green plus milk-yellow, with large mobile-first Chinese text.
- Old dark-blue tech styles are not part of the default publish workflow.
- Avatar lookup is limited to the current project `brand/jiejie_avatar.jpg`, global `assets/brand/jiejie_avatar.jpg`, or explicit `AGENT_AVATAR_PATH`.
- Generated frame images and motion clips must align with scene voiceover order and duration.

## Deprecated Paths

`run_agent.py full`, `run_agent.py full-local-draft`, and old demo assets are intentionally disabled or ignored because they bypass visual strategy, frame review, Lark approval, and publish-specific rendering.
