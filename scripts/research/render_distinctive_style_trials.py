#!/usr/bin/env python3
import json
from pathlib import Path

from playwright.sync_api import sync_playwright


W, H = 1080, 1920


def shell(name: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<style>
* {{ box-sizing: border-box; }}
html, body {{ width:{W}px; height:{H}px; margin:0; overflow:hidden; }}
body {{ font-family:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC",sans-serif; }}
.frame {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; }}
</style>
</head>
<body><main class="frame">{body}</main></body>
</html>"""


def agent_control_room() -> str:
    return shell(
        "agent-control-room",
        """
<style>
.frame {
  background:#0c0f12;
  color:#f4efe4;
}
.frame::before {
  content:""; position:absolute; inset:0;
  background:
    linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px);
  background-size:44px 44px;
  mask-image:linear-gradient(180deg, transparent 0, #000 130px, #000 1580px, transparent 100%);
}
.frame::after {
  content:""; position:absolute; left:74px; right:74px; top:84px; bottom:86px;
  border:1px solid rgba(244,239,228,.16);
  border-radius:34px;
}
.tag {
  position:absolute; left:92px; top:108px;
  color:#2f7654; font-size:28px; font-weight:900; letter-spacing:.16em;
}
.title {
  position:absolute; left:92px; top:178px; width:840px;
  font-size:78px; line-height:1.02; font-weight:950;
}
.title span { color:#ff8b2b; }
.console {
  position:absolute; left:92px; right:92px; top:520px; height:810px;
  border-radius:36px;
  background:linear-gradient(180deg, rgba(255,255,255,.085), rgba(255,255,255,.035));
  border:1px solid rgba(255,255,255,.18);
  box-shadow:0 40px 120px rgba(0,0,0,.5), inset 0 0 80px rgba(88,166,255,.06);
  overflow:hidden;
}
.rail {
  position:absolute; left:104px; top:126px; width:12px; height:560px; background:#ff8b2b; border-radius:99px;
  box-shadow:0 0 22px rgba(255,139,43,.5);
}
.node {
  position:absolute; left:70px; width:420px; height:112px; border-radius:28px;
  border:1px solid rgba(255,255,255,.22); background:#141a20;
  display:flex; align-items:center; padding-left:78px;
  font-size:33px; font-weight:900;
}
.node::before {
  content:""; position:absolute; left:24px; width:28px; height:28px; border-radius:50%; background:#ff8b2b;
  box-shadow:0 0 20px rgba(255,139,43,.8);
}
.n1 { top:80px; } .n2 { top:240px; } .n3 { top:400px; } .n4 { top:560px; }
.status {
  position:absolute; right:58px; top:88px; width:300px; height:250px;
  border:1px solid rgba(88,166,255,.35); border-radius:30px; background:rgba(88,166,255,.08);
  padding:34px;
}
.status b { display:block; color:#2f7654; font-size:28px; margin-bottom:34px; }
.lamp { width:88px; height:88px; border-radius:50%; background:#37d67a; box-shadow:0 0 38px #37d67a; margin:auto; }
.gate {
  position:absolute; right:58px; bottom:98px; width:300px; height:250px;
  border:1px solid rgba(255,139,43,.4); border-radius:30px; background:rgba(255,139,43,.08);
  padding:34px;
}
.gate b { display:block; color:#ff8b2b; font-size:28px; margin-bottom:28px; }
.gate p { margin:0; color:#d7d2c8; font-size:27px; line-height:1.35; font-weight:700; }
.caption {
  position:absolute; left:92px; right:92px; bottom:250px;
  font-size:38px; line-height:1.3; font-weight:850; color:#f4efe4;
}
.brand { position:absolute; left:92px; bottom:104px; font-size:30px; color:#8d948f; font-weight:800; }
</style>
<div class="tag">AGENT CONTROL ROOM</div>
<div class="title">别把 Codex<br>当 <span>聊天框</span></div>
<section class="console">
  <div class="rail"></div>
  <div class="node n1">读项目</div>
  <div class="node n2">做计划</div>
  <div class="node n3">执行修改</div>
  <div class="node n4">验证交付</div>
  <div class="status"><b>VERIFY LIGHT</b><div class="lamp"></div></div>
  <div class="gate"><b>权限闸门</b><p>高风险动作必须经过确认，不让 Agent 自由乱跑。</p></div>
</section>
<div class="caption">高阶用法，是把 Codex 放进一个可控的任务调度系统。</div>
<div class="brand">媛媛姐玩AI</div>
""",
    )


def engineering_dossier() -> str:
    return shell(
        "engineering-dossier",
        """
<style>
.frame {
  background:#191817;
  color:#1f1f1f;
}
.desk {
  position:absolute; inset:0;
  background:
    radial-gradient(circle at 20% 12%, rgba(255,255,255,.08), transparent 260px),
    linear-gradient(135deg, #171615, #26221d);
}
.paper {
  position:absolute; left:78px; top:82px; width:924px; height:1680px;
  background:#faf3e7;
  box-shadow:0 40px 120px rgba(0,0,0,.42);
  transform:rotate(-1.1deg);
  border-radius:8px;
  overflow:hidden;
}
.paper::before {
  content:""; position:absolute; inset:0;
  background:linear-gradient(rgba(0,0,0,.035) 1px, transparent 1px);
  background-size:100% 46px;
  opacity:.35;
}
.stamp {
  position:absolute; right:58px; top:58px; color:#c84c3f;
  border:5px solid #c84c3f; transform:rotate(8deg);
  padding:14px 24px; font-size:30px; font-weight:950; letter-spacing:.08em;
}
.case { position:absolute; left:64px; top:64px; font-size:27px; font-weight:900; color:#2f75b5; }
.title {
  position:absolute; left:64px; top:150px; width:760px;
  font-size:76px; line-height:1.03; font-weight:950;
}
.title b { color:#c84c3f; }
.divider { position:absolute; left:64px; right:64px; top:360px; border-top:5px solid #1f1f1f; }
.evidence {
  position:absolute; left:84px; top:450px; right:84px; display:grid; grid-template-columns:1fr 1fr; gap:28px;
}
.card {
  min-height:245px; background:#fffdf8; border:4px solid #1f1f1f; border-radius:8px; padding:28px;
  box-shadow:9px 9px 0 rgba(31,31,31,.9);
}
.card h2 { margin:0 0 22px; font-size:36px; }
.card p { margin:0; color:#58524b; font-size:28px; line-height:1.36; font-weight:700; }
.thread {
  position:absolute; left:150px; top:1040px; width:660px; height:16px; background:#e98324; transform:rotate(-4deg);
}
.pin { position:absolute; width:38px; height:38px; background:#2f75b5; border-radius:50%; box-shadow:0 0 0 8px rgba(47,117,181,.18); }
.p1 { left:134px; top:1025px; } .p2 { left:780px; top:982px; }
.note {
  position:absolute; left:92px; right:92px; bottom:230px;
  background:#eaf4ff; border-left:12px solid #2f75b5;
  padding:32px 38px; font-size:36px; line-height:1.3; font-weight:850;
}
.brand { position:absolute; left:95px; bottom:96px; color:#70685f; font-size:30px; font-weight:850; }
</style>
<div class="desk"></div>
<section class="paper">
  <div class="case">ENGINEERING DOSSIER / CODEX</div>
  <div class="stamp">已诊断</div>
  <div class="title">不是聊天框<br>是 <b>工程档案</b></div>
  <div class="divider"></div>
  <div class="evidence">
    <div class="card"><h2>任务边界</h2><p>一个任务一个 thread，避免上下文混乱。</p></div>
    <div class="card"><h2>权限记录</h2><p>高风险动作先确认，修改范围可追踪。</p></div>
    <div class="card"><h2>验证证据</h2><p>测试、截图、diff，都是交付证据。</p></div>
    <div class="card"><h2>复用资产</h2><p>跑通后沉淀为 Skill 或 Automation。</p></div>
  </div>
  <div class="thread"></div><div class="pin p1"></div><div class="pin p2"></div>
  <div class="note">每一次 Codex 任务，都应该留下可复盘的工程证据。</div>
  <div class="brand">媛媛姐玩AI</div>
</section>
""",
    )


def metro_workflow() -> str:
    return shell(
        "metro-workflow",
        """
<style>
.frame { background:#f8f5ec; color:#151515; }
.map-title { position:absolute; left:72px; top:74px; font-size:30px; color:#2f75b5; font-weight:950; letter-spacing:.08em; }
.headline { position:absolute; left:72px; top:142px; width:850px; font-size:76px; line-height:1.02; font-weight:950; }
.headline span { color:#e87b20; }
.map {
  position:absolute; left:80px; right:80px; top:430px; height:945px;
  border:5px solid #161616; border-radius:38px; background:#fffef9;
  box-shadow:18px 18px 0 #161616;
}
.line-main { position:absolute; left:180px; top:120px; width:12px; height:675px; background:#e87b20; border-radius:99px; }
.station {
  position:absolute; left:146px; width:80px; height:80px; border:8px solid #e87b20; border-radius:50%; background:#fff;
}
.s1 { top:88px; } .s2 { top:235px; } .s3 { top:382px; } .s4 { top:529px; } .s5 { top:676px; }
.name { position:absolute; left:265px; font-size:36px; font-weight:950; }
.n1 { top:102px; } .n2 { top:249px; } .n3 { top:396px; } .n4 { top:543px; } .n5 { top:690px; }
.branch {
  position:absolute; left:185px; top:380px; width:410px; height:240px;
  border-top:12px solid #2f75b5; border-right:12px solid #2f75b5; border-radius:0 80px 0 0;
}
.branch-station { position:absolute; left:570px; top:582px; width:72px; height:72px; border:8px solid #2f75b5; border-radius:50%; background:#fff; }
.branch-name { position:absolute; left:665px; top:597px; font-size:34px; font-weight:950; color:#2f75b5; }
.risk {
  position:absolute; left:585px; top:230px; width:240px; padding:24px;
  border:5px solid #d65549; border-radius:28px; background:#fff0ed;
  font-size:30px; font-weight:900; color:#b64036;
}
.legend {
  position:absolute; left:86px; right:86px; bottom:64px; display:flex; gap:18px;
}
.legend div { flex:1; border-radius:22px; padding:18px; text-align:center; font-size:25px; font-weight:850; }
.l1 { background:#fff0dc; color:#b45b12; } .l2 { background:#eaf4ff; color:#2f75b5; } .l3 { background:#fff0ed; color:#b64036; }
.caption { position:absolute; left:86px; right:86px; bottom:260px; font-size:38px; line-height:1.28; font-weight:850; }
.brand { position:absolute; left:72px; bottom:86px; font-size:30px; color:#6a665f; font-weight:850; }
</style>
<div class="map-title">CODEX TASK METRO</div>
<div class="headline">把任务跑成<br><span>一张线路图</span></div>
<section class="map">
  <div class="line-main"></div>
  <div class="station s1"></div><div class="name n1">新建 Thread</div>
  <div class="station s2"></div><div class="name n2">读取项目</div>
  <div class="station s3"></div><div class="name n3">计划执行</div>
  <div class="station s4"></div><div class="name n4">验证交付</div>
  <div class="station s5"></div><div class="name n5">归档复用</div>
  <div class="branch"></div><div class="branch-station"></div><div class="branch-name">分支探索</div>
  <div class="risk">权限闸门</div>
  <div class="legend"><div class="l1">主线任务</div><div class="l2">探索分支</div><div class="l3">风险控制</div></div>
</section>
<div class="caption">Codex 高阶使用，就是让每个任务都有主线、分支、闸门和终点。</div>
<div class="brand">媛媛姐玩AI</div>
""",
    )


def write(out: Path):
    out.mkdir(parents=True, exist_ok=True)
    pages = {
        "01_agent_control_room.html": agent_control_room(),
        "02_engineering_dossier.html": engineering_dossier(),
        "03_metro_workflow.html": metro_workflow(),
    }
    paths = []
    for name, html in pages.items():
        p = out / name
        p.write_text(html, encoding="utf-8")
        paths.append(p)
    return paths


def render(paths, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    pngs = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for path in paths:
            png = out / (path.stem + ".png")
            page.goto(path.resolve().as_uri(), wait_until="load")
            page.screenshot(path=str(png), full_page=False)
            pngs.append(png)
        browser.close()
    return pngs


def main():
    root = Path("projects/codex_advanced_tutorial/working/distinctive_style_trials").resolve()
    html = write(root / "html")
    pngs = render(html, root / "png")
    index = {"html": [str(p) for p in html], "png": [str(p) for p in pngs]}
    (root / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(index, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
