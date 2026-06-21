#!/usr/bin/env python3
from __future__ import annotations

import re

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


def render_funnel(frame: dict) -> str:
    items = list_items(frame, 5, 16)[:5]
    return '<div class="funnel">' + "".join(
        f'<div class="funnel-row r{i+1} panel motion-step" style="--motion-base-transform:translateX(-50%);--step:{i}">{esc(item)}</div>' for i, item in enumerate(items)
    ) + "</div>"


def render_timeline_film(frame: dict) -> str:
    items = list_items(frame, 5, 18)[:5]
    return '<div class="timeline-film"><div class="film-strip panel">' + "".join(
        f'<div class="film-frame motion-step" style="--step:{i}"><b>T{i+1}</b><span>{esc(item)}</span></div>' for i, item in enumerate(items)
    ) + "</div></div>"


def render_leaderboard(frame: dict) -> str:
    items = list_items(frame, 5, 18)[:5]
    return '<div class="leaderboard panel">' + "".join(
        f'<div class="rank-row motion-step" style="--step:{i}"><div class="rank-no">#{i+1}</div><div>{esc(item)}</div><div class="rank-score">{95-i*7}</div></div>' for i, item in enumerate(items)
    ) + "</div>"


def render_conversation(frame: dict) -> str:
    items = list_items(frame, 4, 22)[:4]
    return '<div class="conversation">' + "".join(
        f'<div class="bubble {chr(97+i)} panel motion-step" style="--step:{i}">{esc(item)}</div>' for i, item in enumerate(items)
    ) + "</div>"


def render_evidence_wall(frame: dict) -> str:
    items = list_items(frame, 5, 18)[:5]
    return '<div class="evidence-wall">' + "".join(
        f'<div class="evidence-card panel {"big" if i == 0 else ""} motion-step" style="--step:{i}">{esc(item)}</div>' for i, item in enumerate(items)
    ) + "</div>"


def render_data_evidence_stack(frame: dict) -> str:
    if creative_type(frame) == "Data Poster":
        return render_creative_data_poster(frame)
    title_blob = " ".join([clean_text(frame.get("scene_title")), clean_text(frame.get("screen_text"))] + [clean_text(x) for x in frame.get("must_show_text", [])])
    if "模板" in title_blob and "变体" in title_blob:
        return render_template_matrix(frame)
    raw_items = list_items(frame, 7, 30)[:7]
    number, unit = split_number_label(raw_items[0] if raw_items else frame.get("screen_text", "重点"), label_limit=20)
    has_real_number = bool(number)
    if not number:
        number = clamp_text(frame.get("screen_text") or (raw_items[0] if raw_items else "重点"), 24)
        unit = "关键信息"
    cards = raw_items[1:6]
    conclusion = clamp_text(visible_note(frame, frame.get("screen_text")), 44)
    lead = clamp_text(visible_note(frame, "先给判断，再用依据讲清楚为什么重要。"), 46)
    return f"""
<div class="data-evidence-stack{' ' if has_real_number else ' no-number'}">
  <div class="data-number motion-step" style="--step:0">{esc(number)}</div>
  <div class="data-unit motion-step" style="--step:0">{esc(unit)}</div>
  <div class="data-lead motion-step" style="--step:1">{esc(lead)}</div>
  <div class="data-cards">
    {''.join(render_data_card(card, i + 2, 28) for i, card in enumerate(cards))}
  </div>
  <div class="data-conclusion motion-step" style="--step:6">{esc(conclusion)}</div>
</div>"""


