#!/usr/bin/env python3
import html
from pathlib import Path

from brand_assets import find_avatar_asset

W, H = 1080, 1920
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "projects" / "design_direction_samples"
HTML_DIR = OUT / "html"
IMG_DIR = OUT / "images"
AVATAR = find_avatar_asset(OUT)


TITLE = "AI 账单翻 3 倍"
SUBTITLE = "问题不在模型，而在 workflow"
INSIGHT = "真正的成本黑洞，藏在 Agent 内部循环里。"
POINTS = ["不是模型单价贵", "是工具调用、回读、验证在叠加", "先优化 workflow，再优化 prompt"]


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def avatar_html() -> str:
    if AVATAR and AVATAR.exists():
        return f'<img src="{AVATAR.resolve().as_uri()}" alt="">'
    return ""


BASE = """
*{box-sizing:border-box}
html,body{width:1080px;height:1920px;margin:0;overflow:hidden}
body{font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif}
.page{position:relative;width:1080px;height:1920px;overflow:hidden}
.brand{position:absolute;left:76px;top:72px;display:flex;align-items:center;gap:16px;z-index:8}
.avatar{width:64px;height:64px;border-radius:999px;overflow:hidden;background:#fff}
.avatar img{width:100%;height:100%;object-fit:cover}
.brand-name{font-size:29px;font-weight:950;line-height:1;color:var(--brand,#2267b5)}
.brand-sub{margin-top:6px;font-size:14px;font-weight:800;letter-spacing:.06em;color:var(--muted,#777)}
.num{position:absolute;right:76px;top:86px;font-size:18px;font-weight:900;color:var(--muted,#777)}
.title{position:absolute;left:76px;right:76px;margin:0;letter-spacing:0}
.caption-safe{position:absolute;left:0;right:0;bottom:0;height:300px;pointer-events:none}
"""


