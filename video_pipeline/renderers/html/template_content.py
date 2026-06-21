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


def render_case_file(frame: dict) -> str:
    if creative_type(frame) == "Research Card":
        return render_creative_research_card(frame)
    items = list_items(frame, 4, 18)[:4]
    v = variant(frame).lower()
    return f"""
<div class="case-file case-{v} panel motion-step" style="--step:0">
  <div class="case-stamp">CASE REVIEW</div>
  <div class="case-grid">{''.join(f'<div class="case-card motion-step" style="--step:{i}">{esc(item)}</div>' for i, item in enumerate(items))}</div>
</div>"""


def render_creative_research_card(frame: dict) -> str:
    items = list_items(frame, 5, 18)[:5]
    title = clamp_text(frame.get("screen_text") or frame.get("scene_title") or item_or(items, 0, "推荐理由"), 22)
    label = "值得打开"
    if frame.get("content_type") == "book_recommendation":
        label = "书籍推荐"
    elif "github" in " ".join(items).lower() or "url" in " ".join(items).lower():
        label = "开源项目"
    notes = items[1:5]
    url = ""
    for candidate in [*items, str(frame.get("callout") or ""), str(frame.get("display_note") or "")]:
        match = re.search(r"https?://\S+", candidate)
        if match:
            url = match.group(0)
            break
    footer = url or clamp_text(visible_note(frame, "先收藏，再按场景打开试用"), 30)
    klass = f"creative-research-card variant-{variant(frame).lower()}"
    return f"""
<div class="{klass}"{motion_attr(frame)}>
  <section class="source-card motion-step" style="--step:0">
    <div class="source-label">{esc(label)}</div>
    <div class="source-title">{esc(title)}</div>
  </section>
  <div class="source-why">
    {''.join(f'<div class="source-note motion-step" style="--step:{i+1}">{esc(note)}</div>' for i, note in enumerate(notes[:4]))}
  </div>
  <div class="source-url motion-step" style="--step:5">{esc(footer)}</div>
</div>"""


def render_checklist(frame: dict) -> str:
    if creative_type(frame) == "Method Notebook":
        return render_creative_method_notebook(frame)
    has_url = any("github.com" in str(x).lower() or "wawuyu.cn" in str(x).lower() for x in frame.get("must_show_text", []))
    if has_url:
        items = [str(x).strip() for x in frame.get("must_show_text", []) if str(x).strip()][:4]
    else:
        if variant(frame) == "A":
            return render_paper_table(frame)
        items = list_items(frame, 6, 18)[:6]
    v = variant(frame).lower()
    extra = " url-list" if has_url else ""
    return f'<div class="checklist check-{v}{extra} panel">' + "".join(
        f'<div class="check-item motion-step{" url" if ("github.com" in item.lower() or "wawuyu.cn" in item.lower()) else ""}" style="--step:{i}">{esc(item)}</div>'
        for i, item in enumerate(items)
    ) + "</div>"


def render_creative_method_notebook(frame: dict) -> str:
    page_type = str(frame.get("page_type") or "")
    if page_type == "表格":
        from video_pipeline.renderers.html.template_data import render_paper_table

        return render_paper_table(frame)
    if page_type == "矩阵":
        from video_pipeline.renderers.html.template_data import render_taxonomy_matrix

        return render_taxonomy_matrix(frame)
    if page_type == "清单" and variant(frame) != "A":
        if str(frame.get("layout_signature") or "").startswith("guide_"):
            return render_guide_v2(frame)
        from video_pipeline.renderers.html.template_data import render_canvas_grid

        return render_canvas_grid(frame)
    if str(frame.get("layout_signature") or "").startswith("guide_"):
        return render_guide_v2(frame)
    items = list_items(frame, 6, 18)[:6]
    title = clamp_text(frame.get("screen_text") or frame.get("scene_title") or "方法清单", 18)
    klass = f"creative-method-notebook variant-{variant(frame).lower()}"
    return f"""
<div class="{klass}"{motion_attr(frame)}>
  <section class="notebook-sheet motion-step" style="--step:0">
    <div class="notebook-pin"></div>
    <div class="notebook-title">{esc(title)}</div>
    {''.join(f'<div class="method-row motion-step" style="--step:{i+1}"><b>{i+1}</b><span>{esc(item)}</span></div>' for i, item in enumerate(items[:6]))}
  </section>
</div>"""