def render_creative_data_poster(frame: dict) -> str:
    raw_items = list_items(frame, 7, 30)[:7]
    number, unit = split_number_label(raw_items[0] if raw_items else frame.get("screen_text", ""), label_limit=22)
    if not number:
        number, unit = split_number_label(frame.get("screen_text", ""), label_limit=22)
    if not number:
        number = clamp_text(raw_items[0] if raw_items else "重点", 16)
        unit = "关键发现"
    number_class = " poster-text-number" if re.search(r"[\u4e00-\u9fff]", number) and not re.search(r"\d", number) else ""
    chips = raw_items[1:6]
    claim = clamp_text(display_title(frame), 42)
    bottom = clamp_text(display_note(frame), 46)
    bottom_html = ""
    if bottom and not is_duplicate_visible_text(bottom, claim, number, unit, " ".join(chips)):
        bottom_html = f'<div class="poster-bottom motion-step" style="--step:6">{esc(bottom)}</div>'
    klass = f"creative-data-poster variant-{variant(frame).lower()}"
    return f"""
<div class="{klass}"{motion_attr(frame)}>
  <div class="poster-number{number_class} motion-step" style="--step:0">{esc(number)}</div>
  <div class="poster-unit motion-step" style="--step:0">{esc(unit)}</div>
  <div class="poster-claim motion-step" style="--step:1">{esc(claim)}</div>
  <div class="poster-stack">
    {''.join(render_data_card(chip, i + 2, 30).replace('data-card', 'poster-chip') for i, chip in enumerate(chips))}
  </div>
  {bottom_html}
</div>"""


def render_template_matrix(frame: dict) -> str:
    families = ["大数字页", "对比页", "步骤页", "截图页"]
    labels = ["A 清晰", "B 冲击", "C 收藏"]
    raw = [clean_text(x) for x in frame.get("must_show_text", []) if clean_text(x)]
    for text in raw:
        if text.endswith("页") and text not in families and len(families) < 4:
            families.append(text)
    cells = ['<div class="matrix-cell head">模板族</div>']
    cells.extend(f'<div class="matrix-cell head">{esc(x)}</div>' for x in labels)
    for row, family in enumerate(families[:4]):
        cells.append(f'<div class="matrix-cell family motion-step" style="--step:{row}">{esc(family)}</div>')
        for col, _label in enumerate(labels):
            cells.append(
                f'<div class="matrix-cell motion-step" style="--step:{row + col + 1}"><div class="mark"></div></div>'
            )
    return '<div class="template-matrix">' + "".join(cells) + "</div>"


def render_before_after_bench(frame: dict) -> str:
    items = list_items(frame, 8, 26)[:8]
    old_items, new_items = split_even(items)
    prefixed_old = []
    prefixed_new = []
    for item in items:
        old_clean = re.sub(r"^(?:旧做法|以前|过去|RPA|Old|Before)\s*[:：]\s*", "", item, flags=re.I)
        if old_clean != item:
            prefixed_old.append(old_clean)
            continue
        new_clean = re.sub(r"^(?:新做法|现在|未来|Codex|Agent|New|After)\s*[:：]\s*", "", item, flags=re.I)
        if new_clean != item:
            prefixed_new.append(new_clean)
    if prefixed_old and prefixed_new:
        old_items, new_items = prefixed_old, prefixed_new
    if not old_items:
        old_items = [clamp_text(frame.get("screen_text") or frame.get("scene_title") or "旧做法", 24)]
    if not new_items:
        new_items = [clamp_text(visible_note(frame) or item_or(items, 0, "新做法"), 24)]
    old_items = [re.sub(r"^旧做法[:：]\s*", "", x) for x in old_items]
    new_items = [re.sub(r"^新做法[:：]\s*", "", x) for x in new_items]
    caption = clamp_text(visible_note(frame), 46)
    caption_html = ""
    if caption and not is_duplicate_visible_text(caption, frame.get("scene_title", ""), frame.get("screen_text", ""), " ".join(items)):
        caption_html = f'<div class="bench-caption motion-step" style="--step:3">{esc(caption)}</div>'
    return f"""
<div class="before-after-bench">
  <div class="bench-board">
    <section class="bench-col bench-old motion-step" style="--step:0">
      <div class="bench-label">旧做法</div>
      {''.join(f'<p class="bench-point">{esc(x)}</p>' for x in old_items)}
    </section>
    <section class="bench-col bench-new motion-step" style="--step:1">
      <div class="bench-label">新做法</div>
      {''.join(f'<p class="bench-point">{esc(x)}</p>' for x in new_items)}
    </section>
  </div>
  <div class="bench-arrow motion-step" style="--step:2">→</div>
  {caption_html}
</div>"""


