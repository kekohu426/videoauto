#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import os
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


W, H = 1080, 1920
ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "projects" / "agent_token_bill_avocado"
HTML_DIR = PROJECT / "html_frames"
IMG_DIR = PROJECT / "images" / "html_frames"
WORKING_DIR = PROJECT / "working"
BRAND_DIR = PROJECT / "brand"
AVATAR_SRC = ROOT / "projects" / "agent_token_bill_60s" / "brand" / "jiejie_avatar.jpg"
AVATAR = BRAND_DIR / "jiejie_avatar.jpg"


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for candidate in [
        Path(r"C:\Windows\Fonts\msyh.ttc"),
        Path(r"C:\Windows\Fonts\simhei.ttf"),
        Path(r"C:\Windows\Fonts\simsun.ttc"),
        Path(r"C:\Windows\Fonts\arial.ttf"),
    ]:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def avatar_html() -> str:
    if AVATAR.exists():
        return f'<img src="{AVATAR.resolve().as_uri()}" alt="">'
    return '<div class="avatar-fallback">娇</div>'


BASE_CSS = r"""
*{box-sizing:border-box}
html,body{width:1080px;height:1920px;margin:0;overflow:hidden}
body{
  font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif;
  color:var(--ink);background:var(--cream);
}
.page{
  position:relative;width:1080px;height:1920px;overflow:hidden;
  --cream:#f7f0df;--cream-2:#fff9ed;--green:#2f7654;--green-2:#dfe9bf;
  --avocado:#a9be67;--gold:#dda247;--ink:#171915;--muted:#66705f;
  --line:rgba(34,43,31,.18);--red:#b85d4a;
}
.page:before{
  content:"";position:absolute;inset:0;pointer-events:none;opacity:.25;
  background-image:
    linear-gradient(rgba(47,118,84,.045) 1px,transparent 1px),
    linear-gradient(90deg,rgba(47,118,84,.04) 1px,transparent 1px);
  background-size:54px 54px;
}
.brand{
  position:absolute;left:72px;top:188px;z-index:20;display:flex;align-items:center;gap:16px;
}
.avatar{
  width:70px;height:70px;border-radius:50%;overflow:hidden;background:#fff;border:3px solid #fff;
  box-shadow:0 10px 28px rgba(47,82,45,.16);
}
.avatar img{width:100%;height:100%;object-fit:cover}
.avatar-fallback{
  width:100%;height:100%;display:grid;place-items:center;background:var(--green);color:#fff;
  font-size:34px;font-weight:900;
}
.brand-name{font-size:30px;line-height:1;font-weight:950;color:var(--green);letter-spacing:0}
.scene-tag{
  position:absolute;right:72px;top:198px;z-index:20;padding:10px 16px;border:1px solid var(--line);
  border-radius:999px;background:rgba(255,249,237,.72);backdrop-filter:blur(8px);
  font-size:20px;font-weight:950;color:var(--green);
}
.safe{
  position:absolute;left:0;right:0;bottom:0;height:390px;z-index:8;pointer-events:none;
  background:linear-gradient(180deg,rgba(247,240,223,0),rgba(247,240,223,.92) 62%,rgba(247,240,223,.98));
}
.micro{font-size:20px;line-height:1.2;font-weight:900;letter-spacing:.08em;color:var(--green);text-transform:uppercase}
.title{margin:0;font-weight:950;letter-spacing:0;color:var(--ink)}
.pin{
  display:inline-flex;align-items:center;gap:10px;padding:11px 16px;border-radius:999px;
  background:var(--green-2);color:var(--green);font-size:20px;line-height:1;font-weight:950;
}
.pin:before{content:"";width:10px;height:10px;border-radius:50%;background:var(--green)}
"""


