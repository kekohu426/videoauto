#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path


HTML_DIR_NAME = "html_frames"


def esc(value: str) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def slug(value: str) -> str:
    text = []
    for ch in value.lower():
        if ch.isascii() and ch.isalnum():
            text.append(ch)
        elif ch in " _-":
            text.append("-")
        elif "\u4e00" <= ch <= "\u9fff":
            text.append(ch)
    out = "".join(text).strip("-")
    while "--" in out:
        out = out.replace("--", "-")
    return out[:40] or "frame"


def base_css() -> str:
    return """
@font-face {
  font-family: "FrameHei";
  src: local("Microsoft YaHei UI"), local("Microsoft YaHei"), local("SimHei");
}
:root {
  --paper: #fbfaf7;
  --ink: #202020;
  --muted: #72767d;
  --orange: #eb7a22;
  --blue: #2f7fbd;
  --red: #d65549;
  --line: #232323;
  --soft-blue: #eaf6ff;
  --soft-orange: #fff0dc;
  --soft-red: #ffebe7;
}
* { box-sizing: border-box; }
html, body {
  width: 1080px;
  height: 1920px;
  margin: 0;
  overflow: hidden;
  background: var(--paper);
  font-family: "FrameHei", "Microsoft YaHei", sans-serif;
  color: var(--ink);
}
.frame {
  position: relative;
  width: 1080px;
  height: 1920px;
  background:
    radial-gradient(circle at 86% 18%, rgba(47,127,189,.08), transparent 260px),
    linear-gradient(180deg, #fff 0 210px, var(--paper) 210px 1650px, #fff 1650px);
}
.safe-top, .safe-bottom {
  position: absolute;
  left: 0;
  width: 100%;
  pointer-events: none;
}
.safe-top { top: 0; height: 210px; }
.safe-bottom { bottom: 0; height: 270px; }
.chapter {
  position: absolute;
  left: 64px;
  top: 56px;
  color: var(--blue);
  font-weight: 800;
  font-size: 34px;
}
.title {
  position: absolute;
  left: 64px;
  top: 108px;
  width: 920px;
  font-size: 48px;
  line-height: 1.14;
  font-weight: 900;
  letter-spacing: 0;
}
.big-idea {
  position: absolute;
  left: 92px;
  top: 270px;
  width: 896px;
  text-align: center;
  font-size: 62px;
  line-height: 1.12;
  font-weight: 950;
  letter-spacing: 0;
}
.stage {
  position: absolute;
  left: 72px;
  right: 72px;
  top: 435px;
  height: 840px;
}
.label-row {
  position: absolute;
  left: 80px;
  right: 80px;
  top: 1305px;
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
}
.label {
  border: 3px solid var(--orange);
  background: var(--soft-orange);
  border-radius: 22px;
  padding: 13px 22px;
  font-size: 30px;
  font-weight: 850;
  line-height: 1;
}
.callout {
  position: absolute;
  left: 104px;
  right: 104px;
  top: 1415px;
  min-height: 175px;
  border: 5px solid var(--blue);
  border-radius: 28px;
  background: var(--soft-blue);
  padding: 30px 38px;
}
.callout .k {
  color: var(--blue);
  font-size: 30px;
  font-weight: 900;
  margin-bottom: 14px;
}
.callout .v {
  font-size: 36px;
  font-weight: 850;
  line-height: 1.26;
}
.footer-k {
  position: absolute;
  left: 64px;
  top: 1688px;
  color: var(--orange);
  font-size: 30px;
  font-weight: 900;
}
.footer-v {
  position: absolute;
  left: 64px;
  top: 1738px;
  width: 720px;
  color: var(--muted);
  font-size: 31px;
  line-height: 1.35;
}
.brand {
  position: absolute;
  left: 64px;
  bottom: 64px;
  color: #6b6f75;
  font-size: 29px;
  font-weight: 850;
}
.host {
  position: absolute;
  right: 98px;
  bottom: 92px;
  width: 108px;
  height: 108px;
}
.host .head {
  position: absolute;
  inset: 12px;
  border: 4px solid var(--line);
  border-radius: 50%;
  background: #fff7eb;
}
.host .hair {
  position: absolute;
  left: 18px; right: 18px; top: 8px; height: 42px;
  border-top: 5px solid var(--line);
  border-radius: 70% 70% 0 0;
}
.host .eye { position: absolute; top: 52px; width: 8px; height: 8px; background: var(--line); border-radius: 50%; }
.host .eye.l { left: 42px; }
.host .eye.r { right: 42px; }
.host .mouth {
  position: absolute;
  left: 42px; top: 68px;
  width: 28px; height: 12px;
  border-bottom: 3px solid var(--orange);
  border-radius: 0 0 20px 20px;
}
.card {
  border: 5px solid var(--line);
  border-radius: 34px;
  background: #fff;
}
.soft-blue { background: var(--soft-blue); border-color: var(--blue); }
.soft-orange { background: var(--soft-orange); border-color: var(--orange); }
.soft-red { background: var(--soft-red); border-color: var(--red); }
.arrow-right {
  position: absolute;
  height: 10px;
  background: var(--orange);
}
.arrow-right::after {
  content: "";
  position: absolute;
  right: -2px;
  top: -18px;
  border-left: 36px solid var(--orange);
  border-top: 23px solid transparent;
  border-bottom: 23px solid transparent;
}
.arrow-down {
  position: absolute;
  width: 10px;
  background: var(--orange);
}
.arrow-down::after {
  content: "";
  position: absolute;
  left: -18px;
  bottom: -2px;
  border-top: 36px solid var(--orange);
  border-left: 23px solid transparent;
  border-right: 23px solid transparent;
}
.scribble {
  position: absolute;
  border: 4px solid var(--line);
  border-radius: 999px 720px 860px 740px / 760px 980px 700px 860px;
}
.note {
  position: absolute;
  color: var(--blue);
  font-size: 28px;
  font-weight: 850;
}
"""


