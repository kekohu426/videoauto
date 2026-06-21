#!/usr/bin/env python3
import argparse
import json
import shutil
import subprocess
from pathlib import Path

W, H = 1080, 1920
FPS = 24
DURATION = 3.0
FRAME_COUNT = int(FPS * DURATION)


BASE_CSS = r"""
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;background:#fff7e7}
body{font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",Arial,sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;color:#162014}
.frame{position:relative;width:1080px;height:1920px;overflow:hidden;background:
  radial-gradient(circle at 18% 10%,rgba(224,237,181,.72),transparent 320px),
  linear-gradient(180deg,#fffdf4 0%,#fff7e6 58%,#f0dfbd 100%)}
.grain{position:absolute;inset:0;opacity:.26;background-image:linear-gradient(rgba(34,96,63,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(34,96,63,.035) 1px,transparent 1px);background-size:72px 72px}
.brand{position:absolute;left:62px;top:58px;display:flex;align-items:center;gap:16px;color:#1f6847;font-weight:950;font-size:30px}
.avatar{width:62px;height:62px;border-radius:50%;background:#1f6847;color:#fff;display:grid;place-items:center;font-size:31px;box-shadow:0 16px 34px rgba(31,104,71,.20)}
.page{position:absolute;right:62px;top:66px;border:2px solid rgba(31,104,71,.22);border-radius:999px;background:rgba(255,253,245,.78);padding:10px 24px;font-size:28px;font-weight:850;color:#1f6847}
.kicker{position:absolute;left:70px;top:160px;font-size:32px;font-weight:900;color:#7b6337}
.title{position:absolute;left:70px;right:70px;top:250px;font-size:86px;line-height:1.04;font-weight:950;color:#1f6847;letter-spacing:0}
.subtitle{position:absolute;left:74px;right:74px;top:468px;font-size:38px;line-height:1.28;font-weight:850;color:#31442d}
.safe-band{position:absolute;left:0;right:0;bottom:0;height:390px;background:linear-gradient(180deg,transparent,rgba(255,247,230,.96))}
.caption-guide{position:absolute;left:170px;right:170px;bottom:118px;text-align:center;background:rgba(49,68,45,.82);color:#fff;font-size:32px;line-height:1.16;padding:20px 28px;border-radius:0}
.rule{position:absolute;left:70px;right:70px;height:2px;background:rgba(31,104,71,.18)}
.note{position:absolute;color:#7b6337;font-size:26px;font-weight:900}
.hold-badge{position:absolute;right:76px;bottom:420px;background:#dceab0;color:#1f6847;border:2px solid rgba(31,104,71,.22);border-radius:999px;padding:16px 26px;font-size:28px;font-weight:950}
"""


