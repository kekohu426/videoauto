#!/usr/bin/env python3
from pathlib import Path


W, H = 1080, 1920
PROJECT = Path("projects/zizhitongjian_ai_visualized").resolve()


def esc_path(path: Path) -> str:
    return path.resolve().as_uri()


def build_html() -> str:
    avatar = PROJECT / "brand" / "jiejie_avatar.jpg"
    avatar_img = f'<img src="{esc_path(avatar)}" alt="">' if avatar.exists() else ""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width={W},height={H},initial-scale=1">
<style>
* {{ box-sizing: border-box; }}
html, body {{
  width: {W}px;
  height: {H}px;
  margin: 0;
  overflow: hidden;
  background: #fbf8ef;
  color: #171915;
  font-family: "Microsoft YaHei UI", "Microsoft YaHei", "PingFang SC", sans-serif;
}}
.cover {{
  position: relative;
  width: {W}px;
  height: {H}px;
  overflow: hidden;
  background:
    radial-gradient(circle at 86% 16%, rgba(223,233,191,.82), transparent 400px),
    radial-gradient(circle at 8% 76%, rgba(240,212,155,.24), transparent 560px),
    linear-gradient(180deg, #ffffff 0%, #fbf8ef 60%, #f7f0df 100%);
}}
.cover::before {{
  content: "";
  position: absolute;
  inset: 0;
  background:
    linear-gradient(rgba(47,118,84,.034) 1px, transparent 1px),
    linear-gradient(90deg, rgba(47,118,84,.030) 1px, transparent 1px);
  background-size: 54px 54px;
  opacity: .46;
}}
.brand {{
  position: absolute;
  left: 78px;
  top: 188px;
  z-index: 3;
  display: flex;
  align-items: center;
  gap: 18px;
}}
.avatar {{
  width: 72px;
  height: 72px;
  border-radius: 50%;
  overflow: hidden;
  border: 3px solid #fff;
  box-shadow: 0 10px 28px rgba(47,82,45,.16);
  background: rgba(255,255,255,.75);
}}
.avatar img {{ width: 100%; height: 100%; object-fit: cover; }}
.brand-name {{
  color: #2f7654;
  font-size: 32px;
  line-height: 1;
  font-weight: 950;
}}
.tag {{
  position: absolute;
  right: 78px;
  top: 199px;
  z-index: 3;
  height: 50px;
  padding: 0 22px;
  border-radius: 999px;
  display: flex;
  align-items: center;
  color: #2f7654;
  background: rgba(255,249,237,.74);
  border: 1px solid rgba(34,43,31,.16);
  font-size: 20px;
  font-weight: 950;
}}
.title {{
  position: absolute;
  left: 82px;
  right: 82px;
  top: 338px;
  z-index: 2;
  margin: 0;
  color: #171915;
  font-size: 84px;
  line-height: 1.06;
  font-weight: 950;
  letter-spacing: 0;
}}
.title .green {{ color: #2f7654; }}
.title .lime {{ color: #b9dd62; }}
.subline {{
  position: absolute;
  left: 90px;
  right: 90px;
  top: 642px;
  z-index: 2;
  display: grid;
  grid-template-columns: 16px 1fr;
  gap: 24px;
  align-items: start;
}}
.subline .bar {{
  width: 16px;
  height: 154px;
  border-radius: 99px;
  background: linear-gradient(180deg, #2f7654, #b9dd62, #efcd8f);
}}
.subline .text {{
  color: rgba(23,25,21,.84);
  font-size: 42px;
  line-height: 1.24;
  font-weight: 900;
}}
.graph-card {{
  position: absolute;
  left: 92px;
  right: 92px;
  top: 878px;
  height: 476px;
  z-index: 2;
  border-radius: 42px;
  background: rgba(255,250,240,.94);
  border: 1px solid rgba(34,43,31,.16);
  box-shadow: 0 24px 72px rgba(69,82,42,.12);
  overflow: hidden;
}}
.graph-card::before {{
  content: "";
  position: absolute;
  inset: 34px;
  border-radius: 32px;
  background:
    linear-gradient(rgba(47,118,84,.040) 1px, transparent 1px),
    linear-gradient(90deg, rgba(47,118,84,.034) 1px, transparent 1px);
  background-size: 46px 46px;
}}
.graph-title {{
  position: absolute;
  left: 42px;
  top: 38px;
  color: #2f7654;
  font-size: 24px;
  font-weight: 950;
  letter-spacing: .04em;
}}
.line {{
  position: absolute;
  height: 4px;
  border-radius: 99px;
  background: linear-gradient(90deg, rgba(47,118,84,.18), rgba(47,118,84,.68), rgba(194,138,61,.18));
  transform-origin: left center;
}}
.l1 {{ left: 186px; top: 224px; width: 430px; transform: rotate(-17deg); }}
.l2 {{ left: 205px; top: 278px; width: 400px; transform: rotate(22deg); }}
.l3 {{ left: 374px; top: 192px; width: 292px; transform: rotate(45deg); }}
.l4 {{ left: 410px; top: 332px; width: 326px; transform: rotate(-28deg); }}
.node {{
  position: absolute;
  width: 108px;
  height: 108px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  color: #171915;
  background: #dfe9bf;
  font-size: 27px;
  line-height: 1.05;
  font-weight: 950;
  box-shadow: 0 18px 42px rgba(69,82,42,.12);
}}
.n1 {{ left: 128px; top: 188px; background: #b9dd62; }}
.n2 {{ left: 396px; top: 98px; background: #fff3cd; }}
.n3 {{ left: 638px; top: 174px; background: #efcd8f; }}
.n4 {{ left: 304px; top: 318px; background: #ffffff; }}
.n5 {{ left: 670px; top: 318px; background: #dfe9bf; }}
.stats {{
  position: absolute;
  left: 84px;
  right: 84px;
  bottom: 286px;
  z-index: 3;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
}}
.stat {{
  height: 138px;
  border-radius: 30px;
  padding: 20px 18px;
  background: rgba(255,250,240,.90);
  border: 1px solid rgba(34,43,31,.14);
  box-shadow: 0 18px 48px rgba(69,82,42,.10);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}}
.stat b {{
  color: #2f7654;
  font-size: 50px;
  line-height: 1;
  font-weight: 950;
}}
.stat span {{
  margin-top: 12px;
  color: rgba(23,25,21,.68);
  font-size: 23px;
  font-weight: 900;
}}
.footer {{
  position: absolute;
  left: 86px;
  right: 86px;
  bottom: 128px;
  z-index: 3;
  display: flex;
  align-items: center;
  justify-content: space-between;
  color: rgba(23,25,21,.70);
  font-size: 27px;
  font-weight: 900;
}}
.footer strong {{ color: #2f7654; }}
.footer .url {{
  color: #946727;
  font-size: 24px;
  font-weight: 900;
}}
</style>
</head>
<body>
<main class="cover">
  <header class="brand">
    <div class="avatar">{avatar_img}</div>
    <div class="brand-name">娇姐姐玩AI</div>
  </header>
  <div class="tag">AI 开源项目</div>
  <h1 class="title"><span class="green">294卷</span><br>《资治通鉴》<br><span class="lime">被 AI 拆成一张网</span></h1>
  <section class="subline">
    <div class="bar"></div>
    <div class="text">不是读不懂历史，是这本书的信息密度，终于被可视化了。</div>
  </section>
  <section class="graph-card">
    <div class="graph-title">RELATION GRAPH / HISTORY DATABASE</div>
    <div class="line l1"></div><div class="line l2"></div><div class="line l3"></div><div class="line l4"></div>
    <div class="node n1">人物</div>
    <div class="node n2">事件</div>
    <div class="node n3">地点</div>
    <div class="node n4">关系</div>
    <div class="node n5">原文</div>
  </section>
  <section class="stats">
    <div class="stat"><b>720</b><span>人物节点</span></div>
    <div class="stat"><b>1003</b><span>历史事件</span></div>
    <div class="stat"><b>1812</b><span>关系连线</span></div>
  </section>
  <footer class="footer">
    <div><strong>zizhitongjian</strong> 可视化系统</div>
    <div class="url">github.com/JY0284/zizhitongjian</div>
  </footer>
</main>
</body>
</html>"""


def main() -> None:
    from playwright.sync_api import sync_playwright

    cover_dir = PROJECT / "cover"
    cover_dir.mkdir(parents=True, exist_ok=True)
    html_path = cover_dir / "zztj_ai_visualized_cover.html"
    png_path = cover_dir / "zztj_ai_visualized_cover.png"
    html_path.write_text(build_html(), encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        page.goto(html_path.resolve().as_uri(), wait_until="load")
        page.screenshot(path=str(png_path), full_page=False)
        browser.close()

    print(png_path)


if __name__ == "__main__":
    main()
