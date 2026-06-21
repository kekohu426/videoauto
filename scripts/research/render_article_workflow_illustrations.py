#!/usr/bin/env python3
from pathlib import Path

from playwright.sync_api import sync_playwright


BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "assets" / "ai_video_workflow_article_illustrations"
W, H = 2400, 1350


CSS = f"""
* {{ box-sizing: border-box; }}
html, body {{
  margin: 0;
  width: {W}px;
  height: {H}px;
  overflow: hidden;
  background: #fff8e8;
}}
body {{
  font-family: "Microsoft YaHei UI", "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", sans-serif;
  color: #162116;
}}
.frame {{
  position: relative;
  width: {W}px;
  height: {H}px;
  overflow: hidden;
  background:
    radial-gradient(circle at 12% 12%, rgba(128, 153, 90, .22), transparent 430px),
    radial-gradient(circle at 88% 16%, rgba(196, 139, 64, .13), transparent 520px),
    linear-gradient(180deg, #fffdf3 0%, #fff7e4 58%, #f6ebcb 100%);
}}
.frame::before {{
  content: "";
  position: absolute;
  inset: 0;
  opacity: .34;
  background-image:
    linear-gradient(rgba(55, 102, 66, .055) 1px, transparent 1px),
    linear-gradient(90deg, rgba(55, 102, 66, .040) 1px, transparent 1px);
  background-size: 96px 96px;
  mask-image: linear-gradient(180deg, transparent 0%, #000 10%, #000 88%, transparent 100%);
}}
.brand {{
  position: absolute;
  left: 98px;
  top: 74px;
  z-index: 4;
  display: flex;
  align-items: center;
  gap: 18px;
  color: #2f7654;
  font-size: 34px;
  font-weight: 900;
}}
.brand .dot {{
  width: 38px;
  height: 38px;
  border-radius: 999px;
  background: #7f9858;
  border: 5px solid #162116;
  box-shadow: 9px 9px 0 rgba(22, 33, 22, .12);
}}
.page {{
  position: absolute;
  right: 98px;
  top: 78px;
  z-index: 4;
  padding: 12px 28px;
  border: 2px solid rgba(47, 118, 84, .24);
  border-radius: 999px;
  color: rgba(22, 33, 22, .58);
  background: rgba(255, 253, 243, .72);
  font-size: 27px;
  font-weight: 800;
}}
.kicker {{
  position: absolute;
  left: 112px;
  top: 168px;
  z-index: 3;
  color: #9b6a32;
  font-size: 30px;
  font-weight: 900;
  letter-spacing: .05em;
}}
.title {{
  position: absolute;
  left: 108px;
  top: 225px;
  z-index: 3;
  max-width: 1360px;
  font-family: "Noto Serif SC", "STSong", "SimSun", serif;
  font-size: 82px;
  line-height: 1.08;
  letter-spacing: 0;
  font-weight: 900;
}}
.title span {{ color: #2f7654; }}
.subtitle {{
  position: absolute;
  left: 112px;
  top: 415px;
  z-index: 3;
  max-width: 1220px;
  color: rgba(22, 33, 22, .64);
  font-size: 34px;
  line-height: 1.45;
  font-weight: 700;
}}
.caption {{
  position: absolute;
  left: 112px;
  bottom: 76px;
  z-index: 3;
  color: rgba(22, 33, 22, .55);
  font-size: 27px;
  font-weight: 700;
}}
.panel {{
  position: absolute;
  z-index: 2;
  background: rgba(255, 252, 240, .86);
  border: 2px solid rgba(47, 118, 84, .22);
  border-radius: 36px;
}}
.hand {{
  position: absolute;
  z-index: 4;
  width: 120px;
  height: 150px;
}}
.hand .body {{
  position: absolute;
  left: 26px;
  top: 22px;
  width: 76px;
  height: 92px;
  border-radius: 45% 45% 52% 52%;
  background: #7f9858;
  border: 5px solid #162116;
}}
.hand .seed {{
  position: absolute;
  left: 51px;
  top: 68px;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: #e8cb88;
  border: 4px solid #162116;
}}
.hand .eye {{
  position: absolute;
  left: 49px;
  top: 48px;
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #162116;
  box-shadow: 27px 0 #162116;
}}
.hand .leg {{
  position: absolute;
  top: 111px;
  width: 30px;
  height: 24px;
  border-bottom: 5px solid #162116;
}}
.hand .leg.a {{ left: 35px; transform: rotate(20deg); }}
.hand .leg.b {{ left: 72px; transform: rotate(-20deg); }}
.line {{
  position: absolute;
  height: 8px;
  background: #c6863e;
  border-radius: 999px;
  transform-origin: left center;
}}
.line::after {{
  content: "";
  position: absolute;
  right: -18px;
  top: -18px;
  border-left: 34px solid #c6863e;
  border-top: 22px solid transparent;
  border-bottom: 22px solid transparent;
}}
.chip {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 76px;
  padding: 0 30px;
  border: 3px solid rgba(22, 33, 22, .22);
  border-radius: 999px;
  background: rgba(255,255,255,.64);
  color: #2f7654;
  font-size: 31px;
  font-weight: 900;
}}
.mini {{
  color: rgba(22,33,22,.56);
  font-size: 25px;
  font-weight: 800;
}}
"""