def render_guide_v2(frame: dict) -> str:
    items = [clamp_text(x, 20) for x in frame.get("support_items", []) if clean_text(x)]
    if not items:
        items = list_items(frame, 6, 20)[:6]
    signature = str(frame.get("layout_signature") or "guide_task_cards")
    if signature == "guide_check_board":
        fallback_items = ["先判断任务", "再列证据", "风险提前写出", "结论必须上屏", "字幕避开正文", "最后手机检查"]
    else:
        fallback_items = ["目标观众", "停留理由", "核心冲突", "必须信息", "画面承载", "截图价值"]
    for fallback in fallback_items:
        if len(items) >= 6:
            break
        if fallback not in items:
            items.append(fallback)
    hero = clamp_text(frame.get("hero_item") or frame.get("screen_text") or frame.get("scene_title") or "行动清单", 28)
    note = clamp_text(visible_note(frame, "先把内容结构拆清楚，再进入画面设计"), 28)
    if signature == "guide_manual_steps":
        rows = "".join(
            f'<div class="v2-manual-step motion-step" style="--step:{i+1}"><b>{i+1:02d}</b><span>{esc(item)}</span></div>'
            for i, item in enumerate(items[:5])
        )
        return f'<div class="v2-guide-manual"><div class="v2-guide-hero motion-step" style="--step:0">{esc(hero)}</div>{rows}<div class="v2-guide-stamp motion-step" style="--step:6">{esc(note)}</div></div>'
    if signature == "guide_check_board":
        rows = "".join(
            f'<div class="v2-check-tile {"primary" if i == 0 else ""} motion-step" style="--step:{i+1}"><b>{i+1:02d}</b><span>{esc(item)}</span></div>'
            for i, item in enumerate(items[:6])
        )
        return f'<div class="v2-check-board"><div class="v2-guide-hero motion-step" style="--step:0">{esc(hero)}</div><div class="v2-check-grid">{rows}</div><div class="v2-guide-stamp motion-step" style="--step:7">{esc(note)}</div></div>'
    cards = "".join(
        f'<div class="v2-task-card {"primary" if i == 0 else ""} motion-step" style="--step:{i+1}"><b>{i+1}</b><span>{esc(item)}</span></div>'
        for i, item in enumerate(items[:6])
    )
    return f'<div class="v2-task-layout"><div class="v2-guide-hero motion-step" style="--step:0">{esc(hero)}</div><div class="v2-task-cluster">{cards}</div><div class="v2-guide-stamp motion-step" style="--step:7">{esc(note)}</div></div>'


def render_summary(frame: dict) -> str:
    if str(frame.get("layout_signature") or "").startswith("summary_"):
        return render_summary_v2(frame)
    if variant(frame) == "C":
        return render_summary_roles(frame)
    items = list_items(frame, 3, 16)
    v = variant(frame).lower()
    return f"""
<div class="summary-grid summary-{v}">
  <div class="summary-main panel motion-step" style="--step:0">{esc(frame.get("screen_text"))}</div>
  <div class="summary-lanes">{''.join(f'<div class="summary-lane panel motion-step" style="--step:{i+1}">{esc(item)}</div>' for i, item in enumerate(items[:3]))}</div>
</div>"""


def render_quote_poster(frame: dict) -> str:
    if creative_type(frame) == "Quote Editorial":
        return render_creative_quote_editorial(frame)
    items = list_items(frame, 4, 22)
    return f"""
<div class="quote-poster">
  <div class="quote-mark">“</div>
  <div class="quote-main panel motion-step" style="--step:0">{esc(frame.get("screen_text") or item_or(items, 0, "核心观点"))}</div>
  <div class="quote-foot motion-step" style="--step:1">{esc(frame.get("callout") or item_or(items, 1, ""))}</div>
</div>"""