def render_reading_margin_notes(frame: dict) -> str:
    items = list_items(frame, 4, 22)[:4]
    quote = clamp_text(frame.get("screen_text") or item_or(items, 0, "阅读笔记"), 38)
    note = clamp_text(visible_note(frame, item_or(items, 1, "")), 34)
    chip = clamp_text(item_or(items, 2, "适合深度知识选题"), 24)
    return f"""
<div class="reading-margin-notes">
  <div class="reading-quote motion-step" style="--step:0">{esc(quote)}</div>
  <div class="reading-note motion-step" style="--step:1">设计点：<br>{esc(note)}</div>
  <div class="reading-book motion-step" style="--step:2"></div>
  <div class="reading-chip motion-step" style="--step:3">{esc(chip)}</div>
</div>"""


def render_anatomy(frame: dict) -> str:
    items = list_items(frame, 5, 14)[:5]
    return f"""
<div class="anatomy">
  <div class="anatomy-core panel motion-step" style="--step:0">{esc(item_or(items, 0, "核心"))}</div>
  {''.join(f'<div class="anatomy-label l{i} panel motion-step" style="--step:{i}">{esc(item)}</div>' for i, item in enumerate(items[1:5], 1))}
</div>"""


def render_scorecard(frame: dict) -> str:
    items = list_items(frame, 6, 14)[:6]
    return '<div class="scorecard">' + "".join(
        f'<div class="score-item panel motion-step" style="--step:{i}"><div class="score-title">{esc(item)}</div><div class="score-bar"><div class="score-fill" style="--score:{88-i*9}%"></div></div></div>' for i, item in enumerate(items)
    ) + "</div>"


def render_myth_fact(frame: dict) -> str:
    items = list_items(frame, 2, 24)
    return f"""
<div class="mythfact">
  <div class="myth panel motion-step" style="--step:0"><div class="badge-soft">误</div><div>{esc(item_or(items, 0, "旧理解"))}</div></div>
  <div class="fact panel motion-step" style="--step:1"><div class="badge-soft">正</div><div>{esc(item_or(items, 1, "新理解"))}</div></div>
</div>"""


def render_pyramid(frame: dict) -> str:
    items = list_items(frame, 5, 16)[:5]
    return '<div class="pyramid">' + "".join(
        f'<div class="pyramid-level p{i+1} panel motion-step" style="--motion-base-transform:translateX(-50%);--step:{i}">{esc(item)}</div>' for i, item in enumerate(items)
    ) + "</div>"


def render_canvas_grid(frame: dict) -> str:
    items = list_items(frame, 5, 18)[:5]
    labels = ["冲击", "变化", "行动", "信任"]
    hero = clamp_text(frame.get("screen_text") or "一屏只承担一个任务", 24)
    return f'<div class="task-cards"><div class="task-hero motion-step" style="--step:0">{esc(hero)}</div><div class="task-grid">' + "".join(
        f'<div class="task-card motion-step" style="--step:{i+1}"><b>{esc(labels[i] if i < len(labels) else "总结")}</b><span>{esc(item)}</span></div>'
        for i, item in enumerate(items[:4])
    ) + "</div></div>"


def render_calendar(frame: dict) -> str:
    items = list_items(frame, 6, 14)[:6]
    return '<div class="calendar">' + "".join(
        f'<div class="day-card panel motion-step" style="--step:{i}"><b>DAY {i+1}</b>{esc(item)}</div>' for i, item in enumerate(items)
    ) + "</div>"


def render_spotlight(frame: dict) -> str:
    items = list_items(frame, 2, 22)
    return f"""
<div class="spotlight">
  <div class="spotlight-main motion-step" style="--step:0">{esc(frame.get("screen_text") or item_or(items, 0, "重点"))}</div>
  <div class="spotlight-side panel motion-step" style="--step:1">{esc(frame.get("callout") or item_or(items, 1, ""))}</div>
</div>"""


