#!/usr/bin/env python3
from __future__ import annotations

import os
from pathlib import Path

from video_pipeline.renderers.html.branding import IP_BRAND, IP_SUBTITLE, IP_SLOGAN, avatar_path, css_url, project_seed
from video_pipeline.renderers.html.content_blocks import looks_like_internal_note
from video_pipeline.renderers.html.layout_rules import base_css
from video_pipeline.renderers.html.motion import motion_css, timeline_motion_css, timeline_motion_script
from video_pipeline.renderers.html.template_common import creative_type, title_markup, visible_note
from video_pipeline.renderers.html.template_styles import template_css
from video_pipeline.renderers.html.text_utils import clamp_text, esc, is_duplicate_visible_text
from video_pipeline.renderers.html.theme import final_theme_overrides_css, theme_css



def short_note(frame: dict) -> str:
    for key in ["visual_argument_short", "display_note", "callout"]:
        value = clamp_text(frame.get(key), 32)
        if (
            value
            and not looks_like_internal_note(value)
            and not is_duplicate_visible_text(value, frame.get("scene_title", ""), frame.get("screen_text", ""))
        ):
            return value
    return clamp_text(frame.get("speaker_point") or frame.get("voiceover") or "", 32)


def caption_line(frame: dict) -> str:
    mode = os.getenv("AGENT_HTML_CAPTION_BAR", "off").strip().lower()
    # Published videos burn SRT subtitles in render_video.py. The HTML caption
    # bar is opt-in for design debugging only; treating generic truthy env
    # values as "on" caused duplicate subtitle bands in final exports.
    allowed_modes = {"takeaway", "page", "voiceover", "subtitle", "debug"}
    if mode not in allowed_modes:
        return ""

    if mode in {"voiceover", "subtitle"}:
        keys = ["caption_line", "speaker_point", "subtitle_text", "voiceover"]
    else:
        keys = ["page_takeaway", "bottom_takeaway", "visual_argument_short", "hero_item", "caption_line"]

    for key in keys:
        raw = frame.get(key)
        if isinstance(raw, dict):
            raw = raw.get("label") or raw.get("title") or raw.get("text") or raw.get("value")
        elif isinstance(raw, list):
            raw = " / ".join(str(item) for item in raw[:3])
        value = clamp_text(raw, 30)
        if (
            value
            and not looks_like_internal_note(value)
            and not is_duplicate_visible_text(value, frame.get("scene_title", ""), frame.get("screen_text", ""))
        ):
            return value

    if mode in {"voiceover", "subtitle"}:
        return clamp_text(frame.get("screen_text") or frame.get("scene_title") or "", 30)
    return ""


def caption_bar_class(frame: dict) -> str:
    caption = caption_line(frame)
    if caption:
        return "has-caption-bar"
    return "no-caption-bar"


def caption_bar_html(frame: dict) -> str:
    caption = caption_line(frame)
    if not caption:
        return ""
    label = os.getenv("AGENT_HTML_CAPTION_LABEL", "PAGE TAKEAWAY").strip()
    label_html = f'<span class="caption-kicker">{esc(label)}</span>' if label else ""
    return f'<div class="caption-bar motion-step" style="--step:7">{label_html}<span>{esc(caption)}</span></div>'


def shell(frame: dict, body: str, total_frames: int, project: Path) -> str:
    sid = int(frame["scene_id"])
    progress = max(4, min(100, round(sid / max(total_frames, 1) * 100)))
    avatar = avatar_path(project)
    avatar_html = f'<img src="{esc(css_url(avatar))}" alt="">' if avatar else ""
    note = short_note(frame)
    note_html = f'<div class="top-note"><div class="bar"></div><div class="text">{esc(note)}</div></div>' if note else ""
    caption_html = caption_bar_html(frame)
    seed = project_seed(project)
    visual_world = "Avocado Cream Field Manual"
    visual_subworld = seed.get("visual_subworld") or visual_world
    avocado_mode = visual_world == "Avocado Cream Field Manual"
    brand_name = IP_BRAND
    brand_sub_html = "" if avocado_mode else f'<div class="brand-sub">{esc(IP_SUBTITLE)} 路 {esc(IP_SLOGAN)}</div>'
    title_owned_metaphors = {
        "utility_workbench",
        "agent_ledger",
        "support_inbox",
        "learning_certificate",
        "code_memory_graph",
        "security_scanner",
        "inference_accelerator",
        "token_compressor",
        "skill_shelf",
        "social_radar",
        "container_engine",
        "research_scope",
        "marketplace_wall",
        "notebook_stack",
    }
    owns_title = (
        creative_type(frame) in {"Quote Editorial", "Method Notebook", "Data Poster", "Research Card", "Relationship Map"}
        or frame.get("template_family") in {"Summary"}
        or str(frame.get("visual_metaphor") or "") in title_owned_metaphors
    )
    owns_note = False
    frame_class = "frame title-owned" if owns_title and avocado_mode else "frame"
    frame_class = f"{frame_class} {caption_bar_class(frame)}"
    headline_html = "" if owns_title and avocado_mode else f'<h1 class="headline">{title_markup(frame.get("scene_title") or frame.get("screen_text"))}</h1>'
    progress_html = (
        f'<div class="progress"><span>{sid}</span><span class="total">/{total_frames}</span></div>'
        if avocado_mode
        else f'<div class="progress"><span data-page="{sid}">{sid:02d}</span><span class="total">/ {total_frames:02d}</span><div class="progress-line"><div class="progress-fill" style="--progress:{progress}%"></div></div></div>'
    )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{base_css()}{template_css()}{theme_css(seed)}{motion_css(seed)}{final_theme_overrides_css(seed)}{timeline_motion_css()}</style>
</head>
<body data-motion-profile="{esc(seed.get("motion_profile") or "subtle")}" data-visual-world="{esc(visual_world)}" data-visual-subworld="{esc(visual_subworld)}">
<main class="{frame_class}">
  <header class="brand-head">
    <div class="brand-left">
      <div class="avatar">{avatar_html}</div>
      <div>
        <div class="brand-name">{esc(brand_name)}</div>
        {brand_sub_html}
      </div>
    </div>
    {progress_html}
  </header>
  {headline_html}
  {note_html}
  <section class="stage">{body}</section>
  {caption_html}
  <div class="caption-safe"></div>
</main>
{timeline_motion_script()}
</body>
</html>"""