def render_creative_quote_editorial(frame: dict) -> str:
    if str(frame.get("layout_signature") or "").startswith("summary_") or str(frame.get("page_type") or "") in {"金句", "总结"}:
        return render_summary_v2(frame)
    if str(frame.get("layout_signature") or "").startswith("cover_"):
        return render_cover_v2(frame)
    items = list_items(frame, 2, 22)
    quote = clamp_text(frame.get("screen_text") or item_or(items, 0, "核心观点"), 42)
    foot = clamp_text(visible_note(frame, item_or(items, 1, "")), 34)
    foot_html = ""
    if foot and not is_duplicate_visible_text(foot, quote, frame.get("scene_title", "")):
        foot_html = f'<div class="editorial-foot motion-step" style="--step:2">{esc(foot)}</div>'
    chips = [
        clamp_text(item, 14)
        for item in items
        if not is_duplicate_visible_text(item, quote, foot, frame.get("scene_title", ""))
    ][:4]
    chips_html = ""
    if chips:
        chips_html = '<div class="editorial-chips">' + "".join(
            f'<div class="editorial-chip motion-step" style="--step:{i+3}">{esc(chip)}</div>'
            for i, chip in enumerate(chips)
        ) + "</div>"
    klass = f"creative-quote-editorial variant-{variant(frame).lower()}"
    return f"""
<div class="{klass}"{motion_attr(frame)}>
  <div class="editorial-mark">“</div>
  <div class="editorial-quote motion-step" style="--step:1">{esc(quote)}</div>
  {foot_html}
  {chips_html}
</div>"""


def render_intro_radar_cover(frame: dict) -> str:
    text_blob = " ".join(str(x or "") for x in [frame.get("screen_text"), frame.get("scene_title"), frame.get("screen_title")])
    is_github_roundup = "github" in text_blob.lower() or "开源" in text_blob
    if is_github_roundup:
        title = "本周 GitHub\n开源项目雷达"
    else:
        title = clamp_text(frame.get("screen_title") or frame.get("scene_title") or "本期主题", 18)
    raw_items = ["GitHub", "开源项目", "AI Agent", "效率工具", "本周热榜"]
    count = "14"
    count_match = re.search(r"(\d+)\s*个", text_blob + " " + " ".join(raw_items))
    if count_match:
        count = count_match.group(1)
    chips = raw_items[:5]
    return f"""
<div class="intro-radar-cover">
  <div class="intro-field motion-step" style="--step:0">WEEKLY OPEN SOURCE RADAR</div>
  <div class="intro-title motion-step" style="--step:1">{esc(title)}</div>
  <div class="intro-deck motion-step" style="--step:2">从工具箱、AI Agent 到推理加速，先替你筛一遍</div>
  <div class="intro-radar motion-step" style="--step:2">
    <div class="radar-ring-a"></div>
    <div class="radar-ring-b"></div>
    <div class="radar-arm"></div>
    <div class="intro-count"><b>{esc(count)}</b><span>PROJECTS</span></div>
    {''.join(f'<span class="intro-dot d{i+1}">{esc(chip)}</span>' for i, chip in enumerate(chips[:5]))}
  </div>
  <div class="intro-bottom motion-step" style="--step:7">14 个项目，一页一个判断</div>
  <div class="intro-radar-index">
    <span class="motion-step" style="--step:8"><b>01</b>效率工具</span>
    <span class="motion-step" style="--step:9"><b>02</b>AI 编码</span>
    <span class="motion-step" style="--step:10"><b>03</b>安全 / 推理</span>
  </div>
</div>"""


