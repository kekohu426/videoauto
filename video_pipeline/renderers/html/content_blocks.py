#!/usr/bin/env python3
from __future__ import annotations

import re
from typing import Any

from video_pipeline.renderers.html.text_utils import clean_text, clamp_text, esc


def split_number_label(text: str, label_limit: int = 14) -> tuple[str, str]:
    match = re.search(r"(\d+(?:\.\d+)?(?:[+%]?))", text or "")
    if not match:
        return "", clamp_text(text or "关键信息", label_limit)
    number = match.group(1).strip()
    label = (text or "").replace(match.group(1), "", 1).strip(" ，,.-")
    return number, clamp_text(label or "关键信息", label_limit)


def looks_like_internal_note(text: str) -> bool:
    raw = clean_text(text)
    internal_patterns = [
        r"先给判断",
        r"让观众知道",
        r"为什么值得看",
        r"先把本期主题",
        r"热榜感",
        r"最后只保留",
        r"关注动作",
        r"把整套系统收束",
        r"可记住的话",
        r"这一页必须",
        r"PPT 一样",
        r"画面任务",
        r"页面结构",
        r"证明“",
        r"Visual argument",
        r"Short explanation",
        r"layout intent",
        r"renderer",
    ]
    if any(re.search(pattern, raw, flags=re.I) for pattern in internal_patterns):
        return True
    markers = [
        "用 ",
        "表达",
        "画面",
        "布局",
        "Quote Editorial",
        "Before / After",
        "Data Poster",
        "Method Notebook",
        "Relationship Map",
        "Summary",
        "模板",
        "用 before",
        "用 data",
        "用 method",
        "用 quote",
        "用 relationship",
        "scene",
    ]
    return any(marker.lower() in raw.lower() for marker in markers)


def display_title(frame: dict[str, Any]) -> str:
    for key in ["screen_text", "title", "scene_title"]:
        value = clean_text(frame.get(key))
        if value and not re.fullmatch(r"Scene\s+\d+", value, flags=re.I):
            return value
    return "核心观点"


def display_note(frame: dict[str, Any]) -> str:
    for key in ["display_note", "callout"]:
        value = clean_text(frame.get(key))
        if value and not looks_like_internal_note(value):
            return value
    return ""


def render_data_card(card: str, step: int, label_limit: int = 24) -> str:
    number, label = split_number_label(card, label_limit=label_limit)
    if number:
        body = f"<b>{esc(number)}</b>{esc(label)}"
    else:
        body = f"<span>{esc(label)}</span>"
    return f'<div class="data-card motion-step" style="--step:{step}">{body}</div>'