def shell(scene_id: int, role: str, css: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{BASE_CSS}{css}</style>
</head>
<body>
<main class="page scene{scene_id:02d}">
  <header class="brand">
    <div class="avatar">{avatar_html()}</div>
    <div>
      <div class="brand-name">娇姐姐玩AI</div>
    </div>
  </header>
  <div class="scene-tag">{scene_id}/7</div>
  {body}
  <div class="safe"></div>
</main>
</body>
</html>"""


SCENES = [
    {
        "scene_id": 1,
        "role": "HOOK",
        "template": "hook",
        "title": "别再只盯着模型价格了",
        "voiceover": "今天娇姐讲一个特别容易被忽略的 AI 成本黑洞。很多团队发现，用户没涨多少，AI 账单却突然翻了三倍。第一反应都是模型太贵，但真正的问题，往往不在模型价格。",
        "subtitle_text": "今天娇姐讲一个特别容易被忽略的 AI 成本黑洞。很多团队发现，用户没涨多少，AI 账单却突然翻了三倍。第一反应都是模型太贵，但真正的问题，往往不在模型价格。",
    },
    {
        "scene_id": 2,
        "role": "DATA",
        "template": "data",
        "title": "账单翻 3 倍",
        "voiceover": "如果只看输入输出 token 单价，你会误判。Agent 的真实成本，烧在看不见的内部动作里：计划、调用工具、读取上下文、验证结果，每一步都在消耗。",
        "subtitle_text": "如果只看输入输出 token 单价，你会误判。Agent 的真实成本，烧在看不见的内部动作里：计划、调用工具、读取上下文、验证结果，每一步都在消耗。",
    },
    {
        "scene_id": 3,
        "role": "PROCESS",
        "template": "process",
        "title": "Agent 是这样花钱的",
        "voiceover": "一次看似简单的回答，背后可能是一条执行轨迹。它先规划，再调工具，再回读上下文，最后验证。任务越复杂，循环越长，每一轮都在烧 token。",
        "subtitle_text": "一次看似简单的回答，背后可能是一条执行轨迹。它先规划，再调工具，再回读上下文，最后验证。任务越复杂，循环越长，每一轮都在烧 token。",
    },
    {
        "scene_id": 4,
        "role": "COMPARE",
        "template": "comparison",
        "title": "省钱不是换便宜模型",
        "voiceover": "很多人一看到贵，就立刻换更便宜的模型。结果质量下降，返工更多。正确做法是先看工作流结构，找出重复调用、长上下文和无效验证。",
        "subtitle_text": "很多人一看到贵，就立刻换更便宜的模型。结果质量下降，返工更多。正确做法是先看工作流结构，找出重复调用、长上下文和无效验证。",
    },
    {
        "scene_id": 5,
        "role": "CHECKLIST",
        "template": "checklist",
        "title": "先做这 3 件事",
        "voiceover": "想止血，先做三件事。第一，记录每次调用。第二，减少无效回读。第三，设置验收阈值。不要凭感觉优化，要让成本来源先变得可见。",
        "subtitle_text": "想止血，先做三件事。第一，记录每次调用。第二，减少无效回读。第三，设置验收阈值。不要凭感觉优化，要让成本来源先变得可见。",
    },
    {
        "scene_id": 6,
        "role": "FORMULA",
        "template": "formula",
        "title": "一条可控公式",
        "voiceover": "Agent 工作流想变得可控，需要三个东西：任务边界、必要上下文、验收标准。边界让它知道做到哪一步，上下文让它少绕路，验收让结果可以被确认。",
        "subtitle_text": "Agent 工作流想变得可控，需要三个东西：任务边界、必要上下文、验收标准。边界让它知道做到哪一步，上下文让它少绕路，验收让结果可以被确认。",
    },
    {
        "scene_id": 7,
        "role": "SUMMARY",
        "template": "summary",
        "title": "workflow 大于 prompt",
        "voiceover": "记住一句话：Agent 时代，优化 workflow，比优化 prompt 更重要。真正会做 AI 产品的人，不只是会写提示词，更会设计可控、可测、可省钱的流程。更多 AI 干货，关注公众号娇姐话 AI 圈。",
        "subtitle_text": "记住一句话：Agent 时代，优化 workflow，比优化 prompt 更重要。真正会做 AI 产品的人，不只是会写提示词，更会设计可控、可测、可省钱的流程。更多 AI 干货，关注公众号娇姐话 AI 圈。",
    },
]


def scene_html(scene: dict) -> str:
    sid = int(scene["scene_id"])
    template = scene["template"]
    if template == "hook":
        css = r"""
.scene01 .soft-shape{position:absolute;right:-130px;top:280px;width:560px;height:690px;background:#dfe9bf;border-radius:42% 58% 47% 53%;transform:rotate(-17deg)}
.scene01 .card{position:absolute;left:72px;right:72px;top:330px;height:820px;border-radius:44px;padding:68px 64px;background:linear-gradient(160deg,#fffaf0,#f5edd8);border:1px solid rgba(34,43,31,.12);box-shadow:0 34px 90px rgba(69,78,45,.14)}
.scene01 .kicker{display:inline-flex;align-items:center;gap:10px;padding:12px 18px;border-radius:999px;background:#dfe9bf;color:var(--green);font-size:22px;line-height:1;font-weight:950}
.scene01 .kicker:before{content:"";width:10px;height:10px;border-radius:50%;background:var(--green)}
.scene01 .title{margin-top:54px;font-size:118px;line-height:1.02;max-width:760px}
.scene01 .title .green{color:var(--green)}
.scene01 .claim{margin-top:56px;padding-top:34px;border-top:2px solid rgba(47,118,84,.2);font-size:48px;line-height:1.24;font-weight:950;color:#22261d;max-width:780px}
.scene01 .claim .green{color:var(--green)}
.scene01 .subline{margin-top:24px;font-size:34px;line-height:1.32;font-weight:850;color:var(--muted);max-width:760px}
"""
        body = """
<div class="soft-shape"></div>
<section class="card">
  <div class="kicker">AI 成本黑洞</div>
  <h1 class="title">AI 账单<br><span class="green">翻 3 倍</span></h1>
  <div class="claim">问题不在模型价格，<span class="green">而在 workflow。</span></div>
  <div class="subline">先看工作流，再谈模型选择。</div>
</section>
"""
    elif template == "data":
        css = r"""
.scene02 .board{position:absolute;left:72px;right:72px;top:300px;height:930px;border-radius:38px;padding:56px 58px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 32px 86px rgba(75,85,45,.13)}
.scene02 .title{font-size:58px;line-height:1.16;max-width:750px}
.scene02 .number{position:absolute;left:58px;top:260px;font-size:248px;line-height:.86;font-weight:950;color:var(--green);letter-spacing:-8px}
.scene02 .number small{font-size:80px;color:#c9832e;letter-spacing:0}
.scene02 .explain{position:absolute;right:58px;top:322px;width:365px;font-size:34px;line-height:1.28;font-weight:850;color:#24281f}
.scene02 .meter{position:absolute;left:58px;right:58px;top:598px;height:34px;border-radius:999px;background:#e8dec8;overflow:hidden}
.scene02 .meter span{display:block;width:72%;height:100%;border-radius:999px;background:linear-gradient(90deg,var(--green),#a9be67)}
.scene02 .chips{position:absolute;left:58px;right:58px;top:700px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.scene02 .chip{min-height:178px;border-radius:26px;padding:26px;background:#f5efde;border:1px solid var(--line)}
.scene02 .chip b{display:block;margin-bottom:12px;font-size:48px;line-height:1;color:#20251b}
.scene02 .chip span{font-size:26px;line-height:1.25;font-weight:800;color:var(--muted)}
.scene02 .quote{position:absolute;left:96px;right:96px;top:1272px;padding:30px 34px;border-left:9px solid var(--green);font-size:35px;line-height:1.25;font-weight:900;color:#20241b;background:rgba(255,249,237,.72)}
"""
        body = """
<section class="board">
  <div class="micro">DATA EVIDENCE</div>
  <h1 class="title">用一个数字，把问题讲透。</h1>
  <div class="number">3<small>倍</small></div>
  <div class="explain">账单上涨不是孤立事件，而是工作流内部成本叠加的结果。</div>
  <div class="meter"><span></span></div>
  <div class="chips">
    <div class="chip"><b>输入</b><span>长上下文、重复回读、无效检索</span></div>
    <div class="chip"><b>输出</b><span>多轮修正、重复生成、缺少验收</span></div>
  </div>
</section>
<div class="quote">不是模型单价贵，是每一步都在累加。</div>
"""
    elif template == "process":
        css = r"""
.scene03 .path{position:absolute;left:150px;top:390px;width:5px;height:790px;background:linear-gradient(180deg,var(--green),#d8a049);border-radius:999px}
.scene03 .title{position:absolute;left:220px;right:80px;top:295px;font-size:70px;line-height:1.12}
.scene03 .steps{position:absolute;left:122px;right:72px;top:490px;display:grid;gap:22px}
.scene03 .step{position:relative;display:grid;grid-template-columns:118px 1fr;gap:26px;align-items:start;min-height:200px;padding:34px 36px 20px 0}
.scene03 .dot{width:62px;height:62px;border-radius:50%;background:#fff;border:5px solid var(--green);box-shadow:0 0 0 18px #dfe9bf;margin-left:0;display:grid;place-items:center;font-size:24px;font-weight:950;color:var(--green);z-index:2}
.scene03 .box{border-radius:34px;padding:34px 38px;background:rgba(255,251,241,.94);border:1px solid var(--line);box-shadow:0 22px 68px rgba(69,82,42,.11)}
.scene03 .box b{display:block;font-size:40px;line-height:1.1;margin-bottom:14px;color:var(--ink)}
.scene03 .box span{display:block;font-size:28px;line-height:1.28;font-weight:750;color:var(--muted)}
.scene03 .closing{position:absolute;left:218px;right:72px;top:1270px;border-left:9px solid var(--green);border-radius:0 26px 26px 0;padding:24px 30px;background:rgba(255,249,237,.82);color:var(--green);font-size:30px;line-height:1.25;font-weight:950}
"""
        body = """
<h1 class="title">一次回答，背后是一条执行轨迹。</h1>
<div class="path"></div>
<div class="steps">
  <div class="step"><div class="dot">1</div><div class="box"><b>先规划</b><span>把任务拆成多个子步骤。</span></div></div>
  <div class="step"><div class="dot">2</div><div class="box"><b>再调用工具</b><span>搜索、读文件、运行命令、检查结果。</span></div></div>
  <div class="step"><div class="dot">3</div><div class="box"><b>最后验证</b><span>验证失败，就会进入新一轮循环。</span></div></div>
</div>
<div class="closing">任务越复杂，循环越长，每一轮都在烧 token。</div>
"""
    elif template == "comparison":
        css = r"""
.scene04 .title{position:absolute;left:72px;right:72px;top:300px;font-size:66px;line-height:1.12}
.scene04 .split{position:absolute;left:72px;right:72px;top:540px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.scene04 .panel{min-height:610px;border-radius:38px;padding:38px 34px;border:1px solid var(--line);box-shadow:0 24px 74px rgba(69,82,42,.12)}
.scene04 .bad{background:#fff5ec}.scene04 .good{background:#f5fae5}
.scene04 .label{display:inline-block;padding:12px 18px;border-radius:999px;font-size:22px;line-height:1;font-weight:950}
.scene04 .bad .label{background:#f1d2c8;color:#9b4a39}.scene04 .good .label{background:#dfe9bf;color:#2f7654}
.scene04 .panel h2{margin:42px 0 26px;font-size:48px;line-height:1.1;color:var(--ink)}
.scene04 .panel p{margin:0;font-size:30px;line-height:1.32;font-weight:770;color:#3c4135}
.scene04 .arrow{position:absolute;left:489px;top:755px;width:102px;height:102px;border-radius:50%;background:#fff;border:1px solid var(--line);display:grid;place-items:center;font-size:46px;font-weight:950;color:var(--green);box-shadow:0 18px 50px rgba(62,74,40,.16)}
.scene04 .takeaway{position:absolute;left:110px;right:110px;top:1245px;padding:38px 42px;border-radius:34px;background:#fffaf0;border:1px solid var(--line);font-size:38px;line-height:1.25;font-weight:950;color:var(--ink)}
"""
        body = """
<h1 class="title">省钱不是换便宜模型，而是先改 workflow。</h1>
<section class="split">
  <div class="panel bad"><div class="label">不是这样</div><h2>只换便宜模型</h2><p>质量下降，返工变多，最后可能更贵。</p></div>
  <div class="panel good"><div class="label">而是这样</div><h2>先看工作流结构</h2><p>找出重复调用、长上下文、无效验证。</p></div>
</section>
<div class="arrow">→</div>
<div class="takeaway">先减少浪费，再讨论模型选择。</div>
"""
    elif template == "checklist":
        css = r"""
.scene05 .notebook{position:absolute;left:78px;right:78px;top:300px;height:990px;border-radius:42px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 34px 88px rgba(69,82,42,.13);padding:58px}
.scene05 .title{font-size:66px;line-height:1.12;margin-bottom:46px}
.scene05 .rows{display:grid;gap:24px}
.scene05 .row{display:grid;grid-template-columns:72px 1fr;gap:24px;align-items:start;padding:28px 0;border-top:1px solid rgba(34,43,31,.13)}
.scene05 .mark{width:58px;height:58px;border-radius:18px;background:#dfe9bf;display:grid;place-items:center;color:var(--green);font-size:34px;font-weight:950}
.scene05 .row b{display:block;font-size:38px;line-height:1.12;margin-bottom:10px;color:var(--ink)}
.scene05 .row span{font-size:28px;line-height:1.28;font-weight:750;color:var(--muted)}
.scene05 .tagline{display:none}
"""
        body = """
<section class="notebook">
  <div class="micro">ACTION CHECKLIST</div>
  <h1 class="title">AI 账单止血，先做这 3 件事。</h1>
  <div class="rows">
    <div class="row"><div class="mark">✓</div><div><b>记录每次调用</b><span>先把成本来源看见，别凭感觉优化。</span></div></div>
    <div class="row"><div class="mark">✓</div><div><b>减少无效回读</b><span>把稳定资料沉淀成固定上下文。</span></div></div>
    <div class="row"><div class="mark">✓</div><div><b>设置验收阈值</b><span>质量、速度、费用三项一起看。</span></div></div>
  </div>
</section>
<div class="tagline">优化不是玄学，是把浪费找出来。</div>
"""
    elif template == "formula":
        css = r"""
.scene06 .title{position:absolute;left:72px;right:72px;top:300px;font-size:68px;line-height:1.1}
.scene06 .formula-card{position:absolute;left:72px;right:72px;top:570px;padding:54px 52px 62px;border-radius:44px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 34px 90px rgba(69,82,42,.13)}
.scene06 .eq{display:grid;grid-template-columns:1fr 52px 1fr 52px 1fr;gap:16px;align-items:center}
.scene06 .part{height:210px;border-radius:30px;padding:34px 24px;background:#f1ead8;border:1px solid rgba(34,43,31,.12);display:flex;flex-direction:column;justify-content:center;text-align:center}
.scene06 .part b{font-size:42px;line-height:1.08;color:var(--ink)}
.scene06 .part span{margin-top:14px;font-size:22px;line-height:1.18;font-weight:800;color:var(--muted)}
.scene06 .plus{font-size:54px;font-weight:950;color:var(--green);text-align:center}
.scene06 .result{margin-top:38px;padding:32px 34px;border-radius:28px;background:#2f7654;color:#fff;font-size:38px;line-height:1.24;font-weight:950;text-align:center}
.scene06 .note{position:absolute;left:112px;right:112px;top:1280px;font-size:36px;line-height:1.34;font-weight:900;color:#3d4435}
.scene06 .note b{color:#c47a2c}
"""
        body = """
<h1 class="title">让 Agent 可控，就看这三个变量。</h1>
<section class="formula-card">
  <div class="micro">WORKFLOW FORMULA</div>
  <div class="eq">
    <div class="part"><b>任务边界</b><span>知道做到哪一步</span></div>
    <div class="plus">+</div>
    <div class="part"><b>上下文</b><span>只给必要资料</span></div>
    <div class="plus">+</div>
    <div class="part"><b>验收</b><span>用标准确认结果</span></div>
  </div>
  <div class="result">= 可控、可测、可省钱</div>
</section>
<div class="note"><b>关键：</b>先设计流程，再优化 prompt。</div>
"""
    else:
        css = r"""
.scene07 .halo{position:absolute;left:96px;top:315px;width:888px;height:888px;border-radius:46% 54% 55% 45%;background:#dfe9bf;opacity:.86;transform:rotate(10deg)}
.scene07 .inner{position:absolute;left:142px;right:142px;top:400px;height:700px;border-radius:52px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 34px 95px rgba(69,82,42,.14);padding:72px 64px;text-align:center}
.scene07 .micro{color:#c47a2c}
.scene07 .title{margin-top:46px;font-size:82px;line-height:1.08}
.scene07 .title span{color:var(--green)}
.scene07 .closing{margin:52px auto 0;max-width:650px;font-size:34px;line-height:1.32;font-weight:820;color:var(--muted)}
.scene07 .cta{position:absolute;left:160px;right:160px;top:1248px;text-align:center;font-size:38px;line-height:1.28;font-weight:950;color:#1d2719}
.scene07 .cta b{color:var(--green)}
"""
        body = """
<div class="halo"></div>
<section class="inner">
  <div class="micro">FINAL SUMMARY</div>
  <h1 class="title">Agent 时代，<span>workflow 大于 prompt。</span></h1>
  <div class="closing">看懂流程，才能看懂成本、效率和质量。</div>
</section>
<div class="cta">真正会做 AI 产品的人，设计的是可控流程。</div>
"""
    return shell(sid, str(scene["role"]), css, body)


def render_html(paths: list[Path]) -> None:
    from playwright.sync_api import sync_playwright

    IMG_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        for path in paths:
            page.goto(path.resolve().as_uri(), wait_until="load")
            page.evaluate("document.fonts && document.fonts.ready")
            page.screenshot(path=str(IMG_DIR / f"{path.stem}.png"), full_page=False)
        browser.close()


def make_contact_sheet() -> Path:
    frames = sorted(IMG_DIR.glob("scene*.png"))
    thumb_w, thumb_h = 216, 384
    gap, label_h, margin = 24, 40, 34
    cols = 4
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new(
        "RGB",
        (margin * 2 + cols * thumb_w + (cols - 1) * gap, margin * 2 + rows * (thumb_h + label_h) + (rows - 1) * gap),
        "#f7f0df",
    )
    draw = ImageDraw.Draw(sheet)
    label_font = font(22)
    for i, frame in enumerate(frames):
        row, col = divmod(i, cols)
        x = margin + col * (thumb_w + gap)
        y = margin + row * (thumb_h + label_h + gap)
        img = Image.open(frame).convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(img, (x, y))
        draw.rounded_rectangle([x, y, x + thumb_w, y + thumb_h], radius=12, outline="#cfc5ae", width=2)
        draw.text((x + 8, y + thumb_h + 8), frame.stem, fill="#2f7654", font=label_font)
    out = PROJECT / "delivery" / "frame_contact_sheet.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=94)
    return out


def main() -> None:
    for folder in [HTML_DIR, IMG_DIR, WORKING_DIR, BRAND_DIR, PROJECT / "audio", PROJECT / "subtitles", PROJECT / "delivery"]:
        folder.mkdir(parents=True, exist_ok=True)
    if AVATAR_SRC.exists():
        shutil.copy2(AVATAR_SRC, AVATAR)

    html_paths: list[Path] = []
    manifest_scenes = []
    for scene in SCENES:
        sid = int(scene["scene_id"])
        html_path = HTML_DIR / f"scene{sid:02d}.html"
        html_path.write_text(scene_html(scene), encoding="utf-8")
        html_paths.append(html_path)
        manifest_scenes.append(
            {
                "scene_id": sid,
                "title": scene["title"],
                "voiceover": scene["voiceover"],
                "subtitle_text": scene["subtitle_text"],
                "frame_role": scene["template"],
                "image": os.path.relpath(IMG_DIR / f"scene{sid:02d}.png", WORKING_DIR).replace("\\", "/"),
                "overlay_texts": [],
            }
        )

    render_html(html_paths)
    sheet = make_contact_sheet()

    manifest = {
        "project_title": "AI Agent 账单黑洞",
        "article_type": "short_video",
        "signature": "娇姐姐玩AI视频号出品",
        "public_account": "娇姐话AI圈",
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "visual_world": "Avocado Cream Field Manual",
        "scenes": manifest_scenes,
    }
    manifest_path = WORKING_DIR / "scene_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(manifest_path)
    print(sheet)
    for path in sorted(IMG_DIR.glob("scene*.png")):
        print(path)


if __name__ == "__main__":
    main()