def host_html() -> str:
    return '<div class="host"><div class="hair"></div><div class="head"></div><div class="eye l"></div><div class="eye r"></div><div class="mouth"></div></div>'


def shell(scene: dict, body: str) -> str:
    labels = scene.get("must_show_text", [])[:5]
    label_html = "".join(f'<div class="label">{esc(label)}</div>' for label in labels)
    chapter = scene.get("chapter") or f"Scene {int(scene.get('scene_id', 0)):02d}"
    title = scene.get("scene_title") or scene.get("title") or ""
    screen_text = scene.get("screen_text") or scene.get("core_idea") or scene.get("visual_goal") or title
    callout = scene.get("callout") or scene.get("visual_task") or ""
    screenshot_reason = scene.get("screenshot_reason") or ""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{base_css()}{pattern_css()}</style>
</head>
<body>
<main class="frame">
  <div class="chapter">{esc(chapter)}</div>
  <div class="title">{esc(title)}</div>
  <div class="big-idea">{esc(screen_text)}</div>
  <section class="stage">{body}</section>
  <div class="label-row">{label_html}</div>
  <div class="callout"><div class="k">关键理解</div><div class="v">{esc(callout)}</div></div>
  <div class="footer-k">截图价值</div>
  <div class="footer-v">{esc(screenshot_reason)}</div>
  <div class="brand">媛媛姐玩AI</div>
  {host_html()}
</main>
</body>
</html>"""


def pattern_css() -> str:
    return """
