#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def issue_counts(review: dict) -> dict[str, int]:
    issues = review.get("issues") or []
    return {
        "blockers": sum(1 for item in issues if item.get("severity") == "blocker"),
        "warnings": sum(1 for item in issues if item.get("severity") == "warning"),
    }


def scene_statuses(scene_ids: list[int], visual_review: dict, motion_review: dict) -> list[dict]:
    visual_issues = visual_review.get("issues") or []
    motion_issues = motion_review.get("issues") or []
    rows: list[dict] = []
    for scene_id in scene_ids:
        issues = [
            item
            for item in [*visual_issues, *motion_issues]
            if item.get("scene_id") in {scene_id, str(scene_id)}
        ]
        severity = "pass"
        if any(item.get("severity") == "blocker" for item in issues):
            severity = "blocker"
        elif issues:
            severity = "warning"
        rows.append(
            {
                "scene_id": scene_id,
                "status": severity,
                "issues": [
                    {
                        "severity": item.get("severity", "warning"),
                        "code": item.get("code", "unknown"),
                        "message": item.get("message", ""),
                    }
                    for item in issues
                ],
            }
        )
    return rows


def build_publish_quality_report(project: Path) -> dict:
    project = project.resolve()
    frame_manifest = read_json(project / "working" / "frame_render_manifest.json")
    visual_review = read_json(project / "working" / "visual_review.json")
    motion_review = read_json(project / "working" / "motion_review.json")
    frames = frame_manifest.get("frames") or frame_manifest.get("scenes") or []
    scene_ids = [int(frame["scene_id"]) for frame in frames if "scene_id" in frame]
    visual_counts = issue_counts(visual_review)
    motion_counts = issue_counts(motion_review)
    total_blockers = visual_counts["blockers"] + motion_counts["blockers"]
    total_warnings = visual_counts["warnings"] + motion_counts["warnings"]
    return {
        "version": "publish-quality-v1",
        "project_dir": str(project),
        "decision": "pass" if total_blockers == 0 else "blocked",
        "summary": {
            "total_scenes": len(scene_ids),
            "blockers": total_blockers,
            "warnings": total_warnings,
            "visual_review_present": bool(visual_review),
            "motion_review_present": bool(motion_review),
        },
        "quality_gates": {
            "visual_review": "checks readability, mobile safety, duplicate text, legacy style pollution",
            "motion_review": "checks one-shot motion clips, frame deltas, duration alignment when available",
            "publish_gate": "blockers must be fixed before publish render",
        },
        "scenes": scene_statuses(scene_ids, visual_review, motion_review),
    }


def report_markdown(report: dict) -> str:
    summary = report.get("summary", {})
    lines = [
        "# Publish Quality Report",
        "",
        f"- Decision: `{report.get('decision')}`",
        f"- Scenes: `{summary.get('total_scenes', 0)}`",
        f"- Blockers: `{summary.get('blockers', 0)}`",
        f"- Warnings: `{summary.get('warnings', 0)}`",
        "",
        "## Scene Status",
        "",
        "| Scene | Status | Issues |",
        "| --- | --- | --- |",
    ]
    for scene in report.get("scenes", []):
        issue_text = "; ".join(
            f"{item.get('code')}: {item.get('message')}" for item in scene.get("issues", [])
        )
        lines.append(f"| {scene.get('scene_id')} | {scene.get('status')} | {issue_text or '-'} |")
    lines.append("")
    return "\n".join(lines)


def write_publish_quality_report(project: Path) -> tuple[Path, Path]:
    project = project.resolve()
    report = build_publish_quality_report(project)
    working_out = project / "working" / "publish_quality_report.json"
    delivery_out = project / "delivery" / "publish_quality_report.md"
    working_out.parent.mkdir(parents=True, exist_ok=True)
    delivery_out.parent.mkdir(parents=True, exist_ok=True)
    working_out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    delivery_out.write_text(report_markdown(report), encoding="utf-8")
    return working_out, delivery_out