def render_outro_subscribe_card(frame: dict) -> str:
    items = [clamp_text(x, 18) for x in frame.get("support_items", []) if clean_text(x)]
    text_blob = " ".join(str(x) for x in [frame.get("screen_text"), frame.get("scene_title"), *items])
    account = "娇姐话AI圈"
    match = re.search(r"公众号[:：]\s*([^\s，。/]+)", text_blob)
    if match:
        account = clamp_text(match.group(1), 16)
    else:
        for item in items:
            if "娇姐" in item or "AI圈" in item:
                account = clamp_text(item.replace("公众号：", "").replace("公众号:", ""), 16)
                break
    if "逛逛 GitHub" in text_blob:
        account = "逛逛 GitHub"
    title = "关注逛逛 GitHub"
    if "娇姐" in text_blob and "逛逛 GitHub" not in text_blob:
        title = "更多 AI 干货"
    chips = ["开源项目雷达", "AI 工具拆解", "实操工作流"]
    return f"""
<div class="outro-subscribe-card">
  <div class="outro-label motion-step" style="--step:0">KEEP THE RADAR ON</div>
  <div class="outro-title motion-step" style="--step:1">{esc(title)}</div>
  <div class="outro-account-card motion-step" style="--step:2">
    <div class="outro-stamp">关注</div>
    <div class="outro-account-kicker">公众号</div>
    <div class="outro-account-name">{esc(account)}</div>
    <div class="outro-account-note">每周把值得打开的开源项目，整理成能收藏的一页</div>
  </div>
  <div class="outro-chip-row">
    {''.join(f'<span class="motion-step" style="--step:{i+3}">{esc(chip)}</span>' for i, chip in enumerate(chips))}
  </div>
  <div class="outro-final-line motion-step" style="--step:6">下期继续盘点真正值得装进工具箱的项目</div>
</div>"""


def render_roundup_billboard(frame: dict) -> str:
    items = [clamp_text(x, 14) for x in frame.get("support_items", []) if clean_text(x)]
    lanes = ["效率工具", "AI Agent", "客服系统", "LLM 推理"]
    for item in items:
        if len(lanes) >= 4:
            break
        if not is_duplicate_visible_text(item, " ".join(lanes)):
            lanes.append(item)
    return f"""
<div class="roundup-billboard">
  <div class="roundup-kicker motion-step" style="--step:0">OPEN SOURCE HOT LIST</div>
  <div class="roundup-title motion-step" style="--step:1">本周 GitHub<br>开源热榜</div>
  <div class="roundup-scoreboard motion-step" style="--step:2">
    <div class="roundup-score-main"><b>14</b><span>PROJECTS</span></div>
    <div class="roundup-score-copy">从效率工具到 AI Agent，先抓值得打开的项目</div>
  </div>
  <div class="roundup-lanes">
    {''.join(f'<div class="roundup-lane motion-step" style="--step:{i+3}"><b>0{i+1}</b><span>{esc(item)}</span></div>' for i, item in enumerate(lanes[:4]))}
  </div>
</div>"""


def render_roundup_collection_summary(frame: dict) -> str:
    items = [clamp_text(x, 14) for x in frame.get("support_items", []) if clean_text(x)]
    if len(items) < 5:
        items = ["效率工具", "Agent 账本", "代码记忆", "安全扫描", "推理加速"]
    return f"""
<div class="roundup-collection">
  <div class="collection-kicker motion-step" style="--step:0">SAVE THE MAP</div>
  <div class="collection-title motion-step" style="--step:1">收藏这份<br>开源项目雷达</div>
  <div class="collection-map motion-step" style="--step:2">
    <div class="collection-core">14 个项目<br><span>按场景收藏</span></div>
    {''.join(f'<div class="collection-node n{i+1} motion-step" style="--step:{i+3}">{esc(item)}</div>' for i, item in enumerate(items[:5]))}
  </div>
  <div class="collection-note motion-step" style="--step:8">不是看热闹，是把下周可能用到的工具先放进清单</div>
</div>"""


