# Intro / Outro Standard

This workflow treats intro and outro as real scenes, not metadata.

Hard rules:

- Every publish-grade video must start with `scene_kind=intro`.
- Every publish-grade video must end with `scene_kind=outro`.
- Intro voiceover must start with `今天娇姐...`.
- Outro voiceover must include `公众号：娇姐话AI圈`.
- Intro/outro must be included in the Feishu review table.
- Audio, subtitles, HTML frames, motion clips, and final video must all be generated from the same final scene manifest.

Default copy:

- Intro: `今天娇姐和你聊聊：<视频主题>。`
- Outro: `更多 AI 干货，关注公众号：娇姐话AI圈。`

Workflow integration:

- `build-scenes` automatically runs `ensure_intro_outro_scenes.py`.
- Existing projects can run `python scripts\run_agent.py ensure-intro-outro <project_dir>`.
- Running the command repeatedly must not duplicate intro/outro scenes.
