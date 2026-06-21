#!/usr/bin/env python3
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.workflow import pipeline


USAGE = """
Usage:
  run_agent.py init <project_dir>
  run_agent.py validate-env
  run_agent.py validate-workflow [project_dir]
  run_agent.py validate-manifest <manifest.json>
  run_agent.py build-srt <manifest.json> <output.srt>
  run_agent.py build-cover <project_title> <output_cover_manifest.json>
  run_agent.py render <manifest.json> <subtitles.srt> <output.mp4> <temp_dir>
  run_agent.py plan <topic_or_article.md> <project_dir>
  run_agent.py status <project_dir>
  run_agent.py build-scenes <project_dir>
  run_agent.py extract-design-dna <project_dir>
  run_agent.py generate-audio <project_dir>
  run_agent.py build-subtitles <project_dir>
  run_agent.py render-publish <project_dir>
  run_agent.py render-draft <project_dir>
  run_agent.py design-visuals <project_dir>
  run_agent.py design-samples <project_dir> [--motion]
  run_agent.py generate-template-gallery <project_dir>
  run_agent.py render-html-frames <project_dir>
  run_agent.py render-motion-scenes <project_dir> [--skip-existing] [--force]
  run_agent.py build-frame-contact-sheet <project_dir>
  run_agent.py review-frames <project_dir>
  run_agent.py review-motion <project_dir>
  run_agent.py submit-review <project_dir> <base_token> [table_id] [--attach-existing]
  run_agent.py export-lark-storyboard <project_dir> <base_token> [table_id] [--attach-existing]
  run_agent.py sync-lark-review <project_dir> [base_token table_id]
  run_agent.py require-lark-review-pass <project_dir> [base_token table_id]
  run_agent.py visual-research-loop
  run_agent.py full-from-plan <project_dir>

Auxiliary:
  run_agent.py check-screenshots <project_dir>
  run_agent.py render-screenshot-scenes <project_dir>
  run_agent.py build-tutorial-preview <project_dir>

Deprecated:
  run_agent.py full <article.md> <project_dir>
  run_agent.py full-local-draft <article.md> <project_dir>
  run_agent.py demo <output_dir>
  run_agent.py generate-images <project_dir>
  run_agent.py review-visuals <project_dir>
  run_agent.py render-final <project_dir>
"""


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def deprecated_full_message() -> str:
    return (
        "The legacy full/full-local-draft shortcut is disabled because it bypasses "
        "visual strategy, frame review, Lark approval, intro/outro, and the publish render path.\n"
        "Use the fixed workflow instead:\n"
        "  python scripts\\run_agent.py plan <topic_or_article.md> <project_dir>\n"
        "  python scripts\\run_agent.py build-scenes <project_dir>\n"
        "  python scripts\\run_agent.py design-visuals <project_dir>\n"
        "  python scripts\\run_agent.py render-html-frames <project_dir>\n"
        "  python scripts\\run_agent.py build-frame-contact-sheet <project_dir>\n"
        "  python scripts\\run_agent.py submit-review <project_dir> <base_token> [table_id]\n"
        "  python scripts\\run_agent.py require-lark-review-pass <project_dir> [base_token table_id]\n"
        "  python scripts\\run_agent.py generate-audio <project_dir>\n"
        "  python scripts\\run_agent.py build-subtitles <project_dir>\n"
        "  python scripts\\run_agent.py render-publish <project_dir>"
    )


