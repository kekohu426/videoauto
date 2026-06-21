#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from video_pipeline.domain.workflow_contract import DEFAULT_AUDIO_SPEED
from video_pipeline.quality.publish_quality import build_publish_quality_report, write_publish_quality_report


BASE = Path(__file__).resolve().parents[2]


def run(cmd: list[str], **kwargs) -> None:
    subprocess.run(cmd, check=True, **kwargs)


def publish_env() -> dict:
    env = dict(os.environ)
    env.setdefault("AGENT_SCREENSHOT_SCALE", "3")
    env.setdefault("AGENT_DISABLE_KEN_BURNS", "1")
    env.setdefault("AGENT_VIDEO_SHARPEN", "1")
    env.setdefault("AGENT_VIDEO_SCENE_CRF", "12")
    env.setdefault("AGENT_VIDEO_CONCAT_CRF", "12")
    env.setdefault("AGENT_VIDEO_FINAL_CRF", "12")
    env.setdefault("AGENT_VIDEO_SCENE_PRESET", "slow")
    env.setdefault("AGENT_VIDEO_CONCAT_PRESET", "slow")
    env.setdefault("AGENT_VIDEO_FINAL_PRESET", "slow")
    env.setdefault("AGENT_MOTION_FPS", "18")
    env.setdefault("AGENT_MOTION_FRAME_FORMAT", "jpeg")
    env.setdefault("AGENT_MOTION_JPEG_QUALITY", "92")
    env.setdefault("AGENT_KEEP_MOTION_FRAMES", "0")
    env.setdefault("AGENT_UPLOAD_BITRATE", "6000k")
    env.setdefault("AGENT_UPLOAD_BUFSIZE", "12000k")
    env.setdefault(
        "AGENT_SUBTITLE_FORCE_STYLE",
        "FontName=Microsoft YaHei,Bold=0,FontSize=8,"
        "PrimaryColour=&H00FFFFFF,BackColour=&H553F5F37,"
        "OutlineColour=&H553F5F37,BorderStyle=3,Outline=5,"
        "Shadow=0,Alignment=2,MarginV=56",
    )
    return env


def draft_env() -> dict:
    env = publish_env()
    env["AGENT_DISABLE_MOTION_VIDEO"] = "1"
    env["AGENT_SKIP_UPLOAD_VARIANT"] = "1"
    env.pop("AGENT_UPLOAD_BITRATE", None)
    return env


def audio_speed() -> float:
    raw = os.environ.get("AGENT_AUDIO_SPEED", str(DEFAULT_AUDIO_SPEED)).strip()
    try:
        speed = float(raw)
    except ValueError:
        raise ValueError(f"Invalid AGENT_AUDIO_SPEED={raw!r}; expected a positive number")
    if speed <= 0:
        raise ValueError("AGENT_AUDIO_SPEED must be positive")
    return speed


def audio_speed_enabled() -> bool:
    return os.environ.get("AGENT_DISABLE_AUDIO_SPEEDUP", "").lower() not in {"1", "true", "yes", "on"}


def project_paths(project) -> dict[str, Path]:
    project = Path(project).resolve()
    return {
        "project": project,
        "preprod": project / "working" / "preproduction_manifest.json",
        "manifest": project / "working" / "scene_manifest.json",
        "review": project / "working" / "visual_review.json",
        "subtitles": project / "subtitles" / "final.srt",
        "final_video": project / "video" / "final_video.mp4",
        "delivery": project / "delivery",
    }


def require_file(path: Path, label: str, next_step: str | None = None) -> None:
    if not path.exists():
        hint = f" Run `{next_step}` first." if next_step else ""
        print(f"Missing {label}: {path}.{hint}", file=sys.stderr)
        raise SystemExit(2)


def lark_config_path(project) -> Path:
    return Path(project).resolve() / "working" / "lark_storyboard_table.json"


def load_lark_config(project) -> dict | None:
    path = lark_config_path(project)
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def local_review_passed(project) -> bool:
    path = Path(project).resolve() / "working" / "review_feedback.json"
    if not path.exists():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return False
    if data.get("decision") == "pass" or data.get("all_passed") is True:
        return True
    items = data.get("items") or data.get("records") or []
    if items:
        return all(str(item.get("status", "")).strip() == "已通过" for item in items)
    return False


