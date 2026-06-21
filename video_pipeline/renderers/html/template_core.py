#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from video_pipeline.renderers.html.branding import css_url
from video_pipeline.renderers.html.content_blocks import display_note, display_title, render_data_card, split_number_label
from video_pipeline.renderers.html.template_common import (
    creative_type,
    item_or,
    list_items,
    motion_attr,
    optional_block,
    split_even,
    variant,
    visible_note,
)
from video_pipeline.renderers.html.text_utils import clean_text, clamp_text, esc, is_duplicate_visible_text


def render_hero(frame: dict) -> str:
    items = list_items(frame, 3, 16)
    v = variant(frame).lower()
    core = frame.get("screen_text") or "核心观点"
    if variant(frame) == "A":
        hero_text = f"{esc(core)}<br><b>{esc(item_or(items, 0))}</b>"
    elif variant(frame) == "B":
        hero_text = f"{esc(clamp_text(frame.get('callout') or core, 24))}<br><b>{esc(item_or(items, 0))}</b>"
    else:
        hero_text = "不是更多 prompt<br><b>而是工作流能力</b>"
    callout = clamp_text(frame.get("callout") or core, 40)
    label = {"A": "核心判断", "B": "关键信息", "C": "值得截图"}.get(variant(frame), "关键信息")
    hero_text = f'<small>{label}</small><strong>{esc(callout)}</strong>'
    return f"""
<div class="hero-wrap hero hero-{v}">
  <div class="hero-card panel motion-step" style="--step:0">{hero_text}</div>
  <div class="hero-duo">{"".join(f'<div class="hero-mini panel motion-step" style="--step:{i+1}"><small>{esc(["关键问题","记住结论"][i-1] if i < 3 else "补充")}</small>{esc(item)}</div>' for i, item in enumerate(items[1:3], start=1))}</div>
  <div class="hero-thread soft-line motion-step motion-line-x" style="--step:3"></div>
</div>"""


def render_track(frame: dict) -> str:
    if int(frame.get("scene_id") or 0) != 2 and "口播" in " ".join([clean_text(frame.get("scene_title")), clean_text(frame.get("screen_text"))]):
        return render_storyboard_chain(frame)
    if variant(frame) == "C":
        from video_pipeline.renderers.html.template_data import render_workflow_device

        return render_workflow_device(frame)
    items = list_items(frame, 6, 18)[:6]
    v = variant(frame)
    compact = len(items) >= 6 or v == "C"
    gap = 136 if compact else 154
    cards = []
    for i, item in enumerate(items):
        top = 18 + i * gap
        cards.append(
            f'<div class="track-dot motion-step" style="top:{top + 50}px;--step:{i}"></div>'
            f'<div class="track-card panel motion-step" style="top:{top}px;--step:{i}"><b>D{i+1}</b><strong>{esc(item)}</strong><p>{esc(clamp_text(visible_note(frame), 24))}</p></div>'
        )
    mode = {"A": "", "B": " ladder", "C": " board"}.get(v, "")
    klass = ("track compact" if compact else "track") + mode
    return f'<div class="{klass}"><div class="track-line motion-step motion-line-y" style="--step:0"></div>{"".join(cards)}</div>'


def render_storyboard_chain(frame: dict) -> str:
    items = list_items(frame, 6, 18)
    stages = [
        (item_or(items, 0, "主题"), "这一段讲什么"),
        (item_or(items, 1, "审核字段"), "拆成可审核字段"),
        (item_or(items, 2, "观看理由"), "每屏有观看理由"),
        ("字幕安全", "核心内容不被挡住"),
    ]
    return '<div class="storyboard-chain"><div class="chain-line motion-step motion-line-y" style="--step:0"></div>' + "".join(
        f'<div class="chain-card c{i+1} motion-step" style="--step:{i+1}"><b>{i+1}</b><div><strong>{esc(title)}</strong><small>{esc(note)}</small></div></div>'
        for i, (title, note) in enumerate(stages)
    ) + "</div>"


def render_split(frame: dict) -> str:
    items = list_items(frame, 4, 18)
    v = variant(frame).lower()
    left, right = split_even(items)
    return f"""
<div class="split split-{v}">
  <div class="route-panel panel a motion-step" style="--step:0">
    <div class="route-title">普通做法</div>
    {"".join(f'<div class="route-step">{esc(item)}</div>' for item in left)}
  </div>
  <div class="route-panel panel b motion-step" style="--step:1">
    <div class="route-title">系统做法</div>
    {"".join(f'<div class="route-step">{esc(item)}</div>' for item in right)}
  </div>
</div>"""


