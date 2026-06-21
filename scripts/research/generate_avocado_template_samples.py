#!/usr/bin/env python3
from __future__ import annotations

import html
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


W, H = 1080, 1920
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "projects" / "avocado_template_system_samples"
HTML_DIR = OUT / "html"
IMG_DIR = OUT / "images"
AVATAR = ROOT / "projects" / "agent_token_bill_60s" / "brand" / "jiejie_avatar.jpg"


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
    if not AVATAR.exists():
        return '<div class="avatar-fallback">娇</div>'
    return f'<img src="{AVATAR.resolve().as_uri()}" alt="">'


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
  content:"";position:absolute;inset:0;pointer-events:none;opacity:.28;
  background-image:
    linear-gradient(rgba(47,118,84,.045) 1px,transparent 1px),
    linear-gradient(90deg,rgba(47,118,84,.04) 1px,transparent 1px);
  background-size:54px 54px;
}
.brand{
  position:absolute;left:72px;top:68px;z-index:20;display:flex;align-items:center;gap:16px;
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
.brand-sub{margin-top:7px;font-size:16px;line-height:1;font-weight:800;color:var(--muted)}
.scene-tag{
  position:absolute;right:72px;top:82px;z-index:20;padding:10px 16px;border:1px solid var(--line);
  border-radius:999px;background:rgba(255,249,237,.72);backdrop-filter:blur(8px);
  font-size:18px;font-weight:900;color:var(--green);
}
.safe{
  position:absolute;left:0;right:0;bottom:0;height:330px;z-index:8;pointer-events:none;
  background:linear-gradient(180deg,rgba(247,240,223,0),rgba(247,240,223,.92) 62%,rgba(247,240,223,.98));
}
.micro{font-size:20px;line-height:1.2;font-weight:900;letter-spacing:.08em;color:var(--green);text-transform:uppercase}
.title{margin:0;font-weight:950;letter-spacing:0;color:var(--ink)}
.caption{color:var(--muted);font-size:30px;line-height:1.35;font-weight:750}
.pin{
  display:inline-flex;align-items:center;gap:10px;padding:11px 16px;border-radius:999px;
  background:var(--green-2);color:var(--green);font-size:20px;line-height:1;font-weight:950;
}
.pin:before{content:"";width:10px;height:10px;border-radius:50%;background:var(--green)}
.card{
  background:rgba(255,251,241,.92);border:1px solid rgba(34,43,31,.14);
  box-shadow:0 26px 80px rgba(70,80,45,.12);
}
"""


def shell(name: str, role: str, css: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{BASE_CSS}{css}</style>
</head>
<body>
<main class="page {esc(name)}">
  <header class="brand">
    <div class="avatar">{avatar_html()}</div>
    <div>
      <div class="brand-name">娇姐姐玩AI</div>
      <div class="brand-sub">视频号出品</div>
    </div>
  </header>
  <div class="scene-tag">{esc(role)}</div>
  {body}
  <div class="safe"></div>
</main>
</body>
</html>"""


def hook() -> tuple[str, str]:
    css = r"""
.hook .soft-shape{position:absolute;right:-130px;top:210px;width:560px;height:690px;background:#dfe9bf;border-radius:42% 58% 47% 53%;transform:rotate(-17deg)}
.hook .grain-card{position:absolute;left:72px;right:72px;top:244px;height:910px;border-radius:44px;padding:68px 64px;background:linear-gradient(160deg,#fffaf0,#f5edd8);border:1px solid rgba(34,43,31,.12);box-shadow:0 34px 90px rgba(69,78,45,.14)}
.hook .title{margin-top:42px;font-size:104px;line-height:1.03;max-width:720px}
.hook .title .green{color:var(--green)}
.hook .title .gold{color:#c9832e}
.hook .subline{position:absolute;left:64px;right:64px;bottom:92px;padding-top:26px;border-top:2px solid rgba(47,118,84,.2);font-size:38px;line-height:1.28;font-weight:850;color:#303527}
.hook .side-note{position:absolute;right:98px;top:1010px;width:310px;font-size:24px;line-height:1.35;font-weight:850;color:var(--muted)}
.hook .stamp{position:absolute;left:92px;top:1215px;display:flex;align-items:center;gap:18px}
.hook .stamp b{font-size:62px;line-height:1;color:var(--green)}
.hook .stamp span{font-size:25px;line-height:1.2;font-weight:900;color:var(--ink)}
"""
    body = """
<div class="soft-shape"></div>
<section class="grain-card">
  <div class="pin">开场钩子模板</div>
  <h1 class="title">别再只盯着<span class="green">模型价格</span>了</h1>
  <div class="subline">真正让 AI 账单失控的，是 workflow 里看不见的循环。</div>
</section>
<div class="side-note">适合：开头 3 秒、强观点、反常识标题、封面候选。</div>
<div class="stamp"><b>01</b><span>一句话<br>打住用户</span></div>
"""
    return "01_hook", shell("hook", "HOOK", css, body)


def data() -> tuple[str, str]:
    css = r"""
.data .board{position:absolute;left:72px;right:72px;top:232px;height:1010px;border-radius:38px;padding:56px 58px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 32px 86px rgba(75,85,45,.13)}
.data .title{font-size:58px;line-height:1.16;max-width:750px}
.data .number{position:absolute;left:58px;top:248px;font-size:248px;line-height:.86;font-weight:950;color:var(--green);letter-spacing:-8px}
.data .number small{font-size:80px;color:#c9832e;letter-spacing:0}
.data .explain{position:absolute;right:58px;top:310px;width:360px;font-size:34px;line-height:1.28;font-weight:850;color:#24281f}
.data .meter{position:absolute;left:58px;right:58px;top:585px;height:34px;border-radius:999px;background:#e8dec8;overflow:hidden}
.data .meter span{display:block;width:72%;height:100%;border-radius:999px;background:linear-gradient(90deg,var(--green),#a9be67)}
.data .chips{position:absolute;left:58px;right:58px;top:685px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.data .chip{min-height:170px;border-radius:26px;padding:26px;background:#f5efdE;border:1px solid var(--line)}
.data .chip b{display:block;margin-bottom:12px;font-size:48px;line-height:1;color:#20251b}
.data .chip span{font-size:26px;line-height:1.25;font-weight:800;color:var(--muted)}
.data .quote{position:absolute;left:96px;right:96px;top:1305px;padding:28px 34px;border-left:9px solid var(--green);font-size:35px;line-height:1.25;font-weight:900;color:#20241b;background:rgba(255,249,237,.72)}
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
<div class="quote">适合：数据、统计、成本、增长、项目进度。</div>
"""
    return "02_data", shell("data", "DATA", css, body)


def process() -> tuple[str, str]:
    css = r"""
.process .path{position:absolute;left:150px;top:330px;width:5px;height:875px;background:linear-gradient(180deg,var(--green),#d8a049);border-radius:999px}
.process .title{position:absolute;left:220px;right:80px;top:235px;font-size:70px;line-height:1.12}
.process .steps{position:absolute;left:122px;right:72px;top:430px;display:grid;gap:28px}
.process .step{position:relative;display:grid;grid-template-columns:118px 1fr;gap:26px;align-items:start;min-height:220px;padding:34px 36px 34px 0}
.process .dot{width:62px;height:62px;border-radius:50%;background:#fff;border:5px solid var(--green);box-shadow:0 0 0 18px #dfe9bf;margin-left:0;display:grid;place-items:center;font-size:24px;font-weight:950;color:var(--green);z-index:2}
.process .box{border-radius:34px;padding:34px 38px;background:rgba(255,251,241,.94);border:1px solid var(--line);box-shadow:0 22px 68px rgba(69,82,42,.11)}
.process .box b{display:block;font-size:40px;line-height:1.1;margin-bottom:14px;color:var(--ink)}
.process .box span{display:block;font-size:28px;line-height:1.28;font-weight:750;color:var(--muted)}
.process .closing{position:absolute;left:72px;right:72px;top:1320px;border-radius:30px;padding:32px 38px;background:#2f7654;color:#fff;font-size:34px;line-height:1.25;font-weight:900}
"""
    body = """
<h1 class="title">流程型内容：让用户看到“下一步”。</h1>
<div class="path"></div>
<div class="steps">
  <div class="step"><div class="dot">1</div><div class="box"><b>先定位成本</b><span>不要先改 prompt，先找出最贵的调用环节。</span></div></div>
  <div class="step"><div class="dot">2</div><div class="box"><b>再减少循环</b><span>把无效回读、重复生成、过度验证拆出来。</span></div></div>
  <div class="step"><div class="dot">3</div><div class="box"><b>最后做验收</b><span>每次优化都要看账单、速度和结果质量。</span></div></div>
</div>
<div class="closing">适合：教程步骤、操作路径、方法流程、工作流拆解。</div>
"""
    return "03_process", shell("process", "PROCESS", css, body)


def comparison() -> tuple[str, str]:
    css = r"""
.compare .title{position:absolute;left:72px;right:72px;top:230px;font-size:66px;line-height:1.12}
.compare .split{position:absolute;left:72px;right:72px;top:470px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.compare .panel{min-height:610px;border-radius:38px;padding:38px 34px;border:1px solid var(--line);box-shadow:0 24px 74px rgba(69,82,42,.12)}
.compare .bad{background:#fff5ec}
.compare .good{background:#f5fae5}
.compare .label{display:inline-block;padding:12px 18px;border-radius:999px;font-size:22px;line-height:1;font-weight:950}
.compare .bad .label{background:#f1d2c8;color:#9b4a39}
.compare .good .label{background:#dfe9bf;color:#2f7654}
.compare .panel h2{margin:42px 0 26px;font-size:48px;line-height:1.1;color:var(--ink)}
.compare .panel p{margin:0;font-size:30px;line-height:1.32;font-weight:770;color:#3c4135}
.compare .arrow{position:absolute;left:489px;top:755px;width:102px;height:102px;border-radius:50%;background:#fff;border:1px solid var(--line);display:grid;place-items:center;font-size:46px;font-weight:950;color:var(--green);box-shadow:0 18px 50px rgba(62,74,40,.16)}
.compare .takeaway{position:absolute;left:110px;right:110px;top:1205px;padding:38px 42px;border-radius:34px;background:#fffaf0;border:1px solid var(--line);font-size:38px;line-height:1.25;font-weight:950;color:var(--ink)}
.compare .takeaway span{color:var(--green)}
"""
    body = """
<h1 class="title">对比型内容：把误区和正确做法放在同一屏。</h1>
<section class="split">
  <div class="panel bad"><div class="label">不是这样</div><h2>只看模型单价</h2><p>觉得贵，就换更便宜的模型。结果质量下降，返工更多。</p></div>
  <div class="panel good"><div class="label">而是这样</div><h2>先看工作流结构</h2><p>找出重复调用、长上下文、无效验证，再决定怎么省。</p></div>
</section>
<div class="arrow">→</div>
<div class="takeaway">适合：误区纠正、Before / After、观点反转、产品选择。</div>
"""
    return "04_comparison", shell("compare", "COMPARE", css, body)


def checklist() -> tuple[str, str]:
    css = r"""
.checklist .notebook{position:absolute;left:78px;right:78px;top:230px;height:1060px;border-radius:42px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 34px 88px rgba(69,82,42,.13);padding:58px}
.checklist .title{font-size:66px;line-height:1.12;margin-bottom:46px}
.checklist .rows{display:grid;gap:24px}
.checklist .row{display:grid;grid-template-columns:72px 1fr;gap:24px;align-items:start;padding:28px 0;border-top:1px solid rgba(34,43,31,.13)}
.checklist .mark{width:58px;height:58px;border-radius:18px;background:#dfe9bf;display:grid;place-items:center;color:var(--green);font-size:34px;font-weight:950}
.checklist .row b{display:block;font-size:38px;line-height:1.12;margin-bottom:10px;color:var(--ink)}
.checklist .row span{font-size:28px;line-height:1.28;font-weight:750;color:var(--muted)}
.checklist .tagline{position:absolute;left:112px;right:112px;top:1340px;font-size:40px;line-height:1.25;font-weight:950;color:var(--green)}
"""
    body = """
<section class="notebook">
  <div class="micro">ACTION CHECKLIST</div>
  <h1 class="title">给用户一张能照着做的清单。</h1>
  <div class="rows">
    <div class="row"><div class="mark">✓</div><div><b>记录每次调用</b><span>先把成本来源看见，别凭感觉优化。</span></div></div>
    <div class="row"><div class="mark">✓</div><div><b>减少无效回读</b><span>把稳定资料沉淀成固定上下文。</span></div></div>
    <div class="row"><div class="mark">✓</div><div><b>设置验收阈值</b><span>质量、速度、费用三项一起看。</span></div></div>
  </div>
</section>
<div class="tagline">适合：行动清单、Prompt 模板、操作步骤、发布前检查。</div>
"""
    return "05_checklist", shell("checklist", "CHECKLIST", css, body)


def formula() -> tuple[str, str]:
    css = r"""
.formula .title{position:absolute;left:72px;right:72px;top:230px;font-size:68px;line-height:1.1}
.formula .formula-card{position:absolute;left:72px;right:72px;top:505px;padding:54px 52px 62px;border-radius:44px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 34px 90px rgba(69,82,42,.13)}
.formula .eq{display:grid;grid-template-columns:1fr 52px 1fr 52px 1fr;gap:16px;align-items:center}
.formula .part{height:210px;border-radius:30px;padding:34px 24px;background:#f1ead8;border:1px solid rgba(34,43,31,.12);display:flex;flex-direction:column;justify-content:center;text-align:center}
.formula .part b{font-size:42px;line-height:1.08;color:var(--ink)}
.formula .part span{margin-top:14px;font-size:22px;line-height:1.18;font-weight:800;color:var(--muted)}
.formula .plus{font-size:54px;font-weight:950;color:var(--green);text-align:center}
.formula .result{margin-top:38px;padding:32px 34px;border-radius:28px;background:#2f7654;color:#fff;font-size:38px;line-height:1.24;font-weight:950;text-align:center}
.formula .note{position:absolute;left:112px;right:112px;top:1215px;font-size:32px;line-height:1.34;font-weight:800;color:#3d4435}
.formula .note b{color:#c47a2c}
"""
    body = """
<h1 class="title">公式型内容：把抽象经验压成方法论。</h1>
<section class="formula-card">
  <div class="micro">METHOD FORMULA</div>
  <div class="eq">
    <div class="part"><b>任务边界</b><span>让 Agent 知道做到哪一步</span></div>
    <div class="plus">+</div>
    <div class="part"><b>上下文</b><span>只给必要资料和约束</span></div>
    <div class="plus">+</div>
    <div class="part"><b>验收</b><span>用测试和截图确认结果</span></div>
  </div>
  <div class="result">= 可控的 AI 工作流</div>
</section>
<div class="note"><b>适合：</b>方法论、框架总结、模型解释、课程核心页。</div>
"""
    return "06_formula", shell("formula", "FORMULA", css, body)


def diagnosis() -> tuple[str, str]:
    css = r"""
.diagnosis .case{position:absolute;left:72px;right:72px;top:225px;height:1080px;border-radius:42px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 34px 90px rgba(69,82,42,.13);padding:58px 58px}
.diagnosis .title{font-size:64px;line-height:1.12}
.diagnosis .divider{height:2px;background:rgba(47,118,84,.18);margin:38px 0}
.diagnosis .grid{display:grid;gap:22px}
.diagnosis .item{display:grid;grid-template-columns:116px 1fr;gap:22px;align-items:start;border-radius:30px;padding:28px;background:#f5efdE;border:1px solid rgba(34,43,31,.12)}
.diagnosis .badge{height:70px;border-radius:24px;display:grid;place-items:center;font-size:23px;font-weight:950;color:#fff;background:var(--green)}
.diagnosis .item:nth-child(1) .badge{background:#b85d4a}
.diagnosis .item:nth-child(2) .badge{background:#dda247;color:#281c0c}
.diagnosis .item b{display:block;font-size:38px;line-height:1.12;color:var(--ink);margin-bottom:10px}
.diagnosis .item span{font-size:27px;line-height:1.28;font-weight:770;color:var(--muted)}
.diagnosis .ribbon{position:absolute;left:112px;right:112px;top:1355px;border-radius:28px;padding:30px 36px;background:#dfe9bf;color:#24391e;font-size:34px;line-height:1.25;font-weight:950}
"""
    body = """
<section class="case">
  <div class="micro">CASE DIAGNOSIS</div>
  <h1 class="title">案例诊断：先说症状，再拆原因。</h1>
  <div class="divider"></div>
  <div class="grid">
    <div class="item"><div class="badge">症状</div><div><b>账单突然变高</b><span>同样的任务，调用次数和总 token 都在上涨。</span></div></div>
    <div class="item"><div class="badge">原因</div><div><b>Agent 在反复绕路</b><span>缺少明确验收标准，就会不断试错和回读。</span></div></div>
    <div class="item"><div class="badge">解法</div><div><b>先把流程画出来</b><span>定位最贵节点，再做上下文和工具调用优化。</span></div></div>
  </div>
</section>
<div class="ribbon">适合：产品评测、故障复盘、商业案例、用户痛点。</div>
"""
    return "07_diagnosis", shell("diagnosis", "DIAGNOSIS", css, body)


def summary() -> tuple[str, str]:
    css = r"""
.summary .halo{position:absolute;left:96px;top:260px;width:888px;height:888px;border-radius:46% 54% 55% 45%;background:#dfe9bf;opacity:.86;transform:rotate(10deg)}
.summary .inner{position:absolute;left:142px;right:142px;top:345px;height:760px;border-radius:52px;background:#fffaf0;border:1px solid var(--line);box-shadow:0 34px 95px rgba(69,82,42,.14);padding:72px 64px;text-align:center}
.summary .micro{color:#c47a2c}
.summary .title{margin-top:46px;font-size:82px;line-height:1.08}
.summary .title span{color:var(--green)}
.summary .closing{margin:52px auto 0;max-width:650px;font-size:34px;line-height:1.32;font-weight:820;color:var(--muted)}
.summary .cta{position:absolute;left:160px;right:160px;top:1218px;text-align:center;font-size:38px;line-height:1.28;font-weight:950;color:#1d2719}
.summary .cta b{color:var(--green)}
.summary .follow{position:absolute;left:260px;right:260px;top:1395px;border-radius:999px;padding:24px 30px;background:#2f7654;color:#fff;text-align:center;font-size:30px;font-weight:950}
"""
    body = """
<div class="halo"></div>
<section class="inner">
  <div class="micro">FINAL SUMMARY</div>
  <h1 class="title">别把 AI 当工具，<span>要把它当流程。</span></h1>
  <div class="closing">看懂流程，才能看懂成本、效率和质量。</div>
</section>
<div class="cta">适合：结尾金句、路线图收束、关注引导、收藏页。</div>
<div class="follow">更多 AI 干货，关注娇姐</div>
"""
    return "08_summary", shell("summary", "SUMMARY", css, body)


def render_htmls(paths: list[Path]) -> None:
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


def contact_sheet(names: list[str]) -> Path:
    thumb_w, thumb_h = 216, 384
    gap, label_h, margin = 24, 40, 34
    cols = 4
    rows = (len(names) + cols - 1) // cols
    sheet = Image.new(
        "RGB",
        (margin * 2 + cols * thumb_w + (cols - 1) * gap, margin * 2 + rows * (thumb_h + label_h) + (rows - 1) * gap),
        "#f7f0df",
    )
    draw = ImageDraw.Draw(sheet)
    label_font = font(22)
    for i, name in enumerate(names):
        row, col = divmod(i, cols)
        x = margin + col * (thumb_w + gap)
        y = margin + row * (thumb_h + label_h + gap)
        img = Image.open(IMG_DIR / f"{name}.png").convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(img, (x, y))
        draw.rounded_rectangle([x, y, x + thumb_w, y + thumb_h], radius=12, outline="#cfc5ae", width=2)
        draw.text((x + 8, y + thumb_h + 8), name, fill="#2f7654", font=label_font)
    out = OUT / "avocado_template_contact_sheet.jpg"
    sheet.save(out, quality=94)
    return out


def main() -> None:
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    samples = [hook(), data(), process(), comparison(), checklist(), formula(), diagnosis(), summary()]
    paths = []
    names = []
    for name, source in samples:
        path = HTML_DIR / f"{name}.html"
        path.write_text(source, encoding="utf-8")
        paths.append(path)
        names.append(name)
    render_htmls(paths)
    sheet = contact_sheet(names)
    print(sheet)
    for name in names:
        print(IMG_DIR / f"{name}.png")


if __name__ == "__main__":
    main()
