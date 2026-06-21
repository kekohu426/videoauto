# Image Skill Binding

## Bound Skill

This agent is bound to the packaged image-generation skill:

- `skills/tech-article-video-frames.skill`

## Purpose

Use this skill for all article-to-video frame generation tasks.
Do not bypass it with ad-hoc prompts unless the user explicitly requests an experimental style.

## When to call

Call this skill after:
1. article understanding
2. script compression
3. scene decomposition

Call it before:
1. speech generation
2. subtitle generation
3. final video rendering

## Scene Input Mapping

Map each scene object into the skill input like this:

- `scene_id` -> scene sequence number
- `title` / `visual_goal` -> frame role
- `voiceover` summary -> core idea
- `composition_note` -> composition
- `subtitle_keywords` -> labels
- `ip_reference_image` -> ip reference

## Expected Output Per Scene

- one 9:16 mobile-first frame image
- one reusable image prompt
- one scene usage note

## Packaging Rule

Any redistribution of this agent should include the skill file above together with the agent prompts, workflow docs, and scripts.
