#!/usr/bin/env python3
import argparse
import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

W, H = 1080, 1920
FPS = 12
DURATION = 3.0
FRAME_COUNT = int(FPS * DURATION)


def css() -> str:
    return """
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;background:#fff8e8}
body{font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.frame{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--bg);color:#1f2c1f}
.brand{position:absolute;left:68px;top:66px;display:flex;align-items:center;gap:16px;z-index:20}
.avatar{width:62px;height:62px;border-radius:50%;background:#1f6847;color:#fff;display:grid;place-items:center;font-size:24px;font-weight:950;box-shadow:0 14px 32px rgba(31,104,71,.22)}
.brand-text{font-size:30px;font-weight:950;color:#1f6847;line-height:1}
.brand-sub{margin-top:7px;font-size:18px;font-weight:850;color:#6b7a4c}
.page{position:absolute;right:68px;top:72px;border:2px solid rgba(31,104,71,.24);border-radius:999px;padding:10px 22px;font-size:24px;font-weight:950;color:#1f6847;background:rgba(255,253,245,.78)}
.kicker{position:absolute;left:76px;right:76px;top:176px;font-size:32px;line-height:1.2;color:#73552a;font-weight:950}
.title{position:absolute;left:76px;right:76px;top:286px;font-size:84px;line-height:1.05;font-weight:950;color:#1f6847;letter-spacing:0}
.subtitle{position:absolute;left:92px;right:92px;top:516px;font-size:38px;line-height:1.24;font-weight:900;color:#43533c}
.safe{position:absolute;left:0;right:0;bottom:0;height:430px;background:linear-gradient(180deg,transparent,rgba(255,248,232,.94));pointer-events:none}
.caption-safe{position:absolute;left:120px;right:120px;bottom:158px;padding:20px 28px;background:rgba(31,104,71,.84);color:#fff;text-align:center;font-size:31px;line-height:1.18;font-weight:500}
.grain{position:absolute;inset:0;opacity:.16;background-image:radial-gradient(rgba(31,104,71,.13) 1px,transparent 1px);background-size:18px 18px;pointer-events:none}
.step{opacity:var(--o,1);transform:translateY(var(--y,0)) scale(var(--s,1));filter:blur(var(--b,0));transition:none}
.note{background:#fffdf4;border:2px solid rgba(31,104,71,.2);box-shadow:0 24px 70px rgba(59,49,21,.14)}
.accent{color:#b2cf43}

.reading{--bg:linear-gradient(180deg,#fffdf5,#fff6df 58%,#efe1be)}
.reading .book{position:absolute;right:74px;top:760px;width:410px;height:610px;border-radius:22px 44px 44px 22px;background:linear-gradient(145deg,#fffdf7,#f3e5c2 72%,#d9ca9e);border:2px solid rgba(31,104,71,.22);box-shadow:0 36px 88px rgba(57,43,18,.2);transform:rotate(3deg)}
.reading .book:before{content:"阅读\\A笔记";white-space:pre;position:absolute;left:62px;top:78px;font-family:"STSong","SimSun",serif;font-size:86px;line-height:1.08;color:#1f6847;font-weight:900}
.reading .quote{position:absolute;left:80px;top:700px;width:580px;font-family:"STSong","SimSun",serif;font-size:57px;line-height:1.22;font-weight:900;color:#1f2c1f}
.reading .mark{position:absolute;left:84px;top:1192px;padding:22px 34px;border-radius:999px;background:#dfeeb3;color:#1f6847;font-size:34px;font-weight:950;transform:rotate(-3deg)}
.reading .margin{position:absolute;left:620px;top:610px;width:340px;padding:30px;border-radius:28px;background:#fffdf4;border:2px solid rgba(31,104,71,.2);font-size:33px;line-height:1.22;font-weight:900;color:#1f2c1f;box-shadow:0 24px 70px rgba(59,49,21,.14)}

.evidence{--bg:linear-gradient(180deg,#fffdf5,#f4ecd6)}
.evidence .number{position:absolute;left:74px;top:612px;font-size:210px;line-height:.9;font-weight:950;color:#1f6847;letter-spacing:-3px}
.evidence .unit{position:absolute;left:528px;top:702px;font-size:50px;font-weight:950;color:#9b6126}
.evidence .cards{position:absolute;left:76px;right:76px;top:928px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.evidence .card{min-height:176px;border-radius:26px;padding:30px 32px;background:#fffdf4;border:2px solid rgba(31,104,71,.2);box-shadow:0 18px 52px rgba(59,49,21,.12);font-size:40px;font-weight:950;color:#1f6847}
.evidence .card span{display:block;margin-top:12px;font-size:28px;line-height:1.18;color:#43533c}
.evidence .conclusion{position:absolute;left:86px;right:86px;top:1372px;border-radius:28px;padding:34px 40px;background:#1f6847;color:#fff;font-size:44px;line-height:1.16;font-weight:950;box-shadow:0 28px 70px rgba(31,104,71,.24)}

.split{--bg:linear-gradient(180deg,#fffaf0,#eef4dd)}
.split .board{position:absolute;left:70px;right:70px;top:650px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.split .col{min-height:610px;border-radius:34px;padding:38px 34px;background:#fffdf4;border:2px solid rgba(31,104,71,.18);box-shadow:0 28px 72px rgba(59,49,21,.13)}
.split .bad{background:#fff7ed;border-color:rgba(155,97,38,.24)}
.split .good{background:#f7fbec;border-color:rgba(31,104,71,.24)}
.split .label{font-size:34px;font-weight:950;margin-bottom:34px;color:#9b6126}
.split .good .label{color:#1f6847}
.split .point{font-size:38px;line-height:1.16;font-weight:950;margin:0 0 28px;color:#1f2c1f}
.split .arrow{position:absolute;left:487px;top:920px;width:108px;height:108px;border-radius:50%;background:#dfeeb3;color:#1f6847;display:grid;place-items:center;font-size:54px;font-weight:950;box-shadow:0 20px 54px rgba(31,104,71,.16)}
"""