CHECKLIST_HTML = r"""
<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>
__BASE_CSS__
.list{position:absolute;left:86px;right:86px;top:690px;display:grid;gap:26px}
.row{position:relative;min-height:154px;border-radius:30px;background:rgba(255,253,245,.96);border:2px solid rgba(31,104,71,.20);box-shadow:0 22px 52px rgba(73,52,20,.10);padding:34px 36px 30px 96px;opacity:var(--o,0);transform:translateY(var(--y,26px));filter:saturate(var(--sat,.9));}
.row:before{content:attr(data-index);position:absolute;left:30px;top:32px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:var(--dot,#e8eed0);color:#1f6847;font-size:25px;font-weight:950}
.row h2{margin:0;font-size:46px;line-height:1.05;color:#162014}
.row p{margin:14px 0 0;font-size:29px;line-height:1.22;color:#48553d;font-weight:800}
.active{border-color:rgba(31,104,71,.52);box-shadow:0 26px 58px rgba(31,104,71,.18)}
.active:after{content:"正在讲这里";position:absolute;right:28px;top:28px;background:#1f6847;color:#fff;border-radius:999px;padding:8px 16px;font-size:22px;font-weight:900}
.progress{position:absolute;left:88px;right:88px;top:1452px;height:10px;background:rgba(31,104,71,.10);border-radius:999px;overflow:hidden}
.bar{height:100%;width:var(--bar,0%);background:#1f6847;border-radius:999px}
</style></head><body><main class="frame"><div class="grain"></div><div class="brand"><div class="avatar">娇</div><div>娇姐姐玩AI</div></div><div class="page">样片 1/2</div><div class="kicker">动态 PPT 式清单 · 一次进场 · 稳定停留</div><div class="title">把复杂方法<br>拆成 4 个动作</div><div class="subtitle">每次只让用户看一个重点，讲完以后整页完整停住，方便截图。</div><section class="list">
<article class="row r1" data-index="1"><h2>先判断传播理由</h2><p>这条内容为什么值得别人转发？</p></article>
<article class="row r2" data-index="2"><h2>再写顺口播结构</h2><p>钩子、冲突、机制、例子、收尾。</p></article>
<article class="row r3" data-index="3"><h2>每屏只承载一个任务</h2><p>画面不是装饰，是帮观众理解。</p></article>
<article class="row r4" data-index="4"><h2>最后按手机端验收</h2><p>大字、高对比、字幕不能遮住内容。</p></article>
</section><div class="progress"><div class="bar"></div></div><div class="hold-badge">最终 40% 稳定停留</div><div class="safe-band"></div><div class="caption-guide">字幕示意区：不遮挡正文核心信息</div></main><script>
function clamp(x,a,b){return Math.max(a,Math.min(b,x))}
function smooth(x){x=clamp(x,0,1);return x*x*(3-2*x)}
function reveal(p,start,end){return smooth((p-start)/(end-start))}
function setProgress(p){
  const starts=[-0.14,0.20,0.40,0.60];
  const rows=[...document.querySelectorAll('.row')];
  rows.forEach((row,i)=>{
    const r=reveal(p,starts[i],starts[i]+0.16);
    row.style.setProperty('--o', String(0.18 + r*.82));
    row.style.setProperty('--y', `${(1-r)*30}px`);
    row.style.setProperty('--sat', String(.82+r*.18));
    row.style.setProperty('--dot', r>.92 ? '#dceab0' : '#eef0dc');
    row.classList.toggle('active', p>=starts[i] && p<starts[i]+0.20 && p<0.82);
  });
  document.querySelector('.bar').style.setProperty('--bar', `${Math.round(clamp(p,0,1)*100)}%`);
}
setProgress(Number(new URLSearchParams(location.search).get('p')||0));
window.setProgress=setProgress;
</script></body></html>
"""


DATA_HTML = r"""
<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>
__BASE_CSS__
.number{position:absolute;left:74px;top:612px;font-size:220px;line-height:.86;font-weight:950;color:#1f6847;letter-spacing:-3px;transform:translateY(var(--ny,0));opacity:var(--no,1)}
.unit{position:absolute;left:528px;top:690px;font-size:50px;line-height:1.05;font-weight:950;color:#9b6126;opacity:var(--uo,1)}
.cards{position:absolute;left:74px;right:74px;top:900px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.card{min-height:186px;border-radius:28px;background:rgba(255,253,245,.96);border:2px solid rgba(31,104,71,.20);box-shadow:0 20px 48px rgba(73,52,20,.10);padding:30px 30px;opacity:var(--o,0);transform:translateY(var(--y,28px))}
.card b{display:block;font-size:48px;line-height:1;color:#1f6847}
.card span{display:block;margin-top:16px;font-size:30px;line-height:1.2;font-weight:850;color:#3c4d35}
.mapline{position:absolute;left:116px;right:116px;top:1300px;height:112px;border-radius:999px;border:3px solid rgba(31,104,71,.24);opacity:var(--lo,0);transform:scaleX(var(--ls,.88));transform-origin:left center}
.mapline:before,.mapline:after{content:"";position:absolute;top:50%;width:28px;height:28px;border-radius:50%;background:#1f6847;transform:translateY(-50%)}
.mapline:before{left:42px}.mapline:after{right:42px;background:#9b6126}
.conclusion{position:absolute;left:92px;right:92px;top:1458px;font-size:48px;line-height:1.18;font-weight:950;color:#162014;opacity:var(--co,0);transform:translateY(var(--cy,20px))}
.conclusion em{font-style:normal;color:#1f6847}
</style></head><body><main class="frame"><div class="grain"></div><div class="brand"><div class="avatar">娇</div><div>娇姐姐玩AI</div></div><div class="page">样片 2/2</div><div class="kicker">Data Story · 大数字先站出来</div><div class="title">294 卷史书<br>被 AI 拆成一张网</div><div class="subtitle">不是读不进去，是信息密度本来就不适合从第一页硬啃。</div><div class="number">720</div><div class="unit">个人物节点</div><section class="cards">
<article class="card c1"><b>1003</b><span>事件排进时间轴</span></article>
<article class="card c2"><b>703</b><span>地点映射到现代地图</span></article>
<article class="card c3"><b>1812</b><span>关系线连成人物图谱</span></article>
<article class="card c4"><b>Union-Find</b><span>合并赵籍、赵侯、赵烈侯</span></article>
</section><div class="mapline"></div><div class="conclusion">读《资治通鉴》，从<em>翻一本书</em>，变成<em>探索一个历史数据库</em>。</div><div class="safe-band"></div><div class="caption-guide">字幕示意区：内容整体避开底部</div></main><script>
function clamp(x,a,b){return Math.max(a,Math.min(b,x))}
function smooth(x){x=clamp(x,0,1);return x*x*(3-2*x)}
function reveal(p,start,end){return smooth((p-start)/(end-start))}
function setProgress(p){
  const n=reveal(p,0.00,0.14);
  document.querySelector('.number').style.setProperty('--ny', `${(1-n)*22}px`);
  document.querySelector('.number').style.setProperty('--no', String(.35+n*.65));
  document.querySelector('.unit').style.setProperty('--uo', String(.25+n*.75));
  const starts=[0.20,0.32,0.44,0.56];
  document.querySelectorAll('.card').forEach((card,i)=>{
    const r=reveal(p,starts[i],starts[i]+0.14);
    card.style.setProperty('--o', String(0.12+r*.88));
    card.style.setProperty('--y', `${(1-r)*30}px`);
  });
  const l=reveal(p,0.64,0.78);
  document.querySelector('.mapline').style.setProperty('--lo', String(l));
  document.querySelector('.mapline').style.setProperty('--ls', String(.88+l*.12));
  const c=reveal(p,0.76,0.90);
  document.querySelector('.conclusion').style.setProperty('--co', String(c));
  document.querySelector('.conclusion').style.setProperty('--cy', `${(1-c)*20}px`);
}
setProgress(Number(new URLSearchParams(location.search).get('p')||0));
window.setProgress=setProgress;
</script></body></html>
"""


