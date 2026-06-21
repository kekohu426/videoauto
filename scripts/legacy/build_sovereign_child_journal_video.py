#!/usr/bin/env python3
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from brand_assets import find_avatar_asset
from build_sovereign_child_video import BOOK_NOTE, PROJECT, frames


BASE = Path(__file__).resolve().parent.parent
W, H = 1080, 1920
SCREENSHOT_SCALE = int(os.getenv("AGENT_SCREENSHOT_SCALE", "3"))
PUBLISH_SUFFIX = os.getenv("AGENT_PUBLISH_SUFFIX", "_hq")


CSS = """
:root{--paper:#fffaf0;--cream:#f8efdc;--avocado:#2f7654;--avocado2:#8aaa62;--ink:#1a2119;--muted:#68715e;--pencil:#b98545;--line:rgba(47,118,84,.16)}
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;background:#efe3c5}body{font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.frame{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 16% 10%,rgba(138,170,98,.18),transparent 330px),radial-gradient(circle at 88% 24%,rgba(185,133,69,.14),transparent 360px),linear-gradient(180deg,#fffdf5 0%,var(--paper) 42%,#f5ebd4 100%)}
.frame:before{content:"";position:absolute;inset:0;opacity:.28;background-image:linear-gradient(rgba(47,118,84,.065) 1px,transparent 1px),linear-gradient(90deg,rgba(47,118,84,.038) 1px,transparent 1px);background-size:100% 48px,48px 100%;mask-image:linear-gradient(180deg,transparent,#000 10%,#000 86%,transparent)}
.brand{position:absolute;left:74px;top:72px;display:flex;align-items:center;gap:16px;z-index:5}.avatar{width:42px;height:42px;border-radius:50%;overflow:hidden;background:var(--avocado);box-shadow:0 10px 24px rgba(47,118,84,.20)}.avatar img{width:100%;height:100%;object-fit:cover}.brand-name{color:var(--avocado);font-size:22px;font-weight:900}.page-no{position:absolute;right:76px;top:82px;font-size:20px;color:var(--muted);border:1px solid rgba(47,118,84,.20);border-radius:999px;padding:8px 18px;background:rgba(255,250,240,.72)}
.subtitle{position:absolute;left:78px;right:78px;top:154px;color:var(--muted);font-size:27px;line-height:1.45}.subtitle:before{content:"";display:inline-block;width:28px;height:3px;margin:0 14px 8px 0;background:var(--pencil);border-radius:99px}
.title{position:absolute;left:74px;right:74px;top:264px;font-family:"STSong","SimSun","Noto Serif CJK SC",serif;font-size:76px;line-height:1.08;font-weight:900;color:var(--avocado);letter-spacing:0}.title.small{font-size:68px}.underline{background:linear-gradient(transparent 62%,rgba(138,170,98,.28) 0);padding:0 6px}
.caption-safe{position:absolute;left:0;right:0;bottom:0;height:390px;background:linear-gradient(180deg,transparent,rgba(255,250,240,.42));pointer-events:none}
.note,.card{position:absolute;background:rgba(255,250,240,.92);border:1px solid rgba(47,118,84,.14);border-radius:18px;box-shadow:0 24px 64px rgba(61,47,20,.12);color:var(--ink)}
.chip{position:absolute;padding:18px 26px;border-radius:999px;background:#dfeab7;color:var(--avocado);font-size:28px;font-weight:900;box-shadow:0 16px 36px rgba(47,118,84,.12)}
.label{color:var(--pencil);font-size:22px;font-weight:900;letter-spacing:.08em}.serif{font-family:"STSong","SimSun",serif}.green{color:var(--avocado)}.muted{color:var(--muted)}
.book{position:absolute;right:78px;bottom:420px;width:430px;height:640px;border-radius:18px 38px 38px 18px;background:linear-gradient(90deg,rgba(0,0,0,.08),transparent 12%),linear-gradient(155deg,#f6edda,#fffdf5 45%,#e7dbbb);border:1px solid rgba(47,118,84,.18);box-shadow:0 38px 90px rgba(69,52,21,.18);transform:rotate(4deg)}.book:before{content:"主权\\A 儿童";white-space:pre;position:absolute;left:66px;top:86px;color:var(--avocado);font-family:"STSong","SimSun",serif;font-size:72px;line-height:1.08;font-weight:900}.book:after{content:"不是放任孩子\\A 是少一点控制";white-space:pre;position:absolute;left:70px;right:52px;bottom:96px;color:var(--muted);font-size:27px;line-height:1.36;font-weight:800}
.cover-quote{position:absolute;left:86px;top:548px;width:720px;font-family:"STSong","SimSun",serif;font-size:42px;line-height:1.34}.cover-quote b{color:var(--avocado)}
.spread{position:absolute;left:70px;right:70px;top:600px;height:800px;border-radius:28px;display:grid;grid-template-columns:1fr 1fr;background:linear-gradient(90deg,#fffaf0,#fffdf8 49.4%,rgba(47,118,84,.12) 49.6%,#fffaf0 50.4%,#fffdf8);border:1px solid rgba(47,118,84,.15);box-shadow:0 32px 80px rgba(61,47,20,.14);overflow:hidden}.spread:before{content:"";position:absolute;left:50%;top:0;bottom:0;width:34px;transform:translateX(-50%);background:linear-gradient(90deg,transparent,rgba(89,70,31,.10),transparent)}.left-page,.right-page{position:relative;padding:64px 58px}.quote-mark{font-family:Georgia,serif;font-size:154px;color:rgba(138,170,98,.30);line-height:.8}.book-quote{margin-top:28px;font-family:"STSong","SimSun",serif;font-size:46px;line-height:1.2;font-weight:900}.margin-note{position:absolute;left:52px;right:52px;min-height:118px;padding:28px 34px;border-radius:16px;background:rgba(223,234,183,.56);color:var(--avocado);font-size:28px;line-height:1.26;font-weight:900;border-left:8px solid var(--avocado)}.n1{top:72px}.n2{top:282px;background:rgba(249,225,178,.62);color:#815728;border-color:#b98545}.n3{top:498px}.pencil-line{position:absolute;left:94px;bottom:142px;width:250px;height:4px;background:var(--pencil);transform:rotate(-2deg)}
.kpi-grid{position:absolute;left:82px;right:82px;top:540px;display:grid;grid-template-columns:1fr 1fr;gap:28px}.kpi{min-height:190px;padding:34px 32px;position:relative}.kpi b{display:block;color:var(--avocado);font-size:42px;margin-bottom:16px}.kpi span{font-size:30px;line-height:1.25;color:var(--muted);font-weight:800}.kpi:nth-child(2n){transform:rotate(1.2deg)}.kpi:nth-child(2n+1){transform:rotate(-1deg)}
.loop{position:absolute;left:170px;right:170px;top:600px;height:650px}.loop-ring{position:absolute;left:50%;top:50%;width:470px;height:470px;border:6px solid var(--avocado);border-left-color:rgba(138,170,98,.28);border-radius:50%;transform:translate(-50%,-50%)}.loop-center{position:absolute;left:230px;top:250px;width:280px;text-align:center;color:var(--avocado);font-size:36px;line-height:1.22;font-weight:950}.loop-node{position:absolute;width:230px;min-height:110px;padding:24px 22px;text-align:center;font-size:28px;font-weight:900}.ln1{left:255px;top:0}.ln2{right:0;top:248px}.ln3{left:255px;bottom:0}.ln4{left:0;top:248px}
.body-map{position:absolute;left:100px;right:100px;top:560px;height:760px}.core{position:absolute;left:50%;top:290px;width:310px;height:190px;transform:translateX(-50%);display:flex;align-items:center;justify-content:center;font-family:"STSong","SimSun",serif;font-size:54px;font-weight:900;color:var(--avocado)}.orbit{position:absolute;width:250px;min-height:96px;padding:24px 20px;text-align:center;font-size:27px;font-weight:900}.o1{left:270px;top:0}.o2{right:0;top:250px}.o3{left:270px;bottom:0}.o4{left:0;top:250px}
.timeline{position:absolute;left:120px;right:120px;top:560px}.time-item{position:relative;margin:0 0 28px 0;padding:28px 36px 28px 92px;min-height:116px;font-size:31px;font-weight:900;color:var(--ink)}.time-item:before{content:attr(data-no);position:absolute;left:28px;top:28px;color:var(--avocado);font-size:24px;font-weight:950}
.map{position:absolute;left:105px;right:105px;top:550px;height:760px}.map-node{position:absolute;width:280px;min-height:120px;padding:30px 24px;text-align:center;font-size:30px;font-weight:900}.m1{left:245px;top:0}.m2{left:0;top:215px}.m3{right:0;top:215px}.m4{left:80px;top:500px}.m5{right:80px;top:500px}.map:before{content:"";position:absolute;left:50%;top:120px;width:4px;height:450px;background:linear-gradient(var(--avocado),var(--pencil));border-radius:99px}
.boundary-sheet{position:absolute;left:86px;right:86px;top:510px;height:820px}.boundary-line{position:absolute;left:50%;top:40px;bottom:80px;width:7px;border-radius:99px;background:linear-gradient(180deg,var(--avocado),var(--avocado2),var(--pencil));transform:translateX(-50%)}.boundary-word{position:absolute;width:370px;min-height:250px;padding:44px 38px}.boundary-word h2{margin:0 0 18px;font-family:"STSong","SimSun",serif;font-size:66px;line-height:1;color:var(--avocado)}.boundary-word p{margin:0;color:var(--muted);font-size:31px;line-height:1.36;font-weight:800}.bw-left{left:0;top:70px;transform:rotate(-2deg)}.bw-right{right:0;top:250px;transform:rotate(2deg)}.result-note{position:absolute;left:110px;right:110px;bottom:20px;padding:34px 42px;border-radius:18px;background:#dfeab7;color:var(--avocado);font-size:38px;line-height:1.22;font-weight:950;text-align:center;box-shadow:0 18px 42px rgba(47,118,84,.16)}
.mythfact{position:absolute;left:90px;right:90px;top:600px}.mf{position:relative;margin-bottom:34px;min-height:210px;padding:42px 46px}.mf .badge{display:inline-flex;width:56px;height:56px;border-radius:50%;align-items:center;justify-content:center;background:#f4d79c;color:#815728;font-weight:950;margin-right:24px}.mf strong{font-size:42px}.mf p{font-size:30px;line-height:1.36;color:var(--muted);font-weight:800}
.checkgrid{position:absolute;left:86px;right:86px;top:550px;display:grid;grid-template-columns:1fr 1fr;gap:24px}.check{position:relative;min-height:160px;padding:32px 28px 28px 70px;font-size:30px;line-height:1.18;font-weight:900}.check:before{content:"✓";position:absolute;left:28px;top:30px;color:#fff;background:var(--avocado);width:32px;height:32px;border-radius:8px;text-align:center;line-height:32px}
.ending{position:absolute;left:88px;right:88px;top:548px;min-height:480px;padding:54px;border-radius:28px;text-align:center;background:rgba(255,250,240,.92);border:1px solid rgba(47,118,84,.14);box-shadow:0 30px 84px rgba(61,47,20,.13)}.ending h2{font-family:"STSong","SimSun",serif;font-size:64px;line-height:1.16;color:var(--avocado);margin:0 0 42px}.ending .row{display:grid;grid-template-columns:1fr 1fr;gap:18px}.ending .row div{padding:28px 18px;border-radius:18px;background:#dfeab7;color:var(--avocado);font-size:27px;font-weight:900}

/* Video-channel legibility pass: fewer tiny details, stronger contrast, larger body text. */
:root{
  --paper:#fff9eb;
  --cream:#f6ead0;
  --avocado:#1f6847;
  --avocado2:#7f9f49;
  --ink:#111910;
  --muted:#394b35;
  --pencil:#9b6126;
  --line:rgba(31,104,71,.28);
}
.frame{background:linear-gradient(180deg,#fffdf5 0%,#fff8e8 48%,#f3e6ca 100%)}
.frame:before{opacity:.12;background-size:100% 64px,64px 100%}
.brand{left:68px;top:64px;gap:18px}.avatar{width:56px;height:56px}.brand-name{font-size:28px;letter-spacing:0}
.page-no{right:68px;top:70px;font-size:26px;padding:10px 22px;color:var(--ink);border-color:rgba(31,104,71,.34);background:rgba(255,253,245,.92)}
.subtitle{left:72px;right:72px;top:154px;font-size:34px;line-height:1.34;color:var(--muted);font-weight:800}
.subtitle:before{width:34px;height:5px;margin:0 16px 9px 0;background:var(--pencil)}
.title{left:68px;right:68px;top:276px;font-size:88px;line-height:1.04;color:var(--avocado);text-shadow:0 1px 0 rgba(255,255,255,.75)}
.title.small{font-size:78px;line-height:1.06}
.caption-safe{height:450px;background:linear-gradient(180deg,transparent 0%,rgba(255,249,235,.74) 68%,rgba(255,249,235,.96) 100%)}
.note,.card{background:rgba(255,253,245,.98);border:2px solid rgba(31,104,71,.24);box-shadow:0 22px 52px rgba(58,42,18,.14)}
.chip{font-size:34px;padding:20px 32px;background:#dceab0;color:var(--avocado);box-shadow:0 14px 34px rgba(31,104,71,.18)}
.cover-quote{top:555px;width:760px;font-size:50px;line-height:1.28;color:var(--ink);font-weight:900}
.book{right:56px;bottom:432px;width:460px;height:660px;border-color:rgba(31,104,71,.28)}
.book:before{font-size:82px;color:var(--avocado)}
.book:after{font-size:33px;color:var(--ink);font-weight:900}
.spread{left:54px;right:54px;top:610px;height:760px;border:2px solid rgba(31,104,71,.24);box-shadow:0 28px 70px rgba(58,42,18,.15)}
.left-page,.right-page{padding:58px 48px}
.quote-mark{font-size:128px;color:rgba(127,159,73,.28)}
.book-quote{font-size:54px;line-height:1.16;color:var(--ink)}
.margin-note{left:38px;right:38px;min-height:132px;padding:30px 32px;font-size:34px;line-height:1.22;color:var(--avocado);background:#dceab0;border-left:10px solid var(--avocado)}
.n1{top:62px}.n2{top:282px;background:#f7dfad;color:#684014;border-color:#9b6126}.n3{top:502px}
.kpi-grid{left:70px;right:70px;top:548px;gap:30px}.kpi{min-height:210px;padding:38px 34px}.kpi b{font-size:52px}.kpi span{font-size:36px;line-height:1.24;color:var(--ink)}
.loop{left:120px;right:120px;top:584px;height:710px}.loop-ring{width:520px;height:520px;border-width:8px}.loop-center{left:250px;top:262px;width:340px;font-size:44px;line-height:1.16}.loop-node{width:280px;min-height:126px;padding:28px 24px;font-size:34px}
.ln1{left:280px}.ln2{top:270px}.ln3{left:280px}.ln4{top:270px}
.body-map{left:70px;right:70px;top:555px;height:760px}.core{width:360px;height:220px;font-size:66px}.orbit{width:300px;min-height:118px;padding:30px 24px;font-size:34px}.o1{left:320px}.o3{left:320px}
.timeline{left:86px;right:86px;top:540px}.time-item{margin-bottom:30px;padding:34px 40px 34px 104px;min-height:128px;font-size:39px}.time-item:before{font-size:30px;left:30px;top:35px}
.map{left:70px;right:70px;top:548px}.map-node{width:330px;min-height:136px;padding:34px 26px;font-size:37px}.m1{left:305px}.m4{left:92px}.m5{right:92px}
.boundary-sheet{left:62px;right:62px;top:520px}.boundary-line{width:9px}.boundary-word{width:430px;min-height:290px;padding:48px 40px}.boundary-word h2{font-size:78px}.boundary-word p{font-size:37px;line-height:1.3;color:var(--ink)}
.result-note{left:60px;right:60px;bottom:36px;padding:40px 44px;font-size:45px;line-height:1.16;background:#dceab0}
.mythfact{left:70px;right:70px;top:570px}.mf{min-height:245px;padding:46px 46px;margin-bottom:38px}.mf .badge{width:68px;height:68px;font-size:30px}.mf strong{font-size:50px}.mf p{font-size:36px;line-height:1.32;color:var(--ink)}
.checkgrid{left:66px;right:66px;top:535px;gap:28px}.check{min-height:186px;padding:38px 30px 32px 82px;font-size:35px;line-height:1.2}.check:before{left:30px;top:38px;width:38px;height:38px;line-height:38px}
.ending{left:66px;right:66px;top:535px;min-height:560px;padding:58px 46px}.ending h2{font-size:72px;line-height:1.12}.ending .row{gap:22px}.ending .row div{font-size:34px;padding:34px 18px;background:#dceab0}
"""