def render_loop(frame: dict) -> str:
    items = list_items(frame, 3, 16)
    v = variant(frame).lower()
    return f"""
<div class="loop loop-{v}">
  <div class="loop-ring motion-step motion-scale" style="--step:0"></div>
  {"".join(f'<div class="loop-card panel {chr(97+i)} motion-step" style="--step:{i}">{esc(item)}</div>' for i, item in enumerate(items[:3]))}
  <div class="loop-center">{esc(clamp_text(visible_note(frame), 32))}</div>
</div>"""


def render_gate(frame: dict) -> str:
    if variant(frame) == "B":
        return render_risk_grid(frame)
    items = list_items(frame, 4, 16)
    v = variant(frame).lower()
    left, right = split_even(items)
    return f"""
<div class="gate gate-{v}">
  <div class="gate-card panel left motion-step" style="--step:0">{"<br>".join(esc(x) for x in left)}</div>
  <div class="gate-core"></div>
  <div class="gate-card panel right motion-step" style="--step:1">{"<br>".join(esc(x) for x in right)}</div>
</div>"""


def render_risk_grid(frame: dict) -> str:
    items = list_items(frame, 4, 18)[:4]
    return '<div class="risk-grid">' + "".join(
        f'<div class="risk-card motion-step" data-index="{i+1}" style="--step:{i}">{esc(item)}</div>'
        for i, item in enumerate(items)
    ) + "</div>"


def render_stack(frame: dict) -> str:
    items = list_items(frame, 4, 18)[:4]
    v = variant(frame).lower()
    return f'<div class="stack stack-{v}">' + "".join(
        f'<div class="stack-layer panel motion-step" style="--step:{i}"><div class="stack-num">L{i+1}</div><div class="stack-text">{esc(item)}</div></div>'
        for i, item in enumerate(items)
    ) + "</div>"


def render_map(frame: dict) -> str:
    if creative_type(frame) == "Relationship Map":
        return render_creative_relationship_map(frame)
    items = list_items(frame, 5, 18)[:5]
    v = variant(frame).lower()
    return f'<div class="map map-{v}">' + "".join(
        f'<div class="map-node panel n{i+1} motion-step" style="--step:{i}">{esc(item)}</div>'
        for i, item in enumerate(items)
    ) + "</div>"


def render_creative_relationship_map(frame: dict) -> str:
    if str(frame.get("page_type") or "") in {"矩阵", "分类"}:
        from video_pipeline.renderers.html.template_data import render_taxonomy_matrix

        return render_taxonomy_matrix(frame)
    items = list_items(frame, 5, 16)[:5]
    center = clamp_text(frame.get("screen_text") or item_or(items, 0, "关系图"), 14)
    nodes = items[1:5]
    klass = f"creative-relationship-map variant-{variant(frame).lower()}"
    return f"""
<div class="{klass}"{motion_attr(frame)}>
  <div class="rel-line l1 motion-step motion-line-x" style="--step:1"></div>
  <div class="rel-line l2 motion-step motion-line-x" style="--step:2"></div>
  <div class="rel-line l3 motion-step motion-line-x" style="--step:3"></div>
  <div class="rel-line l4 motion-step motion-line-x" style="--step:4"></div>
  <div class="rel-center motion-step" style="--step:0">{esc(center)}</div>
  {''.join(f'<div class="rel-node n{i+1} motion-step" style="--step:{i+1}">{esc(node)}</div>' for i, node in enumerate(nodes[:4]))}
</div>"""


def render_radar(frame: dict) -> str:
    items = list_items(frame, 4, 14)
    v = variant(frame).lower()
    return f"""
<div class="metric-grid radar-{v}">
  {''.join(f'<div class="metric-card panel motion-step" style="--step:{i}"><div class="metric-symbol">0{i+1}</div><div class="metric-title">{esc(item)}</div></div>' for i, item in enumerate(items[:3]))}
  <div class="metric-chart panel motion-step" style="--step:3"><div class="metric-bar" style="height:92px"></div><div class="metric-bar" style="height:128px"></div><div class="metric-bar" style="height:170px"></div><div class="metric-bar" style="height:216px"></div></div>
  <div class="metric-note panel motion-step" style="--step:4"><b>信号判断</b>{esc(clamp_text(visible_note(frame), 48))}</div>
  <div class="metric-footer panel motion-step" style="--step:5">{esc(" / ".join(items[:4]))}</div>
</div>"""