def write_html(out_dir: Path, stem: str, html: str) -> Path:
    path = out_dir / f"{stem}.html"
    path.write_text(html.replace("__BASE_CSS__", BASE_CSS), encoding="utf-8")
    return path


def render_sample(html_path: Path, out_dir: Path, stem: str) -> dict:
    from playwright.sync_api import sync_playwright

    frame_dir = out_dir / f"{stem}_frames"
    if frame_dir.exists():
        shutil.rmtree(frame_dir)
    frame_dir.mkdir(parents=True)

    first_png = out_dir / f"{stem}_first.png"
    hold_png = out_dir / f"{stem}_hold.png"
    mp4 = out_dir / f"{stem}_motion_3s.mp4"

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        page.goto(html_path.resolve().as_uri() + "?p=0", wait_until="load")
        page.screenshot(path=str(first_png), full_page=False)
        page.evaluate("window.setProgress(1)")
        page.screenshot(path=str(hold_png), full_page=False)
        for i in range(FRAME_COUNT):
            progress = i / (FRAME_COUNT - 1)
            page.evaluate("(progress) => window.setProgress(progress)", progress)
            page.screenshot(path=str(frame_dir / f"frame_{i:04d}.png"), full_page=False)
        browser.close()

    cmd = [
        "ffmpeg",
        "-y",
        "-framerate",
        str(FPS),
        "-i",
        str(frame_dir / "frame_%04d.png"),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "16",
        "-preset",
        "slow",
        "-movflags",
        "+faststart",
        str(mp4),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return {
        "html": str(html_path),
        "first_frame": str(first_png),
        "hold_frame": str(hold_png),
        "motion_clip": str(mp4),
        "frame_count": FRAME_COUNT,
        "fps": FPS,
        "duration_seconds": DURATION,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir")
    args = parser.parse_args()
    out_dir = Path(args.output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    checklist_html = write_html(out_dir, "checklist_reveal", CHECKLIST_HTML)
    data_html = write_html(out_dir, "data_story_reveal", DATA_HTML)
    outputs = {
        "checklist": render_sample(checklist_html, out_dir, "checklist_reveal"),
        "data_story": render_sample(data_html, out_dir, "data_story_reveal"),
        "note": "Exploration samples only. Do not merge into production workflow until user confirms.",
    }
    (out_dir / "review_samples_manifest.json").write_text(json.dumps(outputs, ensure_ascii=False, indent=2), encoding="utf-8")
    print(out_dir)
    print(outputs["checklist"]["motion_clip"])
    print(outputs["data_story"]["motion_clip"])


if __name__ == "__main__":
    main()