def ensure_dirs() -> None:
    for rel in ["html_frames_journal", "images/reading_journal", "audio", "subtitles", "video/temp_journal", "delivery", "brand", "docs", "working"]:
        (PROJECT / rel).mkdir(parents=True, exist_ok=True)
    avatar = find_avatar_asset(PROJECT)
    if avatar and avatar.exists():
        shutil.copy2(avatar, PROJECT / "brand" / "jiejie_avatar.jpg")


def avatar_html() -> str:
    avatar = PROJECT / "brand" / "jiejie_avatar.jpg"
    return f'<img src="{avatar.resolve().as_uri()}" alt="">' if avatar.exists() else ""


def shell(scene_id: int, title: str, subtitle: str, body: str, small: bool = False) -> str:
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920,initial-scale=1"><style>{CSS}</style></head><body><main class="frame"><div class="brand"><div class="avatar">{avatar_html()}</div><div class="brand-name">娇姐姐玩AI</div></div><div class="page-no">{scene_id}/12</div><div class="subtitle">{subtitle}</div><h1 class="title {'small' if small else ''}">{title}</h1>{body}<div class="caption-safe"></div></main></body></html>"""


def page_html(frame: dict) -> str:
    sid = frame["scene_id"]
    if sid == 1:
        return shell(sid, '<span class="underline">《主权儿童》</span><br>不是放任孩子', "书籍推荐 · 教育观点 · 读书手帐风", '<div class="cover-quote">它真正挑战的是：<br>父母有没有把 <b>“负责”</b><br>变成 <b>“控制”</b>。</div><div class="book"></div><div class="chip" style="left:96px;bottom:526px;transform:rotate(-4deg)">少一点控制，多一点主权</div>')
    if sid == 2:
        return shell(sid, "父母很爱孩子<br>但也容易替孩子活", "冲突页 · 很多关系紧绷，不是爱太少，而是安排太满", '<div class="spread"><div class="left-page"><div class="quote-mark">“</div><div class="book-quote">替孩子安排，<br>很容易变成替孩子生活。</div><div class="pencil-line"></div></div><div class="right-page"><div class="margin-note n1">什么时候吃</div><div class="margin-note n2">什么时候睡</div><div class="margin-note n3">将来成为什么人</div></div></div>', True)
    if sid == 3:
        return shell(sid, "孩子不是父母项目<br>孩子是一个人", "核心概念页 · 像翻开的读书笔记，而不是流程图", '<div class="spread"><div class="left-page"><div class="quote-mark">“</div><div class="book-quote">主权不是任性，<br>而是孩子对自己的生活，逐步拥有发言权。</div><div class="pencil-line"></div></div><div class="right-page"><div class="margin-note n1">身体：我能感知自己</div><div class="margin-note n2">时间：我能安排节奏</div><div class="margin-note n3">学习：我能提出问题</div></div></div>', True)
    if sid == 4:
        return shell(sid, "吃饭、睡觉、学习<br>都被做成 KPI", "旧模式页 · 孩子的生活被拆成一个个达标任务", '<div class="kpi-grid">' + "".join(f'<div class="kpi card"><b>{x}</b><span>{y}</span></div>' for x, y in [("吃饭", "要达标"), ("睡觉", "要达标"), ("成绩", "要上去"), ("兴趣", "最好有用"), ("社交", "不能出错"), ("未来", "还要可控")]) + "</div>", True)
    if sid == 5:
        return shell(sid, "从控制孩子<br>到设计环境", "转向页 · 父母不是退出，而是换一种参与方式", '<div class="loop"><div class="loop-ring"></div><div class="loop-node note ln1">少一点命令</div><div class="loop-node note ln2">多一点选择</div><div class="loop-node note ln3">边界清楚</div><div class="loop-node note ln4">环境支持</div><div class="loop-center">父母换一种更高级的参与方式</div></div>')
    if sid == 6:
        return shell(sid, "身体主权：<br>先相信自己的感受", "第一条线 · 孩子要重新学会感知自己", '<div class="body-map"><div class="core card">身体<br>感受</div><div class="orbit note o1">饿不饿</div><div class="orbit note o2">困不困</div><div class="orbit note o3">舒服不舒服</div><div class="orbit note o4">冷不冷</div></div>', True)
    if sid == 7:
        return shell(sid, "时间不是填满<br>而是学会安排", "第二条线 · 孩子需要一些不被安排的时间", '<div class="timeline">' + "".join(f'<div class="time-item card" data-no="T{i+1}">{x}</div>' for i, x in enumerate(["自由时间", "无聊时间", "试错时间", "专注时间", "休息时间"])) + "</div>", True)
    if sid == 8:
        return shell(sid, "学习不是被推着跑<br>而是找到内在问题", "第三条线 · 真正长期有效的学习，从自己的问题开始", '<div class="map">' + "".join(f'<div class="map-node card m{i+1}">{x}</div>' for i, x in enumerate(["好奇心", "问题感", "探索", "反馈", "自我驱动"])) + "</div>", True)
    if sid == 9:
        return shell(sid, "尊重选择<br>不等于没有边界", "误区澄清页 · 画面重点是“边界感”，不是卡片堆叠", '<section class="boundary-sheet"><div class="boundary-line"></div><div class="boundary-word card bw-left"><h2>选择</h2><p>孩子在真实生活里练习判断，而不是只学会服从。</p></div><div class="boundary-word card bw-right"><h2>边界</h2><p>父母把规则和后果讲清楚，不用情绪控制。</p></div><div class="result-note">主权需要边界，否则自由会变成混乱。</div></section>')
    if sid == 10:
        return shell(sid, "如果你只想要<br>立刻听话的孩子", "适读判断 · 它不是速效管教术，而是父母心智升级", '<div class="mythfact"><div class="mf card"><span class="badge">误</span><strong>我要立刻听话</strong><p>短期看省事，长期会损伤判断力。</p></div><div class="mf card"><span class="badge" style="background:#dfeab7;color:var(--avocado)">正</span><strong>我要孩子有主见</strong><p>先让孩子练习选择，再一起复盘后果。</p></div></div>', True)
    if sid == 11:
        items = ["经常和孩子拉扯的父母", "害怕放手的父母", "想培养自驱力的人", "教育工作者", "做儿童产品的人", "关注未来教育的人"]
        return shell(sid, "谁最该读<br>《主权儿童》", "推荐页 · 如果你已经厌倦了“更会管孩子”，这本书值得一读", '<div class="checkgrid">' + "".join(f'<div class="check card">{x}</div>' for x in items) + "</div>")
    return shell(sid, "少一点控制<br>孩子才更可能长出自己", "结尾页 · 好养育不是替孩子过一生", '<div class="ending"><h2>好养育不是替孩子过一生，<br>而是让孩子有能力过自己的一生。</h2><div class="row"><div>不是放任</div><div>不是失控</div><div>主权还给孩子</div><div>边界留给父母</div></div></div>', True)


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def render_pages(scene_frames: list[dict]) -> None:
    from playwright.sync_api import sync_playwright

    html_dir = PROJECT / "html_frames_journal"
    image_dir = PROJECT / "images" / "reading_journal"
    html_dir.mkdir(parents=True, exist_ok=True)
    image_dir.mkdir(parents=True, exist_ok=True)
    html_paths = []
    for frame in scene_frames:
        sid = int(frame["scene_id"])
        path = html_dir / f"scene{sid:02d}.html"
        path.write_text(page_html(frame), encoding="utf-8")
        html_paths.append(path)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=SCREENSHOT_SCALE)
        for path in html_paths:
            page.goto(path.resolve().as_uri(), wait_until="load")
            page.screenshot(path=str(image_dir / f"{path.stem}.png"), full_page=False)
        browser.close()