.chat-agent .left, .chat-agent .right {
  position: absolute;
  top: 40px;
  width: 390px;
  height: 680px;
  padding: 48px 38px;
}
.chat-agent .left { left: 35px; }
.chat-agent .right { right: 35px; }
.panel-title {
  text-align: center;
  font-size: 42px;
  font-weight: 950;
  margin-bottom: 52px;
}
.bubble, .node {
  height: 74px;
  border: 4px solid var(--line);
  border-radius: 26px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 30px;
  font-weight: 850;
  margin: 0 auto 34px;
  background: #fff;
}
.bubble { border-color: var(--red); background: #fff1ee; color: #bb3e35; }
.node { width: 250px; }
.chat-agent .mid-arrow { left: 458px; top: 355px; width: 120px; }
.loop-card {
  position: absolute;
  width: 282px;
  height: 142px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 38px;
  font-weight: 950;
}
.loop-card.plan { left: 327px; top: 30px; }
.loop-card.execute { right: 40px; top: 520px; }
.loop-card.verify { left: 40px; top: 520px; }
.loop-line {
  position: absolute;
  width: 540px;
  height: 540px;
  left: 198px;
  top: 140px;
  border: 12px solid var(--orange);
  border-left-color: transparent;
  border-radius: 50%;
  transform: rotate(18deg);
}
.loop-line::after {
  content: "";
  position: absolute;
  right: 17px;
  top: 52px;
  border-left: 42px solid var(--orange);
  border-top: 28px solid transparent;
  border-bottom: 28px solid transparent;
  transform: rotate(42deg);
}
.workflow-stack {
  position: absolute;
  left: 110px;
  right: 110px;
  top: 5px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}
.milestone {
  min-height: 185px;
  padding: 28px 30px;
}
.milestone .num {
  color: var(--orange);
  font-size: 30px;
  font-weight: 950;
  margin-bottom: 10px;
}
.milestone .name {
  font-size: 36px;
  font-weight: 950;
  margin-bottom: 14px;
}
.milestone .sub {
  color: var(--muted);
  font-size: 26px;
  font-weight: 750;
  line-height: 1.25;
}
.workflow-path {
  position: absolute;
  left: 465px;
  top: 160px;
  height: 545px;
}
"""


def body_for(scene: dict) -> str:
    sid = int(scene["scene_id"])
    if sid == 1:
        return """
<div class="chat-agent">
  <div class="left card soft-red">
    <div class="panel-title">聊天框</div>
    <div class="bubble">问一句</div>
    <div class="bubble">答一句</div>
    <div class="bubble">再问一句</div>
  </div>
  <div class="arrow-right mid-arrow"></div>
  <div class="right card soft-blue">
    <div class="panel-title" style="color:var(--blue)">Agent 工作台</div>
    <div class="node">读项目</div>
    <div class="node">做计划</div>
    <div class="node">执行</div>
    <div class="node">验证</div>
  </div>
</div>
"""
    if sid == 13:
        return """
<div class="loop-line"></div>
<div class="loop-card plan card soft-blue">Plan</div>
<div class="loop-card execute card">Execute</div>
<div class="loop-card verify card soft-orange">Verify</div>
<div class="note" style="left:378px;top:732px;">验证结果回到计划</div>
"""
    if sid == 25:
        return """
<div class="workflow-stack">
  <div class="milestone card soft-orange"><div class="num">01</div><div class="name">启动任务</div><div class="sub">新建 thread / 重命名 / 明确目标</div></div>
  <div class="milestone card"><div class="num">02</div><div class="name">理解项目</div><div class="sub">先读项目 / 找入口 / 查风险</div></div>
  <div class="milestone card soft-blue"><div class="num">03</div><div class="name">计划执行</div><div class="sub">Plan / Execute / 最小修改</div></div>
  <div class="milestone card"><div class="num">04</div><div class="name">验证交付</div><div class="sub">跑测试 / 看 diff / 总结风险</div></div>
  <div class="milestone card"><div class="num">05</div><div class="name">探索分支</div><div class="sub">主线稳定 / 分支试方案</div></div>
  <div class="milestone card soft-orange"><div class="num">06</div><div class="name">沉淀收尾</div><div class="sub">Skill / Automation / 归档</div></div>
</div>
<div class="arrow-down workflow-path"></div>
"""
    labels = scene.get("must_show_text", [])[:4]
    cards = []
    for i, label in enumerate(labels):
        cls = ["soft-orange", "", "soft-blue", ""][i % 4]
        cards.append(f'<div class="milestone card {cls}"><div class="num">0{i+1}</div><div class="name">{esc(label)}</div><div class="sub">{esc(scene.get("callout", ""))}</div></div>')
    return f'<div class="workflow-stack">{"".join(cards)}</div>'


def write_html_files(storyboard: dict, scene_ids: set[int], output_dir: Path) -> list[Path]:
    html_dir = output_dir / HTML_DIR_NAME
    html_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for scene in storyboard.get("scenes", []):
        sid = int(scene["scene_id"])
        is_concept = scene.get("visual_type") == "concept" or not scene.get("screenshot_asset")
        if not is_concept or (scene_ids and sid not in scene_ids):
            continue
        html = shell(scene, body_for(scene))
        path = html_dir / f"scene{sid:02d}_{slug(scene.get('scene_title', 'frame'))}.html"
        path.write_text(html, encoding="utf-8")
        paths.append(path)
    return paths


def render_pngs(html_paths: list[Path], image_dir: Path):
    from playwright.sync_api import sync_playwright

    image_dir.mkdir(parents=True, exist_ok=True)
    outputs = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        for html_path in html_paths:
            m = re.search(r"scene(\d{2})_", html_path.name)
            sid = m.group(1) if m else "00"
            out = image_dir / f"html_scene{sid}.png"
            page.goto(html_path.resolve().as_uri(), wait_until="load")
            page.screenshot(path=str(out), full_page=False)
            outputs.append(out)
        browser.close()
    return outputs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("storyboard")
    parser.add_argument("output_dir")
    parser.add_argument("--scene", type=int, action="append", default=[])
    args = parser.parse_args()

    storyboard = json.loads(Path(args.storyboard).read_text(encoding="utf-8"))
    output_dir = Path(args.output_dir).resolve()
    scene_ids = set(args.scene)
    html_paths = write_html_files(storyboard, scene_ids, output_dir)
    pngs = render_pngs(html_paths, output_dir / "png")
    index = {
        "html": [str(p) for p in html_paths],
        "png": [str(p) for p in pngs],
    }
    (output_dir / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"html": len(html_paths), "png": len(pngs), "dir": str(output_dir)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
