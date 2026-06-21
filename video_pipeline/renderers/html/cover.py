#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from video_pipeline.renderers.html.branding import COVER_SUBTITLE, COVER_TITLE, H, IP_BRAND, W, avatar_path, css_url, project_seed
from video_pipeline.renderers.html.exporter import screenshot_scale
from video_pipeline.renderers.html.layout_rules import base_css
from video_pipeline.renderers.html.motion import motion_css
from video_pipeline.renderers.html.template_styles import template_css
from video_pipeline.renderers.html.text_utils import clamp_text, esc
from video_pipeline.renderers.html.theme import theme_css


def cover_html(project: Path) -> str:
    avatar = avatar_path(project)
    avatar_html = f'<img src="{esc(css_url(avatar))}" alt="">' if avatar else ""
    seed = project_seed(project)
    cover_title = clamp_text(seed.get("project_title") or COVER_TITLE, 24)
    cover_subtitle = clamp_text(seed.get("cover_subtitle") or COVER_SUBTITLE, 32)
    chips = [clamp_text(x, 12) for x in (seed.get("cover_chips") or [])[:3]]
    defaults = ["AI\u5de5\u4f5c\u6d41", "\u5185\u5bb9\u7cfb\u7edf", "\u53ef\u53d1\u5e03"]
    while len(chips) < 3:
        chips.append(defaults[len(chips)])
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{base_css()}{template_css()}{theme_css(seed)}{motion_css(seed)}
.cover-title {{ position:absolute; left:88px; right:88px; top:284px; margin:0; font-size:88px; line-height:1.06; font-weight:950; color:#253126; }}
.cover-title span {{ color:#2f7654; }}
.cover-sub {{ position:absolute; left:96px; right:96px; top:590px; display:grid; grid-template-columns:18px 1fr; gap:24px; color:#3f4b3d; font-size:42px; line-height:1.24; font-weight:900; }}
.cover-sub .bar {{ height:142px; border-radius:99px; background:#2f7654; }}
.cover-system {{ position:absolute; left:110px; right:110px; top:850px; min-height:430px; border-radius:42px; padding:58px; display:flex; align-items:center; justify-content:center; text-align:center; color:#253126; font-size:52px; line-height:1.18; font-weight:950; }}
.cover-system span {{ color:#2f7654; }}
.cover-chips {{ position:absolute; left:90px; right:90px; bottom:190px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:18px; }}
.cover-chip {{ height:78px; border-radius:24px; display:flex; align-items:center; justify-content:center; color:#253126; font-size:27px; font-weight:950; }}
</style>
</head>
<body data-motion-profile="{esc(seed.get("motion_profile") or "subtle")}" data-visual-world="Avocado Cream Field Manual" data-visual-subworld="{esc(seed.get("visual_subworld") or "Avocado Tech Manual")}">
<main class="frame">
  <header class="brand-head">
    <div class="brand-left"><div class="avatar">{avatar_html}</div><div><div class="brand-name">{esc(IP_BRAND)}</div></div></div>
  </header>
  <h1 class="cover-title">{esc(cover_title)}<br><span>\u53ef\u53d1\u5e03\u7684\u89c6\u9891\u7cfb\u7edf</span></h1>
  <div class="cover-sub"><div class="bar"></div><div>{esc(cover_subtitle)}<br>\u9009\u9898\u3001\u53e3\u64ad\u3001\u5206\u955c\u3001\u753b\u9762\u3001\u5ba1\u6838\u4e00\u6b21\u4e32\u8d77\u6765</div></div>
  <div class="cover-system panel">Plan -> Design -> Review -> Publish<br><span>\u628a\u521b\u610f\u53d8\u6210\u7a33\u5b9a\u8f93\u51fa</span></div>
  <div class="cover-chips"><div class="cover-chip panel">{esc(chips[0])}</div><div class="cover-chip panel">{esc(chips[1])}</div><div class="cover-chip panel">{esc(chips[2])}</div></div>
  <div class="caption-safe"></div>
</main>
</body>
</html>'''


def render_cover(project: Path, scale: int | None = None) -> Path:
    from playwright.sync_api import sync_playwright

    cover_dir = project / "cover"
    cover_dir.mkdir(parents=True, exist_ok=True)
    html_path = cover_dir / "cover.html"
    out = cover_dir / "cover.png"
    html_path.write_text(cover_html(project), encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=scale or screenshot_scale(None))
        page.goto(html_path.resolve().as_uri(), wait_until="load")
        page.screenshot(path=str(out), full_page=False)
        browser.close()
    return out