def avocado(x: int, y: int) -> str:
    return f"""
<div class="hand" style="left:{x}px; top:{y}px">
  <div class="body"></div><div class="seed"></div><div class="eye"></div>
  <div class="leg a"></div><div class="leg b"></div>
</div>
"""


def shell(name: str, idx: str, kicker: str, title: str, subtitle: str, body: str, caption: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<title>{name}</title>
<style>{CSS}</style>
</head>
<body>
<main class="frame">
  <div class="brand"><span class="dot"></span>娇姐姐玩AI</div>
  <div class="page">{idx}</div>
  <div class="kicker">{kicker}</div>
  <div class="title">{title}</div>
  <div class="subtitle">{subtitle}</div>
  {body}
  <div class="caption">{caption}</div>
</main>
</body>
</html>"""


def workflow_overview() -> str:
    nodes = ["选题", "口播", "分镜", "视觉DNA", "HTML画面", "配音字幕", "成片质检"]
    html_nodes = []
    start_x, y = 210, 690
    gap = 300
    for i, node in enumerate(nodes):
        x = start_x + i * gap
        html_nodes.append(
            f'<div class="node" style="left:{x}px; top:{y + (i % 2) * 92}px">'
            f'<b>{i+1}</b><span>{node}</span></div>'
        )
        if i < len(nodes) - 1:
            lx = x + 160
            ly = y + 56 + (i % 2) * 92
            rot = 16 if i % 2 == 0 else -16
            html_nodes.append(f'<div class="line" style="left:{lx}px; top:{ly}px; width:150px; transform:rotate({rot}deg)"></div>')
    body = f"""
<style>
.node {{
  position:absolute; z-index:3; width:190px; height:130px;
  border:5px solid #162116; border-radius:34px;
  background:#fffdf3; box-shadow:10px 10px 0 rgba(22,33,22,.10);
  display:flex; flex-direction:column; align-items:center; justify-content:center; gap:12px;
}}
.node b {{ color:#c6863e; font-size:34px; }}
.node span {{ color:#162116; font-size:34px; font-weight:900; }}
.machine {{ left:790px; top:520px; width:820px; height:420px; border-style:dashed; }}
.machine-title {{ position:absolute; left:850px; top:545px; color:#2f7654; font-size:42px; font-weight:900; opacity:.86; }}
</style>
<div class="panel machine"></div>
<div class="machine-title">把内容变成可复用工作流</div>
{''.join(html_nodes)}
{avocado(1110, 510)}
"""
    return shell(
        "workflow_overview",
        "01 / 06",
        "AI 视频不是剪辑问题",
        "核心是<span>内容生产工作流</span>",
        "从一篇文章到一条视频，中间需要经过内容拆解、画面设计、配音字幕和手机端质检。",
        body,
        "建议放在文章开头：先建立读者对整套系统的理解。",
    )


def storyboard_sheet() -> str:
    rows = [
        ("口播", "这段到底讲什么"),
        ("画面任务", "这一屏为什么值得看"),
        ("必须出现", "数字 / 产品名 / URL"),
        ("模板类型", "证据页 / 对比页 / 清单页"),
        ("截图价值", "是否适合收藏转发"),
    ]
    trs = "".join([f"<div class='row'><b>{a}</b><span>{b}</span></div>" for a, b in rows])
    body = f"""
<style>
.sheet {{
  position:absolute; left:1040px; top:260px; width:980px; height:840px;
  background:#fffdf3; border:5px solid #162116; border-radius:42px;
  box-shadow:18px 18px 0 rgba(22,33,22,.12); transform:rotate(1deg);
  padding:58px 62px;
}}
.sheet h2 {{ margin:0 0 40px; color:#2f7654; font-size:52px; }}
.row {{
  height:104px; border-bottom:3px solid rgba(22,33,22,.12);
  display:grid; grid-template-columns:240px 1fr; align-items:center;
}}
.row b {{ font-size:36px; color:#162116; }}
.row span {{ font-size:33px; color:rgba(22,33,22,.62); font-weight:800; }}
.pin {{ position:absolute; left:1950px; top:225px; width:54px; height:54px; border-radius:50%; background:#c6863e; border:5px solid #162116; }}
.note {{ position:absolute; left:310px; top:720px; width:560px; font-size:44px; line-height:1.25; font-weight:900; color:#2f7654; }}
.note small {{ display:block; margin-top:26px; color:rgba(22,33,22,.55); font-size:30px; line-height:1.45; }}
</style>
<div class="note">一段口播<br>对应一张画面<small>不是复述文字，而是设计这一屏的观看理由。</small></div>
<div class="sheet"><h2>分镜设计表</h2>{trs}</div>
<div class="pin"></div>
{avocado(800, 835)}
<div class="line" style="left:900px; top:890px; width:190px; transform:rotate(-8deg)"></div>
"""
    return shell(
        "storyboard_sheet",
        "02 / 06",
        "先设计内容，再生产画面",
        "每一屏都要有<span>观看理由</span>",
        "分镜不是把原文切开，而是明确每一屏要承载的事实、观点和截图价值。",
        body,
        "建议放在“把口播拆成分镜”一节。",
    )


def visual_dna() -> str:
    dna = [
        ("视觉世界", "牛油果奶黄 / 内容手册"),
        ("字体策略", "大正文 / 少小字 / 强对比"),
        ("模板组合", "证据页 / 对比页 / 清单页"),
        ("禁用规则", "紫蓝渐变 / 假UI / 小字堆叠"),
        ("动效语言", "一次性出现 / 最后稳定停留"),
    ]
    items = "".join([f"<div class='dna'><b>{a}</b><span>{b}</span></div>" for a, b in dna])
    body = f"""
<style>
.dna-board {{
  position:absolute; left:990px; top:245px; width:1040px; height:860px;
  border-radius:44px; border:5px solid #162116; background:#fffdf3;
  box-shadow:18px 18px 0 rgba(22,33,22,.12); padding:54px;
}}
.subtitle {{ max-width: 820px; }}
.dna-board h2 {{ margin:0 0 38px; font-size:54px; color:#2f7654; }}
.dna {{
  height:116px; display:grid; grid-template-columns:230px 1fr; align-items:center;
  border-top:3px solid rgba(47,118,84,.16);
}}
.dna b {{ font-size:34px; }}
.dna span {{ font-size:32px; color:rgba(22,33,22,.63); font-weight:850; }}
.palette {{ position:absolute; left:298px; top:760px; display:flex; gap:26px; }}
.sw {{ width:118px; height:118px; border-radius:36px; border:5px solid #162116; }}
.sw:nth-child(1) {{ background:#fff8e8; }}
.sw:nth-child(2) {{ background:#7f9858; }}
.sw:nth-child(3) {{ background:#2f7654; }}
.sw:nth-child(4) {{ background:#c6863e; }}
.tag {{ position:absolute; left:300px; top:935px; width:520px; font-size:32px; color:rgba(22,33,22,.62); font-weight:800; line-height:1.38; }}
</style>
<div class="palette"><div class="sw"></div><div class="sw"></div><div class="sw"></div><div class="sw"></div></div>
<div class="tag">视觉 DNA 保证账号统一，内容子风格保证每条视频不重复。</div>
<div class="dna-board"><h2>Visual DNA</h2>{items}</div>
{avocado(720, 630)}
<div class="line" style="left:835px; top:690px; width:170px; transform:rotate(-5deg)"></div>
"""
    return shell(
        "visual_dna",
        "03 / 06",
        "不是每次让 AI 乱设计",
        "先生成视频的<span>视觉 DNA</span>",
        "色彩、字体、模板组合、禁用规则和动效语言，先定下来，再批量生成画面。",
        body,
        "建议放在“先生成视觉 DNA”一节。",
    )


def template_library() -> str:
    cards = [
        ("大数字", "证据页"),
        ("前后对比", "转变页"),
        ("步骤清单", "行动页"),
        ("读书批注", "观点页"),
        ("产品档案", "推荐页"),
        ("总结金句", "收口页"),
    ]
    html_cards = "".join([f"<div class='tpl'><b>{a}</b><span>{b}</span></div>" for a, b in cards])
    body = f"""
<style>
.library {{
  position:absolute; left:830px; top:270px; width:1220px; height:790px;
  display:grid; grid-template-columns:repeat(3, 1fr); gap:32px;
}}
.tpl {{
  position:relative; border:5px solid #162116; border-radius:38px;
  background:#fffdf3; padding:42px; box-shadow:12px 12px 0 rgba(22,33,22,.10);
}}
.tpl::before {{ content:""; position:absolute; left:38px; right:38px; bottom:38px; height:10px; border-radius:99px; background:#c6863e; opacity:.75; }}
.tpl b {{ display:block; color:#2f7654; font-size:44px; margin-bottom:22px; }}
.tpl span {{ color:rgba(22,33,22,.62); font-size:30px; font-weight:900; }}
.left-note {{ position:absolute; left:230px; top:710px; width:500px; color:rgba(22,33,22,.66); font-size:36px; line-height:1.35; font-weight:900; }}
</style>
<div class="left-note">模板控制一致性，变体解决“每天长得一样”的问题。</div>
<div class="library">{html_cards}</div>
{avocado(585, 845)}
<div class="line" style="left:700px; top:900px; width:160px; transform:rotate(-12deg)"></div>
"""
    return shell(
        "template_library",
        "04 / 06",
        "模板库不是偷懒",
        "它是<span>稳定产出</span>的基础",
        "同一视觉体系下，根据内容语义匹配不同模板族和变体，避免机械重复。",
        body,
        "建议放在“模板库决定效率，模板变体决定不死板”一节。",
    )


def html_renderer() -> str:
    body = f"""
<style>
.code {{
  position:absolute; left:260px; top:610px; width:510px; height:330px;
  border:5px solid #162116; border-radius:38px; background:#fffdf3;
  box-shadow:12px 12px 0 rgba(22,33,22,.10); padding:42px;
}}
.code p {{ margin:0 0 24px; height:28px; border-radius:99px; background:rgba(47,118,84,.18); }}
.code p:nth-child(2) {{ width:80%; background:rgba(198,134,62,.35); }}
.code p:nth-child(3) {{ width:62%; }}
.screen {{
  position:absolute; left:1120px; top:470px; width:730px; height:500px;
  border:6px solid #162116; border-radius:42px; background:#fffdf3;
  box-shadow:18px 18px 0 rgba(22,33,22,.12); padding:50px;
}}
.screen h2 {{ margin:0; color:#2f7654; font-size:58px; }}
.screen .big {{ margin-top:58px; font-size:96px; font-weight:900; color:#162116; }}
.screen .url {{ margin-top:44px; display:inline-block; padding:16px 24px; border-radius:999px; background:#e7efd6; color:#2f7654; font-size:28px; font-weight:900; }}
.label {{ position:absolute; color:rgba(22,33,22,.62); font-size:31px; font-weight:900; }}
.label.a {{ left:315px; top:975px; }}
.label.b {{ left:1270px; top:1005px; }}
</style>
<div class="code"><p style="width:96%"></p><p></p><p></p><p style="width:88%"></p><p style="width:70%; background:rgba(47,118,84,.28)"></p></div>
<div class="label a">HTML / CSS 精确控制文字</div>
<div class="screen"><h2>视频画面</h2><div class="big">720 个点</div><div class="url">github.com/project</div></div>
<div class="label b">高清 PNG / 动态 MP4</div>
{avocado(840, 705)}
<div class="line" style="left:940px; top:765px; width:220px; transform:rotate(-2deg)"></div>
"""
    return shell(
        "html_renderer",
        "05 / 06",
        "HTML 不是网页",
        "它是<span>可编程的视频帧</span>",
        "关键文字、URL、字号、留白和手机安全区，都由 HTML/CSS 稳定控制。",
        body,
        "建议放在“为什么用 HTML 做画面”一节。",
    )


def mobile_check() -> str:
    checks = ["字够大", "字幕不挡", "底部留白", "前3秒有钩子"]
    items = "".join([f"<div class='check'>✓ {c}</div>" for c in checks])
    body = f"""
<style>
.phone {{
  position:absolute; left:1260px; top:205px; width:520px; height:940px;
  border:12px solid #162116; border-radius:72px; background:#fffdf3;
  box-shadow:24px 24px 0 rgba(22,33,22,.12); overflow:hidden;
}}
.phone::before {{ content:""; position:absolute; left:170px; top:24px; width:180px; height:26px; border-radius:99px; background:#162116; }}
.top-ui {{ position:absolute; left:40px; right:40px; top:92px; height:84px; border-radius:24px; background:rgba(47,118,84,.12); }}
.content {{ position:absolute; left:58px; right:58px; top:240px; height:360px; border:5px solid #2f7654; border-radius:36px; padding:42px; color:#2f7654; font-size:54px; line-height:1.1; font-weight:900; }}
.subline {{ position:absolute; left:58px; right:58px; bottom:210px; height:72px; border-radius:28px; background:rgba(22,33,22,.82); color:white; display:flex; align-items:center; justify-content:center; font-size:30px; font-weight:700; }}
.bottom-ui {{ position:absolute; left:40px; right:40px; bottom:58px; height:92px; border-radius:30px; background:rgba(198,134,62,.18); }}
.checklist {{ position:absolute; left:260px; top:650px; display:grid; gap:22px; }}
.check {{ width:650px; height:82px; border:4px solid rgba(22,33,22,.2); border-radius:999px; background:rgba(255,255,255,.6); display:flex; align-items:center; padding-left:34px; color:#2f7654; font-size:34px; font-weight:900; }}
</style>
<div class="checklist">{items}</div>
<div class="phone"><div class="top-ui"></div><div class="content">手机端<br>先看清</div><div class="subline">字幕放在安全区</div><div class="bottom-ui"></div></div>
{avocado(930, 875)}
<div class="line" style="left:1050px; top:920px; width:250px; transform:rotate(-14deg)"></div>
"""
    return shell(
        "mobile_check",
        "06 / 06",
        "最终标准不是电脑预览",
        "而是<span>视频号手机端</span>",
        "设计阶段就要考虑底部遮挡、字幕安全区、正文大小和发布后的压缩。",
        body,
        "建议放在“手机端检查比电脑端更重要”一节。",
    )


PAGES = [
    ("01-workflow-overview", workflow_overview),
    ("02-storyboard-sheet", storyboard_sheet),
    ("03-visual-dna", visual_dna),
    ("04-template-library", template_library),
    ("05-html-renderer", html_renderer),
    ("06-mobile-check", mobile_check),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for slug, fn in PAGES:
            html = fn()
            html_path = OUT / f"{slug}.html"
            png_path = OUT / f"{slug}.png"
            html_path.write_text(html, encoding="utf-8")
            page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
            page.screenshot(path=str(png_path), full_page=True)
            print(png_path)
        browser.close()


if __name__ == "__main__":
    main()