def sync_lark_review(project, base_token=None, table_id=None, require_pass=False) -> None:
    paths = project_paths(project)
    config = load_lark_config(paths["project"])
    base_token = base_token or (config or {}).get("base_token")
    table_id = table_id or (config or {}).get("table_id")
    if not base_token or not table_id:
        raise FileNotFoundError(
            "Missing Lark review config. Provide base_token/table_id or create "
            f'{lark_config_path(paths["project"])}'
        )
    cmd = [
        sys.executable,
        str(BASE / "scripts/sync_lark_review_feedback.py"),
        str(paths["project"]),
        "--base-token",
        str(base_token),
        "--table-id",
        str(table_id),
    ]
    if require_pass:
        cmd.append("--require-pass")
    proc = subprocess.run(cmd)
    if proc.returncode == 3:
        print("Lark review gate blocked. See working/review_feedback.json for scenes and comments.", file=sys.stderr)
        raise SystemExit(3)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
    print(str(paths["project"] / "working" / "review_feedback.json"))


def export_lark_storyboard(project, base_token, table_id, attach_existing=False) -> None:
    paths = project_paths(project)
    cmd = [
        sys.executable,
        str(BASE / "scripts/export_storyboard_to_lark_base.py"),
        str(paths["project"]),
        "--base-token",
        str(base_token),
    ]
    if table_id:
        cmd.extend(["--table-id", str(table_id)])
    if attach_existing:
        cmd.append("--attach-existing")
    run(cmd)
    print(str(paths["project"] / "working" / "lark_storyboard_table.json"))


def submit_review(project, base_token, table_id=None, attach_existing=False) -> None:
    paths = project_paths(project)
    require_file(paths["manifest"], "scene manifest")
    if not (paths["project"] / "working" / "frame_render_manifest.json").exists():
        design_visuals(paths["project"])
    if not (paths["project"] / "html_frames" / "index.json").exists():
        render_html_frames(paths["project"])
    build_frame_contact_sheet(paths["project"])
    review_frames(paths["project"])
    export_lark_storyboard(paths["project"], base_token, table_id, attach_existing=attach_existing)
    sync_lark_review(paths["project"], require_pass=False)
    print("Submitted to Feishu review with HTML frame previews. Final rendering is blocked until every scene status is 已通过.")


def require_lark_review_pass(project) -> None:
    paths = project_paths(project)
    if local_review_passed(paths["project"]):
        return
    config = load_lark_config(paths["project"])
    if not config:
        print(
            "Lark review gate blocked. Run submit-review and approve every scene before audio/subtitles/final rendering.",
            file=sys.stderr,
        )
        raise SystemExit(3)
    sync_lark_review(paths["project"], require_pass=True)


def copy_delivery(paths: dict[str, Path], include_video=False) -> None:
    delivery = paths["delivery"]
    delivery.mkdir(parents=True, exist_ok=True)
    for key, name in [
        ("subtitles", "subtitles.srt"),
        ("manifest", "scene_manifest.json"),
        ("preprod", "preproduction_manifest.json"),
        ("review", "visual_review.json"),
    ]:
        src = paths[key]
        if src.exists():
            shutil.copy2(src, delivery / name)
    if include_video and paths["final_video"].exists():
        shutil.copy2(paths["final_video"], delivery / "final_video.mp4")


def plan(source: str, project) -> None:
    project = Path(project).resolve()
    run([sys.executable, str(BASE / "scripts/init_project.py"), str(project)])
    source_path = Path(source)
    planned_source = source
    if source_path.exists():
        input_source = project / "input" / source_path.name
        shutil.copy2(source_path.resolve(), input_source)
        planned_source = str(input_source)
    preprod = project / "working" / "preproduction_manifest.json"
    run([sys.executable, str(BASE / "scripts/generate_preproduction.py"), planned_source, str(preprod), str(project)])
    run([sys.executable, str(BASE / "scripts/validate_manifest.py"), str(BASE / "schemas/preproduction_manifest.schema.json"), str(preprod)])
    print(str(preprod))