def build_video_manifest(scene_frames: list[dict]) -> dict:
    scenes = []
    for frame in scene_frames:
        sid = int(frame["scene_id"])
        image = PROJECT / "images" / "reading_journal" / f"scene{sid:02d}.png"
        scenes.append({
            "scene_id": sid,
            "title": frame["scene_title"],
            "voiceover": frame["voiceover"],
            "visual_goal": frame["visual_task"],
            "frame_role": frame["scene_intent"],
            "core_idea": frame["screen_text"],
            "composition": "Avocado Reading Journal",
            "labels": frame["must_show_text"][:6],
            "subtitle_text": frame["voiceover"],
            "estimated_duration_sec": None,
            "must_keep_info": frame["must_show_text"][:4],
            "must_show_text": frame["must_show_text"],
            "image": os.path.relpath(image, PROJECT / "working").replace("\\", "/"),
            "audio": None,
            "overlay_texts": [],
        })
    return {
        "project_title": "《主权儿童》推荐：别把控制误认为负责",
        "article_type": "other",
        "signature": "娇姐姐玩AI",
        "public_account": "娇姐话AI圈",
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": scenes[0]["voiceover"],
        "ending_cta": scenes[-1]["voiceover"],
        "cover": {"cover_title": "《主权儿童》", "cover_subtitle": "别把控制误认为负责", "final_cover_image": "../images/reading_journal/scene01.png"},
        "scenes": scenes,
    }


