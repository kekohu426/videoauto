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
html,body{margin:0;width:1080px;height:1920px;background:#fff8e8}
body{font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",Arial,sans-serif;color:#111910;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.frame{position:relative;width:1080px;height:1920px;overflow:hidden;background:
  radial-gradient(circle at 12% 10%,rgba(221,235,176,.72),transparent 340px),
  radial-gradient(circle at 88% 76%,rgba(241,211,151,.24),transparent 480px),
  linear-gradient(180deg,#fffdf5 0%,#fff8e8 58%,#f4e4c2 100%)}
.frame:before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(47,118,84,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(47,118,84,.028) 1px,transparent 1px);background-size:64px 64px;opacity:.54}
.brand{position:absolute;left:64px;top:58px;display:flex;align-items:center;gap:16px;color:#1f6847;font-size:30px;font-weight:950}
.avatar{width:62px;height:62px;border-radius:50%;background:#1f6847;color:#fff;display:grid;place-items:center;font-size:31px;box-shadow:0 16px 34px rgba(31,104,71,.18)}
.page{position:absolute;right:64px;top:66px;border:2px solid rgba(31,104,71,.22);border-radius:999px;background:rgba(255,253,245,.78);padding:10px 24px;font-size:28px;font-weight:900;color:#1f6847}
.kicker{position:absolute;left:74px;top:160px;font-size:32px;font-weight:900;color:#7b6337}
.title{position:absolute;left:74px;right:74px;top:245px;font-size:78px;line-height:1.08;font-weight:950;color:#1f6847}
.subtitle{position:absolute;left:78px;right:78px;top:430px;font-size:36px;line-height:1.24;font-weight:850;color:#31442d}
.stage{position:absolute;left:72px;right:72px;top:585px;height:835px}
.screenshot{position:absolute;inset:0;border-radius:34px;background:#fff;border:2px solid rgba(31,104,71,.18);box-shadow:0 30px 80px rgba(70,55,24,.14);overflow:hidden}
.screenshot img{width:100%;height:100%;object-fit:contain;background:#fff}
.safe-band{position:absolute;left:0;right:0;bottom:0;height:390px;background:linear-gradient(180deg,transparent,rgba(247,240,223,.98))}
.caption-guide{position:absolute;left:170px;right:170px;bottom:118px;text-align:center;background:rgba(49,68,45,.82);color:#fff;font-size:32px;line-height:1.16;padding:20px 28px;border-radius:0}
.spotlight-box{position:absolute;border:6px solid #2f7654;border-radius:24px;box-shadow:0 0 0 999px rgba(21,28,18,var(--dim,.18)),0 0 36px rgba(47,118,84,.28);opacity:var(--spot-o,0);transform:scale(var(--spot-s,.96))}
.callout{position:absolute;right:20px;bottom:24px;width:420px;border-radius:28px;background:rgba(255,253,245,.96);border:2px solid rgba(47,118,84,.22);box-shadow:0 24px 64px rgba(70,55,24,.16);padding:30px 32px;opacity:var(--call-o,0);transform:translateY(var(--call-y,26px))}
.callout b{display:block;color:#1f6847;font-size:38px;line-height:1.08;margin-bottom:14px}
.callout span{display:block;color:#31442d;font-size:28px;line-height:1.20;font-weight:850}
.magnifier{position:absolute;right:16px;top:92px;width:425px;height:318px;border-radius:34px;background:#fff;border:5px solid #2f7654;box-shadow:0 30px 80px rgba(70,55,24,.20);overflow:hidden;opacity:var(--mag-o,0);transform:translateY(var(--mag-y,26px)) scale(var(--mag-s,.98))}
.magnifier img{position:absolute;width:var(--source-w);height:var(--source-h);left:var(--crop-x);top:var(--crop-y)}
.tag{position:absolute;left:22px;top:22px;border-radius:999px;background:#dceab0;color:#1f6847;padding:12px 18px;font-size:25px;font-weight:950;opacity:var(--tag-o,0)}
.connector{position:absolute;height:5px;background:#2f7654;border-radius:999px;opacity:var(--line-o,0);transform-origin:left center}
.hold-note{position:absolute;right:78px;bottom:420px;border-radius:999px;background:#dceab0;color:#1f6847;border:2px solid rgba(47,118,84,.22);padding:16px 26px;font-size:27px;font-weight:950;opacity:var(--hold-o,0)}
"""

SPOTLIGHT_HTML = r"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>__CSS__</style></head><body><main class="frame"><div class="brand"><div class="avatar">娇</div><div>娇姐姐玩AI</div></div><div class="page">样片 1/2</div><div class="kicker">Inspection · 截图稳定 · 聚光讲解</div><div class="title">菜单不动<br>只让重点出现</div><div class="subtitle">适合 Codex 菜单、产品页面、开源项目网页讲解。</div><section class="stage"><div class="screenshot"><img src="__SHOT__"></div><div class="spotlight-box" style="left:570px;top:118px;width:310px;height:365px"></div><div class="callout"><b>当前只讲一个区域</b><span>高亮框、解释卡跟着口播出现，截图主体保持稳定。</span></div><div class="tag">三点菜单</div></section><div class="hold-note">最终完整停留</div><div class="safe-band"></div><div class="caption-guide">字幕示意区：不遮挡截图核心</div></main><script>__SCRIPT__</script></body></html>"""

MAGNIFIER_HTML = r"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>__CSS__</style></head><body><main class="frame"><div class="brand"><div class="avatar">娇</div><div>娇姐姐玩AI</div></div><div class="page">样片 2/2</div><div class="kicker">Magnifier · 小字区域 · 局部放大</div><div class="title">看不清的小字<br>用放大窗讲清楚</div><div class="subtitle">主截图稳定，局部放大窗只服务一个重点。</div><section class="stage"><div class="screenshot"><img src="__SHOT__"></div><div class="spotlight-box" style="left:36px;top:142px;width:430px;height:220px"></div><div class="magnifier" style="--source-w:936px;--source-h:835px;--crop-x:-38px;--crop-y:-142px"><img src="__SHOT__"></div><div class="connector" style="left:462px;top:245px;width:150px;transform:rotate(-18deg)"></div><div class="callout"><b>放大窗只放一个重点</b><span>不要多个放大窗堆叠，否则手机端会乱。</span></div></section><div class="hold-note">截图主体始终不动</div><div class="safe-band"></div><div class="caption-guide">字幕示意区：不遮挡截图核心</div></main><script>__SCRIPT__</script></body></html>"""

SCRIPT = r"""
function clamp(x,a,b){return Math.max(a,Math.min(b,x))}
function smooth(x){x=clamp(x,0,1);return x*x*(3-2*x)}
function reveal(p,start,end){return smooth((p-start)/(end-start))}
function setProgress(p){
  p=clamp(Number(p)||0,0,1);
  const spot=reveal(p,.12,.28);
  const call=reveal(p,.34,.50);
  const mag=reveal(p,.46,.64);
  const hold=reveal(p,.76,.90);
  document.documentElement.style.setProperty('--spot-o', String(spot));
  document.documentElement.style.setProperty('--spot-s', String(.96+spot*.04));
  document.documentElement.style.setProperty('--dim', String(.06+spot*.16));
  document.documentElement.style.setProperty('--call-o', String(call));
  document.documentElement.style.setProperty('--call-y', `${(1-call)*26}px`);
  document.documentElement.style.setProperty('--mag-o', String(mag));
  document.documentElement.style.setProperty('--mag-y', `${(1-mag)*28}px`);
  document.documentElement.style.setProperty('--mag-s', String(.98+mag*.02));
  document.documentElement.style.setProperty('--tag-o', String(spot));
  document.documentElement.style.setProperty('--line-o', String(mag));
  document.documentElement.style.setProperty('--hold-o', String(hold));
}
window.setProgress=setProgress;
setProgress(Number(new URLSearchParams(location.search).get('p')||0));
"""


def write_html(out_dir: Path, stem: str, html: str, screenshot: Path) -> Path:
    path = out_dir / f"{stem}.html"
    text = html.replace("__CSS__", BASE_CSS).replace("__SCRIPT__", SCRIPT).replace("__SHOT__", screenshot.resolve().as_uri())
    path.write_text(text, encoding="utf-8")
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
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(FPS), "-i", str(frame_dir / "frame_%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow",
        "-movflags", "+faststart", str(mp4)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return {
        "html": str(html_path),
        "first_frame": str(first_png),
        "hold_frame": str(hold_png),
        "motion_clip": str(mp4),
        "duration_seconds": DURATION,
        "fps": FPS,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir")
    parser.add_argument("--screenshots-dir", default="projects/codex_advanced_tutorial/raw/screenshots")
    args = parser.parse_args()
    out_dir = Path(args.output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    screenshots = Path(args.screenshots_dir).resolve()
    menu = screenshots / "thread_more_menu.png"
    side = screenshots / "side_chat.png"
    if not menu.exists() or not side.exists():
        raise FileNotFoundError(f"Missing screenshots: {menu}, {side}")
    outputs = {
        "stable_spotlight": render_sample(write_html(out_dir, "stable_screenshot_spotlight", SPOTLIGHT_HTML, menu), out_dir, "stable_screenshot_spotlight"),
        "magnifier_callout": render_sample(write_html(out_dir, "magnifier_callout", MAGNIFIER_HTML, side), out_dir, "magnifier_callout"),
        "note": "Inspection review samples only. Do not merge until user confirms.",
    }
    (out_dir / "inspection_review_samples_manifest.json").write_text(json.dumps(outputs, ensure_ascii=False, indent=2), encoding="utf-8")
    print(out_dir)
    print(outputs["stable_spotlight"]["motion_clip"])
    print(outputs["magnifier_callout"]["motion_clip"])


if __name__ == "__main__":
    main()