def build_scenes(project) -> None:
    paths = project_paths(project)
    require_file(paths["preprod"], "preproduction manifest", "python scripts\\run_agent.py plan <topic_or_article.md> <project_dir>")
    run([sys.executable, str(BASE / "scripts/validate_manifest.py"), str(BASE / "schemas/preproduction_manifest.schema.json"), str(paths["preprod"])])
    run([sys.executable, str(BASE / "scripts/generate_manifest.py"), str(paths["preprod"]), str(paths["manifest"]), str(paths["project"])])
    run([sys.executable, str(BASE / "scripts/ensure_intro_outro_scenes.py"), str(paths["manifest"])])
    run([sys.executable, str(BASE / "scripts/validate_manifest.py"), str(BASE / "schemas/scene_manifest.schema.json"), str(paths["manifest"])])
    copy_delivery(paths)
    print(str(paths["manifest"]))


def ensure_intro_outro(project) -> None:
    paths = project_paths(project)
    require_file(paths["manifest"], "scene manifest", "python scripts\\run_agent.py build-scenes <project_dir>")
    run([sys.executable, str(BASE / "scripts/ensure_intro_outro_scenes.py"), str(paths["manifest"])])
    run([sys.executable, str(BASE / "scripts/validate_manifest.py"), str(BASE / "schemas/scene_manifest.schema.json"), str(paths["manifest"])])
    copy_delivery(paths)
    print(str(paths["manifest"]))


def generate_audio(project) -> None:
    paths = project_paths(project)
    require_file(paths["manifest"], "scene manifest", "python scripts\\run_agent.py build-scenes <project_dir>")
    require_lark_review_pass(paths["project"])
    run([sys.executable, str(BASE / "scripts/generate_tts.py"), str(paths["manifest"]), str(paths["project"] / "audio"), str(paths["manifest"])])
    if audio_speed_enabled():
        run([
            sys.executable,
            str(BASE / "scripts/speed_audio_manifest.py"),
            str(paths["manifest"]),
            str(paths["project"] / "audio_fast"),
            str(paths["manifest"]),
            str(audio_speed()),
        ])
    print(str(paths["project"] / "audio"))


def build_subtitles(project) -> None:
    paths = project_paths(project)
    require_file(paths["manifest"], "scene manifest", "python scripts\\run_agent.py build-scenes <project_dir>")
    require_lark_review_pass(paths["project"])
    run([sys.executable, str(BASE / "scripts/build_srt.py"), str(paths["manifest"]), str(paths["subtitles"])])
    copy_delivery(paths)
    print(str(paths["subtitles"]))


def render_publish(project) -> None:
    paths = project_paths(project)
    require_file(paths["manifest"], "scene manifest", "python scripts\\run_agent.py build-scenes <project_dir>")
    require_file(paths["subtitles"], "subtitles", "python scripts\\run_agent.py build-subtitles <project_dir>")
    require_lark_review_pass(paths["project"])
    html_index = paths["project"] / "html_frames" / "index.json"
    if html_index.exists():
        run([
            sys.executable,
            str(BASE / "scripts/render_motion_scenes.py"),
            str(paths["project"]),
            "--skip-existing",
        ], env=publish_env())
        run([sys.executable, str(BASE / "scripts/review_motion_scenes.py"), str(paths["project"])])
    report = build_publish_quality_report(paths["project"])
    if report.get("summary", {}).get("blockers", 0):
        write_publish_quality_report(paths["project"])
        print(
            "Publish quality gate blocked. Fix visual/motion blockers in working/publish_quality_report.json first.",
            file=sys.stderr,
        )
        raise SystemExit(4)
    write_publish_quality_report(paths["project"])
    publish_video = paths["project"] / "video" / "final_video_publish.mp4"
    subprocess.run([
        sys.executable,
        str(BASE / "scripts/render_video.py"),
        str(paths["manifest"]),
        str(paths["subtitles"]),
        str(publish_video),
        str(paths["project"] / "video" / "temp_publish"),
    ], check=True, env=publish_env())
    paths["delivery"].mkdir(parents=True, exist_ok=True)
    shutil.copy2(publish_video, paths["delivery"] / "final_video_publish.mp4")
    upload = publish_video.with_name(f"{publish_video.stem}_upload{publish_video.suffix}")
    if upload.exists():
        shutil.copy2(upload, paths["delivery"] / "final_video_publish_upload.mp4")
    copy_delivery(paths)
    print(str(paths["delivery"] / "final_video_publish.mp4"))
    if (paths["delivery"] / "final_video_publish_upload.mp4").exists():
        print(str(paths["delivery"] / "final_video_publish_upload.mp4"))


