#!/usr/bin/env python3
from __future__ import annotations

import json

from video_pipeline.quality.publish_quality import build_publish_quality_report, write_publish_quality_report


def test_publish_quality_report_summarizes_visual_and_motion_reviews(tmp_path) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    (project / "delivery").mkdir(parents=True)
    (project / "working" / "frame_render_manifest.json").write_text(
        json.dumps({"frames": [{"scene_id": 1}, {"scene_id": 2}]}),
        encoding="utf-8",
    )
    (project / "working" / "visual_review.json").write_text(
        json.dumps(
            {
                "issues": [
                    {"scene_id": 1, "severity": "warning", "code": "mobile_readability", "message": "small text"}
                ]
            }
        ),
        encoding="utf-8",
    )
    (project / "working" / "motion_review.json").write_text(
        json.dumps(
            {
                "issues": [
                    {"scene_id": 2, "severity": "blocker", "code": "missing_motion_frames", "message": "missing"}
                ]
            }
        ),
        encoding="utf-8",
    )

    report = build_publish_quality_report(project)
    assert report["decision"] == "blocked"
    assert report["summary"]["blockers"] == 1
    assert report["summary"]["warnings"] == 1
    assert report["scenes"][0]["status"] == "warning"
    assert report["scenes"][1]["status"] == "blocker"

    working_out, delivery_out = write_publish_quality_report(project)
    assert working_out.exists()
    assert delivery_out.exists()
    assert "Publish Quality Report" in delivery_out.read_text(encoding="utf-8")
