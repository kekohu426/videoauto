#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from scripts.review_rendered_frames import active_renderer_text, frame_metadata_issues


def issue_codes(frame: dict) -> set[str]:
    return {issue["code"] for issue in frame_metadata_issues(frame)}


def test_frame_metadata_issues_block_internal_notes_and_old_styles() -> None:
    frame = {
        "scene_id": 1,
        "screen_text": "核心观点",
        "visual_task": "用 Data Poster 表达",
        "layout": "avoid generic AI gradient",
        "must_show_text": ["核心观点"],
    }
    codes = issue_codes(frame)
    assert "internal_note_leaked" in codes
    assert "old_visual_style_leaked" in codes


def test_frame_metadata_issues_warn_duplicate_and_dense_text() -> None:
    frame = {
        "scene_id": 2,
        "screen_text": "This mobile title is intentionally far too long",
        "scene_title": "重复",
        "must_show_text": ["重复", "行动"],
    }
    codes = issue_codes(frame)
    assert "duplicate_frame_text" in codes
    assert "long_screen_text" in codes


def test_active_renderer_scan_includes_split_renderer_modules() -> None:
    root = Path(__file__).resolve().parents[1]
    text = active_renderer_text(root)
    assert "IP_BRAND" in text
    assert "render_html_frames.py" in text or "render_project" in text
