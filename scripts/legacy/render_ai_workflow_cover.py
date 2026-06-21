from pathlib import Path

from brand_assets import find_avatar_asset

PROJECT = Path(__file__).resolve().parents[1] / "projects" / "ai_video_agent_workflow_article"
AVATAR = find_avatar_asset(PROJECT)


HTML = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>
* {{ box-sizing: border-box; }}
html, body {{
  width: 1080px;
  height: 1920px;
  margin: 0;
  overflow: hidden;
  background: #f8f1df;
  color: #171915;
  font-family: "Microsoft YaHei UI", "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", sans-serif;
}}
.cover {{
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background:
    radial-gradient(circle at 82% 11%, rgba(223,233,191,.92), transparent 360px),
    radial-gradient(circle at 12% 78%, rgba(242,207,142,.34), transparent 470px),
    linear-gradient(180deg, #fffefa 0%, #fbf8ef 56%, #f7f0df 100%);
}}
.cover::before {{
  content: "";
  position: absolute;
  inset: 0;
  background:
    linear-gradient(rgba(47,118,84,.034) 1px, transparent 1px),
    linear-gradient(90deg, rgba(47,118,84,.030) 1px, transparent 1px);
  background-size: 54px 54px;
  opacity: .55;
}}
.brand {{
  position: absolute;
  left: 78px;
  top: 126px;
  display: flex;
  align-items: center;
  gap: 18px;
  z-index: 4;
}}
.avatar {{
  width: 76px;
  height: 76px;
  border-radius: 50%;
  overflow: hidden;
  border: 4px solid #fff;
  box-shadow: 0 14px 34px rgba(47,82,45,.16);
  background: #2f7654;
}}
.avatar img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.brand-name {{
  color: #2f7654;
  font-size: 34px;
  line-height: 1;
  font-weight: 950;
}}
.tag {{
  position: absolute;
  right: 78px;
  top: 142px;
  z-index: 4;
  padding: 12px 22px;
  border: 1px solid rgba(34,43,31,.16);
  border-radius: 999px;
  color: #2f7654;
  background: rgba(255,250,240,.72);
  font-size: 24px;
  line-height: 1;
  font-weight: 900;
}}
.eyebrow {{
  position: absolute;
  left: 84px;
  top: 338px;
  z-index: 4;
  color: #c28a3d;
  font-size: 32px;
  line-height: 1;
  font-weight: 950;
}}
.title {{
  position: absolute;
  left: 78px;
  right: 78px;
  top: 398px;
  z-index: 4;
  margin: 0;
  color: #151914;
  font-size: 112px;
  line-height: 1.04;
  letter-spacing: 0;
  font-weight: 950;
}}
.title .green {{ color: #2f7654; }}
.sub {{
  position: absolute;
  left: 84px;
  right: 120px;
  top: 760px;
  z-index: 4;
  display: grid;
  grid-template-columns: 16px 1fr;
  gap: 24px;
  align-items: start;
}}
.bar {{
  width: 16px;
  height: 178px;
  border-radius: 999px;
  background: #d6a655;
}}
.sub-text {{
  color: #424936;
  font-size: 48px;
  line-height: 1.25;
  font-weight: 850;
}}
.system-card {{
  position: absolute;
  left: 84px;
  right: 84px;
  top: 1048px;
  z-index: 3;
  min-height: 330px;
  border: 1px solid rgba(34,43,31,.16);
  border-radius: 44px;
  background: rgba(255,250,240,.94);
  box-shadow: 0 28px 86px rgba(69,82,42,.14);
  padding: 52px 54px;
}}
.system-title {{
  color: #171915;
  font-size: 58px;
  line-height: 1.08;
  font-weight: 950;
}}
.system-title span {{ color: #2f7654; }}
.steps {{
  margin-top: 34px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}}
.step {{
  height: 84px;
  border-radius: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  color: #fffefa;
  background: #2f7654;
  font-size: 30px;
  line-height: 1;
  font-weight: 950;
}}
.step:nth-child(2) {{ background: #5d9b75; }}
.step:nth-child(3) {{ background: #c28a3d; }}
.bottom {{
  position: absolute;
  left: 84px;
  right: 84px;
  bottom: 224px;
  z-index: 4;
  color: rgba(84,93,76,.86);
  font-size: 34px;
  line-height: 1.28;
  font-weight: 820;
}}
.mark {{
  position: absolute;
  right: 72px;
  bottom: 132px;
  z-index: 4;
  color: rgba(47,118,84,.9);
  font-size: 25px;
  font-weight: 900;
}}
</style>
</head>
<body>
<main class="cover">
  <div class="brand">
    <div class="avatar">{f'<img src="{AVATAR.as_uri()}" alt="">' if AVATAR else ''}</div>
    <div class="brand-name">娇姐姐玩AI</div>
  </div>
  <div class="tag">视频号实战</div>
  <div class="eyebrow">今天调试出来的 AI 视频工作流</div>
  <h1 class="title">AI视频<br><span class="green">不是剪辑</span><br>是系统</h1>
  <section class="sub">
    <div class="bar"></div>
    <div class="sub-text">我用 Codex 搭了一套<br>从文章到成片的<br>视频 Agent 工作流</div>
  </section>
  <section class="system-card">
    <div class="system-title">核心不是工具，<br>而是 <span>内容生产流程</span></div>
    <div class="steps">
      <div class="step">分镜</div>
      <div class="step">画面</div>
      <div class="step">动效</div>
    </div>
  </section>
  <div class="bottom">选题、口播、HTML 页面、配音、字幕、动效、质检，一条链路跑通。</div>
  <div class="mark">公众号：娇姐话AI圈</div>
</main>
</body>
</html>
"""


def main() -> None:
    from playwright.sync_api import sync_playwright

    cover_dir = PROJECT / "cover"
    delivery_dir = PROJECT / "delivery"
    cover_dir.mkdir(parents=True, exist_ok=True)
    delivery_dir.mkdir(parents=True, exist_ok=True)

    html_path = cover_dir / "ai_video_workflow_cover.html"
    png_path = cover_dir / "ai_video_workflow_cover.png"
    delivery_path = delivery_dir / "cover_ai_video_workflow.png"
    html_path.write_text(HTML, encoding="utf-8")

    with sync_playwright() as p:
      browser = p.chromium.launch()
      page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=2)
      page.goto(html_path.as_uri(), wait_until="networkidle")
      page.screenshot(path=str(png_path), full_page=False)
      browser.close()

    delivery_path.write_bytes(png_path.read_bytes())
    print(png_path)
    print(delivery_path)


if __name__ == "__main__":
    main()
