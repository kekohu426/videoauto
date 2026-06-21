# Workflow Test Plan

Run these tests after workflow, visual, review, audio, subtitle, or render changes.

## Fast Checks

```powershell
python scripts\run_agent.py validate-env
python scripts\run_agent.py validate-workflow
python -m pytest tests -q
```

## What Is Covered

- Project initialization creates the fixed directory contract.
- Deprecated `full` and `full-local-draft` cannot produce publishable videos.
- Each workflow stage fails clearly when its required inputs are missing.
- Audio, subtitles, and publish render are blocked until the Lark review gate is configured and passed.
- HTML visual constants keep the default avocado cream visual DNA.
- Motion recipes are bounded to approved one-time reveal patterns.
- Screenshot scale is bounded for stable high-resolution output.

## Not Covered By Fast Checks

- Real Feishu upload and review sync.
- Real TTS generation.
- Full HTML frame screenshot rendering.
- Full motion clip rendering.
- Final MP4 assembly.

Those should be run only when intentionally testing an end-to-end video project.
