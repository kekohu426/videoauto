#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from video_pipeline.renderers.html.branding import COVER_SUBTITLE, COVER_TITLE, IP_BRAND
from video_pipeline.renderers.html.content_blocks import (
    display_note,
    display_title,
    looks_like_internal_note,
    render_data_card,
    split_number_label,
)
from video_pipeline.renderers.html.cover import cover_html
from video_pipeline.renderers.html.exporter import screenshot_scale
from video_pipeline.renderers.html.layout_rules import (
    FRAME_HEIGHT,
    SUBTITLE_SAFE_HEIGHT,
    base_css,
    is_inside_subtitle_safe_zone,
    mobile_text_density,
)
from video_pipeline.renderers.html.motion import hold_ratio, motion_css, normalize_motion_recipe, timeline_motion_css, timeline_motion_script
from video_pipeline.renderers.html.template_shell import caption_line
from video_pipeline.renderers.html.templates import is_approved_page_type, renderer_name_for
from video_pipeline.renderers.html.text_utils import clean_text, clamp_text, esc, is_duplicate_visible_text
from video_pipeline.renderers.html.theme import (
    FORBIDDEN_DEFAULT_STYLES,
    STABLE_VISUAL_WORLD,
    assert_stable_visual_world,
    final_theme_overrides_css,
    stable_theme,
    theme_css,
)


def test_stable_theme_is_avocado_cream() -> None:
    theme = stable_theme()
    assert theme["visual_world"] == STABLE_VISUAL_WORLD
    assert theme["accent"] == "#2f7654"
    assert theme["bg0"] == "#fbf8ef"
    assert "blue" not in " ".join(theme.values()).lower()
    assert FORBIDDEN_DEFAULT_STYLES


def test_theme_css_snapshot_guards_visual_dna() -> None:
    seed = {"visual_world": STABLE_VISUAL_WORLD}
    css = theme_css(seed)
    final_css = final_theme_overrides_css(seed)
    combined = css + final_css

    assert "#fbf8ef" in combined
    assert "#f7f0df" in combined
    assert "#2f7654" in combined
    assert ".brand-sub" in final_css
    assert ".progress-line" in final_css
    for marker in FORBIDDEN_DEFAULT_STYLES:
        assert marker.lower() not in combined.lower()


def test_visual_world_guard() -> None:
    assert assert_stable_visual_world(None) == STABLE_VISUAL_WORLD
    assert assert_stable_visual_world(STABLE_VISUAL_WORLD) == STABLE_VISUAL_WORLD
    try:
        assert_stable_visual_world("Agent Control Room")
    except ValueError as exc:
        assert "unexpected visual_world" in str(exc)
    else:
        raise AssertionError("old visual world should be rejected")


def test_layout_rules_are_phone_first() -> None:
    assert is_inside_subtitle_safe_zone(FRAME_HEIGHT - SUBTITLE_SAFE_HEIGHT)
    assert not is_inside_subtitle_safe_zone(400)
    assert mobile_text_density(20) == "low"
    assert mobile_text_density(60) == "medium"
    assert mobile_text_density(120) == "high"


def test_base_css_lives_in_layout_rules_and_preserves_frame_contract() -> None:
    css = base_css()
    assert "width: 1080px" in css
    assert "height: 1920px" in css
    assert ".caption-safe" in css
    assert ".brand-head" in css


def test_motion_and_template_contract(monkeypatch) -> None:
    monkeypatch.delenv("AGENT_MOTION_HOLD_RATIO", raising=False)
    assert normalize_motion_recipe("number-pop") == "number-pop"
    assert normalize_motion_recipe("unknown") == "list-step"
    assert hold_ratio() == 0.12
    assert is_approved_page_type("Data Poster")
    assert not is_approved_page_type("Agent Control Room")


def test_motion_hold_ratio_is_precise_and_bounded(monkeypatch) -> None:
    monkeypatch.delenv("AGENT_MOTION_HOLD_RATIO", raising=False)
    assert hold_ratio() == 0.12

    monkeypatch.setenv("AGENT_MOTION_HOLD_RATIO", "0.18")
    assert hold_ratio() == 0.18

    monkeypatch.setenv("AGENT_MOTION_HOLD_RATIO", "bad")
    assert hold_ratio() == 0.12

    monkeypatch.setenv("AGENT_MOTION_HOLD_RATIO", "0.01")
    assert hold_ratio() == 0.05

    monkeypatch.setenv("AGENT_MOTION_HOLD_RATIO", "0.80")
    assert hold_ratio() == 0.40


