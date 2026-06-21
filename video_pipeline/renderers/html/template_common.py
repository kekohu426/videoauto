#!/usr/bin/env python3
from __future__ import annotations

import re

from video_pipeline.domain.visual_matching import creative_page_type_for_intent, motion_recipe_for_page_type
from video_pipeline.renderers.html.content_blocks import looks_like_internal_note
from video_pipeline.renderers.html.text_utils import clean_text, clamp_text, esc


def list_items(frame: dict, min_count: int = 3, limit: int = 18) -> list[str]:
    title_blob = clean_text(frame.get("screen_text") or frame.get("scene_title") or "")
    raw_must = frame.get("must_show_text", [])
    items = []
    for raw in raw_must:
        text = clean_text(raw)
        if title_blob and (text == title_blob or (text in title_blob and len(raw_must) >= min_count)):
            continue
        if text and text not in items:
            items.append(text)
    for key in ["display_note", "callout"]:
        if len(items) >= min_count:
            break
        text = clean_text(frame.get(key))
        if text and text not in items:
            items.append(text)
    if not items:
        fallback = frame.get("screen_text") or frame.get("scene_title") or "核心观点"
        items = [clean_text(fallback)]
    for fallback in [frame.get("screen_text"), frame.get("scene_title"), frame.get("visual_task"), frame.get("chapter")]:
        if len(items) >= min_count:
            break
        text = clean_text(fallback)
        if text and text not in items:
            items.append(text)
    return [clamp_text(x, limit) for x in items]


def item_or(items: list[str], index: int, fallback: str = "") -> str:
    if 0 <= index < len(items):
        return items[index]
    return fallback


def split_even(items: list[str]) -> tuple[list[str], list[str]]:
    if not items:
        return [], []
    mid = max(1, (len(items) + 1) // 2)
    return items[:mid], items[mid:]


def visible_note(frame: dict, fallback: str = "") -> str:
    for key in ["display_note", "callout"]:
        value = clean_text(frame.get(key))
        if value and not looks_like_internal_note(value):
            return value
    if fallback and not looks_like_internal_note(fallback):
        return clean_text(fallback)
    return ""


def optional_block(class_name: str, text: str, step: int = 0, extra_class: str = "", style: str = "") -> str:
    value = clean_text(text)
    if not value:
        return ""
    cls = f'{class_name} {extra_class} motion-step'.strip()
    return f'<div class="{cls}" style="--step:{step}{style}">{esc(value)}</div>'


def creative_type(frame: dict) -> str:
    value = str(frame.get("creative_page_type") or "").strip()
    if value:
        return value
    intent = str(frame.get("scene_intent") or frame.get("template_family") or "explain").lower().replace(" ", "_")
    return creative_page_type_for_intent(intent, frame)


def motion_attr(frame: dict) -> str:
    recipe = str(frame.get("motion_recipe") or motion_recipe_for_page_type(creative_type(frame))).strip()
    return f' data-anim="{esc(recipe)}"'


def variant(frame: dict) -> str:
    value = str(frame.get("template_variant") or "A").upper()
    return value if value in {"A", "B", "C"} else "A"


def title_markup(raw_title: str) -> str:
    title = clamp_text(raw_title, 24)
    if re.fullmatch(r"[A-Za-z0-9 ._+/#-]+", title):
        return esc(title)
    if "Codex" in title:
        head, tail = title.split("Codex", 1)
        if tail.strip():
            return f"{esc(head + 'Codex')}<br><span>{esc(tail.strip())}</span>"
    if "：" in title:
        head, tail = title.split("：", 1)
        return f"{esc(head)}<br><span>{esc(tail)}</span>"
    if ":" in title:
        head, tail = title.split(":", 1)
        return f"{esc(head)}<br><span>{esc(tail)}</span>"
    if len(title) > 10:
        mid = max(6, min(len(title) - 4, len(title) // 2))
        return f"{esc(title[:mid])}<br><span>{esc(title[mid:])}</span>"
    return f"<span>{esc(title)}</span>"