def render_cover_v2(frame: dict) -> str:
    if int(frame.get("scene_id") or 0) == 2 and "GitHub" in str(frame.get("screen_text") or frame.get("scene_title") or ""):
        return render_roundup_billboard(frame)
    if str(frame.get("scene_kind") or "") == "intro" or (
        int(frame.get("scene_id") or 0) == 1 and "今天娇姐聊聊" in str(frame.get("screen_text") or frame.get("scene_title") or "")
    ):
        return render_intro_radar_cover(frame)
    quote = clamp_text(frame.get("screen_text") or frame.get("scene_title") or "核心判断", 40)
    hero = clamp_text(frame.get("hero_item") or quote, 30)
    chips = [clamp_text(x, 14) for x in frame.get("support_items", []) if clean_text(x)][:4]
    if not chips:
        chips = list_items(frame, 4, 14)[:4]
    return f"""
<div class="v2-cover-statement">
  <div class="v2-cover-kicker motion-step" style="--step:0">FIELD MANUAL</div>
  <div class="v2-cover-title motion-step" style="--step:1">{esc(quote)}</div>
  <div class="v2-cover-hero motion-step" style="--step:2">{esc(hero)}</div>
  <div class="v2-cover-chips">{''.join(f'<span class="motion-step" style="--step:{i+3}">{esc(chip)}</span>' for i, chip in enumerate(chips[:4]))}</div>
</div>"""


def render_summary_v2(frame: dict) -> str:
    if str(frame.get("scene_kind") or "") == "outro" or str(frame.get("content_type") or "") == "closing":
        return render_outro_subscribe_card(frame)
    if "收藏这份开源项目雷达" in str(frame.get("screen_text") or frame.get("scene_title") or ""):
        return render_roundup_collection_summary(frame)
    claim = clamp_text(frame.get("hero_item") or frame.get("screen_text") or frame.get("scene_title") or "竞争点是工作流", 36)
    items = [clamp_text(x, 16) for x in frame.get("support_items", []) if clean_text(x)]
    if not items:
        items = list_items(frame, 6, 16)[:6]
    summary_roles = ["AI 负责理解", "HTML/CSS 负责呈现", "模板库负责复用", "视觉 DNA 负责识别", "动效负责节奏", "手机检查负责质量"]
    for item in summary_roles:
        if len(items) >= 6:
            break
        if item not in items:
            items.append(item)
    signature = str(frame.get("layout_signature") or "summary_system_map")
    if signature == "summary_quote_lock":
        pills = "".join(
            f'<div class="v2-summary-pill motion-step" style="--step:{i+2}">{esc(item)}</div>'
            for i, item in enumerate(items[:6])
        )
        note = clamp_text(visible_note(frame, "把整套系统收束成一句可记住的话"), 34)
        return f'<div class="v2-summary-quote"><div class="v2-summary-big motion-step" style="--step:0">{esc(claim)}</div><div class="v2-summary-foot motion-step" style="--step:1">{esc(note)}</div><div class="v2-summary-pill-grid">{pills}</div></div>'
    roles = "".join(
        f'<div class="v2-role-pill motion-step" style="--step:{i+1}">{esc(item)}</div>'
        for i, item in enumerate(items[:6])
    )
    return f'<div class="v2-summary-map"><div class="v2-summary-core motion-step" style="--step:0">{esc(claim)}</div><div class="v2-role-cloud">{roles}</div></div>'


def render_argument_card(frame: dict) -> str:
    items = list_items(frame, 6, 32)[:6]
    title = clamp_text(frame.get("screen_text") or frame.get("scene_title") or "核心判断", 48)
    explain = clamp_text(frame.get("display_note") or frame.get("callout") or item_or(items, 0, ""), 52)
    proof_items = items[:3]
    conclusion = clamp_text(item_or(items, 3, frame.get("callout") or frame.get("display_note") or ""), 38)
    if is_duplicate_visible_text(conclusion, title, explain, " ".join(proof_items)):
        conclusion = clamp_text(item_or(items, 4, ""), 38)
    conclusion_html = optional_block("argument-conclusion", conclusion, 5)
    return f"""
<div class="argument-card" data-anim="staggered-reveal">
  <div class="argument-kicker motion-step" style="--step:0">这一页先记住</div>
  <div class="argument-title motion-step" style="--step:1">{esc(title)}</div>
  <div class="argument-explain motion-step" style="--step:2">{esc(explain)}</div>
  <div class="argument-proof-grid">
    {''.join(f'<div class="argument-proof motion-step" style="--step:{i+3}"><b>{i+1}</b><span>{esc(item)}</span></div>' for i, item in enumerate(proof_items))}
  </div>
  {conclusion_html}
</div>"""