def html(name: str, page: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{css()}</style>
</head>
<body>
<main class="frame {name}">
  <div class="grain"></div>
  <div class="brand"><div class="avatar">娇</div><div><div class="brand-text">娇姐姐玩AI</div><div class="brand-sub">出品 · AI圈 · 有趣有料有用</div></div></div>
  <div class="page">{page}</div>
  {body}
  <div class="safe"></div>
  <div class="caption-safe">字幕安全区：这里只放字幕，不压核心内容</div>
</main>
<script>
function smooth(t){{return t*t*(3-2*t)}}
function reveal(progress,start,end){{return Math.max(0,Math.min(1,(progress-start)/(end-start)))}}
function applyStep(el,p){{const v=smooth(p);el.style.setProperty('--o',v.toFixed(3));el.style.setProperty('--y',((1-v)*32).toFixed(1)+'px');el.style.setProperty('--s',(0.98+v*0.02).toFixed(3));el.style.setProperty('--b',((1-v)*4).toFixed(1)+'px')}}
window.prepareStaticFrame=function(){{window.setProgress(1)}}
window.prepareMotionTimeline=function(){{window.setProgress(0)}}
window.setProgress=function(progress){{
  document.querySelectorAll('[data-step]').forEach(el=>{{
    const i=Number(el.dataset.step||0);
    const start=0.08+i*0.14;
    applyStep(el,reveal(progress,start,start+0.20));
  }});
}}
</script>
</body>
</html>"""


SAMPLES = [
    {
        "slug": "reading_margin_notes",
        "class": "reading",
        "page": "A / 阅读型",
        "body": """
<div class="kicker">阅读推荐 · 教育观点 · 收藏感</div>
<div class="title">一本书，<br>先给一个理由</div>
<div class="subtitle" data-step="0">适合书籍、课程、教育理念类内容：先让用户知道为什么值得读。</div>
<div class="quote" data-step="1">真正高级的推荐页，<br>不是堆信息，<br>而是让人想截图。</div>
<div class="margin" data-step="2">设计点：<br>大标题 + 一句金句 + 手写批注感。</div>
<div class="book" data-step="3"></div>
<div class="mark" data-step="4">适合：《主权儿童》这类深度选题</div>
""",
        "recommendation": "适合书籍推荐、教育理念、知识长文。建议进入候选模板，不直接覆盖主流程。",
    },
    {
        "slug": "data_evidence_stack",
        "class": "evidence",
        "page": "B / 数据型",
        "body": """
<div class="kicker">数据故事 · 大数字 · 证据链</div>
<div class="title">先让数字<br>自己站出来</div>
<div class="subtitle" data-step="0">适合开源项目、工具测评、趋势分析：一眼看清“为什么重要”。</div>
<div class="number" data-step="1">720</div>
<div class="unit" data-step="1">个人物节点</div>
<div class="cards">
  <div class="card" data-step="2">1003<span>事件索引，时间轴可拖动</span></div>
  <div class="card" data-step="3">703<span>地点坐标，映射到现代地图</span></div>
  <div class="card" data-step="4">1812<span>关系连线，看见历史结构</span></div>
  <div class="card" data-step="5">294卷<span>原书体量巨大，不适合硬啃</span></div>
</div>
<div class="conclusion" data-step="6">结论：不是读不进去，是信息密度需要被重新组织。</div>
""",
        "recommendation": "最适合合入 Data Story 主流程。手机端清晰，截图价值强，动效有意义。",
    },
    {
        "slug": "before_after_bench",
        "class": "split",
        "page": "C / 对比型",
        "body": """
<div class="kicker">误区纠正 · Before / After · 方法论</div>
<div class="title">同一个主题，<br>换一种讲法</div>
<div class="subtitle" data-step="0">适合教程、观点、工作流优化：把“错在哪里”和“怎么做”并排讲清楚。</div>
<div class="board">
  <section class="col bad" data-step="1">
    <div class="label">旧做法</div>
    <p class="point">上来就生成画面</p>
    <p class="point">文字小、信息散</p>
    <p class="point">用户看完记不住</p>
  </section>
  <section class="col good" data-step="2">
    <div class="label">新做法</div>
    <p class="point">先定观点和分镜</p>
    <p class="point">一屏只讲一个任务</p>
    <p class="point">最后给截图级 hold 帧</p>
  </section>
</div>
<div class="arrow" data-step="3">→</div>
""",
        "recommendation": "适合合入 Split/Comparison 主流程，但要继续做更多版式变体，避免每天都像同一页。",
    },
]


def render_pack(output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg not found")

    rendered = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        for sample in SAMPLES:
            slug = sample["slug"]
            html_path = output_dir / f"{slug}.html"
            first_png = output_dir / f"{slug}_first.png"
            hold_png = output_dir / f"{slug}_hold.png"
            frame_dir = output_dir / f"{slug}_frames"
            motion_mp4 = output_dir / f"{slug}_motion_3s.mp4"
            frame_dir.mkdir(exist_ok=True)
            html_path.write_text(html(sample["class"], sample["page"], sample["body"]), encoding="utf-8")

            page.goto(html_path.resolve().as_uri(), wait_until="load")
            page.evaluate("prepareMotionTimeline()")
            page.screenshot(path=str(first_png), full_page=False)
            page.evaluate("prepareStaticFrame()")
            page.screenshot(path=str(hold_png), full_page=False)

            for i in range(FRAME_COUNT):
                progress = i / max(1, FRAME_COUNT - 1)
                page.evaluate(f"setProgress({progress})")
                page.screenshot(path=str(frame_dir / f"frame_{i:04d}.png"), full_page=False)
            cmd = [
                ffmpeg,
                "-y",
                "-framerate",
                str(FPS),
                "-i",
                str(frame_dir / "frame_%04d.png"),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-vf",
                "scale=1080:1920:flags=lanczos",
                str(motion_mp4),
            ]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            rendered.append(
                {
                    "slug": slug,
                    "first_frame": str(first_png),
                    "hold_frame": str(hold_png),
                    "motion_clip": str(motion_mp4),
                    "recommendation": sample["recommendation"],
                }
            )
        browser.close()

    sheet = Image.new("RGB", (1050, 1780), "#fff8e8")
    draw = ImageDraw.Draw(sheet)
    y = 26
    for item in rendered:
        img = Image.open(item["hold_frame"]).resize((300, 533))
        sheet.paste(img, (26, y))
        draw.text((354, y + 10), item["slug"], fill="#1f6847")
        draw.text((354, y + 52), item["recommendation"][:46], fill="#1f2c1f")
        y += 574
    contact_sheet = output_dir / "review_contact_sheet.png"
    sheet.save(contact_sheet)

    summary = {
        "output_dir": str(output_dir),
        "contact_sheet": str(contact_sheet),
        "samples": rendered,
        "promotion_recommendation": "Prioritize Data Evidence Stack, then Before/After Bench. Keep Reading Margin Notes as a themed candidate for book and education videos.",
    }
    (output_dir / "review_pack_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    (output_dir / "user_review_summary.md").write_text(
        "# User Review Pack\n\n"
        "本轮给你审核 3 个候选方向：\n\n"
        "1. Reading Margin Notes：书籍/教育/知识长文。\n"
        "2. Data Evidence Stack：开源项目/数据故事/工具价值。\n"
        "3. Before After Bench：教程纠错/方法论/工作流优化。\n\n"
        "每个候选都包含首帧、最终 hold 帧和 3 秒 motion clip。建议优先考虑把 Data Evidence Stack 合入 Data Story 模板族。\n",
        encoding="utf-8",
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir")
    args = parser.parse_args()
    summary = render_pack(Path(args.output_dir).resolve())
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
