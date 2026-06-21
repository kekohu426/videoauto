#!/usr/bin/env python3
import json
from pathlib import Path

from playwright.sync_api import sync_playwright


W, H = 1080, 1920


def shell(title: str, style: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<style>
* {{ box-sizing: border-box; }}
html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; }}
body {{ font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",sans-serif; }}
.frame {{ width:{W}px; height:{H}px; position:relative; overflow:hidden; }}
.brand {{ position:absolute; left:72px; bottom:74px; font-weight:800; font-size:30px; opacity:.7; }}
.safe {{ position:absolute; left:0; right:0; bottom:0; height:260px; pointer-events:none; }}
</style>
<title>{title}</title>
</head>
<body>
<main class="frame {style}">
{body}
</main>
</body>
</html>"""


def premium_ppt() -> str:
    return shell(
        "premium-ppt",
        "premium",
        """
<style>
.premium {
  background:
    linear-gradient(145deg, #f7f5ef 0%, #ffffff 40%, #eef6ff 100%);
  color:#181818;
}
.premium::before {
  content:""; position:absolute; inset:70px; border:1px solid rgba(20,20,20,.08);
}
.kicker { position:absolute; left:82px; top:86px; font-size:32px; font-weight:900; color:#2d74b7; }
.headline { position:absolute; left:82px; top:155px; width:850px; font-size:78px; line-height:1.05; letter-spacing:0; font-weight:950; }
.headline b { color:#e8751a; }
.grid { position:absolute; left:92px; top:540px; width:896px; height:720px; display:grid; grid-template-columns:1fr 1fr; gap:34px; }
.panel { position:relative; border-radius:28px; background:rgba(255,255,255,.78); border:1px solid rgba(20,20,20,.12); box-shadow:0 24px 80px rgba(31,54,86,.12); padding:42px; overflow:hidden; }
.panel::after { content:""; position:absolute; right:-70px; bottom:-70px; width:180px; height:180px; border-radius:50%; background:#e8751a; opacity:.1; }
.panel h2 { margin:0 0 28px; font-size:44px; line-height:1; }
.panel p { margin:0; color:#666; font-size:30px; line-height:1.42; font-weight:650; }
.bad h2 { color:#d14d42; }
.good h2 { color:#2d74b7; }
.arrow { position:absolute; left:489px; top:880px; width:100px; height:18px; background:#e8751a; border-radius:99px; }
.arrow::after { content:""; position:absolute; right:-8px; top:-19px; border-left:42px solid #e8751a; border-top:28px solid transparent; border-bottom:28px solid transparent; }
.quote { position:absolute; left:104px; right:104px; bottom:300px; padding:30px 42px; border-left:12px solid #e8751a; background:rgba(255,255,255,.72); font-size:36px; line-height:1.25; font-weight:850; }
</style>
<div class="kicker">Codex 高阶使用</div>
<div class="headline">别再把 Codex<br><b>当聊天框</b></div>
<div class="grid">
  <section class="panel bad"><h2>聊天框</h2><p>问一句，答一句；上下文越堆越乱，任务边界越来越模糊。</p></section>
  <section class="panel good"><h2>Agent 工作台</h2><p>读项目、做计划、执行修改、跑验证，形成可交付闭环。</p></section>
</div>
<div class="arrow"></div>
<div class="quote">高阶用法不是更多 prompt，而是更稳定的工作流。</div>
<div class="brand">媛媛姐玩AI</div>
""",
    )


def hand_drawn() -> str:
    return shell(
        "hand-drawn",
        "hand",
        """
<style>
.hand { background:#fbfaf6; color:#202020; }
.paper { position:absolute; inset:0; background-image:radial-gradient(#1d1d1d 0.55px, transparent 0.55px); background-size:28px 28px; opacity:.035; }
.title { position:absolute; left:78px; top:96px; width:880px; font-size:66px; line-height:1.05; font-weight:950; }
.stroke { text-decoration: underline; text-decoration-color:#ef7d21; text-decoration-thickness:10px; text-underline-offset:13px; }
.sketch { position:absolute; left:72px; top:380px; right:72px; height:900px; }
.box { position:absolute; border:6px solid #1f1f1f; background:#fff; border-radius:42px 52px 38px 46px / 44px 36px 50px 42px; transform:rotate(-1deg); box-shadow:8px 8px 0 #1f1f1f; }
.box.left { left:0; top:70px; width:405px; height:590px; background:#fff0ed; border-color:#cc4d43; }
.box.right { right:0; top:70px; width:405px; height:590px; background:#eaf6ff; border-color:#2f7fbd; transform:rotate(1.2deg); }
.box h2 { text-align:center; margin:54px 0 35px; font-size:42px; }
.chip { margin:22px auto; width:265px; height:74px; border:5px solid #222; border-radius:26px; display:flex; align-items:center; justify-content:center; font-size:30px; font-weight:900; background:#fff; }
.orange-path { position:absolute; left:420px; top:335px; width:110px; height:10px; background:#ef7d21; transform:rotate(1deg); }
.orange-path::after { content:""; position:absolute; right:-12px; top:-21px; border-left:42px solid #ef7d21; border-top:26px solid transparent; border-bottom:26px solid transparent; }
.note { position:absolute; left:120px; right:120px; bottom:300px; border:5px solid #2f7fbd; background:#edf8ff; border-radius:35px 40px 32px 45px; padding:34px 40px; font-size:34px; line-height:1.32; font-weight:850; transform:rotate(-.5deg); }
.doodle { position:absolute; right:128px; bottom:102px; width:130px; height:130px; border:5px solid #222; border-radius:50%; background:#fff6e9; }
.doodle::before { content:""; position:absolute; left:34px; top:52px; width:12px; height:12px; border-radius:50%; background:#222; box-shadow:48px 0 #222; }
.doodle::after { content:""; position:absolute; left:40px; top:75px; width:50px; height:20px; border-bottom:4px solid #ef7d21; border-radius:0 0 30px 30px; }
</style>
<div class="paper"></div>
<div class="title">别再把 Codex<br><span class="stroke">当聊天框</span></div>
<div class="sketch">
  <div class="box left"><h2>聊天框</h2><div class="chip">问一句</div><div class="chip">答一句</div><div class="chip">再问一句</div></div>
  <div class="orange-path"></div>
  <div class="box right"><h2 style="color:#2f7fbd">Agent 工作台</h2><div class="chip">读项目</div><div class="chip">做计划</div><div class="chip">验证</div></div>
</div>
<div class="note">像小黑技术解释图：白底、黑线、橙色主路径、蓝色注释，一屏只讲一个观点。</div>
<div class="brand">媛媛姐玩AI</div><div class="doodle"></div>
""",
    )


def slidev_modern() -> str:
    return shell(
        "slidev-modern",
        "slidev",
        """
<style>
.slidev { background:#111; color:#f7f4ea; }
.slidev::before { content:""; position:absolute; inset:0; background:linear-gradient(120deg, transparent 0 55%, rgba(233,122,31,.18) 55% 56%, transparent 56%), radial-gradient(circle at 75% 22%, rgba(47,127,189,.32), transparent 360px); }
.num { position:absolute; left:76px; top:74px; color:#e97a1f; font-size:34px; font-weight:900; letter-spacing:.08em; }
.headline { position:absolute; left:76px; top:180px; width:890px; font-size:86px; line-height:1.02; font-weight:950; }
.headline span { color:#e97a1f; }
.terminal { position:absolute; left:86px; right:86px; top:670px; height:430px; border:1px solid rgba(255,255,255,.18); background:rgba(255,255,255,.06); backdrop-filter:blur(20px); border-radius:30px; box-shadow:0 30px 90px rgba(0,0,0,.35); padding:44px; }
.line { font-size:36px; line-height:1.8; font-weight:800; color:#dceeff; }
.line::before { content:"› "; color:#e97a1f; }
.takeaway { position:absolute; left:86px; right:86px; bottom:330px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:18px; }
.tile { border:1px solid rgba(255,255,255,.16); background:rgba(255,255,255,.08); border-radius:24px; padding:30px 22px; min-height:150px; }
.tile b { display:block; color:#e97a1f; font-size:28px; margin-bottom:18px; }
.tile span { font-size:28px; font-weight:750; line-height:1.25; }
.brand { color:#f7f4ea; opacity:.68; }
</style>
<div class="num">FRAME / 01</div>
<div class="headline">Codex 不是聊天框<br>是 <span>Agent Runtime</span></div>
<div class="terminal">
  <div class="line">read project context</div>
  <div class="line">plan minimal change</div>
  <div class="line">execute with permission</div>
  <div class="line">verify before delivery</div>
</div>
<div class="takeaway">
  <div class="tile"><b>Plan</b><span>先理解边界</span></div>
  <div class="tile"><b>Execute</b><span>只做必要修改</span></div>
  <div class="tile"><b>Verify</b><span>交付前验证</span></div>
</div>
<div class="brand">媛媛姐玩AI</div>
""",
    )


def satori_card() -> str:
    return shell(
        "satori-card",
        "satori",
        """
<style>
.satori { background:#f3efe7; color:#161616; }
.card { position:absolute; left:74px; top:92px; right:74px; bottom:92px; border-radius:46px; background:#fffdf8; box-shadow:0 35px 110px rgba(50,35,20,.16); overflow:hidden; border:1px solid rgba(0,0,0,.08); }
.bar { position:absolute; left:0; top:0; bottom:0; width:26px; background:#e97a1f; }
.eyebrow { position:absolute; left:82px; top:76px; font-size:30px; font-weight:900; color:#2f7fbd; }
.title { position:absolute; left:82px; right:70px; top:165px; font-size:82px; line-height:1.05; font-weight:950; }
.diagram { position:absolute; left:82px; right:82px; top:610px; height:560px; }
.step { position:absolute; height:112px; border:4px solid #222; border-radius:28px; background:#fff; padding:28px 34px; font-size:34px; font-weight:900; }
.s1 { left:0; top:0; width:360px; }
.s2 { right:0; top:0; width:360px; border-color:#2f7fbd; background:#ecf7ff; }
.s3 { left:0; bottom:0; width:360px; border-color:#d65549; background:#fff0ed; }
.s4 { right:0; bottom:0; width:360px; border-color:#e97a1f; background:#fff2df; }
.center { position:absolute; left:312px; top:190px; width:230px; height:170px; border-radius:34px; background:#161616; color:#fff; display:flex; align-items:center; justify-content:center; text-align:center; font-size:34px; font-weight:950; }
.rule { position:absolute; left:82px; right:82px; bottom:282px; font-size:38px; line-height:1.32; color:#3f4348; font-weight:800; }
.brand { left:82px; bottom:76px; }
</style>
<div class="card">
  <div class="bar"></div>
  <div class="eyebrow">收藏型方法论卡</div>
  <div class="title">把 Codex 用成<br>工作系统</div>
  <div class="diagram">
    <div class="step s1">任务边界</div>
    <div class="step s2">上下文</div>
    <div class="step s3">权限</div>
    <div class="step s4">验证</div>
    <div class="center">Agent<br>工作台</div>
  </div>
  <div class="rule">不是让 AI 多回答几句，而是让每个任务都有计划、执行和验证。</div>
  <div class="brand">媛媛姐玩AI</div>
</div>
""",
    )


def write_trials(out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    pages = {
        "01_premium_ppt.html": premium_ppt(),
        "02_hand_drawn.html": hand_drawn(),
        "03_slidev_modern.html": slidev_modern(),
        "04_satori_card.html": satori_card(),
    }
    paths = []
    for name, html in pages.items():
        path = out_dir / name
        path.write_text(html, encoding="utf-8")
        paths.append(path)
    return paths


def render(paths: list[Path], png_dir: Path):
    png_dir.mkdir(parents=True, exist_ok=True)
    outputs = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for path in paths:
            out = png_dir / (path.stem + ".png")
            page.goto(path.resolve().as_uri(), wait_until="load")
            page.screenshot(path=str(out), full_page=False)
            outputs.append(out)
        browser.close()
    return outputs


def main():
    out_dir = Path("projects/codex_advanced_tutorial/working/html_style_trials").resolve()
    paths = write_trials(out_dir / "html")
    pngs = render(paths, out_dir / "png")
    index = {"html": [str(p) for p in paths], "png": [str(p) for p in pngs]}
    (out_dir / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(index, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