def render_workflow_device(frame: dict) -> str:
    items = list_items(frame, 6, 12)[:6]
    focus = clamp_text(visible_note(frame, "把内容变成可复用工作流"), 18)
    nodes = []
    positions = ["n1", "n2", "n3", "n4", "n5", "n6"]
    for i, item in enumerate(items[:6]):
        nodes.append(f'<div class="workflow-node panel {positions[i]} motion-step" style="--step:{i+1}"><b>{i+1}</b>{esc(item)}</div>')
    return f"""
<div class="workflow-device">
  <div class="workflow-focus motion-step" style="--step:0"></div>
  {"".join(nodes)}
  <div class="workflow-line motion-step motion-line-x" style="left:278px;top:292px;width:86px;--motion-base-transform:rotate(0deg);--step:1"></div>
  <div class="workflow-line motion-step motion-line-x" style="left:584px;top:292px;width:86px;--motion-base-transform:rotate(0deg);--step:2"></div>
  <div class="workflow-line motion-step motion-line-x" style="left:789px;top:365px;width:192px;--motion-base-transform:rotate(90deg);--step:3"></div>
  <div class="workflow-line motion-step motion-line-x" style="left:278px;top:592px;width:86px;--motion-base-transform:rotate(0deg);--step:4"></div>
  <div class="workflow-line motion-step motion-line-x" style="left:584px;top:592px;width:86px;--motion-base-transform:rotate(0deg);--step:5"></div>
  <div class="annotation-chip motion-step" style="left:190px;right:190px;top:760px;text-align:center;--step:0">{esc(focus)}</div>
</div>"""


def render_paper_table(frame: dict) -> str:
    raw = list_items(frame, 5, 16)[:5]
    labels = ["口播", "画面任务", "必须出现", "模板类型", "截图价值"]
    rows = []
    for i, label in enumerate(labels):
        value = raw[i] if i < len(raw) else ["这一段讲什么", "这一屏为什么值得看", "数字 / 产品名 / URL", "证据页 / 对比页", "是否适合收藏转发"][i]
        rows.append(f'<div class="paper-row motion-step" style="--step:{i}"><b>{label}</b><span>{esc(value)}</span></div>')
    title = clamp_text(frame.get("scene_title") or frame.get("screen_text") or "分镜设计表", 10)
    return f"""
<div class="paper-table">
  <div class="paper-sheet motion-step" style="--step:0">
    <div class="paper-title">{esc(title)}</div>
    {''.join(rows)}
  </div>
  <div class="paper-arrow motion-step" style="--step:4"></div>
</div>"""


# PPT workflow renderers. These override the older generic/list-like versions above.
def render_timeline_film(frame: dict) -> str:
    return render_creative_timeline_board(frame)


def _content_items(frame: dict, max_count: int, limit: int = 18) -> list[str]:
    """Visible PPT content, preferring curated evidence over matching fallbacks."""
    items: list[str] = []
    title = clean_text(frame.get("screen_title") or frame.get("screen_text") or frame.get("scene_title"))
    for key in ["evidence_items", "must_show_text"]:
        for raw in frame.get(key, []) or []:
            text = clamp_text(clean_text(raw), limit)
            if not text:
                continue
            if title and (text == title or text in title):
                continue
            if any(marker in text.lower() for marker in ["layout", "template", "visual", "主视觉", "页面结构", "节点足够大", "字幕安全区"]):
                continue
            if text not in items:
                items.append(text)
            if len(items) >= max_count:
                return items
    return items


def _workflow_nodes(frame: dict) -> list[str]:
    items = _content_items(frame, 6, 16)
    defaults = ["输入", "拆解", "生成", "检查", "输出"]
    for item in defaults:
        if len(items) >= 5:
            break
        if item not in items:
            items.append(item)
    return items[:6]