def draft_manifest_from_html_frames(project: Path, manifest_path: Path) -> Path:
    html_index_path = project / "html_frames" / "index.json"
    require_file(html_index_path, "html frame index", "python scripts\\run_agent.py render-html-frames <project_dir>")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    html_index = json.loads(html_index_path.read_text(encoding="utf-8"))
    png_by_scene = {int(item["scene_id"]): item.get("png") for item in html_index.get("rendered", [])}
    for scene in manifest.get("scenes", []):
        sid = int(scene["scene_id"])
        png = png_by_scene.get(sid)
        if not png or not Path(png).exists():
            raise FileNotFoundError(f"Missing static HTML frame PNG for scene {sid:02d}. Run render-html-frames first.")
        scene["image"] = Path(os.path.relpath(Path(png), manifest_path.parent)).as_posix()
        scene.pop("motion_video", None)
    out = project / "working" / "draft_scene_manifest.json"
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def render_draft(project) -> None:
    paths = project_paths(project)
    require_file(paths["manifest"], "scene manifest", "python scripts\\run_agent.py build-scenes <project_dir>")
    require_file(paths["subtitles"], "subtitles", "python scripts\\run_agent.py build-subtitles <project_dir>")
    if not (paths["project"] / "html_frames" / "index.json").exists():
        render_html_frames(paths["project"])
    draft_manifest = draft_manifest_from_html_frames(paths["project"], paths["manifest"])
    draft_video = paths["project"] / "video" / "final_video_draft.mp4"
    subprocess.run([
        sys.executable,
        str(BASE / "scripts/render_video.py"),
        str(draft_manifest),
        str(paths["subtitles"]),
        str(draft_video),
        str(paths["project"] / "video" / "temp_draft"),
    ], check=True, env=draft_env())
    paths["delivery"].mkdir(parents=True, exist_ok=True)
    shutil.copy2(draft_video, paths["delivery"] / "final_video_draft.mp4")
    print(str(paths["delivery"] / "final_video_draft.mp4"))


def design_visuals(project) -> None:
    paths = project_paths(project)
    run([sys.executable, str(BASE / "scripts/extract_design_dna.py"), str(paths["project"])])
    run([sys.executable, str(BASE / "scripts/design_visual_strategy.py"), str(paths["project"])])
    run([sys.executable, str(BASE / "scripts/match_visual_templates.py"), str(paths["project"])])
    print(str(paths["project"] / "working" / "design_dna.json"))
    print(str(paths["project"] / "working" / "visual_strategy.json"))
    print(str(paths["project"] / "working" / "visual_storyboard.json"))


def render_html_frames(project) -> None:
    paths = project_paths(project)
    require_file(paths["project"] / "working" / "frame_render_manifest.json", "frame render manifest", "python scripts\\run_agent.py design-visuals <project_dir>")
    run([sys.executable, str(BASE / "scripts/render_html_frames.py"), str(paths["project"])])
    print(str(paths["project"] / "images" / "html_frames"))


def render_motion_scenes(project, skip_existing=False, force=False) -> None:
    paths = project_paths(project)
    require_file(paths["project"] / "html_frames" / "index.json", "html frame index", "python scripts\\run_agent.py render-html-frames <project_dir>")
    cmd = [sys.executable, str(BASE / "scripts/render_motion_scenes.py"), str(paths["project"])]
    if skip_existing:
        cmd.append("--skip-existing")
    if force:
        cmd.append("--force")
    run(cmd)
    print(str(paths["project"] / "video" / "motion_scenes"))


