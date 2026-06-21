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


def highlight_style(focus: str | None) -> str:
    mapping = {
        "left_sidebar": "left:54px;top:38px;width:210px;height:540px;",
        "whole_menu": "left:285px;top:78px;width:430px;height:500px;",
        "menu_top": "left:285px;top:78px;width:430px;height:260px;",
        "search_results": "left:230px;top:110px;width:560px;height:360px;",
        "plugin_list": "left:230px;top:130px;width:610px;height:410px;",
        "automation_entry": "left:250px;top:150px;width:560px;height:360px;",
        "automation_create": "left:250px;top:150px;width:560px;height:360px;",
        "side_chat_panel": "right:70px;top:80px;width:360px;height:500px;",
        "branch_entry": "left:285px;top:265px;width:430px;height:190px;",
        "thread_list": "left:90px;top:100px;width:430px;height:430px;",
    }
    return mapping.get(focus or "", "left:80px;top:80px;width:420px;height:360px;")


def magnifier_style(focus: str | None) -> str:
    mapping = {
        "left_sidebar": "left:-34px;top:-28px;",
        "whole_menu": "left:-250px;top:-70px;",
        "menu_top": "left:-250px;top:-72px;",
        "search_results": "left:-210px;top:-96px;",
        "plugin_list": "left:-210px;top:-118px;",
        "automation_entry": "left:-224px;top:-132px;",
        "automation_create": "left:-224px;top:-132px;",
        "side_chat_panel": "left:-470px;top:-80px;",
        "branch_entry": "left:-250px;top:-255px;",
        "thread_list": "left:-78px;top:-90px;",
    }
    return mapping.get(focus or "", "left:-80px;top:-80px;")


def focus_label(focus: str | None) -> str:
    mapping = {
        "left_sidebar": "侧边栏",
        "whole_menu": "菜单功能",
        "menu_top": "顶部操作",
        "search_results": "搜索结果",
        "plugin_list": "插件列表",
        "automation_entry": "自动化入口",
        "automation_create": "创建自动化",
        "side_chat_panel": "侧边聊天",
        "branch_entry": "分支入口",
        "thread_list": "任务列表",
    }
    return mapping.get(focus or "", "重点区域")


def render_inspection(frame: dict, screenshot_dir: Path) -> str:
    asset = frame.get("screenshot_asset")
    img = screenshot_dir / asset if asset else None
    if not img or not img.exists():
        raise FileNotFoundError(asset or "missing screenshot asset")
    v = variant(frame).lower()
    focus = frame.get("highlight_focus")
    callout = esc(clamp_text(visible_note(frame), 46))
    label = esc(focus_label(focus))

    if v == "b":
        return f"""
<div class="inspection inspection-b">
  <div class="shot"><img src="{esc(css_url(img))}" alt=""></div>
  <div class="highlight-box motion-step" style="--step:0;{highlight_style(focus)}"></div>
  <div class="magnifier-window motion-step" style="--step:1"><img src="{esc(css_url(img))}" alt="" style="{magnifier_style(focus)}"></div>
  <div class="connector-line motion-step motion-line-x" style="--step:1;left:410px;top:235px;--motion-base-transform:rotate(-18deg);"></div>
  <div class="inspection-card panel motion-step" style="--step:2">
    <h2>局部放大讲清楚</h2>
    <p>{callout}</p>
  </div>
</div>"""

    if v == "c":
        return f"""
<div class="inspection inspection-c">
  <div class="shot"><img src="{esc(css_url(img))}" alt=""></div>
  <div class="highlight-box motion-step" style="--step:0;{highlight_style(focus)}"></div>
  <div class="annotation-chip motion-step" style="--step:1;left:42px;top:42px;">1. {label}</div>
  <div class="annotation-chip motion-step" style="--step:2;left:84px;top:608px;">2. 只讲一个重点</div>
  <div class="inspection-card panel motion-step" style="--step:3">
    <h2>注释层逐步出现</h2>
    <p>{callout}</p>
  </div>
</div>"""

    return f"""
<div class="inspection inspection-a">
  <div class="shot"><img src="{esc(css_url(img))}" alt=""></div>
  <div class="focus-tag motion-step" style="--step:0">{label}</div>
  <div class="highlight-box motion-step" style="--step:1;{highlight_style(focus)}"></div>
  <div class="inspection-card panel motion-step" style="--step:2">
    <h2>当前只讲一个区域</h2>
    <p>{callout}</p>
  </div>
</div>"""