def _blocks(frame: dict, role: str | None = None, limit: int = 6) -> list[dict]:
    raw = frame.get("evidence_blocks") or []
    blocks = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        text = clean_text(item.get("text"))
        if not text:
            continue
        block = {"role": clean_text(item.get("role") or "category"), "text": clamp_text(text, 34)}
        if role and block["role"] != role:
            continue
        if block not in blocks:
            blocks.append(block)
        if len(blocks) >= limit:
            break
    if blocks:
        return blocks
    return [{"role": "category", "text": item} for item in _content_items(frame, limit, 22)]


def _hero(frame: dict, fallback: str = "") -> str:
    return clamp_text(frame.get("hero_item") or frame.get("screen_title") or frame.get("screen_text") or fallback, 34)


def _support(frame: dict, limit: int = 5) -> list[str]:
    items = [clean_text(x) for x in frame.get("support_items", []) if clean_text(x)]
    if not items:
        items = [b["text"] for b in _blocks(frame, limit=limit)]
    return [clamp_text(x, 24) for x in items[:limit]]


def render_creative_timeline_board(frame: dict) -> str:
    if str(frame.get("page_type") or "") == "时间轴":
        return render_motion_timeline_board(frame)
    signature = str(frame.get("layout_signature") or "")
    if signature in {"flow_orbit", "flow_layers", "flow_roadmap", "flow_production_line"}:
        return render_flow_v2(frame)
    items = _workflow_nodes(frame)
    title = clamp_text(frame.get("screen_title") or frame.get("screen_text") or "工作流链路", 18)
    return f"""
<div class="ppt-workflow-track">
  <div class="ppt-track-title motion-step" style="--step:0">{esc(title)}</div>
  <div class="ppt-track-rail motion-step motion-line-x" style="--step:1"></div>
  <div class="ppt-track-grid">
    {''.join(f'<div class="ppt-track-node n{i+1} motion-step" style="--step:{i+1}"><b>{i+1:02d}</b><span>{esc(item)}</span></div>' for i, item in enumerate(items))}
  </div>
</div>"""


def render_flow_v2(frame: dict) -> str:
    signature = str(frame.get("layout_signature") or "flow_pipeline")
    blocks = _blocks(frame, limit=6)
    hero = _hero(frame, "工作流")
    if signature == "flow_orbit":
        cells = "".join(
            f'<div class="v2-orbit-node o{i+1} motion-step" style="--step:{i+1}"><b>{i+1:02d}</b><span>{esc(block["text"])}</span></div>'
            for i, block in enumerate(blocks[:5])
        )
        return f'<div class="v2-flow-orbit"><div class="v2-orbit-core motion-step" style="--step:0">{esc(hero)}</div>{cells}</div>'
    if signature == "flow_layers":
        labels = ["输入层", "拆解层", "生成层", "检查层"]
        cells = "".join(
            f'<div class="v2-layer-row motion-step" style="--step:{i+1}"><b>{esc(labels[i] if i < len(labels) else f"L{i+1}")}</b><span>{esc(block["text"])}</span></div>'
            for i, block in enumerate(blocks[:4])
        )
        return f'<div class="v2-flow-layers"><div class="v2-layer-hero motion-step" style="--step:0">{esc(hero)}</div>{cells}</div>'
    if signature == "flow_roadmap":
        if len(blocks) < 5:
            for text in ["钩子", "痛点", "证据", "机制", "结尾"]:
                if len(blocks) >= 5:
                    break
                if not any(block["text"] == text for block in blocks):
                    blocks.append({"role": "step", "text": text})
        cells = "".join(
            f'<div class="v2-road-stop r{i+1} motion-step" style="--step:{i+1}"><b>{i+1}</b><span>{esc(block["text"])}</span></div>'
            for i, block in enumerate(blocks[:5])
        )
        return f'<div class="v2-flow-roadmap"><div class="v2-road-hero motion-step" style="--step:0">{esc(hero)}</div><div class="v2-road-line motion-step motion-line-x" style="--step:1"></div>{cells}</div>'
    cells = "".join(
        f'<div class="v2-production-card motion-step" style="--step:{i+1}"><b>{i+1:02d}</b><span>{esc(block["text"])}</span></div>'
        for i, block in enumerate(blocks[:6])
    )
    return f'<div class="v2-production-line"><div class="v2-production-hero motion-step" style="--step:0">{esc(hero)}</div><div class="v2-production-grid">{cells}</div></div>'