def table_arg(flags: list[str]) -> tuple[str | None, list[str]]:
    table_id = None
    if flags and not flags[0].startswith("--"):
        table_id = flags[0]
        flags = flags[1:]
    return table_id, flags


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(USAGE)
        return 1

    action = argv[0]

    if action == "init" and len(argv) == 2:
        run([sys.executable, str(BASE / "scripts/init_project.py"), argv[1]])
    elif action == "validate-env" and len(argv) == 1:
        run([sys.executable, str(BASE / "scripts/validate_environment.py")])
    elif action == "validate-workflow" and len(argv) in (1, 2):
        cmd = [sys.executable, str(BASE / "scripts/validate_workflow_contract.py")]
        if len(argv) == 2:
            cmd.append(argv[1])
        return subprocess.run(cmd).returncode
    elif action == "validate-manifest" and len(argv) == 2:
        run([sys.executable, str(BASE / "scripts/validate_manifest.py"), str(BASE / "schemas/scene_manifest.schema.json"), argv[1]])
    elif action == "build-srt" and len(argv) == 3:
        run([sys.executable, str(BASE / "scripts/build_srt.py"), argv[1], argv[2]])
    elif action == "build-cover" and len(argv) == 3:
        run([sys.executable, str(BASE / "scripts/build_cover_manifest.py"), argv[1], argv[2]])
    elif action == "render" and len(argv) == 5:
        run([sys.executable, str(BASE / "scripts/render_video.py"), argv[1], argv[2], argv[3], argv[4]])
    elif action == "plan" and len(argv) == 3:
        pipeline.plan(argv[1], argv[2])
    elif action == "status" and len(argv) == 2:
        pipeline.status(argv[1])
    elif action == "build-scenes" and len(argv) == 2:
        pipeline.build_scenes(argv[1])
    elif action == "extract-design-dna" and len(argv) == 2:
        run([sys.executable, str(BASE / "scripts/extract_design_dna.py"), argv[1]])
    elif action == "ensure-intro-outro" and len(argv) == 2:
        pipeline.ensure_intro_outro(argv[1])
    elif action == "generate-audio" and len(argv) == 2:
        pipeline.generate_audio(argv[1])
    elif action == "build-subtitles" and len(argv) == 2:
        pipeline.build_subtitles(argv[1])
    elif action == "render-publish" and len(argv) == 2:
        pipeline.render_publish(argv[1])
    elif action == "render-draft" and len(argv) == 2:
        pipeline.render_draft(argv[1])
    elif action == "design-visuals" and len(argv) == 2:
        pipeline.design_visuals(argv[1])
    elif action == "generate-template-gallery" and len(argv) == 2:
        pipeline.generate_template_gallery(argv[1])
    elif action == "design-samples" and len(argv) in (2, 3):
        pipeline.design_samples(argv[1], motion="--motion" in argv[2:])
    elif action == "render-html-frames" and len(argv) == 2:
        pipeline.render_html_frames(argv[1])
    elif action == "render-motion-scenes" and len(argv) >= 2:
        flags = argv[2:]
        if any(flag not in {"--skip-existing", "--force"} for flag in flags):
            print(USAGE)
            return 1
        pipeline.render_motion_scenes(argv[1], skip_existing="--skip-existing" in flags, force="--force" in flags)
    elif action == "build-frame-contact-sheet" and len(argv) == 2:
        pipeline.build_frame_contact_sheet(argv[1])
    elif action == "review-frames" and len(argv) == 2:
        pipeline.review_frames(argv[1])
    elif action == "review-motion" and len(argv) == 2:
        pipeline.review_motion(argv[1])
    elif action == "submit-review" and len(argv) in (3, 4, 5):
        table_id, flags = table_arg(argv[3:])
        pipeline.submit_review(argv[1], argv[2], table_id, attach_existing="--attach-existing" in flags)
    elif action == "export-lark-storyboard" and len(argv) in (3, 4, 5):
        table_id, flags = table_arg(argv[3:])
        pipeline.export_lark_storyboard(argv[1], argv[2], table_id, attach_existing="--attach-existing" in flags)
    elif action == "sync-lark-review" and len(argv) in (2, 4):
        if len(argv) == 4:
            pipeline.sync_lark_review(argv[1], argv[2], argv[3], require_pass=False)
        else:
            pipeline.sync_lark_review(argv[1], require_pass=False)
    elif action == "require-lark-review-pass" and len(argv) in (2, 4):
        if len(argv) == 4:
            pipeline.sync_lark_review(argv[1], argv[2], argv[3], require_pass=True)
        else:
            pipeline.sync_lark_review(argv[1], require_pass=True)
    elif action == "visual-research-loop" and len(argv) == 1:
        pipeline.visual_research_loop()
    elif action == "full-from-plan" and len(argv) == 2:
        pipeline.full_from_plan(argv[1])
    elif action == "prepare-codex-tutorial" and len(argv) == 2:
        print("prepare-codex-tutorial is deprecated; use plan/build-scenes/design-visuals instead.", file=sys.stderr)
        return 2
    elif action == "check-screenshots" and len(argv) == 2:
        run([sys.executable, str(BASE / "scripts/check_screenshot_assets.py"), argv[1]])
    elif action == "render-screenshot-scenes" and len(argv) == 2:
        paths = pipeline.project_paths(argv[1])
        run([
            sys.executable,
            str(BASE / "scripts/render_screenshot_scenes.py"),
            str(paths["project"] / "working" / "screenshot_storyboard.json"),
            str(paths["project"] / "raw" / "screenshots"),
            str(paths["project"] / "images"),
        ])
    elif action == "build-tutorial-preview" and len(argv) == 2:
        print("build-tutorial-preview is deprecated; use the standard storyboard review workflow.", file=sys.stderr)
        return 2
    elif action in {"full", "full-local-draft"} and len(argv) == 3:
        print(deprecated_full_message())
        return 2
    elif action in {"demo", "generate-images", "review-visuals", "render-final"}:
        print(f"{action} is deprecated and not part of the stable publish workflow.", file=sys.stderr)
        return 2
    else:
        print(USAGE)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
