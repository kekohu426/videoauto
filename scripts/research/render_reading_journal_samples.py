#!/usr/bin/env python3
from pathlib import Path


BASE = Path(__file__).resolve().parent.parent
PROJECT = BASE / "projects" / "sovereign_child_book"
OUT = PROJECT / "style_samples" / "reading_journal"
W, H = 1080, 1920


def avatar_uri() -> str:
    avatar = PROJECT / "brand" / "jiejie_avatar.jpg"
    if avatar.exists():
        return avatar.resolve().as_uri()
    return ""


CSS = """
:root {
  --paper:#fffaf0;
  --cream:#f8efdc;
  --cream2:#f2e6c9;
  --avocado:#2f7654;
  --avocado2:#8aaa62;
  --ink:#1a2119;
  --muted:#68715e;
  --pencil:#b98545;
  --line:rgba(47,118,84,.16);
}
* { box-sizing:border-box; }
html, body { margin:0; width:1080px; height:1920px; background:#efe3c5; }
body {
  font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",sans-serif;
  color:var(--ink);
}
.frame {
  position:relative;
  width:1080px;
  height:1920px;
  overflow:hidden;
  background:
    radial-gradient(circle at 16% 10%, rgba(138,170,98,.18), transparent 330px),
    radial-gradient(circle at 88% 24%, rgba(185,133,69,.14), transparent 360px),
    linear-gradient(180deg,#fffdf5 0%, var(--paper) 42%, #f5ebd4 100%);
}
.frame::before {
  content:"";
  position:absolute;
  inset:0;
  opacity:.28;
  background-image:
    linear-gradient(rgba(47,118,84,.065) 1px, transparent 1px),
    linear-gradient(90deg, rgba(47,118,84,.038) 1px, transparent 1px);
  background-size:100% 48px, 48px 100%;
  mask-image:linear-gradient(180deg, transparent, #000 10%, #000 86%, transparent);
}
.brand {
  position:absolute;
  left:74px;
  top:72px;
  display:flex;
  align-items:center;
  gap:16px;
  z-index:5;
}
.avatar {
  width:42px;
  height:42px;
  border-radius:50%;
  overflow:hidden;
  background:var(--avocado);
  box-shadow:0 10px 24px rgba(47,118,84,.20);
}
.avatar img { width:100%; height:100%; object-fit:cover; display:block; }
.brand-name {
  color:var(--avocado);
  font-size:22px;
  font-weight:900;
}
.page-no {
  position:absolute;
  right:76px;
  top:82px;
  font-size:20px;
  color:var(--muted);
  border:1px solid rgba(47,118,84,.20);
  border-radius:999px;
  padding:8px 18px;
  background:rgba(255,250,240,.72);
}
.subtitle {
  position:absolute;
  left:78px;
  right:78px;
  top:154px;
  color:var(--muted);
  font-size:27px;
  line-height:1.45;
  letter-spacing:0;
}
.subtitle::before {
  content:"";
  display:inline-block;
  width:28px;
  height:3px;
  margin:0 14px 8px 0;
  background:var(--pencil);
  border-radius:99px;
}
.title {
  position:absolute;
  left:74px;
  right:74px;
  top:250px;
  font-family:"STSong","SimSun","Noto Serif CJK SC",serif;
  font-size:78px;
  line-height:1.08;
  font-weight:900;
  letter-spacing:0;
  color:var(--avocado);
}
.caption-safe {
  position:absolute;
  left:0;
  right:0;
  bottom:0;
  height:390px;
  pointer-events:none;
  background:linear-gradient(180deg, transparent, rgba(255,250,240,.42));
}
.underline {
  background:linear-gradient(transparent 62%, rgba(138,170,98,.28) 0);
  padding:0 6px;
}
.tape {
  position:absolute;
  height:48px;
  background:rgba(242,215,157,.74);
  transform:rotate(-3deg);
  box-shadow:0 8px 20px rgba(85,61,28,.08);
}
.note {
  position:absolute;
  background:rgba(255,250,240,.90);
  border:1px solid rgba(47,118,84,.14);
  border-radius:10px;
  box-shadow:0 22px 58px rgba(61,47,20,.12);
  color:var(--ink);
}
.small-label {
  color:var(--pencil);
  font-size:22px;
  font-weight:900;
  letter-spacing:.08em;
}

/* Sample 01 */
.cover-title {
  top:306px;
  font-size:86px;
}
.cover-quote {
  position:absolute;
  left:86px;
  top:548px;
  width:720px;
  font-family:"STSong","SimSun",serif;
  font-size:42px;
  line-height:1.34;
}
.cover-quote b { color:var(--avocado); }
.book {
  position:absolute;
  right:78px;
  bottom:420px;
  width:430px;
  height:640px;
  border-radius:18px 38px 38px 18px;
  background:
    linear-gradient(90deg, rgba(0,0,0,.08), transparent 12%),
    linear-gradient(155deg,#f6edda,#fffdf5 45%,#e7dbbb);
  border:1px solid rgba(47,118,84,.18);
  box-shadow:0 38px 90px rgba(69,52,21,.18);
  transform:rotate(4deg);
}
.book::before {
  content:"主权\\A 儿童";
  white-space:pre;
  position:absolute;
  left:66px;
  top:86px;
  color:var(--avocado);
  font-family:"STSong","SimSun",serif;
  font-size:72px;
  line-height:1.08;
  font-weight:900;
}
.book::after {
  content:"不是放任孩子\\A 是少一点控制";
  white-space:pre;
  position:absolute;
  left:70px;
  right:52px;
  bottom:96px;
  color:var(--muted);
  font-size:27px;
  line-height:1.36;
  font-weight:800;
}
.cover-chip {
  position:absolute;
  left:96px;
  bottom:526px;
  padding:18px 26px;
  border-radius:999px;
  background:#dfeab7;
  color:var(--avocado);
  font-size:28px;
  font-weight:900;
  transform:rotate(-4deg);
}

/* Sample 02 */
.spread {
  position:absolute;
  left:70px;
  right:70px;
  top:560px;
  height:940px;
  border-radius:28px;
  display:grid;
  grid-template-columns:1fr 1fr;
  background:linear-gradient(90deg,#fffaf0,#fffdf8 49.4%,rgba(47,118,84,.12) 49.6%,#fffaf0 50.4%,#fffdf8);
  border:1px solid rgba(47,118,84,.15);
  box-shadow:0 32px 80px rgba(61,47,20,.14);
  overflow:hidden;
}
.sample-concept .title {
  top:276px;
  font-size:74px;
}
.sample-concept .spread {
  top:600px;
  height:800px;
}
.sample-concept .left-page,
.sample-concept .right-page {
  padding-top:64px;
}
.sample-concept .book-quote {
  font-size:46px;
}
.sample-concept .margin-note {
  min-height:118px;
  font-size:28px;
}
.sample-concept .n1 { top:72px; }
.sample-concept .n2 { top:282px; }
.sample-concept .n3 { top:498px; }
.spread::before {
  content:"";
  position:absolute;
  left:50%;
  top:0;
  bottom:0;
  width:34px;
  transform:translateX(-50%);
  background:linear-gradient(90deg, transparent, rgba(89,70,31,.10), transparent);
}
.left-page, .right-page { position:relative; padding:82px 58px; }
.quote-mark {
  font-family:Georgia,serif;
  font-size:154px;
  color:rgba(138,170,98,.30);
  line-height:.8;
}
.book-quote {
  margin-top:28px;
  font-family:"STSong","SimSun",serif;
  font-size:54px;
  line-height:1.2;
  font-weight:900;
}
.margin-note {
  position:absolute;
  left:52px;
  right:52px;
  min-height:136px;
  padding:30px 34px;
  border-radius:16px;
  background:rgba(223,234,183,.56);
  color:var(--avocado);
  font-size:31px;
  line-height:1.26;
  font-weight:900;
  border-left:8px solid var(--avocado);
}
.n1 { top:96px; transform:rotate(1.4deg); }
.n2 { top:326px; transform:rotate(-1.2deg); background:rgba(249,225,178,.62); color:#815728; border-color:#b98545; }
.n3 { top:566px; transform:rotate(1deg); }
.pencil-line {
  position:absolute;
  left:94px;
  bottom:142px;
  width:250px;
  height:4px;
  background:var(--pencil);
  transform:rotate(-2deg);
}

/* Sample 03 */
.boundary-sheet {
  position:absolute;
  left:86px;
  right:86px;
  top:444px;
  height:890px;
}
.boundary-line {
  position:absolute;
  left:50%;
  top:60px;
  bottom:50px;
  width:7px;
  border-radius:99px;
  background:linear-gradient(180deg,var(--avocado),var(--avocado2),var(--pencil));
  transform:translateX(-50%);
}
.boundary-word {
  position:absolute;
  width:370px;
  min-height:250px;
  padding:44px 38px;
  border-radius:22px;
  background:rgba(255,250,240,.92);
  border:1px solid rgba(47,118,84,.16);
  box-shadow:0 24px 64px rgba(61,47,20,.12);
}
.boundary-word h2 {
  margin:0 0 18px;
  font-family:"STSong","SimSun",serif;
  font-size:66px;
  line-height:1;
  color:var(--avocado);
}
.boundary-word p {
  margin:0;
  color:var(--muted);
  font-size:31px;
  line-height:1.36;
  font-weight:800;
}
.bw-left { left:0; top:92px; transform:rotate(-2deg); }
.bw-right { right:0; top:274px; transform:rotate(2deg); }
.result-note {
  position:absolute;
  left:110px;
  right:110px;
  bottom:28px;
  padding:34px 42px;
  border-radius:18px;
  background:#dfeab7;
  color:var(--avocado);
  font-size:38px;
  line-height:1.22;
  font-weight:950;
  text-align:center;
  box-shadow:0 18px 42px rgba(47,118,84,.16);
}
"""