def render_motion_timeline_board(frame: dict) -> str:
    steps = [clean_text(x) for x in frame.get("motion_steps", []) if clean_text(x)]
    if not steps:
        steps = list_items(frame, 5, 18)[:5]
    time_labels = ["0s", "0.5s", "1.2s", "2s", "Hold"]
    title = clamp_text(frame.get("screen_title") or "动效按口播节奏出现", 18)
    return f"""
<div class="motion-board">
  <div class="motion-board-title motion-step" style="--step:0">{esc(title)}</div>
  <div class="motion-axis motion-step motion-line-x" style="--step:1"></div>
  <div class="motion-events">
    {''.join(f'<div class="motion-event e{i+1} motion-step" style="--step:{i+1}"><b>{esc(time_labels[i] if i < len(time_labels) else str(i))}</b><span>{esc(step)}</span></div>' for i, step in enumerate(steps[:5]))}
  </div>
  <div class="motion-hold motion-step" style="--step:6">最后 30%-40% 保持稳定，让观众看清楚</div>
</div>"""


def render_template_matrix(frame: dict) -> str:
    blob = " ".join(
        [clean_text(frame.get("screen_title")), clean_text(frame.get("screen_text"))]
        + [clean_text(x) for x in frame.get("evidence_items", [])]
        + [clean_text(x) for x in frame.get("must_show_text", [])]
    )
    if str(frame.get("page_type") or "") in {"矩阵", "分类"} and not any(x in blob for x in ["模板", "变体", "A 版", "B 版", "C 版"]):
        return render_taxonomy_matrix(frame)
    families = ["大数字页", "对比页", "步骤页", "截图页"]
    labels = ["A 清晰", "B 冲击", "C 收藏"]
    raw = _content_items(frame, 8, 16)
    for text in raw:
        if text.endswith("页") and text not in families and len(families) < 4:
            families.append(text)
    cells = ['<div class="matrix-cell head">模板族</div>']
    cells.extend(f'<div class="matrix-cell head">{esc(x)}</div>' for x in labels)
    for row, family in enumerate(families[:4]):
        cells.append(f'<div class="matrix-cell family motion-step" style="--step:{row}">{esc(family)}</div>')
        for col, _label in enumerate(labels):
            cells.append(f'<div class="matrix-cell motion-step" style="--step:{row + col + 1}"><div class="mark"></div></div>')
    return '<div class="template-matrix">' + "".join(cells) + "</div>"


def render_taxonomy_matrix(frame: dict) -> str:
    signature = str(frame.get("layout_signature") or "")
    if signature in {"matrix_tag_wall", "matrix_axis_map", "matrix_variant_table"}:
        return render_matrix_v2(frame)
    title = clamp_text(frame.get("screen_title") or frame.get("screen_text") or "分类矩阵", 18)
    items = _content_items(frame, 6, 18)
    headings = ["Tech Manual", "Product Lab", "Reading Journal", "Editorial", "Data Story", "Screenshot"]
    while len(items) < 6:
        items.append(headings[len(items)])
    return f"""
<div class="taxonomy-board">
  <div class="taxonomy-title motion-step" style="--step:0">{esc(title)}</div>
  <div class="taxonomy-grid">
    {''.join(f'<div class="taxonomy-cell c{i+1} motion-step" style="--step:{i+1}"><b>{esc(headings[i])}</b><span>{esc(item)}</span></div>' for i, item in enumerate(items[:6]))}
  </div>
</div>"""