def render_formula_board(frame: dict) -> str:
    items = list_items(frame, 3, 14)
    terms = [item_or(items, i, "") for i in range(3)]
    return f"""
<div class="formula-board panel">
  <div class="formula-eq motion-step" style="--step:0">{esc(terms[0])}{' + ' if terms[1] else ''}{esc(terms[1])}<br>{'= ' if terms[2] else ''}{esc(terms[2])}</div>
  <div class="formula-parts">{''.join(f'<div class="formula-part motion-step" style="--step:{i+1}">{esc(x)}</div>' for i, x in enumerate(items[:3]))}</div>
  <div class="formula-note motion-step" style="--step:4">{esc(clamp_text(visible_note(frame), 42))}</div>
</div>"""


def render_quadrant(frame: dict) -> str:
    items = list_items(frame, 4, 14)[:4]
    axes = ["HIGH / EASY", "HIGH / HARD", "LOW / EASY", "LOW / HARD"]
    return '<div class="quadrant">' + "".join(
        f'<div class="quad-cell panel motion-step" style="--step:{i}" data-axis="{axes[i]}">{esc(item)}</div>' for i, item in enumerate(items)
    ) + "</div>"


def render_decision_tree(frame: dict) -> str:
    return render_semantic_router(frame)


def render_semantic_router(frame: dict) -> str:
    items = list_items(frame, 5, 18)
    pairs = [
        (item_or(items, 0, "对比"), "对比 / 风险页"),
        (item_or(items, 1, "步骤"), "步骤 / 清单页"),
        (item_or(items, 2, "流程"), "流程 / 闭环页"),
        (item_or(items, 3, "证据"), "大数字证据页"),
    ]
    return f"""
<div class="semantic-router">
  <div class="semantic-root motion-step" style="--step:0">{esc(items[4] if len(items) > 4 else "模板匹配")}</div>
  <div class="semantic-grid">
    {''.join(f'<div class="semantic-card motion-step" style="--step:{i+1}"><b>{esc(a)}</b><span>{esc(b)}</span></div>' for i, (a, b) in enumerate(pairs))}
  </div>
</div>"""


def render_summary_roles(frame: dict) -> str:
    items = list_items(frame, 7, 14)
    claim = clamp_text(frame.get("screen_text") or frame.get("scene_title") or "竞争点是工作流", 30)
    roles = items[:6]
    action = clamp_text(visible_note(frame, "关注公众号：娇姐话AI圈"), 28)
    if is_duplicate_visible_text(action, claim, " ".join(roles)):
        action = ""
    return f"""
<div class="summary-roles">
  <div class="summary-claim motion-step" style="--step:0">{esc(claim)}</div>
  <div class="role-strip">
    {''.join(f'<div class="role-card motion-step" style="--step:{i+1}">{esc(x)}</div>' for i, x in enumerate(roles[:6]))}
  </div>
  {optional_block("summary-action", action, 7)}
</div>"""


def render_legacy_decision_tree(frame: dict) -> str:
    items = list_items(frame, 4, 16)
    return f"""
<div class="decision-tree">
  <div class="decision-root panel motion-step" style="--step:0">{esc(frame.get("screen_text") or item_or(items, 0, "判断"))}</div>
  {"".join(f'<div class="decision-branch b{i} panel motion-step" style="--step:{i}">{esc(item)}</div>' for i, item in enumerate(items[1:4], start=1))}
</div>"""