def test_motion_css_is_timeline_driven_and_non_looping(monkeypatch) -> None:
    monkeypatch.delenv("AGENT_MOTION_HOLD_RATIO", raising=False)
    css = motion_css({"motion_profile": "subtle"}) + timeline_motion_css()
    script = timeline_motion_script()

    assert "prepareMotionTimeline" in script
    assert "setProgress" in script
    assert "setTimelineTime" in script
    assert "setMotionTimelineDuration" in script
    assert "dataset.motionDurationSec" in script
    assert 'dataset.motionHoldRatio = "0.1200"' in script
    assert "var holdStarts = 0.8800" in script
    assert "animation: none" in css
    assert "infinite" not in css.lower()
    assert "infinite" not in script.lower()


def test_template_renderer_routing() -> None:
    assert renderer_name_for("Data Poster", "Hero") == ("render_creative_data_poster", False)
    assert renderer_name_for("Research Card", "Case File") == ("render_creative_research_card", False)
    assert renderer_name_for("Method Notebook", "Checklist") == ("render_creative_method_notebook", False)
    assert renderer_name_for("Method Notebook", "Track") == ("render_creative_method_notebook", False)
    assert renderer_name_for("Annotated Desk", "Inspection") == ("render_inspection", True)
    assert renderer_name_for("Unknown", "Before After Bench") == ("render_before_after_bench", False)
    assert renderer_name_for("Unknown", "Unknown") == ("render_map", False)


def test_screenshot_scale_is_bounded() -> None:
    assert screenshot_scale(None) == 3
    assert screenshot_scale("3") == 3
    assert screenshot_scale("99") == 4
    assert screenshot_scale("bad") == 3


def test_text_utils_clean_and_clamp_visible_text() -> None:
    title = "标题"
    body = "正文"
    name = "娇姐"
    seq = "一二三四五"
    workflow = "AI 工作流"
    sentence = "今天讲 AI 工作流"
    cost = "成本黑洞"

    assert clean_text(f"<b>{title}</b><br>{body}") == f"{title} {body}"
    assert esc(f'"{name}"') == "&quot;娇姐&quot;"
    assert clamp_text(seq, 4) == "一二三..."
    assert is_duplicate_visible_text(workflow, sentence)
    assert not is_duplicate_visible_text(cost, sentence)


def test_content_block_helpers_keep_visible_text_clean() -> None:
    people = "个人物"
    finding = "关键发现"
    internal = "用 Data Poster 表达这个画面"
    system = "真正难复制的是你的系统"
    point = "核心观点"
    note = "关注判断本身"

    assert split_number_label(f"720 {people}") == ("720", people)
    assert split_number_label(finding) == ("", finding)
    assert looks_like_internal_note(internal)
    assert not looks_like_internal_note(system)
    assert display_title({"scene_title": "Scene 01", "screen_text": point}) == point
    assert display_note({"callout": "用 quote 页面表达", "display_note": note}) == note
    assert "<b>1812</b>" in render_data_card("1812 条关系", 2)


def test_active_source_files_do_not_contain_mojibake_markers() -> None:
    root = Path(__file__).resolve().parents[1]
    active_files = [
        root / "scripts" / "render_html_frames.py",
        root / "scripts" / "visual_system_lib.py",
        root / "video_pipeline" / "renderers" / "html" / "theme.py",
        root / "video_pipeline" / "renderers" / "html" / "content_blocks.py",
        root / "scripts" / "export_storyboard_to_lark_base.py",
        root / "scripts" / "sync_lark_review_feedback.py",
    ]
    markers = ["锟", "婵", "閸", "閻", "閳", "\ufffd"]
    for path in active_files:
        text = path.read_text(encoding="utf-8")
        assert not any(marker in text for marker in markers), f"mojibake marker found in {path}"


def test_branding_and_cover_use_current_ip_without_mojibake(tmp_path: Path) -> None:
    html = cover_html(tmp_path)

    assert IP_BRAND == "娇姐姐玩AI"
    assert COVER_TITLE == "AI 工作流视频"
    assert COVER_SUBTITLE == "把一个想法做成可发布的视频"
    assert "娇姐姐玩AI" in html
    assert "可发布的视频系统" in html
    assert "???" not in html
    assert "Codex 高阶使用指南" not in html


def test_html_caption_bar_is_opt_in_debug_only(monkeypatch) -> None:
    frame = {"caption_line": "这句只应该在调试时出现在 HTML 条里"}

    monkeypatch.delenv("AGENT_HTML_CAPTION_BAR", raising=False)
    assert caption_line(frame) == ""

    monkeypatch.setenv("AGENT_HTML_CAPTION_BAR", "1")
    assert caption_line(frame) == ""

    monkeypatch.setenv("AGENT_HTML_CAPTION_BAR", "takeaway")
    assert caption_line(frame) == frame["caption_line"]