def render_matrix_v2(frame: dict) -> str:
    signature = str(frame.get("layout_signature") or "matrix_taxonomy")
    hero = _hero(frame, "分类地图")
    items = _support(frame, 6)
    if signature == "matrix_axis_map":
        cells = "".join(
            f'<div class="v2-axis-point p{i+1} motion-step" style="--step:{i+1}">{esc(item)}</div>'
            for i, item in enumerate(items[:5])
        )
        return f'<div class="v2-axis-map"><div class="v2-axis-title motion-step" style="--step:0">{esc(hero)}</div><div class="v2-axis-x"></div><div class="v2-axis-y"></div>{cells}</div>'
    if signature == "matrix_variant_table":
        rows = [
            ("大数字页", ["数字先压住", "证据卡跟进", "结论可截图"]),
            ("对比页", ["旧方式变弱", "新方案放大", "箭头给判断"]),
            ("步骤页", ["编号清楚", "路径可执行", "留出复盘点"]),
            ("截图页", ["主体不乱动", "高亮框解释", "关键 URL 可读"]),
        ]
        cols = ["A 清晰", "B 冲击", "C 收藏"]
        support = _support(frame, 6)
        if support:
            rows[0] = (clamp_text(support[0], 9), rows[0][1])
        if len(support) > 1:
            rows[1] = (clamp_text(support[1], 9), rows[1][1])
        cells = ['<div class="v2-variant-cell head">模板族</div>']
        cells.extend(f'<div class="v2-variant-cell head">{esc(col)}</div>' for col in cols)
        for row_index, (family, variants) in enumerate(rows):
            cells.append(f'<div class="v2-variant-cell family motion-step" style="--step:{row_index + 1}">{esc(family)}</div>')
            for col_index, copy in enumerate(variants):
                cells.append(
                    f'<div class="v2-variant-cell motion-step" style="--step:{row_index + col_index + 2}"><b>{esc(copy)}</b></div>'
                )
        return f'<div class="v2-variant-shell"><div class="v2-variant-hero motion-step" style="--step:0">{esc(hero)}</div><div class="v2-variant-table">' + "".join(cells) + "</div></div>"
    chips = "".join(
        f'<div class="v2-tag-chip t{i+1} motion-step" style="--step:{i+1}">{esc(item)}</div>'
        for i, item in enumerate(items[:6])
    )
    return f'<div class="v2-tag-wall"><div class="v2-tag-hero motion-step" style="--step:0">{esc(hero)}</div>{chips}</div>'


def render_before_after_bench(frame: dict) -> str:
    if str(frame.get("layout_signature") or "").startswith("compare_"):
        return render_compare_v2(frame)
    items = _content_items(frame, 8, 26) or list_items(frame, 8, 26)[:8]
    old_items = []
    new_items = []
    for item in items:
        old_clean = re.sub(r"^(?:旧做法|以前|过去|Old|Before)\s*[:：]\s*", "", item, flags=re.I)
        new_clean = re.sub(r"^(?:新做法|现在|未来|New|After|Agent|Codex)\s*[:：]\s*", "", item, flags=re.I)
        if old_clean != item:
            old_items.append(old_clean)
        elif new_clean != item:
            new_items.append(new_clean)
    if not (old_items and new_items):
        old_items, new_items = split_even(items)
    if not old_items:
        old_items = ["只找工具", "只做一条视频"]
    if not new_items:
        new_items = ["搭系统", "持续生产视频"]
    return f"""
<div class="before-after-bench ppt-bench">
  <div class="bench-board">
    <section class="bench-col bench-old motion-step" style="--step:0">
      <div class="bench-label">旧做法</div>
      {''.join(f'<p class="bench-point">{esc(x)}</p>' for x in old_items[:4])}
    </section>
    <section class="bench-col bench-new motion-step" style="--step:1">
      <div class="bench-label">新做法</div>
      {''.join(f'<p class="bench-point">{esc(x)}</p>' for x in new_items[:4])}
    </section>
  </div>
  <div class="bench-arrow motion-step" style="--step:2">→</div>
</div>"""