def run(cmd: list[str], env: dict | None = None) -> None:
    subprocess.run(cmd, cwd=BASE, check=True, env=env)


def build_contact_sheet() -> Path:
    from PIL import Image, ImageDraw, ImageFont

    image_dir = PROJECT / "images" / "reading_journal"
    out = PROJECT / "delivery" / "journal_contact_sheet.png"
    thumbs = []
    for i in range(1, 13):
        img = Image.open(image_dir / f"scene{i:02d}.png").resize((216, 384))
        thumbs.append((i, img))
    sheet = Image.new("RGB", (4 * 260, 3 * 450), "#fffaf0")
    draw = ImageDraw.Draw(sheet)
    for idx, (sid, img) in enumerate(thumbs):
        x = (idx % 4) * 260 + 22
        y = (idx // 4) * 450 + 18
        sheet.paste(img, (x, y))
        draw.text((x, y + 392), f"Scene {sid:02d}", fill="#2f7654")
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    return out


def main() -> None:
    ensure_dirs()
    (PROJECT / "docs" / "book_recommendation_notes.md").write_text(BOOK_NOTE, encoding="utf-8")
    scene_frames = frames()
    render_pages(scene_frames)
    manifest = build_video_manifest(scene_frames)
    write_json(PROJECT / "working" / "scene_manifest_journal.json", manifest)

    env = dict(os.environ)
    env.setdefault("AGENT_TTS_RATE", "+50%")
    env.setdefault("AGENT_TTS_PROVIDER", "auto")
    run([sys.executable, str(BASE / "scripts" / "generate_tts.py"), str(PROJECT / "working" / "scene_manifest_journal.json"), str(PROJECT / "audio"), str(PROJECT / "working" / "scene_manifest_journal.json")], env=env)
    run([sys.executable, str(BASE / "scripts" / "build_srt.py"), str(PROJECT / "working" / "scene_manifest_journal.json"), str(PROJECT / "subtitles" / "final_journal.srt")])
    render_env = dict(env)
    render_env["AGENT_SUBTITLE_FORCE_STYLE"] = "FontName=Microsoft YaHei,Bold=0,FontSize=8,PrimaryColour=&H00FFFFFF,BackColour=&H553F5F37,OutlineColour=&H553F5F37,BorderStyle=3,Outline=5,Shadow=0,Alignment=2,MarginV=56"
    video_name = f"sovereign_child_journal{PUBLISH_SUFFIX}.mp4"
    cover_name = f"cover_journal{PUBLISH_SUFFIX}.png"
    run([sys.executable, str(BASE / "scripts" / "render_video.py"), str(PROJECT / "working" / "scene_manifest_journal.json"), str(PROJECT / "subtitles" / "final_journal.srt"), str(PROJECT / "video" / video_name), str(PROJECT / "video" / "temp_journal")], env=render_env)

    delivery = PROJECT / "delivery"
    shutil.copy2(PROJECT / "video" / video_name, delivery / video_name)
    shutil.copy2(PROJECT / "subtitles" / "final_journal.srt", delivery / "subtitles_journal.srt")
    shutil.copy2(PROJECT / "working" / "scene_manifest_journal.json", delivery / "scene_manifest_journal.json")
    shutil.copy2(PROJECT / "images" / "reading_journal" / "scene01.png", delivery / cover_name)
    contact = build_contact_sheet()
    print(delivery / video_name)
    print(contact)


if __name__ == "__main__":
    main()
