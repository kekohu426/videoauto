#!/usr/bin/env python3
from __future__ import annotations


def template_css() -> str:
    return """
.hero-wrap { position: absolute; inset: 0; }
.hero-card {
  position: absolute;
  left: 26px;
  right: 26px;
  top: 26px;
  min-height: 360px;
  border-radius: 34px;
  padding: 48px 52px;
  display: block;
  font-size: 48px;
  line-height: 1.18;
  font-weight: 950;
}
.hero-card small { display:block; margin-bottom:24px; color:var(--accent2); font-family:var(--body-font); font-size:20px; letter-spacing:0; font-weight:950; }
.hero-card strong { display:block; color:var(--panel-ink); font-weight:950; }
.hero-card b { color: var(--accent); font-weight: 950; }
.hero-duo { position: absolute; left: 42px; right: 42px; top: 474px; display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
.hero-mini { min-height: 174px; border-radius: 28px; padding: 30px; font-size: 32px; line-height: 1.18; font-weight: 900; }
.hero-mini small { display:block; margin-bottom:18px; color: #efcd8f; font-size: 18px; letter-spacing:.08em; }
.hero-mini:nth-child(2) small { color: #2f7654; }
.hero-thread { position:absolute; left: 138px; right: 138px; top: 690px; height: 4px; border-radius: 99px; }
.hero.hero-a .hero-card { top: 76px; min-height: 420px; justify-content:center; text-align:left; }
.hero.hero-a .hero-duo { top: 560px; }
.hero.hero-b .hero-card { left: 0; right: 0; top: 96px; min-height: 330px; border-radius: 34px; font-size: 52px; }
.hero.hero-b .hero-duo { left: 0; right: 0; top: 470px; grid-template-columns:1fr 1fr; gap:22px; }
.hero.hero-b .hero-mini { min-height:150px; }

.track { position: absolute; inset: 0; }
.track-line { position:absolute; left: 66px; top: 36px; bottom: 40px; width: 2px; background: linear-gradient(180deg,#2f7654,rgba(47,118,84,.20),rgba(239,205,143,.18)); }
.track-card { position:absolute; left: 118px; right: 26px; min-height: 112px; border-radius: 28px; padding: 22px 34px 22px 38px; }
.track-dot { position:absolute; left: 53px; width: 28px; height: 28px; border-radius:50%; background:#dfe9bf; box-shadow:0 0 26px rgba(47,118,84,.20); }
.track-card b { display:block; color:#efcd8f; font-size:18px; letter-spacing:.10em; margin-bottom:10px; }
.track-card strong { display:block; color:#eef7f2; font-size:38px; line-height:1.1; font-weight:950; }
.track-card p { margin:10px 0 0; color:rgba(238,247,242,.64); font-size:26px; line-height:1.22; font-weight:760; }
.track.compact .track-card { min-height: 106px; padding-top: 20px; padding-bottom: 18px; }
.track.compact .track-card p { display: none; }
.track.ladder .track-line { display:none; }
.track.ladder .track-dot { display:none; }
.track.ladder .track-card { left: auto; right:auto; width: 390px; min-height: 132px; }
.track.ladder .track-card:nth-child(2n) { left: 34px; }
.track.ladder .track-card:nth-child(2n+1) { right: 34px; }
.track.ladder::before { content:""; position:absolute; left: 50%; top: 84px; bottom: 92px; width: 4px; border-radius:99px; background: linear-gradient(180deg,#2f7654,#dfe9bf,#efcd8f); opacity:.62; }
.track.board { display:grid; grid-template-columns: 1fr 1fr; grid-auto-rows: 250px; gap: 22px; padding: 18px; }
.track.board .track-line,.track.board .track-dot { display:none; }
.track.board .track-card { position:relative; left:auto !important; right:auto !important; top:auto !important; min-height:0; }

.split { position:absolute; inset: 0; display:grid; grid-template-columns: 1fr 1fr; gap: 28px; }
.route-panel { min-height: 800px; border-radius: 34px; padding: 38px 30px; }
.route-title { height: 88px; display:flex; align-items:center; justify-content:center; text-align:center; border-radius: 24px; font-size: 31px; line-height:1.1; font-weight:950; margin-bottom: 30px; border: 1px solid rgba(255,255,255,.13); }
.route-panel.a .route-title { color:#efcd8f; background:rgba(239,205,143,.06); }
.route-panel.b .route-title { color:#2f7654; background:rgba(47,118,84,.08); }
.route-step { min-height: 104px; border-radius: 22px; padding: 26px 24px; margin-bottom: 18px; background: rgba(255,255,255,.045); color:#eef7f2; font-size: 33px; line-height:1.13; font-weight:920; }
.route-meta { margin-top: 28px; padding-top: 24px; border-top: 1px solid rgba(255,255,255,.075); color: rgba(238,247,242,.58); font-size: 22px; line-height:1.36; font-weight:720; }
.split.split-b { display:block; }
.split.split-b .route-panel { position:absolute; width: 520px; min-height: 560px; }
.split.split-b .route-panel.a { left: 16px; top: 56px; transform: rotate(-2.2deg); }
.split.split-b .route-panel.b { right: 16px; top: 220px; transform: rotate(2.2deg); }
.split.split-b::after { content:"换成工作流"; position:absolute; left: 316px; top: 86px; width: 276px; height: 276px; border-radius:50%; display:flex; align-items:center; justify-content:center; text-align:center; color:#10161d; background:#dfe9bf; box-shadow:0 0 46px rgba(47,118,84,.18); font-size:38px; line-height:1.1; font-weight:950; }
.split.split-c .route-panel { min-height: 760px; }

.loop { position:absolute; inset:0; }
.loop-ring { position:absolute; left: 204px; top: 58px; width: 508px; height: 508px; border-radius:50%; border: 10px solid rgba(217,242,124,.82); border-left-color: rgba(133,223,255,.20); transform: rotate(26deg); filter: drop-shadow(0 0 20px rgba(217,242,124,.12)); }
.loop-card { position:absolute; width: 285px; min-height: 128px; border-radius: 28px; padding: 24px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size: 36px; line-height:1.1; font-weight:950; }
.loop-card.a { left: 310px; top: 4px; }
.loop-card.b { right: 30px; top: 454px; }
.loop-card.c { left: 30px; top: 454px; }
.loop-center { position:absolute; left: 268px; top: 236px; width: 380px; text-align:center; color:#2f7654; font-size: 34px; line-height:1.2; font-weight:950; }
.loop.loop-a .loop-ring { left: 182px; top: 112px; width: 540px; height: 540px; }
.loop.loop-a .loop-card.a { left: 314px; top: 28px; }
.loop.loop-a .loop-card.b { right: 8px; top: 422px; }
.loop.loop-a .loop-card.c { left: 8px; top: 422px; }
.loop.loop-b .loop-ring { border-radius:40px; transform:rotate(0deg); border-left-color:rgba(217,242,124,.82); left: 120px; width: 660px; height: 420px; top: 132px; }
.loop.loop-b .loop-card.a { left: 58px; top: 70px; }
.loop.loop-b .loop-card.b { right: 58px; top: 70px; }
.loop.loop-b .loop-card.c { left: 310px; top: 568px; }

.inspection { position:absolute; inset:0; }
.shot { position:absolute; left: 18px; right: 18px; top: 0; height: 590px; border-radius: 34px; overflow:hidden; background:#0b1016; border:1px solid rgba(218,239,238,.18); box-shadow:0 32px 94px rgba(0,0,0,.34); }
.shot img { width:100%; height:100%; object-fit:contain; background:#0b1016; }
.highlight-box { position:absolute; border:4px solid #dfe9bf; border-radius:18px; box-shadow:0 0 0 999px rgba(0,0,0,.18), 0 0 34px rgba(47,118,84,.20); }
.inspection-card { position:absolute; left: 62px; right: 62px; top: 642px; min-height: 174px; border-radius: 30px; padding: 30px 36px; }
.inspection-card h2 { margin: 0 0 16px; color:#2f7654; font-size: 30px; line-height:1.1; }
.inspection-card p { margin:0; color:#eef7f2; font-size: 36px; line-height:1.2; font-weight:900; }
.scanline { position:absolute; left: 54px; right: 54px; top: 616px; height: 3px; border-radius:99px; }
.focus-tag { position:absolute; left: 44px; top: 24px; z-index:3; border-radius:999px; padding:12px 20px; background:#dfe9bf; color:#10161d; font-size:25px; font-weight:950; }
.magnifier-window { position:absolute; right: 26px; top: 58px; width:390px; height:290px; z-index:3; border-radius:30px; overflow:hidden; background:#fff; border:5px solid var(--accent); box-shadow:0 28px 74px rgba(0,0,0,.26); }
.magnifier-window img { position:absolute; width:910px; height:640px; left:-70px; top:-80px; object-fit:cover; }
.connector-line { position:absolute; z-index:2; height:5px; width:150px; border-radius:999px; background:var(--accent); transform:rotate(-18deg); transform-origin:left center; }
.annotation-chip { position:absolute; z-index:3; border-radius:999px; padding:11px 18px; background:rgba(255,250,240,.96); border:2px solid color-mix(in srgb, var(--accent) 28%, transparent); color:var(--panel-ink); font-size:25px; line-height:1.05; font-weight:950; box-shadow:0 16px 42px rgba(0,0,0,.14); }
.inspection.inspection-a .shot { height:650px; background:#fff; }
.inspection.inspection-a .shot img { background:#fff; }
.inspection.inspection-a .highlight-box { border-color:var(--accent); box-shadow:0 0 0 999px rgba(0,0,0,.20),0 0 36px color-mix(in srgb,var(--accent) 32%,transparent); }
.inspection.inspection-a .inspection-card { left:460px; right:38px; top:510px; min-height:180px; background:rgba(255,250,240,.96); color:var(--panel-ink); }
.inspection.inspection-a .inspection-card h2 { color:var(--accent); font-size:36px; }
.inspection.inspection-a .inspection-card p { color:#253126; font-size:31px; line-height:1.18; }
.inspection.inspection-a .scanline { display:none; }
.inspection.inspection-b .shot { left: 20px; right: 20px; top: 0; height: 650px; background:#fff; }
.inspection.inspection-b .shot img { background:#fff; object-fit:cover; }
.inspection.inspection-b .highlight-box { border-color:var(--accent); box-shadow:0 0 0 999px rgba(0,0,0,.18),0 0 34px color-mix(in srgb,var(--accent) 28%,transparent); }
.inspection.inspection-b .inspection-card { left: 420px; right: 28px; top: 548px; min-height: 170px; background:rgba(255,250,240,.96); }
.inspection.inspection-b .inspection-card h2 { color:var(--accent); font-size:35px; }
.inspection.inspection-b .inspection-card p { color:#253126; font-size:30px; line-height:1.16; }
.inspection.inspection-b .scanline { display:none; }
.inspection.inspection-c .shot { left: 14px; right: 220px; top: 32px; height: 670px; background:#fff; }
.inspection.inspection-c .shot img { background:#fff; }
.inspection.inspection-c .inspection-card { left: 565px; right: 18px; top: 92px; min-height: 500px; background:rgba(255,250,240,.96); }
.inspection.inspection-c .inspection-card h2 { color:var(--accent); font-size:34px; }
.inspection.inspection-c .inspection-card p { color:#253126; font-size:30px; }
.inspection.inspection-c .scanline { display:none; }
.inspection .inspection-card { color:#253126; }
.inspection .inspection-card h2 { color:#84a71d; text-shadow:none; }
.inspection .inspection-card p { color:#253126; text-shadow:none; }
.inspection .annotation-chip { color:#253126; text-shadow:none; }

.gate { position:absolute; inset:0; }
.gate-card { position:absolute; top: 70px; width: 382px; min-height: 540px; border-radius: 34px; padding: 42px 34px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size: 43px; line-height:1.14; font-weight:950; }
.gate-card.left { left: 40px; border-color: rgba(239,205,143,.24); }
.gate-card.right { right: 40px; border-color: rgba(133,223,255,.26); }
.gate-core { position:absolute; left: 424px; top: 294px; width: 62px; height:62px; border-radius:50%; background:#dfe9bf; box-shadow: 0 0 38px rgba(47,118,84,.20); }
.gate.gate-b .gate-card { width: 760px; min-height: 190px; left: 74px; right:auto; }
.gate.gate-b .gate-card.left { top: 82px; }
.gate.gate-b .gate-card.right { top: 430px; }
.gate.gate-b .gate-core { left: 424px; top: 322px; }
.gate.gate-c .gate-card.left { left: 18px; top: 126px; }
.gate.gate-c .gate-card.right { right: 18px; top: 126px; }
.gate.gate-c .gate-core { top: 350px; }

.stack { position:absolute; inset: 24px 28px 0; display:grid; grid-template-rows: repeat(4, 1fr); gap: 22px; }
.stack-layer { border-radius: 30px; padding: 28px 34px; display:grid; grid-template-columns: 82px 1fr; align-items:center; gap: 22px; }
.stack-num { color:#dfe9bf; font-size: 35px; font-weight:950; }
.stack-text { color:#eef7f2; font-size: 39px; line-height:1.1; font-weight:950; }
.stack-layer:nth-child(2) .stack-num { color:#2f7654; }
.stack-layer:nth-child(3) .stack-num { color:#efcd8f; }
.stack.stack-b { display:block; }
.stack.stack-b .stack-layer { position:absolute; left: 50%; transform: translateX(-50%); height: 138px; }
.stack.stack-b .stack-layer:nth-child(1) { top: 18px; width: 880px; }
.stack.stack-b .stack-layer:nth-child(2) { top: 200px; width: 760px; }
.stack.stack-b .stack-layer:nth-child(3) { top: 382px; width: 640px; }
.stack.stack-b .stack-layer:nth-child(4) { top: 564px; width: 520px; }
.stack.stack-c .stack-layer { border-left: 5px solid rgba(47,118,84,.20); }

.map { position:absolute; inset: 0; }
.map::before { content:""; position:absolute; left:74px; top: 36px; bottom: 56px; width:2px; background: linear-gradient(180deg,#2f7654,#dfe9bf,rgba(239,205,143,.15)); }
.map-node { position:absolute; left: 120px; right: 32px; min-height: 130px; border-radius: 28px; padding: 28px 36px; color:#eef7f2; font-size: 37px; line-height:1.1; font-weight:950; }
.map-node::before { content:""; position:absolute; left:-58px; top:50%; width:20px; height:20px; margin-top:-10px; border-radius:50%; background:#2f7654; box-shadow: 0 0 22px rgba(47,118,84,.24); }
.map-node.n1 { top: 28px; } .map-node.n2 { top: 188px; } .map-node.n3 { top: 348px; } .map-node.n4 { top: 508px; } .map-node.n5 { top: 668px; }
.map.map-b::before { display:none; }
.map.map-b .map-node { width: 365px; min-height: 150px; left:auto; right:auto; }
.map.map-b .map-node::before { display:none; }
.map.map-b .map-node.n1 { left: 268px; top: 22px; }
.map.map-b .map-node.n2 { left: 42px; top: 214px; }
.map.map-b .map-node.n3 { right: 42px; top: 214px; }
.map.map-b .map-node.n4 { left: 112px; top: 482px; }
.map.map-b .map-node.n5 { right: 112px; top: 482px; }
.map.map-c .map-node { border-left: 5px solid rgba(133,223,255,.45); }

.checklist { position:absolute; left: 20px; right:20px; top: 20px; border-radius: 34px; padding: 18px 40px; }
.check-item { min-height: 122px; padding: 28px 18px 28px 94px; position:relative; border-bottom: 1px solid rgba(255,255,255,.075); color:#eef7f2; font-size: 38px; line-height:1.14; font-weight:920; }
.check-item:last-child { border-bottom: 0; }
.check-item::before { content:"OK"; position:absolute; left:0; top: 28px; width: 60px; height:60px; border-radius:18px; display:flex; align-items:center; justify-content:center; background:#efcd8f; color:#10161d; font-size:24px; font-weight:950; }
.checklist.check-b { display:grid; grid-template-columns:1fr 1fr; gap: 22px; padding: 28px; background:transparent; border:0; box-shadow:none; }
.checklist.check-b .check-item { min-height: 185px; border:1px solid rgba(218,239,238,.16); border-radius: 28px; background:rgba(25,38,49,.66); padding-top: 86px; }
.checklist.check-c .check-item::before { background:#dfe9bf; }
.checklist.url-list { top: 58px; left: 54px; right: 54px; padding: 34px 42px; }
.checklist.url-list .check-item { min-height: 132px; padding-left: 90px; font-size: 38px; line-height: 1.12; overflow-wrap: anywhere; word-break: break-word; }
.checklist.url-list .check-item::before { top: 32px; }
.checklist.url-list .check-item.url { font-size: 34px; line-height: 1.08; font-family: "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif; }

.metric-grid { position:absolute; inset: 28px 20px 0; display:grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: 220px 300px 210px; gap: 22px; }
.metric-card { border-radius: 30px; padding: 26px 18px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.metric-symbol { color:#dfe9bf; font-size: 58px; line-height:1; font-weight:950; margin-bottom:18px; }
.metric-title { color:#eef7f2; font-size: 31px; line-height:1.12; font-weight:920; }
.metric-chart { grid-column: 1 / span 2; border-radius: 30px; padding: 34px; display:flex; align-items:flex-end; gap:24px; }
.metric-bar { width:78px; border-radius: 16px 16px 5px 5px; background: linear-gradient(180deg,#2f7654,rgba(47,118,84,.22)); }
.metric-note { border-radius:30px; padding: 34px; color:rgba(238,247,242,.67); font-size:27px; line-height:1.35; font-weight:760; }
.metric-note b { display:block; color:#efcd8f; font-size: 34px; line-height:1.1; margin-bottom:18px; }
.metric-footer { grid-column: 1 / span 3; border-radius: 30px; padding: 32px 38px; color:#eef7f2; font-size: 34px; line-height:1.18; font-weight:900; }
.metric-grid.radar-b { grid-template-columns: 1fr 1fr; grid-template-rows: 250px 250px 250px; }
.metric-grid.radar-b .metric-chart { grid-column:1 / span 2; }
.metric-grid.radar-b .metric-footer { display:none; }
.metric-grid.radar-c .metric-card { border-radius: 50%; min-height: 220px; }

.case-file { position:absolute; inset: 30px 24px 0; border-radius: 36px; padding: 42px; }
.case-stamp { color:#efcd8f; font-size: 20px; font-weight:950; letter-spacing:.12em; }
.case-grid { margin-top: 34px; display:grid; grid-template-columns: 1fr 1fr; gap: 22px; }
.case-card { min-height: 188px; border-radius: 26px; padding: 28px; background: rgba(255,255,255,.048); color:#eef7f2; font-size: 35px; line-height:1.12; font-weight:920; }
.case-file.case-b { transform: rotate(-1.2deg); }
.case-file.case-b .case-grid { grid-template-columns: 1fr; }
.case-file.case-b .case-card { min-height: 128px; }
.case-file.case-c .case-card:nth-child(1) { grid-column: 1 / span 2; min-height: 230px; font-size: 38px; color:#dfe9bf; }

.summary-grid { position:absolute; inset: 20px 20px 0; display:grid; grid-template-rows: 1fr 250px; gap: 24px; }
.summary-main { border-radius: 40px; padding: 58px; display:flex; align-items:center; justify-content:center; text-align:center; color:#dfe9bf; font-size: 58px; line-height:1.15; font-weight:950; }
.summary-lanes { display:grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.summary-lane { border-radius: 28px; padding: 24px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size: 27px; line-height:1.2; font-weight:900; }
.summary-grid.summary-b { grid-template-rows: 250px 1fr; }
.summary-grid.summary-b .summary-main { grid-row: 2; border-radius: 130px 40px 130px 40px; }
.summary-grid.summary-c .summary-main { color:#eef7f2; border: 1px solid rgba(217,242,124,.36); }

.quote-poster { position:absolute; inset: 22px 20px 0; }
.quote-mark { position:absolute; left: 18px; top: -20px; color:rgba(217,242,124,.24); font-size: 220px; line-height:1; font-weight:950; }
.quote-main { position:absolute; left: 40px; right:40px; top:120px; min-height:420px; border-radius:46px; padding:60px; display:flex; align-items:center; color:#eef7f2; font-size:60px; line-height:1.14; font-weight:950; }
.quote-foot { position:absolute; left:80px; right:80px; top:630px; min-height:120px; border-left:5px solid #efcd8f; padding:20px 0 20px 34px; color:rgba(238,247,242,.72); font-size:30px; line-height:1.25; font-weight:820; }

.intro-radar-cover { position:absolute; inset:0; color:#162116; }
.intro-field { position:absolute; left:8px; top:4px; color:#9b6a32; font-size:24px; line-height:1; font-weight:950; letter-spacing:.10em; }
.intro-title { position:absolute; left:2px; right:100px; top:58px; font-family:var(--display-font); color:#162116; font-size:88px; line-height:1.02; font-weight:950; letter-spacing:0; white-space:pre-line; }
.intro-title::after { content:""; position:absolute; left:0; bottom:-24px; width:310px; height:14px; border-radius:99px; background:#c6863e; transform:rotate(-2deg); }
.intro-deck { position:absolute; left:4px; right:40px; top:252px; color:#44523d; font-size:31px; line-height:1.18; font-weight:900; }
.intro-radar { position:absolute; left:8px; right:8px; top:330px; height:535px; border:6px solid #162116; border-radius:52px; background:#fffdf3; box-shadow:18px 20px 0 rgba(22,33,22,.10); overflow:hidden; }
.intro-radar::before { content:""; position:absolute; inset:34px; border-radius:42px; background:radial-gradient(circle at 50% 50%, rgba(47,118,84,.14), transparent 150px), linear-gradient(90deg, transparent 49.5%, rgba(47,118,84,.24) 50%, transparent 50.5%), linear-gradient(0deg, transparent 49.5%, rgba(47,118,84,.16) 50%, transparent 50.5%); }
.radar-ring-a, .radar-ring-b { position:absolute; left:50%; top:50%; border:5px dashed rgba(47,118,84,.42); border-radius:50%; transform:translate(-50%,-50%); }
.radar-ring-a { width:230px; height:230px; }
.radar-ring-b { width:380px; height:380px; border-color:rgba(198,134,62,.36); }
.radar-arm { position:absolute; left:50%; top:50%; width:205px; height:9px; border-radius:99px; background:#2f7654; transform-origin:left center; transform:rotate(-24deg); box-shadow:0 0 28px rgba(47,118,84,.30); }
.intro-count { position:absolute; left:50%; top:50%; width:190px; height:190px; border:7px solid #162116; border-radius:50%; background:#2f7654; color:#fffdf3; transform:translate(-50%,-50%) rotate(-4deg); display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; box-shadow:12px 14px 0 rgba(22,33,22,.12); }
.intro-count b { font-size:92px; line-height:.8; font-weight:950; }
.intro-count span { margin-top:12px; color:#dfe9bf; font-size:20px; line-height:1; font-weight:950; letter-spacing:.08em; }
.intro-dot { position:absolute; max-width:190px; min-height:58px; border:4px solid #162116; border-radius:999px; background:#fffdf3; color:#2f7654; display:flex; align-items:center; justify-content:center; text-align:center; padding:10px 18px; font-size:24px; line-height:1.05; font-weight:950; box-shadow:8px 8px 0 rgba(22,33,22,.07); }
.intro-dot.d1 { left:74px; top:68px; }
.intro-dot.d2 { right:86px; top:78px; background:#dfe9bf; }
.intro-dot.d3 { left:98px; bottom:74px; background:#fff4d8; }
.intro-dot.d4 { right:76px; bottom:86px; }
.intro-dot.d5 { left:50%; bottom:42px; transform:translateX(-50%); background:#e8f1cc; }
.intro-bottom { position:absolute; left:46px; right:46px; top:905px; min-height:95px; border-radius:999px; background:#162116; color:#fffdf3; box-shadow:14px 14px 0 rgba(22,33,22,.10); display:flex; align-items:center; justify-content:center; text-align:center; padding:20px 36px; font-size:38px; line-height:1.08; font-weight:950; }
.intro-radar-index { position:absolute; left:18px; right:18px; top:1032px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:16px; }
.intro-radar-index span { min-height:92px; border:4px solid #162116; border-radius:28px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.08); color:#162116; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; font-size:26px; line-height:1.08; font-weight:950; }
.intro-radar-index span:nth-child(2) { background:#dfe9bf; color:#2f7654; }
.intro-radar-index span:nth-child(3) { background:#fff4d8; }
.intro-radar-index b { display:block; margin-bottom:7px; color:#9b6a32; font-size:22px; line-height:1; letter-spacing:.06em; font-weight:950; }

.outro-subscribe-card { position:absolute; inset:0; color:#162116; }
.outro-label { position:absolute; left:0; top:20px; color:#9b6a32; font-size:24px; line-height:1; font-weight:950; letter-spacing:.10em; }
.outro-title { position:absolute; left:0; right:0; top:78px; font-family:var(--display-font); color:#162116; font-size:82px; line-height:1.02; font-weight:950; letter-spacing:0; }
.outro-account-card { position:absolute; left:36px; right:36px; top:235px; height:480px; border:7px solid #162116; border-radius:54px; background:#162116; color:#fffdf3; box-shadow:18px 20px 0 rgba(22,33,22,.12); overflow:hidden; padding:58px 62px; }
.outro-account-card::after { content:""; position:absolute; right:-90px; bottom:-105px; width:360px; height:360px; border:9px dashed rgba(223,233,191,.28); border-radius:50%; transform:rotate(18deg); }
.outro-stamp { position:absolute; right:58px; top:52px; width:150px; height:150px; border:8px double #dfe9bf; border-radius:50%; color:#dfe9bf; display:flex; align-items:center; justify-content:center; text-align:center; font-size:42px; line-height:1; font-weight:950; transform:rotate(8deg); }
.outro-account-kicker { color:#dfe9bf; font-size:26px; line-height:1; font-weight:950; letter-spacing:.12em; }
.outro-account-name { margin-top:34px; max-width:620px; font-family:var(--display-font); color:#fffdf3; font-size:82px; line-height:1.02; font-weight:950; }
.outro-account-note { margin-top:36px; max-width:600px; color:rgba(255,253,243,.80); font-size:32px; line-height:1.22; font-weight:850; }
.outro-chip-row { position:absolute; left:48px; right:48px; top:770px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:18px; }
.outro-chip-row span { min-height:106px; border:5px solid #162116; border-radius:28px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; color:#2f7654; font-size:29px; line-height:1.08; font-weight:950; padding:14px 16px; }
.outro-chip-row span:nth-child(2n) { background:#dfe9bf; }
.outro-chip-row span:nth-child(3) { background:#fff4d8; color:#162116; }
.outro-final-line { position:absolute; left:82px; right:82px; top:930px; min-height:118px; border-radius:38px; border:5px solid #162116; background:#fff4d8; box-shadow:12px 12px 0 rgba(22,33,22,.08); padding:24px 34px; color:#162116; display:flex; align-items:center; justify-content:center; text-align:center; font-size:34px; line-height:1.15; font-weight:950; }

.roundup-billboard { position:absolute; inset:0; color:#162116; }
.roundup-kicker { position:absolute; left:0; top:18px; color:#9b6a32; font-size:24px; line-height:1; font-weight:950; letter-spacing:.10em; }
.roundup-title { position:absolute; left:0; right:120px; top:70px; font-family:var(--display-font); color:#162116; font-size:80px; line-height:1.03; font-weight:950; letter-spacing:0; }
.roundup-title::after { content:""; position:absolute; left:0; bottom:-24px; width:235px; height:13px; border-radius:99px; background:#c6863e; transform:rotate(-2deg); }
.roundup-scoreboard { position:absolute; left:36px; right:36px; top:330px; height:330px; border:7px solid #162116; border-radius:54px; background:#162116; color:#fffdf3; box-shadow:18px 20px 0 rgba(22,33,22,.12); overflow:hidden; padding:48px 54px; display:grid; grid-template-columns:260px 1fr; gap:36px; align-items:center; }
.roundup-scoreboard::after { content:""; position:absolute; right:-105px; bottom:-118px; width:380px; height:380px; border:9px dashed rgba(223,233,191,.28); border-radius:50%; transform:rotate(14deg); }
.roundup-score-main { position:relative; z-index:1; width:230px; height:230px; border:8px solid #dfe9bf; border-radius:50%; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; transform:rotate(-4deg); }
.roundup-score-main b { font-size:108px; line-height:.8; font-weight:950; }
.roundup-score-main span { margin-top:14px; color:#dfe9bf; font-size:21px; line-height:1; font-weight:950; letter-spacing:.08em; }
.roundup-score-copy { position:relative; z-index:1; max-width:510px; color:rgba(255,253,243,.86); font-size:42px; line-height:1.15; font-weight:950; }
.roundup-lanes { position:absolute; left:54px; right:54px; top:715px; display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.roundup-lane { min-height:118px; border:5px solid #162116; border-radius:30px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.08); display:grid; grid-template-columns:62px 1fr; align-items:center; gap:14px; padding:18px 22px; }
.roundup-lane:nth-child(2), .roundup-lane:nth-child(3) { background:#dfe9bf; }
.roundup-lane b { width:54px; height:54px; border-radius:50%; background:#2f7654; color:#fffdf3; display:grid; place-items:center; font-size:22px; line-height:1; font-weight:950; }
.roundup-lane span { color:#162116; font-size:31px; line-height:1.1; font-weight:950; }

.roundup-collection { position:absolute; inset:0; color:#162116; }
.collection-kicker { position:absolute; left:0; top:18px; color:#9b6a32; font-size:24px; line-height:1; font-weight:950; letter-spacing:.10em; }
.collection-title { position:absolute; left:0; right:160px; top:70px; font-family:var(--display-font); color:#162116; font-size:78px; line-height:1.03; font-weight:950; letter-spacing:0; }
.collection-map { position:absolute; left:40px; right:40px; top:340px; height:520px; border:7px solid #162116; border-radius:60px; background:#fffdf3; box-shadow:18px 20px 0 rgba(22,33,22,.12); overflow:hidden; }
.collection-map::before { content:""; position:absolute; left:50%; top:50%; width:380px; height:380px; border:7px dashed rgba(47,118,84,.36); border-radius:50%; transform:translate(-50%,-50%); }
.collection-core { position:absolute; left:50%; top:50%; width:250px; height:250px; border:8px solid #162116; border-radius:50%; background:#2f7654; color:#fffdf3; transform:translate(-50%,-50%) rotate(-3deg); display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; font-size:46px; line-height:1.05; font-weight:950; box-shadow:12px 14px 0 rgba(22,33,22,.12); }
.collection-core span { margin-top:12px; color:#dfe9bf; font-size:24px; line-height:1; }
.collection-node { position:absolute; min-width:170px; min-height:64px; border:5px solid #162116; border-radius:999px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.08); color:#2f7654; display:flex; align-items:center; justify-content:center; text-align:center; padding:10px 22px; font-size:27px; line-height:1.05; font-weight:950; }
.collection-node.n1 { left:64px; top:80px; }
.collection-node.n2 { right:70px; top:90px; background:#dfe9bf; }
.collection-node.n3 { left:88px; bottom:95px; background:#fff4d8; color:#162116; }
.collection-node.n4 { right:70px; bottom:110px; }
.collection-node.n5 { left:50%; bottom:46px; transform:translateX(-50%); background:#dfe9bf; }
.collection-note { position:absolute; left:78px; right:78px; top:910px; min-height:124px; border-radius:38px; border:5px solid #162116; background:#162116; box-shadow:12px 12px 0 rgba(22,33,22,.10); color:#fffdf3; display:flex; align-items:center; justify-content:center; text-align:center; padding:24px 38px; font-size:34px; line-height:1.18; font-weight:950; }

.formula-board { position:absolute; inset: 36px 24px 0; border-radius:38px; padding:54px; }
.formula-eq { height:260px; border-radius:34px; display:flex; align-items:center; justify-content:center; text-align:center; color:#dfe9bf; font-size:58px; line-height:1.12; font-weight:950; background:rgba(255,255,255,.045); }
.formula-parts { margin-top:34px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:20px; }
.formula-part { min-height:176px; border-radius:26px; padding:26px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size:33px; line-height:1.12; font-weight:920; background:rgba(255,255,255,.046); }
.formula-note { margin-top:28px; color:rgba(238,247,242,.65); font-size:28px; line-height:1.28; font-weight:760; }

.argument-card { position:absolute; left:0; right:0; top:0; min-height:980px; border:5px solid #162116; border-radius:36px; background:#fffdf3; box-shadow:14px 14px 0 rgba(22,33,22,.10); padding:48px 54px; color:#162116; }
.argument-kicker { display:inline-flex; align-items:center; height:48px; padding:0 22px; border-radius:999px; background:#dfe9bf; border:3px solid #162116; color:#2f7654; font-size:23px; line-height:1; font-weight:950; box-shadow:6px 6px 0 rgba(22,33,22,.10); }
.argument-title { margin-top:30px; max-width:890px; color:#2f7654; font-family:var(--display-font); font-size:54px; line-height:1.12; font-weight:950; letter-spacing:0; }
.argument-explain { margin-top:24px; max-width:880px; border-left:8px solid #c28a3d; padding:8px 0 8px 26px; color:#38443a; font-size:31px; line-height:1.34; font-weight:900; }
.argument-proof-grid { margin-top:42px; display:grid; grid-template-columns:1fr; gap:16px; }
.argument-proof { min-height:104px; border:4px solid #162116; border-radius:26px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.09); padding:20px 28px; display:grid; grid-template-columns:62px 1fr; align-items:center; gap:20px; color:#162116; }
.argument-proof b { width:52px; height:52px; border-radius:50%; display:grid; place-items:center; background:#dfe9bf; color:#2f7654; border:3px solid #162116; font-size:27px; line-height:1; font-weight:950; }
.argument-proof span { font-size:31px; line-height:1.18; font-weight:950; }
.argument-conclusion { position:absolute; left:54px; right:54px; bottom:48px; min-height:112px; border-radius:32px; border:4px solid #162116; background:#2f7654; box-shadow:10px 10px 0 rgba(22,33,22,.12); color:#fffdf3; display:flex; align-items:center; justify-content:center; text-align:center; padding:22px 34px; font-size:30px; line-height:1.18; font-weight:950; }

.quadrant { position:absolute; inset: 10px 24px 0; display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:18px; }
.quad-cell { position:relative; border-radius:30px; padding:30px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size:31px; line-height:1.16; font-weight:920; }
.quad-cell::before { content:attr(data-axis); position:absolute; left:24px; top:22px; color:#efcd8f; font-size:17px; letter-spacing:.08em; font-weight:950; }
.quadrant::after { content:""; position:absolute; left:50%; top:0; bottom:0; width:2px; background:rgba(47,118,84,.16); box-shadow:-444px 455px 0 -1px rgba(217,242,124,.22); }

.decision-tree { position:absolute; inset: 0 20px; }
.decision-root { position:absolute; left:184px; right:184px; top:18px; min-height:150px; border-radius:34px; display:flex; align-items:center; justify-content:center; text-align:center; color:#dfe9bf; font-size:36px; line-height:1.15; font-weight:950; padding:30px; }
.decision-branch { position:absolute; width:350px; min-height:170px; border-radius:30px; padding:30px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size:30px; line-height:1.16; font-weight:900; }
.decision-branch.b1 { left:20px; top:282px; } .decision-branch.b2 { right:20px; top:282px; } .decision-branch.b3 { left:160px; right:160px; width:auto; top:560px; color:#2f7654; }
.decision-tree::before { content:""; position:absolute; left:50%; top:168px; width:2px; height:430px; background:linear-gradient(#2f7654,#dfe9bf); opacity:.45; }

.funnel { position:absolute; inset: 30px 40px 0; }
.funnel-row { position:absolute; left:50%; transform:translateX(-50%); height:118px; border-radius:28px; display:flex; align-items:center; justify-content:center; color:#eef7f2; font-size:31px; line-height:1.1; font-weight:950; }
.funnel-row.r1 { top:0; width:820px; } .funnel-row.r2 { top:150px; width:680px; } .funnel-row.r3 { top:300px; width:540px; } .funnel-row.r4 { top:450px; width:400px; } .funnel-row.r5 { top:600px; width:260px; color:#10161d; background:#dfe9bf; }

.timeline-film { position:absolute; inset: 24px 18px 0; }
.film-strip { position:absolute; left:28px; right:28px; top:0; bottom:0; border-radius:34px; padding:34px 38px; display:grid; grid-template-rows:repeat(5, 1fr); gap:20px; }
.film-frame { border-radius:24px; background:rgba(255,255,255,.046); display:grid; grid-template-columns:96px 1fr; align-items:center; gap:22px; padding:20px 26px; color:#eef7f2; font-size:33px; line-height:1.1; font-weight:920; }
.film-frame b { color:#dfe9bf; font-size:28px; }

.leaderboard { position:absolute; inset: 26px 32px 0; border-radius:38px; padding:34px; }
.rank-row { min-height:124px; border-radius:26px; margin-bottom:20px; padding:24px 30px; display:grid; grid-template-columns:76px 1fr 112px; align-items:center; gap:20px; background:rgba(255,255,255,.046); color:#eef7f2; font-size:30px; line-height:1.14; font-weight:920; }
.rank-no { color:#dfe9bf; font-size:40px; font-weight:950; }
.rank-score { color:#efcd8f; text-align:right; font-size:27px; }

.conversation { position:absolute; inset: 26px 20px 0; }
.bubble { position:absolute; max-width:620px; min-height:132px; border-radius:34px; padding:30px 34px; color:#eef7f2; font-size:30px; line-height:1.22; font-weight:850; }
.bubble.a { left:20px; top:20px; border-bottom-left-radius:10px; }
.bubble.b { right:20px; top:210px; border-bottom-right-radius:10px; color:#10161d; background:#dfe9bf; }
.bubble.c { left:20px; top:430px; border-bottom-left-radius:10px; }
.bubble.d { right:20px; top:640px; border-bottom-right-radius:10px; color:#2f7654; }

.evidence-wall { position:absolute; inset: 18px 16px 0; display:grid; grid-template-columns:1fr 1fr; grid-auto-rows:190px; gap:18px; }
.evidence-card { position:relative; border-radius:28px; padding:30px; color:#eef7f2; font-size:32px; line-height:1.12; font-weight:920; }
.evidence-card::before { content:""; position:absolute; left:28px; top:-8px; width:54px; height:16px; border-radius:4px; background:#efcd8f; opacity:.9; }
.evidence-card.big { grid-column:1 / span 2; min-height:230px; color:#dfe9bf; font-size:38px; }

.data-evidence-stack { position:absolute; inset:0; color:#1f2c1f; }
.data-evidence-stack .data-number { position:absolute; left:0; top:28px; font-size:160px; line-height:.92; font-weight:950; color:var(--accent); letter-spacing:0; max-width:900px; }
.data-evidence-stack .data-unit { position:absolute; left:420px; top:116px; right:0; color:#9b6126; font-size:38px; line-height:1.08; font-weight:950; }
.data-evidence-stack .data-lead { position:absolute; left:0; right:0; top:244px; color:#43533c; font-size:34px; line-height:1.18; font-weight:900; }
.data-evidence-stack .data-cards { position:absolute; left:0; right:0; top:366px; display:grid; grid-template-columns:1fr 1fr; gap:18px; }
.data-evidence-stack .data-card { min-height:128px; border-radius:22px; padding:24px 26px; background:#fffdf4; border:2px solid rgba(31,104,71,.18); box-shadow:0 18px 50px rgba(59,49,21,.10); color:#1f2c1f; font-size:29px; line-height:1.16; font-weight:920; word-break:normal; overflow-wrap:break-word; }
.data-evidence-stack .data-card b { display:block; margin-bottom:8px; color:var(--accent); font-size:38px; line-height:1; font-weight:950; }
.data-evidence-stack .data-conclusion { position:absolute; left:8px; right:8px; top:770px; min-height:136px; border-radius:28px; padding:28px 36px; background:var(--accent); color:#fff; display:flex; align-items:center; justify-content:center; text-align:center; font-size:34px; line-height:1.14; font-weight:950; box-shadow:0 26px 62px rgba(31,104,71,.22); }

.before-after-bench { position:absolute; inset:0; }
.before-after-bench .bench-board { position:absolute; left:0; right:0; top:44px; display:grid; grid-template-columns:1fr 1fr; gap:24px; }
.before-after-bench .bench-col { min-height:660px; border-radius:30px; padding:34px 30px; background:#fffdf4; border:2px solid rgba(31,104,71,.18); box-shadow:0 24px 62px rgba(59,49,21,.12); color:#1f2c1f; }
.before-after-bench .bench-old { background:#fff7ed; border-color:rgba(155,97,38,.24); }
.before-after-bench .bench-new { background:#f7fbec; border-color:rgba(31,104,71,.24); }
.before-after-bench .bench-label { margin-bottom:28px; color:#9b6126; font-size:33px; line-height:1; font-weight:950; }
.before-after-bench .bench-new .bench-label { color:var(--accent); }
.before-after-bench .bench-point { margin:0 0 22px; padding-left:24px; position:relative; font-size:31px; line-height:1.18; font-weight:950; word-break:normal; overflow-wrap:break-word; }
.before-after-bench .bench-point::before { content:""; position:absolute; left:0; top:.48em; width:9px; height:9px; border-radius:50%; background:currentColor; opacity:.55; }
.before-after-bench .bench-arrow { position:absolute; left:50%; top:342px; transform:translateX(-50%); width:96px; height:96px; border-radius:50%; display:grid; place-items:center; background:#dfeeb3; color:var(--accent); font-size:52px; line-height:1; font-weight:950; box-shadow:0 22px 56px rgba(31,104,71,.16); z-index:2; }
.before-after-bench .bench-caption { position:absolute; left:36px; right:36px; top:758px; min-height:128px; border-radius:26px; padding:28px 34px; background:rgba(255,253,244,.92); border:2px solid rgba(31,104,71,.14); color:#43533c; font-size:30px; line-height:1.18; font-weight:900; }

.reading-margin-notes { position:absolute; inset:0; color:#1f2c1f; }
.reading-margin-notes .reading-quote { position:absolute; left:0; top:118px; width:610px; font-family:var(--display-font); color:#1f2c1f; font-size:55px; line-height:1.2; font-weight:900; }
.reading-margin-notes .reading-note { position:absolute; right:0; top:48px; width:350px; border-radius:28px; padding:30px; background:#fffdf4; border:2px solid rgba(31,104,71,.18); box-shadow:0 24px 64px rgba(59,49,21,.12); color:#1f2c1f; font-size:31px; line-height:1.18; font-weight:900; }
.reading-margin-notes .reading-book { position:absolute; right:14px; top:288px; width:388px; height:520px; border-radius:22px 42px 42px 22px; background:linear-gradient(145deg,#fffdf7,#f3e5c2 72%,#d9ca9e); border:2px solid rgba(31,104,71,.22); box-shadow:0 36px 88px rgba(57,43,18,.18); transform:rotate(3deg); }
.reading-margin-notes .reading-book::before { content:"阅读\\A笔记"; white-space:pre; position:absolute; left:58px; top:72px; color:var(--accent); font-family:var(--display-font); font-size:76px; line-height:1.08; font-weight:900; }
.reading-margin-notes .reading-chip { position:absolute; left:8px; bottom:96px; max-width:720px; border-radius:999px; padding:20px 34px; background:#dfeeb3; color:var(--accent); font-size:32px; line-height:1.08; font-weight:950; transform:rotate(-2deg); }

.anatomy { position:absolute; inset: 16px 20px 0; }
.anatomy-core { position:absolute; left:230px; top:180px; width:450px; height:300px; border-radius:44px; display:flex; align-items:center; justify-content:center; text-align:center; color:#dfe9bf; font-size:44px; line-height:1.1; font-weight:950; }
.anatomy-label { position:absolute; width:300px; min-height:120px; border-radius:28px; padding:24px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size:27px; line-height:1.15; font-weight:900; }
.anatomy-label.l1 { left:0; top:34px; } .anatomy-label.l2 { right:0; top:34px; } .anatomy-label.l3 { left:0; top:560px; } .anatomy-label.l4 { right:0; top:560px; }

.scorecard { position:absolute; inset: 28px 24px 0; display:grid; grid-template-columns:1fr 1fr; grid-template-rows:220px 220px 220px; gap:20px; }
.score-item { border-radius:30px; padding:30px; color:#eef7f2; display:flex; flex-direction:column; justify-content:space-between; }
.score-title { font-size:35px; line-height:1.1; font-weight:940; }
.score-bar { height:14px; border-radius:99px; background:rgba(238,247,242,.12); overflow:hidden; }
.score-fill { height:100%; width:var(--score); background:linear-gradient(90deg,#2f7654,#dfe9bf,#efcd8f); }

.mythfact { position:absolute; inset: 30px 22px 0; display:grid; grid-template-rows:1fr 1fr; gap:26px; }
.myth, .fact { border-radius:38px; padding:46px; display:grid; grid-template-columns:130px 1fr; align-items:center; gap:30px; color:#eef7f2; font-size:38px; line-height:1.18; font-weight:950; }
.badge-soft { width:108px; height:108px; border-radius:50%; display:flex; align-items:center; justify-content:center; background:#efcd8f; color:#10161d; font-size:38px; font-weight:950; }
.fact .badge-soft { background:#dfe9bf; }

.pyramid { position:absolute; inset: 32px 52px 0; }
.pyramid-level { position:absolute; left:50%; transform:translateX(-50%); height:130px; border-radius:28px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size:30px; line-height:1.12; font-weight:930; }
.pyramid-level.p1 { top:0; width:320px; color:#10161d; background:#dfe9bf; } .pyramid-level.p2 { top:150px; width:470px; } .pyramid-level.p3 { top:300px; width:620px; } .pyramid-level.p4 { top:450px; width:770px; } .pyramid-level.p5 { top:600px; width:900px; }

.canvas-grid { position:absolute; inset: 18px 18px 0; display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1.1fr .9fr 1fr; gap:18px; }
.canvas-cell { border-radius:30px; padding:28px; color:#eef7f2; font-size:28px; line-height:1.18; font-weight:900; }
.canvas-cell b { display:block; color:#2f7654; font-size:18px; letter-spacing:.1em; margin-bottom:18px; }
.canvas-cell.wide { grid-column:1 / span 2; }

.calendar { position:absolute; inset: 24px 28px 0; display:grid; grid-template-columns:repeat(3, 1fr); grid-auto-rows:180px; gap:20px; }
.day-card { border-radius:28px; padding:26px; color:#eef7f2; font-size:27px; line-height:1.16; font-weight:900; }
.day-card b { display:block; color:#efcd8f; font-size:22px; margin-bottom:16px; }

.spotlight { position:absolute; inset: 0; }
.spotlight-main { position:absolute; left:80px; right:80px; top:148px; min-height:430px; border-radius:999px; display:flex; align-items:center; justify-content:center; text-align:center; padding:60px; color:#10161d; background:#dfe9bf; box-shadow:0 0 80px rgba(47,118,84,.16); font-size:56px; line-height:1.12; font-weight:950; }
.spotlight-side { position:absolute; left:130px; right:130px; top:670px; min-height:130px; border-radius:32px; display:flex; align-items:center; justify-content:center; text-align:center; color:#eef7f2; font-size:31px; line-height:1.18; font-weight:900; }

.workflow-device { position:absolute; inset:0; }
.workflow-focus {
  position:absolute; left:84px; right:84px; top:6px; height:120px;
  border:4px solid #162116;
  background:#dfe9bf;
  border-radius:34px;
  box-shadow:10px 10px 0 rgba(22,33,22,.10);
}
.workflow-focus::before {
  content:"输入：文章 / 选题 / 项目";
  position:absolute; inset:0;
  display:flex; align-items:center; justify-content:center;
  color:#162116; font-size:34px; line-height:1.08; font-weight:950;
  background:transparent; border:0; box-shadow:none;
}
.workflow-focus::after {
  content:"";
  position:absolute; left:50%; top:120px; width:6px; height:80px;
  margin-left:-3px; background:#c6863e; border-radius:99px;
}
.workflow-node {
  position:absolute; width:250px; height:142px; border-radius:32px;
  display:flex; flex-direction:column; align-items:center; justify-content:center;
  color:#162116; font-size:34px; line-height:1.08; font-weight:950;
  padding:16px 18px; text-align:center; overflow:hidden;
}
.workflow-node b { color:#c6863e; font-size:26px; margin-bottom:10px; }
.workflow-node.n1 { left:24px; top:220px; }
.workflow-node.n2 { left:330px; top:220px; }
.workflow-node.n3 { right:24px; top:220px; }
.workflow-node.n4 { left:24px; top:520px; }
.workflow-node.n5 { left:330px; top:520px; }
.workflow-node.n6 { right:24px; top:520px; }
.workflow-line { position:absolute; height:8px; background:#c6863e; border-radius:99px; transform-origin:left center; }
.workflow-line::after {
  content:""; position:absolute; right:-14px; top:-16px;
  border-left:30px solid #c6863e; border-top:20px solid transparent; border-bottom:20px solid transparent;
}
.paper-table { position:absolute; inset:0; }
.paper-sheet {
  position:absolute; left:30px; right:30px; top:10px; min-height:780px;
  border:5px solid #162116; border-radius:42px 36px 46px 38px;
  background:#fffdf3; box-shadow:16px 16px 0 rgba(22,33,22,.12);
  transform:rotate(.8deg); padding:50px 54px;
}
.paper-sheet::after {
  content:""; position:absolute; right:30px; top:-33px; width:60px; height:60px;
  border-radius:50%; background:#c6863e; border:5px solid #162116;
}
.paper-title { color:#2f7654; font-size:50px; line-height:1; font-weight:950; margin:0 0 30px; }
.paper-row {
  display:grid; grid-template-columns:250px 1fr; gap:32px; align-items:center;
  min-height:102px; border-bottom:3px solid rgba(22,33,22,.12);
}
.paper-row b { color:#162116; font-size:34px; line-height:1.08; }
.paper-row span { color:rgba(22,33,22,.62); font-size:31px; line-height:1.14; font-weight:900; }
.paper-arrow {
  position:absolute; left:-20px; top:610px; width:132px; height:8px; background:#c6863e; border-radius:99px;
}
.paper-arrow::after {
  content:""; position:absolute; right:-16px; top:-17px;
  border-left:34px solid #c6863e; border-top:21px solid transparent; border-bottom:21px solid transparent;
}

.risk-grid { position:absolute; inset:30px 20px 0; display:grid; grid-template-columns:1fr 1fr; gap:24px; }
.risk-card { position:relative; min-height:292px; border:5px solid #162116; border-radius:34px; background:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.10); padding:88px 30px 30px; display:flex; align-items:center; justify-content:center; text-align:center; color:#162116; font-size:44px; line-height:1.08; font-weight:950; }
.risk-card::before { content:attr(data-index); position:absolute; left:28px; top:24px; width:46px; height:46px; border-radius:50%; background:#c6863e; color:#fffdf3; display:grid; place-items:center; font-size:24px; font-weight:950; }
.risk-card:nth-child(2n)::before { background:#2f7654; }
.risk-card:nth-child(4) { background:#f7fbec; }
.template-matrix { position:absolute; inset:10px 12px 0; display:grid; grid-template-columns:1.12fr 1fr 1fr 1fr; grid-template-rows:84px repeat(4, 1fr); gap:14px; }
.matrix-cell { border:4px solid #162116; border-radius:24px; background:#fffdf3; box-shadow:7px 7px 0 rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:16px; color:#162116; font-size:31px; line-height:1.08; font-weight:950; }
.matrix-cell.head { background:#dfe9bf; color:#2f7654; font-size:27px; }
.matrix-cell.family { color:#9b6a32; background:#fff7e4; }
.template-matrix .mark { width:26px; height:26px; border-radius:50%; background:#2f7654; box-shadow:0 0 0 8px rgba(47,118,84,.10); }
.semantic-router { position:absolute; inset:10px 12px 0; }
.semantic-root { position:absolute; left:118px; right:118px; top:0; height:126px; border:5px solid #162116; border-radius:36px; background:#dfe9bf; box-shadow:10px 10px 0 rgba(22,33,22,.10); display:flex; align-items:center; justify-content:center; color:#2f7654; font-size:42px; line-height:1.08; font-weight:950; }
.semantic-grid { position:absolute; left:0; right:0; top:190px; display:grid; grid-template-columns:1fr 1fr; gap:22px; }
.semantic-card { min-height:180px; border:5px solid #162116; border-radius:32px; background:#fffdf3; box-shadow:10px 10px 0 rgba(22,33,22,.09); padding:28px; color:#162116; }
.semantic-card b { display:block; color:#9b6a32; font-size:28px; line-height:1.08; margin-bottom:18px; }
.semantic-card span { display:block; color:#162116; font-size:38px; line-height:1.08; font-weight:950; }
.semantic-card:nth-child(2n) b { color:#2f7654; }
.task-cards { position:absolute; inset:0; }
.task-hero { position:absolute; left:0; right:0; top:0; min-height:190px; border:5px solid #162116; border-radius:38px; background:#2f7654; box-shadow:12px 12px 0 rgba(22,33,22,.12); color:#fffdf3; display:flex; align-items:center; justify-content:center; text-align:center; padding:34px 56px; font-size:46px; line-height:1.10; font-weight:950; }
.task-grid { position:absolute; left:0; right:0; top:250px; display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.task-card { min-height:165px; border:5px solid #162116; border-radius:32px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); padding:26px; color:#162116; }
.task-card b { display:block; color:#9b6a32; font-size:24px; line-height:1; margin-bottom:14px; }
.task-card span { display:block; font-size:35px; line-height:1.08; font-weight:950; }
.task-card:nth-child(2n) b { color:#2f7654; }
.storyboard-chain { position:absolute; inset:18px 24px 0; }
.chain-card { position:absolute; left:60px; right:60px; min-height:132px; border:5px solid #162116; border-radius:34px; background:#fffdf3; box-shadow:10px 10px 0 rgba(22,33,22,.09); display:grid; grid-template-columns:78px 1fr; align-items:center; gap:20px; padding:24px 34px; color:#162116; }
.chain-card b { width:58px; height:58px; border-radius:50%; display:grid; place-items:center; background:#dfe9bf; color:#2f7654; font-size:24px; font-weight:950; }
.chain-card strong { display:block; font-size:42px; line-height:1.08; font-weight:950; }
.chain-card small { display:block; margin-top:8px; color:rgba(22,33,22,.58); font-size:23px; line-height:1.12; font-weight:850; }
.chain-card.c1 { top:0; }
.chain-card.c2 { top:195px; }
.chain-card.c3 { top:390px; }
.chain-card.c4 { top:585px; }
.chain-line { position:absolute; left:50%; top:128px; bottom:110px; width:6px; margin-left:-3px; background:#c6863e; border-radius:99px; }
.summary-roles { position:absolute; inset:0; }
.summary-claim { position:absolute; left:0; right:0; top:10px; min-height:280px; border:5px solid #162116; border-radius:42px; background:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.10); display:flex; align-items:center; justify-content:center; text-align:center; padding:42px 54px; color:#2f7654; font-size:52px; line-height:1.12; font-family:var(--display-font); font-weight:950; }
.role-strip { position:absolute; left:0; right:0; top:340px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:16px; }
.role-card { min-height:118px; border:5px solid #162116; border-radius:28px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px; color:#162116; font-size:28px; line-height:1.08; font-weight:950; }
.role-card:nth-child(2) { background:#dfe9bf; color:#2f7654; }
.summary-action { position:absolute; left:70px; right:70px; top:650px; min-height:104px; border:5px solid #162116; border-radius:34px; background:#2f7654; color:#fffdf3; box-shadow:10px 10px 0 rgba(22,33,22,.10); display:flex; align-items:center; justify-content:center; text-align:center; padding:24px; font-size:32px; line-height:1.10; font-weight:950; }

.creative-data-poster { position:absolute; inset:0; color:#162116; }
.creative-data-poster .poster-number { position:absolute; left:4px; top:0; font-size:150px; line-height:.92; font-weight:950; color:#2f7654; letter-spacing:0; font-family:var(--display-font); max-width:900px; }
.creative-data-poster .poster-number.poster-text-number { left:0; right:0; top:34px; font-size:96px; line-height:.96; text-align:center; }
.creative-data-poster .poster-unit { position:absolute; left:410px; top:76px; right:0; max-width:none; color:#9b6a32; font-size:38px; line-height:1.08; font-weight:950; }
.creative-data-poster .poster-claim { position:absolute; left:0; right:0; top:218px; min-height:120px; display:flex; align-items:center; color:#162116; font-size:39px; line-height:1.15; font-weight:950; }
.creative-data-poster .poster-stack { position:absolute; left:0; right:0; top:356px; display:grid; grid-template-columns:1fr 1fr; gap:16px; }
.creative-data-poster .poster-chip { min-height:116px; border:4px solid #162116; border-radius:24px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.10); padding:20px 24px; color:#162116; font-size:27px; line-height:1.12; font-weight:950; word-break:normal; overflow-wrap:break-word; }
.creative-data-poster .poster-chip b { display:block; color:#2f7654; font-size:36px; line-height:1; margin-bottom:8px; }
.creative-data-poster .poster-bottom { position:absolute; left:28px; right:28px; top:742px; min-height:128px; border:5px solid #162116; border-radius:34px; background:#2f7654; color:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:24px 34px; font-size:31px; line-height:1.14; font-weight:950; }
.creative-data-poster.variant-b .poster-number { top:34px; transform:rotate(-3deg); }
.creative-data-poster.variant-b .poster-claim { left:210px; top:290px; right:18px; font-size:39px; }
.creative-data-poster.variant-b .poster-stack { top:430px; transform:rotate(1deg); }
.creative-data-poster.variant-c .poster-number { left:50%; transform:translateX(-50%); top:24px; text-align:center; }
.creative-data-poster.variant-c .poster-number.poster-text-number { left:0; right:0; transform:none; top:46px; text-align:center; }
.creative-data-poster.variant-c .poster-unit { left:0; right:0; top:194px; max-width:none; text-align:center; }
.creative-data-poster.variant-c .poster-claim { top:250px; text-align:center; justify-content:center; }
.creative-data-poster.variant-c .poster-stack { top:418px; }
.creative-data-poster.variant-c .poster-bottom { top:766px; }

.creative-research-card { position:absolute; inset:0; color:#162116; }
.creative-research-card .source-card { position:absolute; left:18px; right:18px; top:16px; min-height:392px; border:5px solid #162116; border-radius:42px; background:#fffdf3; box-shadow:14px 14px 0 rgba(22,33,22,.11); padding:44px 48px; transform:rotate(-1deg); }
.creative-research-card .source-label { display:inline-flex; align-items:center; min-height:46px; padding:0 22px; border-radius:999px; background:#dfe9bf; color:#2f7654; border:3px solid #162116; font-size:24px; line-height:1; font-weight:950; }
.creative-research-card .source-title { margin-top:30px; color:#162116; font-family:var(--display-font); font-size:62px; line-height:1.08; font-weight:950; }
.creative-research-card .source-why { position:absolute; left:54px; right:54px; top:460px; display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.creative-research-card .source-note { min-height:150px; border:4px solid #162116; border-radius:28px; background:#fff8e4; box-shadow:8px 8px 0 rgba(22,33,22,.08); padding:26px; color:#162116; font-size:31px; line-height:1.12; font-weight:950; }
.creative-research-card .source-url { position:absolute; left:80px; right:80px; top:775px; min-height:88px; border:4px solid #162116; border-radius:999px; background:#2f7654; color:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.11); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px 28px; font-size:28px; line-height:1.08; font-weight:950; overflow-wrap:anywhere; }
.creative-research-card.variant-b .source-card { top:40px; transform:rotate(2deg); background:#f7fbec; }
.creative-research-card.variant-b .source-why { top:492px; left:24px; right:24px; }
.creative-research-card.variant-c .source-card { left:56px; right:56px; top:6px; min-height:440px; text-align:center; }
.creative-research-card.variant-c .source-why { grid-template-columns:1fr; top:500px; }

.creative-method-notebook { position:absolute; inset:0; color:#162116; }
.creative-method-notebook .notebook-sheet { position:absolute; left:24px; right:24px; top:0; min-height:850px; border:5px solid #162116; border-radius:42px 34px 46px 38px; background:#fffdf3; box-shadow:16px 16px 0 rgba(22,33,22,.12); padding:46px 48px; }
.creative-method-notebook .notebook-sheet::before { content:""; position:absolute; left:36px; top:0; bottom:0; width:6px; background:repeating-linear-gradient(180deg,#2f7654 0 24px,transparent 24px 54px); opacity:.22; }
.creative-method-notebook .notebook-title { margin-left:30px; color:#2f7654; font-family:var(--display-font); font-size:52px; line-height:1.05; font-weight:950; margin-bottom:28px; }
.creative-method-notebook .method-row { margin-left:30px; min-height:104px; display:grid; grid-template-columns:64px 1fr; gap:22px; align-items:center; border-top:3px solid rgba(22,33,22,.10); color:#162116; font-size:36px; line-height:1.08; font-weight:950; }
.creative-method-notebook .method-row b { width:52px; height:52px; border-radius:50%; display:grid; place-items:center; background:#dfe9bf; color:#2f7654; border:3px solid #162116; font-size:23px; }
.creative-method-notebook .notebook-pin { position:absolute; right:42px; top:-28px; width:64px; height:64px; border-radius:50%; background:#c6863e; border:5px solid #162116; }
.creative-method-notebook.variant-b .notebook-sheet { transform:rotate(.8deg); }
.creative-method-notebook.variant-b .method-row { grid-template-columns:1fr; min-height:92px; }
.creative-method-notebook.variant-b .method-row b { display:none; }
.creative-method-notebook.variant-c .notebook-title { font-size:46px; }
.creative-method-notebook.variant-c .method-row { font-size:34px; }

.creative-relationship-map { position:absolute; inset:0; color:#162116; }
.creative-relationship-map .rel-center { position:absolute; left:50%; top:260px; width:330px; min-height:188px; transform:translateX(-50%); border:5px solid #162116; border-radius:44px; background:#2f7654; color:#fffdf3; box-shadow:14px 14px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:30px; font-size:42px; line-height:1.08; font-weight:950; z-index:2; }
.creative-relationship-map .rel-node { position:absolute; width:285px; min-height:118px; border:5px solid #162116; border-radius:32px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); display:flex; align-items:center; justify-content:center; text-align:center; padding:22px; color:#162116; font-size:31px; line-height:1.08; font-weight:950; }
.creative-relationship-map .rel-node.n1 { left:18px; top:52px; }
.creative-relationship-map .rel-node.n2 { right:18px; top:52px; }
.creative-relationship-map .rel-node.n3 { left:18px; top:612px; }
.creative-relationship-map .rel-node.n4 { right:18px; top:612px; }
.creative-relationship-map .rel-line { position:absolute; left:50%; top:358px; width:360px; height:5px; background:#c6863e; border-radius:99px; transform-origin:left center; opacity:.9; }
.creative-relationship-map .l1 { transform:rotate(-134deg); }
.creative-relationship-map .l2 { transform:rotate(-46deg); }
.creative-relationship-map .l3 { transform:rotate(134deg); }
.creative-relationship-map .l4 { transform:rotate(46deg); }
.creative-relationship-map.variant-b .rel-center { top:80px; }
.creative-relationship-map.variant-b .rel-node.n1 { top:360px; left:42px; }
.creative-relationship-map.variant-b .rel-node.n2 { top:360px; right:42px; }
.creative-relationship-map.variant-b .rel-node.n3 { top:610px; left:90px; }
.creative-relationship-map.variant-b .rel-node.n4 { top:610px; right:90px; }

.creative-quote-editorial { position:absolute; inset:0; color:#162116; }
.creative-quote-editorial .editorial-label { position:absolute; left:28px; top:34px; color:#9b6a32; font-size:24px; line-height:1; font-weight:950; letter-spacing:.08em; }
.creative-quote-editorial .editorial-quote { position:absolute; left:22px; right:22px; top:120px; min-height:430px; color:#162116; font-family:var(--display-font); font-size:68px; line-height:1.08; font-weight:950; }
.creative-quote-editorial .editorial-mark { position:absolute; right:20px; top:0; color:rgba(47,118,84,.16); font-family:Georgia,serif; font-size:260px; line-height:1; }
.creative-quote-editorial .editorial-foot { position:absolute; left:56px; right:56px; top:650px; min-height:132px; border-left:8px solid #2f7654; padding:22px 0 22px 34px; color:rgba(22,33,22,.66); font-size:33px; line-height:1.18; font-weight:900; }
.creative-quote-editorial.variant-b .editorial-quote { top:80px; font-size:76px; transform:rotate(-1.2deg); }
.creative-quote-editorial.variant-c .editorial-quote { text-align:center; top:150px; }
.creative-quote-editorial.variant-c .editorial-foot { text-align:center; border-left:0; border-top:6px solid #2f7654; padding:28px 10px 0; }

.ppt-workflow-track { position:absolute; inset:0; color:#162116; }
.ppt-track-title { position:absolute; left:0; right:0; top:0; min-height:150px; display:flex; align-items:center; color:#162116; font-family:var(--display-font); font-size:54px; line-height:1.08; font-weight:950; }
.ppt-track-rail { position:absolute; left:58px; right:58px; top:392px; height:8px; border-radius:99px; background:#c6863e; }
.ppt-track-grid { position:absolute; left:0; right:0; top:208px; height:520px; }
.ppt-track-node { position:absolute; width:205px; min-height:146px; border:5px solid #162116; border-radius:30px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); padding:22px 18px; text-align:center; color:#162116; }
.ppt-track-node b { display:block; color:#2f7654; font-size:24px; line-height:1; margin-bottom:14px; font-weight:950; }
.ppt-track-node span { display:block; font-size:28px; line-height:1.08; font-weight:950; }
.ppt-track-node.n1 { left:0; top:0; } .ppt-track-node.n2 { left:230px; top:155px; } .ppt-track-node.n3 { left:460px; top:0; } .ppt-track-node.n4 { right:0; top:155px; }
.ppt-track-node.n5 { left:0; top:350px; } .ppt-track-node.n6 { left:230px; top:505px; } .ppt-track-node.n7 { left:460px; top:350px; } .ppt-track-node.n8 { right:0; top:505px; }

.motion-board { position:absolute; inset:0; color:#162116; }
.motion-board-title { position:absolute; left:0; right:0; top:0; min-height:150px; color:#162116; font-size:54px; line-height:1.08; font-family:var(--display-font); font-weight:950; }
.motion-axis { position:absolute; left:60px; right:60px; top:410px; height:7px; border-radius:99px; background:#2f7654; }
.motion-events { position:absolute; left:0; right:0; top:210px; height:420px; }
.motion-event { position:absolute; width:170px; min-height:170px; border:5px solid #162116; border-radius:34px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); padding:22px 18px; text-align:center; }
.motion-event b { display:inline-flex; min-height:42px; padding:0 18px; border-radius:999px; align-items:center; justify-content:center; background:#dfe9bf; color:#2f7654; border:3px solid #162116; font-size:22px; line-height:1; font-weight:950; margin-bottom:18px; }
.motion-event span { display:block; color:#162116; font-size:28px; line-height:1.08; font-weight:950; }
.motion-event.e1 { left:0; top:0; } .motion-event.e2 { left:190px; top:198px; } .motion-event.e3 { left:380px; top:0; } .motion-event.e4 { left:570px; top:198px; } .motion-event.e5 { right:0; top:0; }
.motion-hold { position:absolute; left:110px; right:110px; top:700px; min-height:110px; border:5px solid #162116; border-radius:34px; background:#2f7654; color:#fffdf3; box-shadow:10px 10px 0 rgba(22,33,22,.10); display:flex; align-items:center; justify-content:center; text-align:center; padding:22px 34px; font-size:32px; line-height:1.12; font-weight:950; }

.taxonomy-board { position:absolute; inset:0; color:#162116; }
.taxonomy-title { position:absolute; left:0; right:0; top:0; min-height:130px; display:flex; align-items:center; color:#162116; font-size:52px; line-height:1.08; font-family:var(--display-font); font-weight:950; }
.taxonomy-grid { position:absolute; left:0; right:0; top:170px; display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.taxonomy-cell { min-height:168px; border:5px solid #162116; border-radius:32px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); padding:24px 26px; color:#162116; }
.taxonomy-cell b { display:block; color:#9b6a32; font-size:24px; line-height:1; margin-bottom:16px; font-weight:950; }
.taxonomy-cell span { display:block; font-size:33px; line-height:1.08; font-weight:950; }
.taxonomy-cell.c2, .taxonomy-cell.c5 { background:#dfe9bf; }
.taxonomy-cell.c2 b, .taxonomy-cell.c5 b { color:#2f7654; }
.taxonomy-cell.c4 { background:#fff7e4; }

.ppt-bench .bench-col { background:#fffdf3; }
.ppt-bench .bench-old { transform:rotate(-1.2deg); }
.ppt-bench .bench-new { transform:rotate(1.2deg); }
.ppt-bench .bench-label { color:#2f7654; }
.ppt-bench .bench-point { color:#162116; }

.caption-bar {
  position:absolute; left:92px; right:92px; bottom:96px; min-height:74px;
  border:4px solid #162116; border-radius:0;
  background:#2f7654; color:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.12);
  display:flex; align-items:center; justify-content:center; gap:18px; text-align:center;
  padding:14px 28px; font-size:30px; line-height:1.12; font-weight:900;
  z-index:20;
}
.caption-kicker {
  flex:0 0 auto; padding:7px 12px; border:2px solid rgba(255,253,243,.8);
  font-size:18px; line-height:1; letter-spacing:0; font-weight:900;
}
.caption-bar span:last-child {
  min-width:0;
}

.top-note {
  position:absolute !important; left:92px !important; right:92px !important; top:270px !important;
  min-height:44px !important; display:grid !important; grid-template-columns:18px 1fr !important;
  gap:20px !important; align-items:start !important;
}
.top-note .text { color:#354333 !important; font-size:27px !important; line-height:1.24 !important; font-weight:850 !important; }
.top-note .bar { width:5px !important; min-height:36px !important; background:#c6863e !important; border-radius:99px !important; }

.frame .stage, .frame.title-owned .stage {
  top:380px !important;
  bottom:250px !important;
}

.ppt-workflow-track { transform:scale(1.12); transform-origin:center top; }
.ppt-track-title { display:none; }
.ppt-track-grid { top:40px; height:670px; }
.ppt-track-rail { top:360px; left:28px; right:28px; }
.ppt-track-node { width:250px; min-height:172px; padding:26px 22px; }
.ppt-track-node span { font-size:32px; }
.ppt-track-node.n1 { left:0; top:0; } .ppt-track-node.n2 { left:310px; top:140px; } .ppt-track-node.n3 { right:0; top:0; }
.ppt-track-node.n4 { left:0; top:360px; } .ppt-track-node.n5 { left:310px; top:500px; } .ppt-track-node.n6 { right:0; top:360px; }
.ppt-track-node.n7, .ppt-track-node.n8 { display:none; }

.taxonomy-board { transform:scale(1.08); transform-origin:center top; }
.taxonomy-title { display:none; }
.taxonomy-grid { top:10px; gap:24px; }
.taxonomy-cell { min-height:204px; padding:30px; }
.taxonomy-cell b { font-size:26px; }
.taxonomy-cell span { font-size:36px; }

.motion-board { transform:scale(1.08); transform-origin:center top; }
.motion-board-title { display:none; }
.motion-axis { top:380px; }
.motion-events { top:70px; }
.motion-event { width:195px; min-height:190px; }
.motion-event span { font-size:30px; }
.motion-hold { top:640px; min-height:120px; font-size:34px; }

.paper-table { transform:scale(1.08); transform-origin:center top; }
.paper-sheet { top:0; min-height:820px; padding:54px 58px; }
.paper-title { font-size:52px; }
.paper-row { min-height:118px; }
.paper-row b { font-size:38px; }
.paper-row span { font-size:35px; color:#162116; }

.task-cards { transform:scale(1.08); transform-origin:center top; }
.task-hero { min-height:220px; font-size:50px; }
.task-grid { top:285px; gap:24px; }
.task-card { min-height:190px; }
.task-card span { font-size:38px; }

.ppt-bench { transform:scale(1.07); transform-origin:center top; }
.before-after-bench .bench-board { top:20px; gap:32px; }
.before-after-bench .bench-col { min-height:650px; padding:42px 34px; }
.before-after-bench .bench-point { font-size:35px; line-height:1.16; }
.before-after-bench .bench-arrow { top:336px; }

.v2-cover-statement, .v2-flow-orbit, .v2-flow-layers, .v2-flow-roadmap, .v2-production-line,
.v2-compare-board, .v2-tag-wall, .v2-axis-map, .v2-variant-shell, .v2-variant-table, .v2-field-manual,
.v2-guide-manual, .v2-check-board, .v2-task-layout, .v2-summary-map, .v2-summary-quote {
  position:absolute; inset:0; color:#162116;
}
.v2-cover-kicker { color:#9b6a32; font-size:28px; font-weight:950; letter-spacing:.08em; }
.v2-cover-title { position:absolute; left:0; right:0; top:72px; font-family:var(--display-font); font-size:72px; line-height:1.03; font-weight:950; }
.v2-cover-hero { position:absolute; left:0; right:0; top:455px; min-height:150px; border:5px solid #162116; border-radius:40px; background:#2f7654; color:#fffdf3; box-shadow:14px 14px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:28px 42px; font-size:40px; line-height:1.12; font-weight:950; }
.v2-cover-chips { position:absolute; left:0; right:0; top:655px; display:grid; grid-template-columns:1fr 1fr; gap:18px; }
.v2-cover-chips span { min-height:82px; border:4px solid #162116; border-radius:24px; background:#fffdf3; display:flex; align-items:center; justify-content:center; text-align:center; padding:14px; font-size:28px; font-weight:950; box-shadow:7px 7px 0 rgba(22,33,22,.08); }

.v2-orbit-core { position:absolute; left:50%; top:295px; width:330px; min-height:210px; transform:translateX(-50%); border:6px solid #162116; border-radius:54px; background:#2f7654; color:#fffdf3; box-shadow:16px 16px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:30px; font-size:42px; line-height:1.08; font-weight:950; z-index:2; }
.v2-orbit-core::before { content:""; position:absolute; inset:-90px; border:6px solid rgba(47,118,84,.28); border-radius:50%; z-index:-1; }
.v2-orbit-node { position:absolute; width:250px; min-height:130px; border:5px solid #162116; border-radius:32px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); padding:22px; text-align:center; }
.v2-orbit-node b, .v2-production-card b, .v2-road-stop b { display:block; color:#2f7654; font-size:22px; margin-bottom:10px; font-weight:950; }
.v2-orbit-node span, .v2-production-card span, .v2-road-stop span { font-size:31px; line-height:1.08; font-weight:950; }
.v2-orbit-node.o1 { left:0; top:40px; } .v2-orbit-node.o2 { right:0; top:40px; } .v2-orbit-node.o3 { right:10px; top:590px; } .v2-orbit-node.o4 { left:10px; top:590px; } .v2-orbit-node.o5 { left:50%; top:720px; transform:translateX(-50%); }

.v2-layer-hero, .v2-production-hero, .v2-guide-hero, .v2-table-hero, .v2-road-hero { min-height:132px; border:5px solid #162116; border-radius:36px; background:#2f7654; color:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:24px 36px; font-size:42px; line-height:1.08; font-weight:950; }
.v2-layer-row { min-height:132px; margin-top:22px; border:5px solid #162116; border-radius:30px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); display:grid; grid-template-columns:160px 1fr; gap:24px; align-items:center; padding:22px 28px; }
.v2-layer-row b, .v2-table-row b { color:#9b6a32; font-size:30px; font-weight:950; }
.v2-layer-row span, .v2-table-row span { font-size:34px; line-height:1.1; font-weight:950; }
.v2-road-hero { position:absolute; left:0; right:0; top:0; min-height:150px; font-size:40px; }
.v2-road-line { position:absolute; left:42px; right:42px; top:474px; height:10px; border-radius:99px; background:#c6863e; }
.v2-road-stop { position:absolute; width:255px; min-height:176px; border:5px solid #162116; border-radius:34px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); padding:24px 20px; text-align:center; }
.v2-road-stop.r1 { left:0; top:245px; width:275px; min-height:235px; background:#fff7e4; transform:rotate(-1.2deg); }
.v2-road-stop.r2 { left:300px; top:405px; }
.v2-road-stop.r3 { right:300px; top:245px; }
.v2-road-stop.r4 { right:0; top:405px; width:275px; }
.v2-road-stop.r5 { left:50%; top:640px; width:300px; min-height:158px; transform:translateX(-50%); background:#dfe9bf; }
.v2-production-grid { margin-top:24px; display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.v2-production-card { min-height:170px; border:5px solid #162116; border-radius:30px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.09); padding:24px; text-align:center; }

.v2-compare-hero { position:absolute; left:40px; right:40px; top:0; min-height:116px; display:flex; align-items:center; justify-content:center; text-align:center; color:#2f7654; font-size:42px; line-height:1.08; font-family:var(--display-font); font-weight:950; }
.v2-compare-old, .v2-compare-new { position:absolute; top:155px; width:385px; min-height:600px; border:5px solid #162116; border-radius:36px; background:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.10); padding:38px 34px; }
.v2-compare-old { left:0; transform:rotate(-1deg); background:#fff7e8; opacity:.82; }
.v2-compare-new { right:0; transform:rotate(1deg); background:#eef6d6; }
.v2-compare-new-strong .v2-compare-new, .v2-compare-board.new-strong .v2-compare-new { min-height:650px; top:130px; }
.v2-compare-old b, .v2-compare-new b { display:block; margin-bottom:28px; color:#9b6a32; font-size:34px; font-weight:950; }
.v2-compare-new b { color:#2f7654; }
.v2-compare-old p, .v2-compare-new p { margin:0 0 24px; font-size:34px; line-height:1.12; font-weight:950; }
.v2-compare-arrow { position:absolute; left:50%; top:420px; width:86px; height:86px; transform:translateX(-50%); border:5px solid #162116; border-radius:50%; background:#dfe9bf; color:#2f7654; display:grid; place-items:center; font-size:48px; font-weight:950; z-index:3; }

.v2-tag-hero, .v2-axis-title { min-height:132px; border:5px solid #162116; border-radius:36px; background:#2f7654; color:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:24px 36px; font-size:42px; font-weight:950; }
.v2-tag-chip { position:absolute; min-height:118px; border:5px solid #162116; border-radius:999px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.09); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px 28px; font-size:32px; line-height:1.08; font-weight:950; }
.v2-tag-chip.t1 { left:0; top:190px; width:340px; } .v2-tag-chip.t2 { right:0; top:210px; width:330px; background:#dfe9bf; } .v2-tag-chip.t3 { left:80px; top:370px; width:360px; } .v2-tag-chip.t4 { right:70px; top:410px; width:330px; } .v2-tag-chip.t5 { left:0; top:590px; width:350px; background:#fff7e4; } .v2-tag-chip.t6 { right:0; top:610px; width:350px; }
.v2-axis-map { padding-top:0; }
.v2-axis-x, .v2-axis-y { position:absolute; background:#c6863e; border-radius:99px; }
.v2-axis-x { left:70px; right:70px; top:500px; height:8px; }
.v2-axis-y { left:50%; top:200px; bottom:80px; width:8px; }
.v2-axis-point { position:absolute; width:250px; min-height:130px; border:5px solid #162116; border-radius:30px; background:#fffdf3; box-shadow:9px 9px 0 rgba(22,33,22,.09); display:flex; align-items:center; justify-content:center; text-align:center; padding:20px; font-size:30px; font-weight:950; }
.v2-axis-point.p1 { left:0; top:215px; } .v2-axis-point.p2 { right:0; top:240px; } .v2-axis-point.p3 { left:60px; top:590px; } .v2-axis-point.p4 { right:60px; top:615px; } .v2-axis-point.p5 { left:50%; top:405px; transform:translateX(-50%); background:#dfe9bf; }
.v2-variant-shell { display:flex; flex-direction:column; gap:22px; }
.v2-variant-hero { min-height:112px; border:5px solid #162116; border-radius:34px; background:#2f7654; color:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:20px 34px; font-size:36px; line-height:1.1; font-weight:950; }
.v2-variant-table { flex:1; min-height:610px; display:grid; grid-template-columns:1.08fr 1fr 1fr 1fr; grid-template-rows:72px repeat(4, 1fr); gap:12px; }
.v2-variant-cell { border:4px solid #162116; border-radius:22px; background:#fffdf3; box-shadow:6px 6px 0 rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:14px; font-size:25px; line-height:1.08; font-weight:950; }
.v2-variant-cell.head { background:#dfe9bf; color:#2f7654; font-size:24px; }
.v2-variant-cell.family { background:#fff7e4; color:#9b6a32; font-size:29px; }
.v2-variant-cell b { font-size:24px; line-height:1.08; font-weight:950; }

.v2-field-manual { transform:rotate(.5deg); }
.v2-table-row { min-height:108px; border-bottom:3px solid rgba(22,33,22,.14); display:grid; grid-template-columns:150px 1fr; gap:24px; align-items:center; background:#fffdf3; padding:0 22px; }
.v2-table-row:nth-child(2n) { background:#f7fbec; }
.v2-guide-hero { min-height:162px; font-size:40px; padding:28px 40px; }
.v2-guide-manual .v2-manual-step { min-height:108px; margin-top:16px; border:5px solid #162116; border-radius:30px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.09); display:grid; grid-template-columns:74px 1fr; gap:20px; align-items:center; padding:18px 26px; }
.v2-manual-step b, .v2-check-tile b, .v2-task-card b { color:#2f7654; font-size:26px; font-weight:950; }
.v2-manual-step span, .v2-check-tile span, .v2-task-card span { font-size:31px; line-height:1.08; font-weight:950; }
.v2-check-grid, .v2-task-cluster { margin-top:24px; display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.v2-check-tile, .v2-task-card { min-height:152px; border:5px solid #162116; border-radius:30px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.09); padding:22px; }
.v2-check-tile.primary, .v2-task-card.primary { grid-column:span 2; min-height:168px; background:#fff7e4; display:grid; grid-template-columns:86px 1fr; align-items:center; gap:20px; }
.v2-check-tile.primary span, .v2-task-card.primary span { font-size:36px; }
.v2-check-tile.primary b, .v2-task-card.primary b { font-size:34px; }
.v2-check-tile:nth-child(2n), .v2-task-card:nth-child(2n) { background:#f4f8e7; }
.v2-check-tile:nth-child(3n), .v2-task-card:nth-child(3n) { background:#fff7e4; }
.v2-guide-stamp { position:absolute; left:40px; right:40px; bottom:12px; min-height:104px; border:5px solid #162116; border-radius:999px; background:#dfe9bf; color:#2f7654; box-shadow:9px 9px 0 rgba(22,33,22,.10); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px 34px; font-size:31px; line-height:1.1; font-weight:950; }

.v2-summary-core, .v2-summary-big { position:absolute; left:0; right:0; top:20px; min-height:300px; border:6px solid #162116; border-radius:46px; background:#fffdf3; color:#2f7654; box-shadow:14px 14px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:42px 56px; font-family:var(--display-font); font-size:58px; line-height:1.08; font-weight:950; }
.v2-role-cloud { position:absolute; left:0; right:0; top:380px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:18px; }
.v2-role-pill { min-height:108px; border:5px solid #162116; border-radius:999px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px; font-size:29px; line-height:1.08; font-weight:950; }
.v2-role-pill:nth-child(2n) { background:#dfe9bf; color:#2f7654; }
.v2-summary-quote .v2-summary-big { top:0; min-height:360px; background:#162116; color:#fffdf3; font-size:68px; border-radius:52px; }
.v2-summary-foot { position:absolute; left:40px; right:40px; top:395px; min-height:105px; border-left:8px solid #c6863e; padding:18px 28px; font-size:34px; line-height:1.16; font-weight:950; }
.v2-summary-pill-grid { position:absolute; left:0; right:0; top:545px; display:grid; grid-template-columns:1fr 1fr; gap:18px; }
.v2-summary-pill { min-height:105px; border:5px solid #162116; border-radius:28px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.09); display:flex; align-items:center; justify-content:center; text-align:center; padding:16px 20px; color:#162116; font-size:29px; line-height:1.08; font-weight:950; }
.v2-summary-pill:nth-child(2n) { background:#dfe9bf; color:#2f7654; }

.metaphor-open-book, .metaphor-boundary, .metaphor-editorial, .metaphor-constellation, .metaphor-mobile-poster, .metaphor-quote-lock {
  position:absolute; inset:0; color:#162116;
}
.metaphor-open-book .book-sheet { position:absolute; left:0; right:0; top:72px; height:650px; border-radius:30px; background:#fffdf8; box-shadow:0 28px 70px rgba(22,33,22,.12); display:grid; grid-template-columns:1fr 16px 1fr; overflow:hidden; }
.book-page { position:relative; padding:70px 58px; }
.book-fold { background:linear-gradient(90deg,rgba(22,33,22,.04),rgba(22,33,22,.18),rgba(22,33,22,.04)); }
.book-mark { color:#d8e3bf; font-family:Georgia,serif; font-size:104px; line-height:.7; }
.book-quote { margin-top:65px; color:#162116; font-family:"KaiTi","STKaiti","SimSun",serif; font-size:48px; line-height:1.18; font-weight:700; }
.book-underline { position:absolute; left:90px; bottom:88px; width:260px; height:5px; border-radius:99px; background:#c6863e; transform:rotate(-2deg); }
.book-note { min-height:112px; margin-bottom:72px; border-left:8px solid #2f7654; border-radius:16px; background:#e8f1cc; display:flex; align-items:center; gap:18px; padding:24px 32px; box-shadow:0 12px 28px rgba(22,33,22,.05); }
.book-note.n2 { margin-left:22px; background:#f7e7bf; border-left-color:#c6863e; }
.book-note b { color:#2f7654; font-size:27px; font-weight:950; }
.book-note span { color:#2f7654; font-size:31px; line-height:1.12; font-weight:950; }

.boundary-hero { position:absolute; left:0; right:140px; top:0; color:#2f7654; font-family:"KaiTi","STKaiti","SimSun",serif; font-size:48px; line-height:1.12; font-weight:700; }
.boundary-spine { position:absolute; left:50%; top:112px; width:8px; height:610px; border-radius:99px; background:linear-gradient(#2f7654,#c6863e); transform:translateX(-50%); }
.boundary-note { position:absolute; width:370px; min-height:220px; border:2px solid rgba(47,118,84,.18); border-radius:24px; background:rgba(255,253,243,.78); box-shadow:0 24px 58px rgba(22,33,22,.10); padding:38px 34px; }
.boundary-note.b1 { left:12px; top:175px; transform:rotate(-2.2deg); }
.boundary-note.b2 { right:12px; top:315px; transform:rotate(1.8deg); }
.boundary-note.b3 { left:170px; top:570px; width:520px; min-height:145px; background:#e6efca; transform:rotate(-.7deg); }
.boundary-note b { display:block; color:#2f7654; font-family:"KaiTi","STKaiti","SimSun",serif; font-size:56px; line-height:1; margin-bottom:24px; font-weight:500; }
.boundary-note span { color:rgba(22,33,22,.68); font-size:31px; line-height:1.23; font-weight:950; }
.boundary-take { position:absolute; left:120px; right:120px; top:765px; min-height:96px; border-radius:18px; background:#dfe9bf; color:#2f7654; box-shadow:0 20px 48px rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px 28px; font-size:33px; line-height:1.1; font-weight:950; }

.editorial-rule { position:absolute; left:36px; top:18px; width:7px; height:720px; border-radius:99px; background:#2f7654; box-shadow:22px 0 0 rgba(47,118,84,.06); }
.editorial-statement { position:absolute; left:86px; top:35px; width:545px; color:#162116; font-family:"KaiTi","STKaiti","SimSun",serif; font-size:76px; line-height:1.04; font-weight:700; }
.editorial-statement::before { content:""; position:absolute; left:-16px; top:-32px; width:150px; height:16px; border-radius:99px; background:#c6863e; transform:rotate(-3deg); }
.editorial-code { position:absolute; left:96px; top:360px; width:420px; margin:0; border-left:8px solid #c6863e; border-radius:0 28px 28px 0; background:#162116; color:#dfe9bf; box-shadow:18px 18px 0 rgba(22,33,22,.08); padding:34px; font-size:30px; line-height:1.22; font-weight:800; }
.editorial-notes { position:absolute; right:0; top:36px; width:320px; display:flex; flex-direction:column; gap:30px; }
.editorial-notes article { border-radius:22px; background:rgba(232,241,204,.9); padding:25px 28px; box-shadow:0 18px 48px rgba(22,33,22,.08); }
.editorial-notes article:nth-child(2) { margin-left:-44px; background:#fff4d8; }
.editorial-notes b { display:block; color:#2f7654; font-size:28px; margin-bottom:10px; font-weight:950; }
.editorial-notes span { color:#38443c; font-size:26px; line-height:1.12; font-weight:950; }
.editorial-tools { position:absolute; left:575px; top:625px; display:flex; gap:10px; transform:rotate(1.5deg); }
.editorial-tools span { padding:10px 16px; border:3px solid #162116; border-radius:999px; background:#fffdf3; color:#2f7654; font-size:22px; font-weight:950; }

.project-dossier { position:absolute; inset:0; color:#162116; }
.project-rail { position:absolute; left:30px; top:26px; width:7px; height:740px; border-radius:999px; background:#2f7654; box-shadow:20px 0 0 rgba(47,118,84,.07); }
.project-kicker { position:absolute; left:62px; top:28px; color:#9b6a32; font-size:24px; line-height:1; font-weight:950; letter-spacing:.08em; }
.project-name { position:absolute; left:62px; top:72px; width:620px; font-family:"Microsoft YaHei UI","Microsoft YaHei",sans-serif; color:#162116; font-size:82px; line-height:.98; font-weight:950; letter-spacing:0; }
.project-name.long { font-size:66px; line-height:.96; width:660px; }
.project-name.xlong { font-size:56px; line-height:.94; width:700px; }
.project-name::after { content:""; position:absolute; left:0; bottom:-24px; width:168px; height:14px; border-radius:99px; background:#c6863e; transform:rotate(-2deg); }
.project-metric { position:absolute; left:62px; top:280px; width:410px; min-height:190px; }
.project-metric b { display:block; color:#2f7654; font-size:122px; line-height:.82; font-weight:950; letter-spacing:0; }
.project-metric span { display:block; margin-top:20px; color:#38443c; font-size:36px; line-height:1.05; font-weight:950; }
.project-repo { position:absolute; left:62px; top:505px; width:500px; margin:0; border-radius:0 30px 30px 0; border-left:9px solid #c6863e; background:#162116; color:#dfe9bf; padding:34px 34px 32px; font-size:28px; line-height:1.25; font-weight:850; box-shadow:18px 18px 0 rgba(22,33,22,.08); }
.project-notes { position:absolute; right:0; top:70px; width:330px; display:flex; flex-direction:column; gap:24px; }
.project-notes article { border-radius:24px; background:#fffdf3; padding:24px 26px; box-shadow:0 20px 52px rgba(22,33,22,.09); border:3px solid rgba(22,33,22,.05); transform:rotate(.6deg); }
.project-notes article:nth-child(2) { margin-left:-54px; background:#e8f1cc; transform:rotate(-1deg); }
.project-notes article:nth-child(3) { margin-left:-12px; background:#fff4d8; transform:rotate(1.2deg); }
.project-notes b { display:block; color:#2f7654; font-size:27px; line-height:1; margin-bottom:12px; font-weight:950; }
.project-notes span { display:block; color:#38443c; font-size:27px; line-height:1.12; font-weight:920; }
.project-chips { position:absolute; left:580px; bottom:72px; right:16px; display:flex; flex-wrap:wrap; justify-content:flex-end; gap:12px; transform:rotate(1deg); }
.project-chips span { max-width:190px; padding:10px 16px; border:3px solid #162116; border-radius:999px; background:#fffdf3; color:#2f7654; font-size:22px; line-height:1.05; font-weight:950; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.project-dossier.variant-b .project-rail { left:auto; right:36px; height:690px; box-shadow:-20px 0 0 rgba(47,118,84,.07); }
.project-dossier.variant-b .project-kicker { left:50px; top:32px; }
.project-dossier.variant-b .project-name { left:50px; top:82px; width:520px; }
.project-dossier.variant-b .project-metric { left:50px; top:330px; }
.project-dossier.variant-b .project-repo { left:50px; top:570px; width:455px; border-left:0; border-right:9px solid #c6863e; border-radius:30px 0 0 30px; }
.project-dossier.variant-b .project-notes { right:78px; top:74px; width:305px; }
.project-dossier.variant-b .project-chips { left:58px; right:auto; bottom:54px; justify-content:flex-start; }
.project-dossier.variant-c .project-rail { left:50%; top:42px; height:650px; transform:translateX(-50%) rotate(1deg); opacity:.55; }
.project-dossier.variant-c .project-kicker { left:52px; top:34px; }
.project-dossier.variant-c .project-name { left:52px; top:82px; width:760px; font-size:66px; }
.project-dossier.variant-c .project-metric { left:52px; top:292px; width:320px; }
.project-dossier.variant-c .project-metric b { font-size:104px; }
.project-dossier.variant-c .project-repo { left:52px; top:540px; width:430px; }
.project-dossier.variant-c .project-notes { right:24px; top:260px; width:360px; gap:20px; }
.project-dossier.variant-c .project-notes article:nth-child(2) { margin-left:-28px; }
.project-dossier.variant-c .project-chips { left:470px; bottom:52px; right:26px; }

.project-art { position:absolute; inset:0; color:#162116; }
.art-kicker { position:absolute; left:42px; top:18px; color:#9b6a32; font-size:22px; line-height:1; font-weight:950; letter-spacing:.10em; }
.art-name { position:absolute; left:42px; top:60px; width:720px; font-family:"Microsoft YaHei UI","Microsoft YaHei",sans-serif; color:#162116; font-size:74px; line-height:.98; font-weight:950; letter-spacing:0; z-index:3; }
.art-name.long { font-size:58px; line-height:.98; width:760px; }
.art-name.xlong { font-size:50px; line-height:.96; width:770px; }
.art-name::after { content:""; position:absolute; left:0; bottom:-18px; width:150px; height:12px; border-radius:99px; background:#c6863e; transform:rotate(-2.5deg); }
.art-hero { position:absolute; left:34px; right:34px; top:215px; height:455px; border:6px solid #162116; border-radius:42px; background:#fffdf3; box-shadow:16px 18px 0 rgba(22,33,22,.10); overflow:hidden; }
.art-metric { position:absolute; left:42px; top:688px; width:270px; min-height:132px; border-left:8px solid #2f7654; padding-left:22px; }
.art-metric b { display:block; color:#2f7654; font-size:72px; line-height:.88; font-weight:950; letter-spacing:0; }
.art-metric span { display:block; margin-top:12px; color:#38443c; font-size:30px; line-height:1.04; font-weight:950; }
.art-notes { position:absolute; right:34px; top:685px; width:560px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:14px; }
.art-notes article { min-height:126px; border:4px solid rgba(22,33,22,.10); border-radius:26px; background:rgba(255,253,243,.92); box-shadow:8px 10px 0 rgba(22,33,22,.05); padding:18px; }
.art-notes article:nth-child(2) { background:#e8f1cc; transform:rotate(-1deg); }
.art-notes article:nth-child(3) { background:#fff4d8; transform:rotate(1deg); }
.art-notes b { display:block; color:#2f7654; font-size:24px; line-height:1; margin-bottom:10px; font-weight:950; }
.art-notes span { color:#38443c; font-size:23px; line-height:1.1; font-weight:920; }
.art-repo { position:absolute; left:350px; bottom:34px; right:36px; height:58px; border-radius:999px; background:#162116; color:#dfe9bf; display:flex; align-items:center; justify-content:center; padding:0 28px; font-size:24px; line-height:1; font-weight:900; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }

.workbench { background:linear-gradient(180deg,#fffdf3 0 52%,#e8f1cc 52%); }
.bench-top { position:absolute; left:58px; right:58px; top:64px; height:90px; border-radius:28px; background:#162116; box-shadow:0 120px 0 #c6863e; }
.tool-slot { position:absolute; width:205px; height:118px; border:5px solid #162116; border-radius:28px; background:#fffdf3; display:flex; align-items:center; justify-content:center; text-align:center; color:#2f7654; font-size:30px; line-height:1; font-weight:950; box-shadow:8px 8px 0 rgba(22,33,22,.09); }
.tool-slot.wide { left:58px; top:218px; width:320px; }
.tool-slot:nth-child(3) { left:412px; top:218px; }
.tool-slot:nth-child(4) { left:642px; top:218px; }
.tool-slot:nth-child(5) { left:292px; top:82px; transform:rotate(-2deg); }

.ledger { padding:34px 42px; background:#f8f1d7; }
.ledger-total { position:absolute; left:44px; top:38px; width:260px; height:180px; border-radius:32px; background:#2f7654; color:#fffdf3; display:flex; flex-direction:column; justify-content:center; padding:26px; box-shadow:10px 10px 0 rgba(22,33,22,.12); }
.ledger-total b { font-size:70px; line-height:.9; }
.ledger-total span { font-size:28px; font-weight:950; }
.ledger-row { margin-left:330px; height:100px; border-bottom:4px solid rgba(22,33,22,.12); display:grid; grid-template-columns:1fr 60px; align-items:center; gap:20px; font-size:30px; line-height:1.08; font-weight:950; }
.ledger-row b { color:#c6863e; font-size:28px; }

.inbox { background:#f7fbec; }
.message-card { position:absolute; width:430px; min-height:130px; border:5px solid #162116; border-radius:34px; background:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.08); padding:28px; font-size:30px; line-height:1.1; font-weight:950; }
.message-card b { display:block; color:#2f7654; font-size:25px; margin-bottom:12px; }
.message-card.m1 { left:58px; top:55px; }
.message-card.m2 { right:64px; top:150px; background:#e8f1cc; transform:rotate(1.5deg); }
.message-card.m3 { left:175px; top:285px; background:#fff4d8; transform:rotate(-1deg); }

.certificate { background:#fff9df; display:flex; align-items:center; justify-content:center; }
.cert-ribbon { position:absolute; left:56px; top:48px; height:62px; border-radius:999px; background:#162116; color:#fffdf3; display:flex; align-items:center; padding:0 28px; font-size:24px; font-weight:950; letter-spacing:.08em; }
.cert-seal { position:absolute; right:78px; top:72px; width:190px; height:190px; border:8px double #c6863e; border-radius:50%; color:#2f7654; display:flex; align-items:center; justify-content:center; text-align:center; padding:24px; font-size:46px; line-height:.95; font-weight:950; transform:rotate(8deg); }
.cert-lines { position:absolute; left:88px; right:300px; top:155px; display:flex; flex-direction:column; gap:22px; }
.cert-lines span { min-height:62px; border-bottom:5px solid rgba(47,118,84,.28); font-size:32px; line-height:1.1; font-weight:950; }

.codegraph svg { position:absolute; inset:22px; width:calc(100% - 44px); height:calc(100% - 44px); }
.codegraph path { fill:none; stroke:#c6863e; stroke-width:7; stroke-linecap:round; stroke-dasharray:18 15; opacity:.68; }
.node { position:absolute; min-width:160px; max-width:250px; min-height:82px; border:5px solid #162116; border-radius:999px; background:#e8f1cc; color:#2f7654; display:flex; align-items:center; justify-content:center; text-align:center; padding:15px 20px; font-size:25px; line-height:1.05; font-weight:950; box-shadow:8px 8px 0 rgba(22,33,22,.08); }
.node.n1 { left:54px; top:170px; } .node.n2 { left:300px; top:48px; background:#fff4d8; } .node.n3 { right:56px; top:185px; } .node.n4 { left:330px; bottom:48px; background:#fffdf3; }

.scanner { background:repeating-linear-gradient(135deg,#fffdf3 0 28px,#fff7e4 28px 56px); }
.scan-beam { position:absolute; left:0; right:0; top:176px; height:22px; background:#2f7654; box-shadow:0 0 40px rgba(47,118,84,.45); transform:rotate(-5deg); }
.risk-score { position:absolute; left:54px; top:74px; color:#2f7654; font-size:112px; line-height:.88; font-weight:950; }
.scanner span { position:relative; display:inline-flex; margin:250px 14px 0 34px; max-width:220px; min-height:92px; border:5px solid #162116; border-radius:24px; background:#fffdf3; align-items:center; padding:16px; color:#38443c; font-size:25px; line-height:1.08; font-weight:950; }

.accelerator { background:#162116; color:#fffdf3; }
.gauge { position:absolute; left:54px; top:58px; width:290px; height:290px; border:12px solid #dfe9bf; border-right-color:#c6863e; border-radius:50%; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.gauge b { color:#dfe9bf; font-size:82px; line-height:.9; }
.gauge span { color:#fffdf3; font-size:30px; font-weight:950; }
.cache-lanes { position:absolute; left:420px; right:58px; top:82px; display:flex; flex-direction:column; gap:26px; }
.cache-lanes i { height:54px; border-radius:999px; background:linear-gradient(90deg,#dfe9bf,#2f7654); box-shadow:12px 12px 0 rgba(255,253,243,.08); }
.cache-lanes i:nth-child(2) { width:82%; } .cache-lanes i:nth-child(3) { width:65%; } .cache-lanes i:nth-child(4) { width:92%; }

.compressor { display:grid; grid-template-columns:1.15fr .7fr 1fr; align-items:center; gap:22px; padding:42px; background:#f7fbec; }
.before-block, .after-block, .press-block { min-height:250px; border:6px solid #162116; border-radius:34px; display:flex; align-items:center; justify-content:center; text-align:center; padding:24px; font-size:38px; line-height:1.05; font-weight:950; }
.before-block { background:#fffdf3; }
.press-block { background:#2f7654; color:#fffdf3; font-size:62px; transform:rotate(-2deg); box-shadow:10px 10px 0 rgba(22,33,22,.12); }
.after-block { background:#dfe9bf; color:#2f7654; }

.shelf, .marketplace { display:grid; grid-template-columns:1fr 1fr; gap:20px; padding:36px; background:#fff9df; }
.shelf-card, .market-tile { border:5px solid #162116; border-radius:28px; background:#fffdf3; box-shadow:8px 8px 0 rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:22px; font-size:29px; line-height:1.08; font-weight:950; }
.shelf-card:nth-child(2), .market-tile:nth-child(2n) { background:#e8f1cc; transform:rotate(1deg); }
.shelf-card:nth-child(3), .market-tile:nth-child(3n) { background:#fff4d8; transform:rotate(-1deg); }
.marketplace { grid-template-columns:1fr 1fr 1fr; }
.market-tile { min-height:120px; font-size:25px; }

.radar { background:#162116; }
.radar-ring { position:absolute; left:50%; top:50%; border:5px dashed #dfe9bf; border-radius:50%; transform:translate(-50%,-50%); opacity:.72; }
.radar-ring.r1 { width:220px; height:220px; } .radar-ring.r2 { width:410px; height:410px; opacity:.42; }
.radar-sweep { position:absolute; left:50%; top:50%; width:220px; height:6px; background:#2f7654; transform-origin:left center; transform:rotate(-28deg); box-shadow:0 0 30px #2f7654; }
.ping { position:absolute; max-width:190px; border-radius:999px; background:#fffdf3; color:#2f7654; padding:14px 20px; font-size:23px; line-height:1.05; font-weight:950; }
.ping.p1 { left:80px; top:90px; } .ping.p2 { right:70px; top:120px; } .ping.p3 { left:95px; bottom:96px; } .ping.p4 { right:105px; bottom:72px; }

.containers { background:#f7fbec; padding:54px; }
.container-box { position:absolute; width:360px; min-height:106px; border:6px solid #162116; border-radius:24px; background:#2f7654; color:#fffdf3; box-shadow:10px 10px 0 rgba(22,33,22,.10); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px; font-size:28px; line-height:1.08; font-weight:950; }
.container-box.c1 { left:70px; top:76px; } .container-box.c2 { right:80px; top:174px; background:#c6863e; } .container-box.c3 { left:150px; top:280px; background:#162116; } .container-box.c4 { right:150px; top:54px; width:250px; background:#dfe9bf; color:#2f7654; }

.scope { background:#fffdf3; }
.scope-lens { position:absolute; left:235px; top:80px; width:300px; height:300px; border:12px solid #162116; border-radius:50%; box-shadow:22px 22px 0 rgba(47,118,84,.16); }
.scope-lens::after { content:""; position:absolute; right:-95px; bottom:-50px; width:150px; height:26px; border-radius:999px; background:#162116; transform:rotate(38deg); }
.source { position:absolute; max-width:210px; min-height:80px; border-radius:24px; background:#e8f1cc; padding:18px; display:flex; align-items:center; justify-content:center; text-align:center; font-size:24px; line-height:1.06; font-weight:950; }
.source.s1 { left:55px; top:55px; } .source.s2 { right:58px; top:85px; background:#fff4d8; } .source.s3 { left:75px; bottom:72px; } .source.s4 { right:96px; bottom:60px; background:#fffdf3; border:4px solid rgba(22,33,22,.10); }

.notebooks { background:#f7fbec; }
.notebook { position:absolute; width:560px; min-height:95px; border:6px solid #162116; border-radius:26px; background:#fffdf3; box-shadow:12px 12px 0 rgba(22,33,22,.09); padding:24px 34px; display:flex; align-items:center; color:#162116; font-size:30px; line-height:1.06; font-weight:950; }
.notebook.nb1 { left:105px; top:84px; transform:rotate(-4deg); } .notebook.nb2 { left:170px; top:175px; background:#e8f1cc; transform:rotate(2deg); } .notebook.nb3 { left:115px; top:270px; background:#fff4d8; transform:rotate(-1deg); } .notebook.nb4 { left:235px; top:360px; width:420px; }

.constellation-lines { position:absolute; inset:0; width:100%; height:100%; overflow:visible; }
.constellation-lines path { fill:none; stroke:#c6863e; stroke-width:5; stroke-linecap:round; stroke-dasharray:12 18; opacity:.55; }
.dna-core { position:absolute; left:298px; top:220px; width:330px; height:300px; border:7px solid #162116; border-radius:50%; background:#2f7654; color:#fffdf3; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:34px; box-shadow:18px 22px 0 rgba(22,33,22,.10); }
.dna-core small { color:#dfe9bf; font-size:24px; letter-spacing:.06em; font-weight:950; }
.dna-core b { margin-top:14px; font-size:39px; line-height:1.08; }
.orbit { position:absolute; width:245px; min-height:132px; border-radius:28px 60px 28px 60px; background:rgba(255,253,243,.84); padding:24px 28px; box-shadow:0 18px 48px rgba(22,33,22,.08); }
.orbit b { display:block; color:#2f7654; font-size:28px; margin-bottom:12px; font-weight:950; }
.orbit span { font-size:25px; line-height:1.18; font-weight:950; }
.orbit.o1 { left:20px; top:80px; transform:rotate(-5deg); }
.orbit.o2 { right:18px; top:70px; background:#f7e7bf; border-radius:70px 26px 70px 26px; transform:rotate(4deg); }
.orbit.o3 { left:40px; top:610px; background:#f4f8e7; border-radius:24px 70px 24px 70px; transform:rotate(2deg); }
.orbit.o4 { right:26px; top:620px; border-radius:64px 24px 64px 24px; transform:rotate(-3deg); }
.orbit.o5 { left:350px; top:0; background:#fff7e4; border-radius:999px; transform:rotate(-1deg); }

.giant-metric { position:absolute; left:0; top:30px; width:460px; height:310px; color:#2f7654; }
.giant-metric b { display:block; font-size:190px; line-height:.8; font-weight:950; letter-spacing:0; }
.giant-metric span { display:block; margin-top:18px; font-size:42px; line-height:1.12; font-weight:950; }
.phone-outline { position:absolute; right:10px; top:20px; width:360px; height:670px; border:8px solid #162116; border-radius:58px; background:#fffdf3; box-shadow:18px 18px 0 rgba(22,33,22,.09); padding:34px; }
.phone-top { height:54px; border-radius:999px; background:#e8f1cc; color:#2f7654; display:grid; place-items:center; font-size:25px; font-weight:950; }
.phone-main { height:380px; margin:28px 0; border:4px dashed rgba(47,118,84,.35); border-radius:34px; background:linear-gradient(180deg,rgba(47,118,84,.08),transparent); }
.phone-caption-zone { height:118px; border-radius:32px; background:#2f7654; color:#fffdf3; display:grid; place-items:center; text-align:center; font-size:26px; font-weight:950; }
.inspection-marks { position:absolute; left:20px; top:375px; width:500px; height:350px; }
.mark { position:absolute; width:250px; min-height:116px; border-left:8px solid #2f7654; border-radius:18px; background:rgba(255,253,243,.84); padding:20px 24px; box-shadow:0 16px 38px rgba(22,33,22,.08); }
.mark b { display:block; color:#2f7654; font-size:25px; font-weight:950; }
.mark span { font-size:24px; line-height:1.16; font-weight:950; }
.mark.m1 { left:0; top:0; transform:rotate(-2deg); }
.mark.m2 { left:235px; top:74px; background:#fff7e4; transform:rotate(2deg); }
.mark.m3 { left:20px; top:188px; background:#f4f8e7; transform:rotate(1deg); }
.mark.m4 { left:255px; top:245px; transform:rotate(-2deg); }

.quote-lock-main { position:absolute; left:40px; right:40px; top:0; min-height:350px; border:6px solid #162116; border-radius:54px; background:#162116; color:#fffdf3; box-shadow:14px 14px 0 rgba(22,33,22,.12); display:flex; align-items:center; justify-content:center; text-align:center; padding:42px 56px; font-family:var(--display-font); font-size:68px; line-height:1.08; font-weight:950; transform:rotate(-.7deg); }
.quote-lock-axis { position:absolute; left:50%; top:390px; width:8px; height:330px; border-radius:99px; background:linear-gradient(#2f7654,#c6863e); opacity:.75; }
.quote-lock-roles { position:absolute; left:50px; right:50px; top:425px; display:grid; grid-template-columns:1fr 1fr; gap:22px 34px; }
.role-token { min-height:86px; border-radius:999px; background:rgba(255,253,243,.84); box-shadow:0 16px 42px rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px 24px; color:#162116; font-size:26px; line-height:1.08; font-weight:950; }
.role-token:nth-child(2n) { background:#dfe9bf; color:#2f7654; transform:rotate(1deg); }
.role-token:nth-child(3n) { transform:rotate(-1deg); }
.quote-lock-foot { position:absolute; left:120px; right:120px; top:790px; min-height:92px; border-radius:999px; background:#fff7e4; color:#162116; box-shadow:0 16px 42px rgba(22,33,22,.08); display:flex; align-items:center; justify-content:center; text-align:center; padding:18px 30px; font-size:29px; line-height:1.1; font-weight:950; }

/* Video-channel readability defaults: prioritize phone playback over desktop previews. */
.track-card strong { font-size: 44px; line-height: 1.08; }
.track-card p { font-size: 30px; line-height: 1.2; }
.route-step { font-size: 38px; line-height: 1.12; }
.route-meta { font-size: 26px; line-height: 1.3; }
.loop-card { font-size: 41px; line-height: 1.08; }
.loop-center { font-size: 39px; }
.inspection-card h2 { font-size: 34px; }
.inspection-card p { font-size: 42px; line-height: 1.15; }
.gate-card { font-size: 48px; line-height: 1.1; }
.stack-text { font-size: 44px; line-height: 1.08; }
.map-node { font-size: 43px; line-height: 1.08; }
.check-item { font-size: 43px; line-height: 1.1; }
.checklist.url-list .check-item { font-size: 40px; line-height: 1.1; }
.checklist.url-list .check-item.url { font-size: 36px; line-height: 1.08; }
.metric-symbol { font-size: 66px; }
.metric-title { font-size: 36px; line-height: 1.08; }
.metric-note { font-size: 31px; line-height: 1.25; }
.metric-note b { font-size: 38px; }
.metric-footer { font-size: 38px; line-height: 1.14; }
.case-card { font-size: 40px; line-height: 1.08; }
.case-file.case-c .case-card:nth-child(1) { font-size: 43px; }
.summary-main { font-size: 64px; line-height: 1.1; }
.summary-lane { font-size: 31px; line-height: 1.16; }
.quote-main { font-size: 66px; line-height: 1.1; }
.quote-foot { font-size: 34px; line-height: 1.18; }
.formula-eq { font-size: 64px; line-height: 1.08; }
.formula-part { font-size: 38px; line-height: 1.08; }
.formula-note { font-size: 32px; line-height: 1.22; }
.quad-cell { font-size: 36px; line-height: 1.12; }
.decision-root { font-size: 41px; line-height: 1.1; }
.decision-branch { font-size: 35px; line-height: 1.12; }
.funnel-row { font-size: 36px; line-height: 1.08; }
.film-frame { font-size: 38px; line-height: 1.08; }
.film-frame b { font-size: 32px; }
.rank-row { font-size: 35px; line-height: 1.1; }
.bubble { font-size: 35px; line-height: 1.16; }
.evidence-card { font-size: 37px; line-height: 1.08; }
.evidence-card.big { font-size: 43px; }
.anatomy-core { font-size: 50px; line-height: 1.08; }
.anatomy-label { font-size: 32px; line-height: 1.1; }
.score-title { font-size: 40px; line-height: 1.08; }
.myth, .fact { font-size: 43px; line-height: 1.12; }
.pyramid-level { font-size: 35px; line-height: 1.08; }
.canvas-cell { font-size: 33px; line-height: 1.12; }
.day-card { font-size: 32px; line-height: 1.12; }
.spotlight-main { font-size: 62px; line-height: 1.08; }
.spotlight-side { font-size: 36px; line-height: 1.12; }
.workflow-node { font-size: 30px; }
.paper-row b { font-size: 36px; }
.paper-row span { font-size: 33px; }
"""
