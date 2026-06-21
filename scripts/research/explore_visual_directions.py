#!/usr/bin/env python3
import argparse
from pathlib import Path

W, H = 1080, 1920

BASE_CSS = """
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px}body{font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.frame{position:relative;width:1080px;height:1920px;overflow:hidden;color:#111910}
.brand{position:absolute;left:68px;top:64px;display:flex;align-items:center;gap:18px;font-size:28px;font-weight:950;color:#1f6847}.avatar{width:56px;height:56px;border-radius:50%;background:#1f6847;box-shadow:0 14px 30px rgba(31,104,71,.20);display:grid;place-items:center;color:#fff}.page{position:absolute;right:68px;top:70px;border:1.8px solid rgba(31,104,71,.30);border-radius:999px;padding:10px 22px;font-size:26px;background:rgba(255,253,245,.82)}.kicker{position:absolute;left:76px;right:76px;top:166px;font-size:34px;line-height:1.28;color:#394b35;font-weight:850}.title{position:absolute;left:72px;right:72px;top:315px;font-size:86px;line-height:1.05;font-weight:950;color:#1f6847;letter-spacing:0}.safe{position:absolute;left:0;right:0;bottom:0;height:450px;background:linear-gradient(180deg,transparent,rgba(255,249,235,.92))}
.caption{position:absolute;left:160px;right:160px;bottom:170px;text-align:center;background:rgba(63,95,55,.78);color:#fff;border-radius:0;padding:26px 30px;font-size:36px;line-height:1.18}
.panel{background:rgba(255,253,245,.96);border:2px solid rgba(31,104,71,.22);box-shadow:0 24px 60px rgba(58,42,18,.13)}
"""


def shell(name: str, body: str, class_name: str) -> str:
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920,initial-scale=1"><style>{BASE_CSS}{body}</style></head><body><main class="frame {class_name}"><div class="brand"><div class="avatar">娇</div><div>娇姐姐玩AI</div></div><div class="page">{name}</div><div class="safe"></div><div class="caption">手机端优先：大字、强对比、少小字</div></main></body></html>"""