def review_frames(project) -> None:
    paths = project_paths(project)
    require_file(paths["project"] / "working" / "frame_render_manifest.json", "frame render manifest", "python scripts\\run_agent.py design-visuals <project_dir>")
    run([sys.executable, str(BASE / "scripts/review_rendered_frames.py"), str(paths["project"])])
    write_publish_quality_report(paths["project"])
    print(str(paths["project"] / "working" / "visual_review.json"))


def review_motion(project) -> None:
    paths = project_paths(project)
    motion_index = paths["project"] / "video" / "motion_scenes" / "index.json"
    if not motion_index.exists():
        raise FileNotFoundError(f"Missing motion scene index. Run render-motion-scenes first: {motion_index}")
    run([sys.executable, str(BASE / "scripts/review_motion_scenes.py"), str(paths["project"])])
    write_publish_quality_report(paths["project"])
    print(str(paths["project"] / "working" / "motion_review.json"))


def build_frame_contact_sheet(project) -> None:
    paths = project_paths(project)
    run([sys.executable, str(BASE / "scripts/build_frame_contact_sheet.py"), str(paths["project"])])
    print(str(paths["project"] / "delivery" / "frame_contact_sheet.png"))


def generate_template_gallery(project) -> None:
    paths = project_paths(project)
    run([sys.executable, str(BASE / "scripts/generate_template_gallery.py"), str(paths["project"])])
    print(str(paths["project"] / "delivery" / "template_gallery_contact_sheet.png"))


def design_samples(project, motion=False) -> None:
    paths = project_paths(project)
    cmd = [sys.executable, str(BASE / "scripts/generate_creative_samples.py"), str(paths["project"])]
    if motion:
        cmd.append("--motion")
    run(cmd)
    print(str(paths["project"] / "delivery" / "creative_samples" / "creative_samples_contact_sheet.png"))


def visual_research_loop() -> None:
    run([sys.executable, str(BASE / "scripts/run_visual_research_loop.py")])


def full_from_plan(project) -> None:
    build_scenes(project)
    design_visuals(project)
    render_html_frames(project)
    build_frame_contact_sheet(project)
    review_frames(project)
    config = load_lark_config(project)
    if config:
        sync_lark_review(project, require_pass=True)
    else:
        print(
            "Review package is ready, but no Feishu review table is configured. "
            "Run submit-review before audio/subtitles/final rendering.",
            file=sys.stderr,
        )
        raise SystemExit(3)
    generate_audio(project)
    build_subtitles(project)
    render_publish(project)


def status(project) -> None:
    paths = project_paths(project)
    checks = [
        ("preproduction", paths["preprod"]),
        ("scene manifest", paths["manifest"]),
        ("frame render manifest", paths["project"] / "working" / "frame_render_manifest.json"),
        ("visual review", paths["review"]),
        ("motion review", paths["project"] / "working" / "motion_review.json"),
        ("lark review feedback", paths["project"] / "working" / "review_feedback.json"),
        ("subtitles", paths["subtitles"]),
        ("final video", paths["delivery"] / "final_video.mp4"),
        ("publish video", paths["delivery"] / "final_video_publish.mp4"),
        ("publish upload video", paths["delivery"] / "final_video_publish_upload.mp4"),
        ("draft video", paths["delivery"] / "final_video_draft.mp4"),
        ("cover", paths["delivery"] / "cover_ai_video_workflow.png"),
    ]
    for label, path in checks:
        print(f'{label}: {"OK" if path.exists() else "MISSING"} {path}')
    for label, directory in [
        ("images", paths["project"] / "images"),
        ("audio raw", paths["project"] / "audio"),
        ("audio 1.5x", paths["project"] / "audio_fast"),
    ]:
        count = len(list(directory.glob("*"))) if directory.exists() else 0
        print(f"{label}: {count} files {directory}")
    html_dir = paths["project"] / "html_frames"
    html_count = len(list(html_dir.glob("scene*.html"))) if html_dir.exists() else 0
    print(f"html frames: {html_count} files {html_dir}")
    motion_dir = paths["project"] / "video" / "motion_scenes"
    motion_count = len(list(motion_dir.glob("scene*_motion.mp4"))) if motion_dir.exists() else 0
    print(f"motion scenes: {motion_count} files {motion_dir}")