def shell(name: str, css: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{BASE}{css}</style>
</head>
<body>
<main class="page {esc(name)}">
  <header class="brand">
    <div class="avatar">{avatar_html()}</div>
    <div><div class="brand-name">娇姐话AI圈</div><div class="brand-sub">视频号出品 · AI干货</div></div>
  </header>
  <div class="num">STYLE / {esc(name.upper())}</div>
  {body}
  <div class="caption-safe"></div>
</main>
</body>
</html>"""


def sample_editorial() -> tuple[str, str]:
    css = """
.editorial{--brand:#1e5fa8;--muted:#776f62;background:#faf7ef;color:#161616}
.editorial:before{content:"";position:absolute;inset:32px;border:1px solid #d9d1c3;border-radius:56px}
.editorial:after{content:"";position:absolute;left:76px;right:76px;top:196px;height:1px;background:#d8d0c1}
.editorial .title{top:246px;font-family:"Noto Serif SC","Songti SC",serif;font-size:96px;line-height:1.02;font-weight:900;color:#151515}
.editorial .title span{display:block;color:#c77813}
.deck{position:absolute;left:80px;right:80px;top:520px;font-family:"Noto Serif SC","Songti SC",serif;font-size:44px;line-height:1.36;color:#35302b}
.pull{position:absolute;left:80px;right:80px;top:780px;padding:54px 58px 62px;border-left:10px solid #1e5fa8;background:#fff;box-shadow:0 28px 90px rgba(60,45,25,.12)}
.pull small{display:block;margin-bottom:26px;color:#1e5fa8;font-size:19px;font-weight:950;letter-spacing:.08em}
.pull strong{display:block;font-family:"Noto Serif SC","Songti SC",serif;font-size:66px;line-height:1.16;color:#141414}
.notes{position:absolute;left:80px;right:80px;bottom:330px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px}
.note{min-height:154px;padding:24px 22px;border-top:1px solid #d5cbb9;color:#292724;font-size:27px;line-height:1.22;font-weight:800}
"""
    body = f"""
<h1 class="title">{TITLE}<span>{SUBTITLE}</span></h1>
<div class="deck">把 AI 成本从“模型价格表”拉回到“工作流结构”。</div>
<section class="pull"><small>KEY INSIGHT</small><strong>{INSIGHT}</strong></section>
<div class="notes">{''.join(f'<div class="note">{esc(p)}</div>' for p in POINTS)}</div>
"""
    return "editorial", shell("editorial", css, body)


def sample_keynote() -> tuple[str, str]:
    css = """
.keynote{--brand:#d8f071;--muted:rgba(255,255,255,.58);background:#070809;color:#f7f1e5}
.keynote:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 68% 18%,rgba(216,240,113,.18),transparent 360px),radial-gradient(circle at 18% 70%,rgba(90,170,255,.16),transparent 430px)}
.keynote .brand-name{color:#d8f071}.keynote .title{top:256px;font-size:116px;line-height:.98;font-weight:950;color:#fff}
.keynote .title span{display:block;color:#d8f071}
.big-number{position:absolute;left:76px;top:610px;font-size:360px;line-height:.8;font-weight:950;color:#fff;letter-spacing:-10px}
.big-number em{font-style:normal;color:#d8f071}
.sentence{position:absolute;left:520px;right:74px;top:685px;font-size:42px;line-height:1.22;font-weight:850;color:#f7f1e5}
.rail{position:absolute;left:76px;right:76px;bottom:420px;height:2px;background:linear-gradient(90deg,#d8f071,#5aaaff,transparent)}
.chips{position:absolute;left:76px;right:76px;bottom:500px;display:flex;gap:18px}
.chip{padding:20px 26px;border:1px solid rgba(255,255,255,.18);border-radius:999px;background:rgba(255,255,255,.06);font-size:25px;font-weight:850;color:#fff}
"""
    body = f"""
<h1 class="title">账单翻 <span>3 倍</span></h1>
<div class="big-number">3<em>x</em></div>
<div class="sentence">{SUBTITLE}<br><br>{INSIGHT}</div>
<div class="chips">{''.join(f'<div class="chip">{esc(p)}</div>' for p in POINTS)}</div>
<div class="rail"></div>
"""
    return "keynote", shell("keynote", css, body)


def sample_consulting() -> tuple[str, str]:
    css = """
.consulting{--brand:#164f8f;--muted:#6b7280;background:#f4f7fb;color:#111827}
.consulting:before{content:"";position:absolute;left:54px;right:54px;top:190px;bottom:300px;background:#fff;border:1px solid #dde5ef;box-shadow:0 34px 100px rgba(20,50,90,.10)}
.consulting .title{top:250px;font-size:72px;line-height:1.08;font-weight:950;color:#111827}
.consulting .title span{display:block;color:#164f8f}
.matrix{position:absolute;left:92px;right:92px;top:570px;display:grid;grid-template-columns:1.2fr .8fr;gap:22px}
.main-cell{min-height:430px;padding:48px;background:#101827;color:#fff}
.main-cell small{color:#8dd5ff;font-size:18px;font-weight:950;letter-spacing:.1em}
.main-cell strong{display:block;margin-top:30px;font-size:54px;line-height:1.12}
.side{display:grid;gap:22px}.side div{padding:28px;background:#edf4fb;border-left:7px solid #164f8f;font-size:28px;line-height:1.18;font-weight:850}
.flow{position:absolute;left:92px;right:92px;top:1110px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.step{padding:28px 24px;min-height:150px;background:#fff;border:1px solid #dce5ef;font-size:26px;line-height:1.18;font-weight:850}
.step b{display:block;margin-bottom:18px;color:#c47a12;font-size:18px}
"""
    body = f"""
<h1 class="title">{TITLE}<span>{SUBTITLE}</span></h1>
<section class="matrix"><div class="main-cell"><small>ROOT CAUSE</small><strong>{INSIGHT}</strong></div><div class="side"><div>可见成本：输入 / 输出</div><div>隐藏成本：工具调用 / 回读 / 验证</div></div></section>
<div class="flow">{''.join(f'<div class="step"><b>0{i+1}</b>{esc(p)}</div>' for i,p in enumerate(POINTS))}</div>
"""
    return "consulting", shell("consulting", css, body)


def sample_field_manual() -> tuple[str, str]:
    css = """
.field{--brand:#2067a8;--muted:#6f6657;background:#f4ead8;color:#1e1b17}
.field:before{content:"";position:absolute;inset:0;background:linear-gradient(#dacdb8 1px,transparent 1px);background-size:100% 56px;opacity:.38}
.field .title{top:238px;font-size:80px;line-height:1.05;font-weight:950;color:#201c17}
.field .title span{display:block;color:#bd6824}
.paper{position:absolute;left:82px;right:82px;top:575px;min-height:620px;padding:54px 58px;background:#fffaf0;border:2px solid #2b2118;box-shadow:14px 14px 0 #2b2118;transform:rotate(-1deg)}
.paper:before{content:"";position:absolute;right:38px;top:38px;width:150px;height:150px;border:4px solid #bd6824;border-radius:50%;opacity:.25}
.paper small{font-size:22px;font-weight:950;color:#2067a8;letter-spacing:.08em}
.paper strong{display:block;margin-top:38px;font-size:58px;line-height:1.14;font-weight:950}
.scribbles{position:absolute;left:105px;right:105px;bottom:360px;display:grid;gap:18px}
.scribble{padding:20px 26px;border:2px dashed #2b2118;border-radius:18px;background:rgba(255,250,240,.78);font-size:29px;font-weight:850}
"""
    body = f"""
<h1 class="title">{TITLE}<span>{SUBTITLE}</span></h1>
<section class="paper"><small>FIELD NOTE</small><strong>{INSIGHT}</strong></section>
<div class="scribbles">{''.join(f'<div class="scribble">{esc(p)}</div>' for p in POINTS)}</div>
"""
    return "field", shell("field", css, body)


def sample_magazine() -> tuple[str, str]:
    css = """
.magazine{--brand:#0f5f84;--muted:#5f6b72;background:#eaf1ef;color:#121516}
.magazine:before{content:"";position:absolute;left:0;top:0;bottom:0;width:290px;background:#0f5f84}
.magazine .brand-name{color:#fff}.magazine .brand-sub{color:rgba(255,255,255,.72)}.magazine .num{color:#0f5f84}
.magazine .title{left:342px;right:72px;top:240px;font-size:72px;line-height:1.05;font-weight:950;color:#111}
.magazine .title span{display:block;color:#0f5f84}
.vertical{position:absolute;left:72px;top:245px;writing-mode:vertical-rl;color:#fff;font-size:72px;font-weight:950;letter-spacing:.08em}
.feature{position:absolute;left:342px;right:72px;top:600px;padding:52px 46px;background:#fff;box-shadow:0 24px 80px rgba(20,70,80,.13)}
.feature small{font-size:18px;font-weight:950;color:#c47520;letter-spacing:.12em}
.feature strong{display:block;margin-top:24px;font-size:50px;line-height:1.2}
.list{position:absolute;left:342px;right:72px;bottom:350px;display:grid;gap:16px}
.list div{padding:22px 26px;background:rgba(255,255,255,.65);border-left:6px solid #0f5f84;font-size:27px;font-weight:850}
"""
    body = f"""
<div class="vertical">成本黑洞</div>
<h1 class="title">{TITLE}<span>{SUBTITLE}</span></h1>
<section class="feature"><small>COVER STORY</small><strong>{INSIGHT}</strong></section>
<div class="list">{''.join(f'<div>{esc(p)}</div>' for p in POINTS)}</div>
"""
    return "magazine", shell("magazine", css, body)


def sample_avocado() -> tuple[str, str]:
    css = """
.avocado{--brand:#2d6f50;--muted:#6e7566;background:#f7f4e8;color:#1a1d17}
.avocado:before{content:"";position:absolute;left:-130px;top:330px;width:520px;height:520px;background:#dfe9bc;border-radius:58% 42% 48% 52%;transform:rotate(-18deg)}
.avocado:after{content:"";position:absolute;right:-160px;bottom:280px;width:560px;height:560px;background:#f0d49b;border-radius:46% 54% 56% 44%;opacity:.55}
.avocado .title{top:238px;font-size:82px;line-height:1.06;font-weight:950;color:#1b1e18}
.avocado .title span{display:block;color:#2d6f50}
.board{position:absolute;left:92px;right:92px;top:610px;padding:50px 52px 58px;background:#fff;border:2px solid #1a1d17;border-radius:36px;box-shadow:0 20px 0 #dfe9bc}
.board small{display:block;color:#d18122;font-size:20px;font-weight:950;letter-spacing:.08em}
.board strong{display:block;margin-top:26px;font-size:56px;line-height:1.16;font-weight:950}
.cards{position:absolute;left:92px;right:92px;bottom:340px;display:grid;grid-template-columns:1fr;gap:18px}
.cards div{padding:24px 30px;background:#fff;border:2px solid rgba(26,29,23,.18);border-radius:28px;font-size:29px;font-weight:850}
.cards div:before{content:"";display:inline-block;width:14px;height:14px;border-radius:50%;background:#8bad42;margin-right:14px}
"""
    body = f"""
<h1 class="title">{TITLE}<span>{SUBTITLE}</span></h1>
<section class="board"><small>舒服但有锋芒的信息页</small><strong>{INSIGHT}</strong></section>
<div class="cards">{''.join(f'<div>{esc(p)}</div>' for p in POINTS)}</div>
"""
    return "avocado", shell("avocado", css, body)


def render(html_paths: list[Path]) -> None:
    from playwright.sync_api import sync_playwright
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for html_path in html_paths:
            page.goto(html_path.resolve().as_uri(), wait_until="load")
            page.evaluate("document.fonts && document.fonts.ready")
            page.screenshot(path=str(IMG_DIR / f"{html_path.stem}.png"), full_page=False)
        browser.close()


def make_contact_sheet(names: list[str]) -> Path:
    from PIL import Image, ImageDraw
    thumbs = []
    for name in names:
        path = IMG_DIR / f"{name}.png"
        with Image.open(path) as img:
            thumb = img.convert("RGB").resize((216, 384))
        thumbs.append((name, thumb))
    sheet = Image.new("RGB", (216 * 3, 424 * 2), (245, 242, 236))
    draw = ImageDraw.Draw(sheet)
    for idx, (name, thumb) in enumerate(thumbs):
        x = (idx % 3) * 216
        y = (idx // 3) * 424
        sheet.paste(thumb, (x, y))
        draw.text((x + 12, y + 390), name, fill=(30, 30, 30))
    out = OUT / "design_direction_contact_sheet.jpg"
    sheet.save(out, quality=94)
    return out


def main() -> None:
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    samples = [
        sample_editorial(),
        sample_keynote(),
        sample_consulting(),
        sample_field_manual(),
        sample_magazine(),
        sample_avocado(),
    ]
    html_paths = []
    for name, text in samples:
        path = HTML_DIR / f"{name}.html"
        path.write_text(text, encoding="utf-8")
        html_paths.append(path)
    render(html_paths)
    contact = make_contact_sheet([name for name, _ in samples])
    print(contact)
    for name, _ in samples:
        print(IMG_DIR / f"{name}.png")


if __name__ == "__main__":
    main()