SAMPLES = [
    (
        "Reading Journal",
        "reading",
        """
.reading{background:linear-gradient(180deg,#fffdf5,#fff8e8 55%,#f3e6ca)}
.reading:before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(31,104,71,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(31,104,71,.030) 1px,transparent 1px);background-size:64px 64px;opacity:.5}.reading .kicker{display:block}.reading .kicker:before{content:"— ";color:#9b6126}.reading .title{font-family:"STSong","SimSun",serif;font-size:92px}.book{position:absolute;right:70px;top:820px;width:420px;height:610px;border-radius:20px 42px 42px 20px;background:linear-gradient(155deg,#f7ecd3,#fffdf7 45%,#e4d8b8);border:2px solid rgba(31,104,71,.22);box-shadow:0 36px 88px rgba(58,42,18,.18);transform:rotate(3deg)}.book:before{content:"主题\\A 书页";white-space:pre;position:absolute;left:64px;top:78px;font-family:"STSong";font-size:82px;line-height:1.1;color:#1f6847}.quote{position:absolute;left:78px;top:585px;width:720px;font-size:50px;line-height:1.25;font-family:"STSong";font-weight:900}.quote b{color:#1f6847}.chip{position:absolute;left:82px;top:1340px;padding:22px 34px;border-radius:999px;background:#dceab0;color:#1f6847;font-size:34px;font-weight:950;transform:rotate(-3deg)}
.reading .kicker{content:"";}.reading .kicker::after{content:"读书推荐 · 教育观点 · 可收藏";}.reading .title::after{content:"一本书\\A改变一个判断";white-space:pre}.reading .quote::after{content:"真正好的推荐页，\\A不是堆信息，\\A而是让人想截图。";white-space:pre}.reading .frame{}""",
        '<div class="kicker"></div><div class="title"></div><div class="quote"></div><div class="book"></div><div class="chip">少一点控制，多一点主权</div>',
    ),
    (
        "Editorial Poster",
        "editorial",
        """
.editorial{background:#fffaf0}.editorial:before{content:"";position:absolute;left:0;top:0;bottom:0;width:210px;background:#dceab0}.editorial:after{content:"OPINION";position:absolute;right:-84px;top:520px;transform:rotate(90deg);font-size:128px;font-weight:950;color:rgba(31,104,71,.08)}.editorial .kicker:after{content:"观点视频 · 反常识 · 强标题"}.editorial .title{left:92px;top:350px;font-size:104px;line-height:1.0;max-width:790px}.editorial .title:after{content:"别把负责\\A误认成控制";white-space:pre}.slash{position:absolute;left:92px;top:775px;width:780px;height:12px;background:#9b6126;transform:rotate(-2deg)}.bigquote{position:absolute;left:92px;right:92px;top:860px;font-size:54px;line-height:1.24;font-weight:900}.bigquote:after{content:"一个观点能不能留下，\\A取决于它有没有被设计成\\A一张完整的海报。";white-space:pre}
""",
        '<div class="kicker"></div><div class="title"></div><div class="slash"></div><div class="bigquote"></div>',
    ),
    (
        "Avocado Product Lab",
        "product",
        """
.product{background:linear-gradient(180deg,#f8fbf1,#edf4df)}.product .kicker:after{content:"产品测评 · URL · 功能拆解"}.product .title{font-size:82px}.product .title:after{content:"一个工具\\A值不值得打开";white-space:pre}.device{position:absolute;left:80px;right:80px;top:620px;height:710px;border-radius:34px;background:#fff;border:2px solid rgba(31,104,71,.24);box-shadow:0 28px 70px rgba(45,61,38,.16);padding:46px}.bar{height:56px;border-radius:999px;background:#edf3df;color:#1f6847;font-size:28px;font-weight:900;display:flex;align-items:center;padding-left:28px}.tiles{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:46px}.tile{min-height:170px;border-radius:22px;background:#fffaf0;border:2px solid rgba(31,104,71,.18);padding:30px;font-size:34px;font-weight:950;color:#111910}.tile span{display:block;margin-top:14px;font-size:28px;color:#394b35}.url{position:absolute;left:118px;right:118px;bottom:470px;background:#1f6847;color:#fff;border-radius:18px;padding:28px 34px;font-size:31px;font-weight:900;text-align:center}
""",
        '<div class="kicker"></div><div class="title"></div><section class="device"><div class="bar">https://example.com</div><div class="tiles"><div class="tile">功能<span>解决什么问题</span></div><div class="tile">证据<span>真实截图和数字</span></div><div class="tile">适合谁<span>明确使用场景</span></div><div class="tile">不适合谁<span>降低误点成本</span></div></div></section><div class="url">产品名 + URL 必须清楚可读</div>',
    ),
    (
        "Data Story",
        "data",
        """
.data{background:linear-gradient(180deg,#fffdf5,#f4ecd6)}.data .kicker:after{content:"数据故事 · 大数字 · 证据链"}.data .title{font-size:78px}.data .title:after{content:"先让数字\\A自己站出来";white-space:pre}.number{position:absolute;left:76px;right:76px;top:630px;font-size:230px;line-height:.9;color:#1f6847;font-weight:950;letter-spacing:-4px}.number:after{content:"720";}.unit{position:absolute;left:580px;top:710px;font-size:52px;font-weight:950;color:#9b6126}.unit:after{content:"个节点"}.evidence{position:absolute;left:82px;right:82px;top:950px;display:grid;grid-template-columns:1fr 1fr;gap:24px}.evidence div{min-height:170px;border-radius:22px;padding:32px;background:#fffdf5;border:2px solid rgba(31,104,71,.20);font-size:38px;font-weight:950}.evidence span{display:block;font-size:28px;color:#394b35;margin-top:14px}
""",
        '<div class="kicker"></div><div class="title"></div><div class="number"></div><div class="unit"></div><div class="evidence"><div>1003<span>事件索引</span></div><div>703<span>地点坐标</span></div><div>1812<span>关系连线</span></div><div>294卷<span>原始体量</span></div></div>',
    ),
    (
        "Storyboard Board",
        "storyboard",
        """
.storyboard{background:#fff8e8}.storyboard .kicker:after{content:"流程教程 · 分镜 · 逐步呈现"}.storyboard .title{font-size:78px}.storyboard .title:after{content:"把复杂流程\\A拆成四张便签";white-space:pre}.rail{position:absolute;left:102px;top:610px;bottom:470px;width:8px;background:#1f6847;border-radius:99px}.step{position:absolute;left:150px;right:90px;min-height:165px;border-radius:24px;background:#fffdf5;border:2px solid rgba(31,104,71,.22);box-shadow:0 18px 46px rgba(58,42,18,.10);padding:34px 38px;font-size:42px;font-weight:950}.step span{display:block;font-size:28px;color:#394b35;margin-top:12px}.s1{top:570px}.s2{top:790px}.s3{top:1010px}.s4{top:1230px}.dot{position:absolute;left:80px;width:52px;height:52px;border-radius:50%;background:#dceab0;border:8px solid #1f6847}.d1{top:620px}.d2{top:840px}.d3{top:1060px}.d4{top:1280px}
""",
        '<div class="kicker"></div><div class="title"></div><div class="rail"></div><div class="dot d1"></div><div class="dot d2"></div><div class="dot d3"></div><div class="dot d4"></div><div class="step s1">选题<span>先判断有没有传播理由</span></div><div class="step s2">口播<span>先把观点讲顺</span></div><div class="step s3">分镜<span>每屏只承载一个任务</span></div><div class="step s4">发布<span>按手机端重新验收</span></div>',
    ),
]


def render(output: Path) -> None:
    from PIL import Image, ImageDraw
    from playwright.sync_api import sync_playwright

    output.mkdir(parents=True, exist_ok=True)
    html_paths = []
    for idx, (name, cls, css, body) in enumerate(SAMPLES, 1):
        html_path = output / f"sample{idx:02d}_{cls}.html"
        html_path.write_text(shell(f"{idx}/{len(SAMPLES)}", css, cls).replace("</main>", body + "</main>"), encoding="utf-8")
        html_paths.append(html_path)
    pngs = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=3)
        for html_path in html_paths:
            out = html_path.with_suffix(".png")
            page.goto(html_path.resolve().as_uri(), wait_until="load")
            page.screenshot(path=str(out), full_page=False)
            pngs.append(out)
        browser.close()
    sheet = Image.new("RGB", (len(pngs) * 236 + 24, 450), "#fffaf0")
    draw = ImageDraw.Draw(sheet)
    for idx, png in enumerate(pngs):
        img = Image.open(png).resize((216, 384))
        x = 12 + idx * 236
        sheet.paste(img, (x, 16))
        draw.text((x, 410), png.stem, fill="#1f6847")
    sheet.save(output / "visual_direction_contact_sheet.png")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", default="output/visual_direction_exploration")
    args = parser.parse_args()
    render(Path(args.output_dir).resolve())
    print(Path(args.output_dir).resolve() / "visual_direction_contact_sheet.png")


if __name__ == "__main__":
    main()