def shell(page_no: str, title: str, subtitle: str, body: str, page_class: str = "") -> str:
    avatar = avatar_uri()
    avatar_img = f'<img src="{avatar}" alt="">' if avatar else ""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080,height=1920,initial-scale=1">
<style>{CSS}</style>
</head>
<body>
<main class="frame {page_class}">
  <div class="brand"><div class="avatar">{avatar_img}</div><div class="brand-name">娇姐姐玩AI</div></div>
  <div class="page-no">{page_no}</div>
  <div class="subtitle">{subtitle}</div>
  <h1 class="title">{title}</h1>
  {body}
  <div class="caption-safe"></div>
</main>
</body>
</html>"""


def pages() -> list[tuple[str, str]]:
    page1 = shell(
        "样片 1/3",
        '<span class="underline">《主权儿童》</span><br>不是放任孩子',
        "书籍推荐 · 教育观点 · 读书手帐风",
        """
        <div class="tape" style="left:86px;top:516px;width:230px"></div>
        <div class="cover-quote">它真正挑战的是：<br>父母有没有把 <b>“负责”</b><br>变成 <b>“控制”</b>。</div>
        <div class="book"></div>
        <div class="cover-chip">少一点控制，多一点主权</div>
        """,
    )
    page2 = shell(
        "样片 2/3",
        "孩子不是父母项目<br>孩子是一个人",
        "核心概念页 · 像翻开的读书笔记，而不是流程图",
        """
        <section class="spread">
          <div class="left-page">
            <div class="quote-mark">“</div>
            <div class="book-quote">主权不是任性，<br>而是孩子对自己的生活，逐步拥有发言权。</div>
            <div class="pencil-line"></div>
          </div>
          <div class="right-page">
            <div class="margin-note n1">身体：我能感知自己</div>
            <div class="margin-note n2">时间：我能安排节奏</div>
            <div class="margin-note n3">学习：我能提出问题</div>
          </div>
        </section>
        """,
        "sample-concept",
    )
    page3 = shell(
        "样片 3/3",
        "尊重选择<br>不等于没有边界",
        "误区澄清页 · 画面重点是“边界感”，不是卡片堆叠",
        """
        <section class="boundary-sheet">
          <div class="boundary-line"></div>
          <div class="boundary-word bw-left"><h2>选择</h2><p>孩子在真实生活里练习判断，而不是只学会服从。</p></div>
          <div class="boundary-word bw-right"><h2>边界</h2><p>父母把规则和后果讲清楚，不用情绪控制。</p></div>
          <div class="result-note">主权需要边界，否则自由会变成混乱。</div>
        </section>
        """,
    )
    return [("sample01_cover.html", page1), ("sample02_concept.html", page2), ("sample03_boundary.html", page3)]


def main() -> None:
    from playwright.sync_api import sync_playwright

    OUT.mkdir(parents=True, exist_ok=True)
    html_paths = []
    for filename, content in pages():
        path = OUT / filename
        path.write_text(content, encoding="utf-8")
        html_paths.append(path)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for html_path in html_paths:
            page.goto(html_path.resolve().as_uri(), wait_until="load")
            page.screenshot(path=str(html_path.with_suffix(".png")), full_page=False)
        browser.close()

    for path in html_paths:
        print(path.with_suffix(".png"))


if __name__ == "__main__":
    main()