def render_compare_v2(frame: dict) -> str:
    old_items = [b["text"] for b in _blocks(frame, "old", 3)]
    new_items = [b["text"] for b in _blocks(frame, "new", 3)]
    if not old_items:
        old_items = ["旧方式不稳定", "信息没有承载"]
    if not new_items:
        new_items = ["新方式可复用", "关键证据上屏"]
    hero = _hero(frame, "旧方式 vs 新系统")
    signature = str(frame.get("layout_signature") or "compare_split")
    cls = "v2-compare-board"
    if signature == "compare_old_weak_new_strong":
        cls += " new-strong"
    if signature == "compare_error_correct":
        cls += " error-correct"
    return f"""
<div class="{cls}">
  <div class="v2-compare-hero motion-step" style="--step:0">{esc(hero)}</div>
  <section class="v2-compare-old motion-step" style="--step:1"><b>旧方式</b>{''.join(f'<p>{esc(x)}</p>' for x in old_items[:3])}</section>
  <section class="v2-compare-new motion-step" style="--step:2"><b>新系统</b>{''.join(f'<p>{esc(x)}</p>' for x in new_items[:3])}</section>
  <div class="v2-compare-arrow motion-step" style="--step:3">→</div>
</div>"""


def render_canvas_grid(frame: dict) -> str:
    items = _content_items(frame, 5, 18) or list_items(frame, 5, 18)[:5]
    labels = ["冲击", "变化", "行动", "信任"]
    hero = clamp_text(frame.get("screen_title") or frame.get("screen_text") or "一屏只承担一个任务", 24)
    return f'<div class="task-cards"><div class="task-hero motion-step" style="--step:0">{esc(hero)}</div><div class="task-grid">' + "".join(
        f'<div class="task-card motion-step" style="--step:{i+1}"><b>{esc(labels[i] if i < len(labels) else "总结")}</b><span>{esc(item)}</span></div>'
        for i, item in enumerate(items[:4])
    ) + "</div></div>"


def render_paper_table(frame: dict) -> str:
    if str(frame.get("layout_signature") or "").startswith("table_"):
        return render_table_v2(frame)
    raw = _content_items(frame, 5, 18) or list_items(frame, 5, 18)[:5]
    labels = ["口播", "画面任务", "必须出现", "页面类型", "字幕风险"]
    fallback = ["这一段讲什么", "这一屏证明什么", "数字 / 产品名 / URL", "证据页 / 对比页", "不要挡住正文"]
    rows = []
    for i, label in enumerate(labels):
        value = raw[i] if i < len(raw) else fallback[i]
        rows.append(f'<div class="paper-row motion-step" style="--step:{i}"><b>{label}</b><span>{esc(value)}</span></div>')
    title = clamp_text(frame.get("screen_title") or frame.get("scene_title") or frame.get("screen_text") or "分镜字段表", 14)
    return f"""
<div class="paper-table">
  <div class="paper-sheet motion-step" style="--step:0">
    <div class="paper-title">{esc(title)}</div>
    {''.join(rows)}
  </div>
  <div class="paper-arrow motion-step" style="--step:4"></div>
</div>"""


def render_table_v2(frame: dict) -> str:
    blocks = _blocks(frame, limit=6)
    hero = _hero(frame, "字段手册")
    signature = str(frame.get("layout_signature") or "table_field_manual")
    labels = ["字段", "用途", "证据", "风险", "动作", "结论"]
    rows = "".join(
        f'<div class="v2-table-row motion-step" style="--step:{i+1}"><b>{esc(labels[i] if i < len(labels) else block["role"])}</b><span>{esc(block["text"])}</span></div>'
        for i, block in enumerate(blocks[:6])
    )
    cls = "v2-field-manual"
    if signature == "table_annotation_form":
        cls += " annotated"
    if signature == "table_check_board":
        cls += " check-board"
    return f'<div class="{cls}"><div class="v2-table-hero motion-step" style="--step:0">{esc(hero)}</div>{rows}</div>'
