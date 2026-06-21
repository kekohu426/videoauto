#!/usr/bin/env python3
from __future__ import annotations


STABLE_VISUAL_WORLD = "Avocado Cream Field Manual"

AVOCADO_CREAM_THEME = {
    "visual_world": STABLE_VISUAL_WORLD,
    "bg0": "#fbf8ef",
    "bg1": "#ffffff",
    "bg2": "#f7f0df",
    "panel": "rgba(255,250,240,.94)",
    "panel_ink": "#171915",
    "ink": "#171915",
    "muted": "rgba(84,93,76,.78)",
    "accent": "#2f7654",
    "accent2": "#2f7654",
    "accent3": "#c28a3d",
    "grid": "rgba(47,118,84,.040)",
}

FORBIDDEN_DEFAULT_STYLES = (
    "Agent Control Room",
    "dark tech dashboard",
    "blue cyber UI",
    "blue tech dashboard",
    "generic AI gradient",
)


def stable_theme() -> dict[str, str]:
    return dict(AVOCADO_CREAM_THEME)


def assert_stable_visual_world(value: str | None) -> str:
    if value and value != STABLE_VISUAL_WORLD:
        raise ValueError(f"unexpected visual_world={value!r}; expected {STABLE_VISUAL_WORLD!r}")
    return STABLE_VISUAL_WORLD


from video_pipeline.renderers.html.text_utils import esc


WORLD_THEMES = {
    STABLE_VISUAL_WORLD: stable_theme()
}


def theme_css(seed: dict) -> str:
    dna_palette = (seed.get("design_dna") or {}).get("palette") or {}
    theme = dict(WORLD_THEMES.get(seed.get("visual_world"), WORLD_THEMES["Avocado Cream Field Manual"]))
    theme.update({
        "bg0": dna_palette.get("background", theme["bg0"]),
        "bg1": dna_palette.get("paper", theme["bg1"]),
        "bg2": dna_palette.get("paper_alt", theme["bg2"]),
        "panel": f"{dna_palette.get('paper', '#fffaf0')}",
        "panel_ink": dna_palette.get("ink", theme["panel_ink"]),
        "ink": dna_palette.get("ink", theme["ink"]),
        "muted": dna_palette.get("muted", theme["muted"]),
        "accent": dna_palette.get("avocado", theme["accent"]),
        "accent2": dna_palette.get("cream_green", theme["accent2"]),
        "accent3": dna_palette.get("warm_orange", theme["accent3"]),
    })
    world = esc(seed.get("visual_world") or "Avocado Cream Field Manual")
    return f"""
:root {{
  --body-font:"Microsoft YaHei UI","Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif;
  --display-font:"Noto Serif SC","Songti SC","STSong","Times New Roman",serif;
  --bg0:{theme['bg0']}; --bg1:{theme['bg1']}; --bg2:{theme['bg2']};
  --panel:{theme['panel']}; --panel-ink:{theme['panel_ink']}; --ink:{theme['ink']};
  --muted:{theme['muted']}; --accent:{theme['accent']}; --accent2:{theme['accent2']};
  --accent3:{theme['accent3']}; --grid:{theme['grid']};
}}
html,body {{ background:var(--bg2); color:var(--ink); }}
.frame {{
  background:
    radial-gradient(circle at 16% 7%, color-mix(in srgb, var(--accent2) 10%, transparent), transparent 380px),
    radial-gradient(circle at 86% 18%, color-mix(in srgb, var(--accent3) 8%, transparent), transparent 430px),
    radial-gradient(circle at 52% 56%, color-mix(in srgb, var(--accent) 8%, transparent), transparent 660px),
    linear-gradient(180deg, var(--bg1) 0%, var(--bg0) 56%, var(--bg2) 100%);
}}
.frame::before {{
  background: linear-gradient(var(--grid) 1px, transparent 1px), linear-gradient(90deg, var(--grid) 1px, transparent 1px);
  background-size:96px 96px;
  opacity:.72;
}}
.panel,.track-card,.route-panel,.loop-card,.gate-card,.stack-layer,.map-node,.metric-card,.metric-chart,.metric-note,.metric-footer,.case-file,.checklist,.summary-main,.summary-lane,.formula-board,.quad-cell,.decision-root,.decision-branch,.funnel-row,.film-strip,.leaderboard,.bubble,.evidence-card,.anatomy-core,.anatomy-label,.score-item,.myth,.fact,.pyramid-level,.canvas-cell,.day-card,.spotlight-side,.inspection-card {{
  background: linear-gradient(180deg, rgba(255,255,255,.072), rgba(255,255,255,.020)), var(--panel);
  border-color: color-mix(in srgb, var(--accent2) 26%, transparent);
  color: var(--panel-ink);
}}
.headline,.cover-title,.cover-system {{ color:var(--ink); }}
.headline span,.cover-title span,.hero-card b,.loop-center,.stack-num,.metric-symbol,.summary-main,.formula-eq,.spotlight-main {{ color:var(--accent); }}
.brand-name,.inspection-card h2,.route-panel.b .route-title,.metric-note b,.rank-no,.canvas-cell b {{ color:var(--accent2); }}
.brand-sub,.top-note .text,.cover-sub {{ color:var(--muted); }}
.check-item,.metric-title,.evidence-card,.case-card,.summary-lane,.formula-part,.score-title,.myth,.fact,.canvas-cell,.day-card {{
  color:var(--panel-ink);
}}
.check-item {{
  border-bottom-color:color-mix(in srgb, var(--panel-ink) 12%, transparent);
}}
.checklist.check-b .check-item,.route-step,.film-frame {{
  background:color-mix(in srgb, var(--panel) 84%, white 16%);
  border-color:color-mix(in srgb, var(--accent2) 22%, transparent);
}}
.top-note .bar,.cover-sub .bar {{ background:var(--accent3); }}
.soft-line,.progress-fill {{ background:linear-gradient(90deg,var(--accent2),var(--accent),var(--accent3)); }}
.loop-ring {{ border-color:color-mix(in srgb, var(--accent) 78%, transparent); border-left-color:color-mix(in srgb, var(--accent2) 32%, transparent); }}
.gate-core,.check-item::before {{ background:var(--accent); }}
.route-panel.a .route-title {{ color:var(--accent3); }}
.route-panel.b .route-title {{ color:var(--accent2); }}
.highlight-box {{ border-color:var(--accent); box-shadow:0 0 0 999px rgba(0,0,0,.18), 0 0 34px color-mix(in srgb, var(--accent) 38%, transparent); }}
.brand-head::after {{
  content:"{world}";
  position:absolute; left:0; top:82px;
  color:color-mix(in srgb, var(--accent3) 78%, transparent);
  font-size:13px; font-weight:900; letter-spacing:.12em;
}}
.headline,.hero-card,.summary-main,.formula-eq,.quote-main,.spotlight-main {{
  font-family:var(--display-font);
}}
body[data-visual-world="Avocado Cream Field Manual"] .frame {{
  background:
    radial-gradient(circle at 84% 18%, rgba(223,233,191,.72), transparent 390px),
    radial-gradient(circle at 8% 78%, rgba(240,212,155,.22), transparent 520px),
    linear-gradient(180deg, #ffffff 0%, #fbf8ef 62%, #f7f0df 100%);
}}
body[data-visual-world="Avocado Cream Field Manual"] .frame::before {{
  background:
    linear-gradient(rgba(47,118,84,.035) 1px, transparent 1px),
    linear-gradient(90deg, rgba(47,118,84,.032) 1px, transparent 1px);
  background-size:54px 54px;
  opacity:.44;
}}
body[data-visual-world="Avocado Cream Field Manual"] .frame::after,
body[data-visual-world="Avocado Cream Field Manual"] .brand-head::after,
body[data-visual-world="Avocado Cream Field Manual"] .brand-sub,
body[data-visual-world="Avocado Cream Field Manual"] .progress-line {{
  display:none;
}}
body[data-visual-world="Avocado Cream Field Manual"] .brand-head {{
  top:188px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .brand-name {{
  color:#2f7654;
  font-size:30px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .avatar {{
  width:70px;
  height:70px;
  border:3px solid #fff;
  box-shadow:0 10px 28px rgba(47,82,45,.16);
}}
body[data-visual-world="Avocado Cream Field Manual"] .progress {{
  display:flex;
  align-items:center;
  gap:0;
  padding:10px 16px;
  border:1px solid rgba(34,43,31,.16);
  border-radius:999px;
  background:rgba(255,249,237,.72);
  color:#2f7654;
  font-size:20px;
  font-weight:950;
}}
body[data-visual-world="Avocado Cream Field Manual"] .progress span:first-child {{
  font-size:20px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .progress .total {{
  color:#2f7654;
  font-size:20px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .headline {{
  top:300px;
  color:#171915;
  font-family:var(--body-font);
  font-size:70px;
  line-height:1.10;
}}
body[data-visual-world="Avocado Cream Field Manual"] .headline span {{
  color:#2f7654;
  text-shadow:none;
}}
body[data-visual-world="Avocado Cream Field Manual"] .top-note .bar {{
  background:#2f7654;
  box-shadow:none;
}}
body[data-visual-world="Avocado Cream Field Manual"] .top-note {{
  top:455px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .stage {{
  top:600px;
  height:760px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .caption-safe {{
  height:520px;
  background:linear-gradient(180deg, rgba(247,240,223,0), rgba(247,240,223,.92) 52%, rgba(247,240,223,.98));
}}
body[data-visual-world="Avocado Cream Field Manual"] .track,
body[data-visual-world="Avocado Cream Field Manual"] .split,
body[data-visual-world="Avocado Cream Field Manual"] .loop,
body[data-visual-world="Avocado Cream Field Manual"] .inspection,
body[data-visual-world="Avocado Cream Field Manual"] .gate,
body[data-visual-world="Avocado Cream Field Manual"] .map,
body[data-visual-world="Avocado Cream Field Manual"] .metric-grid,
body[data-visual-world="Avocado Cream Field Manual"] .case-file,
body[data-visual-world="Avocado Cream Field Manual"] .summary-grid,
body[data-visual-world="Avocado Cream Field Manual"] .quote-poster,
body[data-visual-world="Avocado Cream Field Manual"] .quadrant,
body[data-visual-world="Avocado Cream Field Manual"] .decision-tree,
body[data-visual-world="Avocado Cream Field Manual"] .funnel,
body[data-visual-world="Avocado Cream Field Manual"] .leaderboard,
body[data-visual-world="Avocado Cream Field Manual"] .conversation,
body[data-visual-world="Avocado Cream Field Manual"] .evidence-wall,
body[data-visual-world="Avocado Cream Field Manual"] .anatomy,
body[data-visual-world="Avocado Cream Field Manual"] .scorecard,
body[data-visual-world="Avocado Cream Field Manual"] .mythfact,
body[data-visual-world="Avocado Cream Field Manual"] .pyramid,
body[data-visual-world="Avocado Cream Field Manual"] .canvas-grid,
body[data-visual-world="Avocado Cream Field Manual"] .calendar,
body[data-visual-world="Avocado Cream Field Manual"] .spotlight {{
  bottom:120px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .panel,
body[data-visual-world="Avocado Cream Field Manual"] .track-card,
body[data-visual-world="Avocado Cream Field Manual"] .route-panel,
body[data-visual-world="Avocado Cream Field Manual"] .loop-card,
body[data-visual-world="Avocado Cream Field Manual"] .gate-card,
body[data-visual-world="Avocado Cream Field Manual"] .stack-layer,
body[data-visual-world="Avocado Cream Field Manual"] .map-node,
body[data-visual-world="Avocado Cream Field Manual"] .metric-card,
body[data-visual-world="Avocado Cream Field Manual"] .metric-chart,
body[data-visual-world="Avocado Cream Field Manual"] .metric-note,
body[data-visual-world="Avocado Cream Field Manual"] .metric-footer,
body[data-visual-world="Avocado Cream Field Manual"] .checklist,
body[data-visual-world="Avocado Cream Field Manual"] .summary-main,
body[data-visual-world="Avocado Cream Field Manual"] .summary-lane,
body[data-visual-world="Avocado Cream Field Manual"] .formula-board,
body[data-visual-world="Avocado Cream Field Manual"] .case-file,
body[data-visual-world="Avocado Cream Field Manual"] .canvas-cell,
body[data-visual-world="Avocado Cream Field Manual"] .day-card,
body[data-visual-world="Avocado Cream Field Manual"] .spotlight-side {{
  background:rgba(255,250,240,.94);
  border:1px solid rgba(34,43,31,.16);
  box-shadow:0 24px 72px rgba(69,82,42,.12);
  color:#171915;
}}
body[data-visual-world="Avocado Cream Field Manual"] .track-card p,
body[data-visual-world="Avocado Cream Field Manual"] .route-meta,
body[data-visual-world="Avocado Cream Field Manual"] .formula-note {{
  color:rgba(84,93,76,.78);
}}
body[data-visual-world="Avocado Cream Field Manual"] .route-step,
body[data-visual-world="Avocado Cream Field Manual"] .film-frame,
body[data-visual-world="Avocado Cream Field Manual"] .score-title,
body[data-visual-world="Avocado Cream Field Manual"] .metric-title,
body[data-visual-world="Avocado Cream Field Manual"] .metric-note,
body[data-visual-world="Avocado Cream Field Manual"] .metric-footer,
body[data-visual-world="Avocado Cream Field Manual"] .check-item,
body[data-visual-world="Avocado Cream Field Manual"] .evidence-card,
body[data-visual-world="Avocado Cream Field Manual"] .case-card,
body[data-visual-world="Avocado Cream Field Manual"] .formula-part,
body[data-visual-world="Avocado Cream Field Manual"] .myth,
body[data-visual-world="Avocado Cream Field Manual"] .fact,
body[data-visual-world="Avocado Cream Field Manual"] .canvas-cell,
body[data-visual-world="Avocado Cream Field Manual"] .day-card,
body[data-visual-world="Avocado Cream Field Manual"] .spotlight-side {{
  color:#171915;
}}
body[data-visual-world="Avocado Cream Field Manual"] .route-step,
body[data-visual-world="Avocado Cream Field Manual"] .film-frame,
body[data-visual-world="Avocado Cream Field Manual"] .check-item,
body[data-visual-world="Avocado Cream Field Manual"] .evidence-card,
body[data-visual-world="Avocado Cream Field Manual"] .formula-part {{
  background:rgba(255,255,255,.46);
  border-color:rgba(34,43,31,.12);
}}
body[data-visual-world="Avocado Cream Field Manual"] .canvas-cell b,
body[data-visual-world="Avocado Cream Field Manual"] .day-card b {{
  color:#c28a3d;
}}
body[data-visual-world="Avocado Cream Field Manual"] .check-item {{
  border-bottom-color:rgba(34,43,31,.10);
}}
body[data-visual-world="Avocado Cream Field Manual"] .check-item::before {{
  background:#5d9b75;
  color:#ffffff;
}}
body[data-visual-world="Avocado Cream Field Manual"] .checklist.url-list {{
  top:0;
  padding:28px 38px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .checklist.url-list .check-item {{
  min-height:116px;
  font-size:34px;
  line-height:1.10;
}}
body[data-visual-world="Avocado Cream Field Manual"] .checklist.url-list .check-item.url {{
  font-size:30px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .inspection-card {{
  display:none;
}}
body[data-visual-world="Avocado Cream Field Manual"] .shot {{
  height:680px;
  background:#f8f0df;
  border-color:rgba(34,43,31,.16);
  box-shadow:0 24px 72px rgba(69,82,42,.13);
}}
body[data-visual-world="Avocado Cream Field Manual"] .shot img {{
  background:#f8f0df;
}}
body[data-visual-world="Avocado Cream Field Manual"] .scanline {{
  top:704px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .timeline-film {{
  inset:0 18px 168px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .film-strip {{
  padding:22px 34px;
  gap:12px;
  grid-template-rows:repeat(5, minmax(78px, 1fr));
}}
body[data-visual-world="Avocado Cream Field Manual"] .film-frame {{
  min-height:0;
  padding:12px 24px;
  font-size:32px;
  line-height:1.06;
}}
body[data-visual-world="Avocado Cream Field Manual"] .film-frame b {{
  font-size:26px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .scorecard {{
  grid-template-rows:repeat(3, minmax(0, 1fr));
  gap:18px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .score-item {{
  padding:26px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .formula-board {{
  inset:20px 24px 126px;
  padding:42px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .formula-eq {{
  height:220px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .formula-parts {{
  margin-top:26px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .formula-part {{
  min-height:148px;
}}
body[data-visual-world="Avocado Cream Field Manual"] .formula-note {{
  margin-top:22px;
}}
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .motion-step {{
  opacity:1 !important;
  filter:none !important;
  animation:none !important;
}}
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .track-dot,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .gate-core,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .map-node::before,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .check-item::before,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .highlight-box {{
  animation:none !important;
}}
"""




def final_theme_overrides_css(seed: dict) -> str:
    if seed.get("visual_world") != "Avocado Cream Field Manual":
        return ""
    return """
/* Article Workflow DNA v2: vertical version of the approved WeChat illustration style.
   Goal: hand-drawn cream paper, thick readable outlines, large Chinese type,
   sparse information density, strong phone readability. */
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .motion-step {
  opacity: 1 !important;
  transform: var(--motion-base-transform, none) !important;
  filter: none !important;
  animation: none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .brand-sub,
body[data-visual-world="Avocado Cream Field Manual"] .progress-line {
  display:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .frame {
  background:
    radial-gradient(circle at 12% 8%, rgba(128,153,90,.26), transparent 320px),
    radial-gradient(circle at 88% 15%, rgba(198,134,62,.14), transparent 420px),
    linear-gradient(180deg,#fffdf3 0%,#fff7e4 58%,#f6ebcb 100%) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .frame::before {
  opacity:.32 !important;
  background:
    linear-gradient(rgba(47,118,84,.050) 1px, transparent 1px),
    linear-gradient(90deg, rgba(47,118,84,.038) 1px, transparent 1px) !important;
  background-size:64px 64px !important;
  mask-image:linear-gradient(180deg, transparent 0%, #000 9%, #000 86%, transparent 100%) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .frame::after {
  display:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .brand-head {
  left:74px !important;
  right:74px !important;
  top:70px !important;
  height:72px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .brand-left {
  gap:16px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .avatar {
  width:42px !important;
  height:42px !important;
  border:4px solid #162116 !important;
  box-shadow:8px 8px 0 rgba(22,33,22,.13) !important;
  background:#7f9858 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .brand-name {
  color:#2f7654 !important;
  font-size:28px !important;
  font-weight:950 !important;
  letter-spacing:0 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .progress {
  padding:9px 20px !important;
  border:2px solid rgba(47,118,84,.24) !important;
  border-radius:999px !important;
  background:rgba(255,253,243,.72) !important;
  color:rgba(22,33,22,.58) !important;
  font-size:25px !important;
  font-weight:950 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .progress span:first-child,
body[data-visual-world="Avocado Cream Field Manual"] .progress .total {
  color:rgba(22,33,22,.58) !important;
  font-size:25px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .headline {
  top:200px !important;
  left:74px !important;
  right:74px !important;
  color:#162116 !important;
  font-family:var(--display-font) !important;
  font-size:54px !important;
  line-height:1.13 !important;
  font-weight:950 !important;
  letter-spacing:0 !important;
  max-height:190px !important;
  overflow:hidden !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .headline span {
  color:#2f7654 !important;
  text-shadow:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .top-note {
  left:78px !important;
  right:78px !important;
  top:420px !important;
  min-height:112px !important;
  grid-template-columns:26px 1fr !important;
  gap:16px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .top-note .bar {
  width:24px !important;
  height:4px !important;
  margin-top:24px !important;
  background:#c6863e !important;
  box-shadow:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .top-note .text {
  color:rgba(22,33,22,.63) !important;
  font-size:31px !important;
  line-height:1.36 !important;
  font-weight:850 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .stage {
  left:74px !important;
  right:74px !important;
  top:590px !important;
  height:850px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .frame.title-owned .stage {
  top:250px !important;
  height:1190px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .frame.title-owned .top-note {
  display:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .caption-safe {
  height:500px !important;
  background:linear-gradient(180deg, rgba(246,235,203,0), rgba(246,235,203,.92) 56%, rgba(246,235,203,.98)) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .panel,
body[data-visual-world="Avocado Cream Field Manual"] .track-card,
body[data-visual-world="Avocado Cream Field Manual"] .route-panel,
body[data-visual-world="Avocado Cream Field Manual"] .loop-card,
body[data-visual-world="Avocado Cream Field Manual"] .gate-card,
body[data-visual-world="Avocado Cream Field Manual"] .stack-layer,
body[data-visual-world="Avocado Cream Field Manual"] .map-node,
body[data-visual-world="Avocado Cream Field Manual"] .metric-card,
body[data-visual-world="Avocado Cream Field Manual"] .metric-chart,
body[data-visual-world="Avocado Cream Field Manual"] .metric-note,
body[data-visual-world="Avocado Cream Field Manual"] .metric-footer,
body[data-visual-world="Avocado Cream Field Manual"] .checklist,
body[data-visual-world="Avocado Cream Field Manual"] .summary-main,
body[data-visual-world="Avocado Cream Field Manual"] .summary-lane,
body[data-visual-world="Avocado Cream Field Manual"] .formula-board,
body[data-visual-world="Avocado Cream Field Manual"] .case-file,
body[data-visual-world="Avocado Cream Field Manual"] .canvas-cell,
body[data-visual-world="Avocado Cream Field Manual"] .day-card,
body[data-visual-world="Avocado Cream Field Manual"] .spotlight-side,
body[data-visual-world="Avocado Cream Field Manual"] .data-card,
body[data-visual-world="Avocado Cream Field Manual"] .bench-col,
body[data-visual-world="Avocado Cream Field Manual"] .reading-note {
  background:#fffdf3 !important;
  border:5px solid #162116 !important;
  border-radius:34px !important;
  box-shadow:12px 12px 0 rgba(22,33,22,.11) !important;
  color:#162116 !important;
  backdrop-filter:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .track-card,
body[data-visual-world="Avocado Cream Field Manual"] .route-step,
body[data-visual-world="Avocado Cream Field Manual"] .check-item,
body[data-visual-world="Avocado Cream Field Manual"] .evidence-card,
body[data-visual-world="Avocado Cream Field Manual"] .case-card,
body[data-visual-world="Avocado Cream Field Manual"] .formula-part,
body[data-visual-world="Avocado Cream Field Manual"] .film-frame,
body[data-visual-world="Avocado Cream Field Manual"] .score-item,
body[data-visual-world="Avocado Cream Field Manual"] .quad-cell,
body[data-visual-world="Avocado Cream Field Manual"] .rank-row,
body[data-visual-world="Avocado Cream Field Manual"] .bubble,
body[data-visual-world="Avocado Cream Field Manual"] .myth,
body[data-visual-world="Avocado Cream Field Manual"] .fact {
  border:4px solid #162116 !important;
  border-radius:28px !important;
  background:#fffdf3 !important;
  color:#162116 !important;
  box-shadow:9px 9px 0 rgba(22,33,22,.09) !important;
}
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .canvas-cell,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .day-card,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .score-item,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .formula-part,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .track-card,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .track-card strong,
body[data-render-mode="static"][data-visual-world="Avocado Cream Field Manual"] .track-card p {
  opacity: 1 !important;
  filter: none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .track-card strong {
  color: #171915 !important;
  font-size:42px !important;
  line-height:1.08 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .track-card p {
  color: rgba(22,33,22,.58) !important;
  font-size:27px !important;
  line-height:1.20 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .route-panel,
body[data-visual-world="Avocado Cream Field Manual"] .gate-card,
body[data-visual-world="Avocado Cream Field Manual"] .myth,
body[data-visual-world="Avocado Cream Field Manual"] .fact,
body[data-visual-world="Avocado Cream Field Manual"] .summary-main,
body[data-visual-world="Avocado Cream Field Manual"] .summary-lane,
body[data-visual-world="Avocado Cream Field Manual"] .checklist,
body[data-visual-world="Avocado Cream Field Manual"] .checklist.check-b .check-item {
  color: #171915 !important;
  background: rgba(255,250,240,.96) !important;
  border-color: rgba(47,118,84,.16) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .summary-main {
  color: #2f7654 !important;
  text-shadow: none !important;
  font-family:var(--display-font) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .route-meta,
body[data-visual-world="Avocado Cream Field Manual"] .route-step,
body[data-visual-world="Avocado Cream Field Manual"] .check-item {
  color: #171915 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .route-title,
body[data-visual-world="Avocado Cream Field Manual"] .bench-label,
body[data-visual-world="Avocado Cream Field Manual"] .data-unit,
body[data-visual-world="Avocado Cream Field Manual"] .case-stamp {
  color:#9b6a32 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-number,
body[data-visual-world="Avocado Cream Field Manual"] .data-card b,
body[data-visual-world="Avocado Cream Field Manual"] .metric-symbol,
body[data-visual-world="Avocado Cream Field Manual"] .reading-chip,
body[data-visual-world="Avocado Cream Field Manual"] .stack-num,
body[data-visual-world="Avocado Cream Field Manual"] .rank-no {
  color:#2f7654 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .metric-title,
body[data-visual-world="Avocado Cream Field Manual"] .metric-footer {
  color:#162116 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .metric-bar {
  background:linear-gradient(180deg,#2f7654,#dfe9bf,#c6863e) !important;
  border:3px solid #162116 !important;
  box-shadow:7px 7px 0 rgba(22,33,22,.10) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-conclusion,
body[data-visual-world="Avocado Cream Field Manual"] .spotlight-main,
body[data-visual-world="Avocado Cream Field Manual"] .funnel-row.r5,
body[data-visual-world="Avocado Cream Field Manual"] .pyramid-level.p1,
body[data-visual-world="Avocado Cream Field Manual"] .bubble.b,
body[data-visual-world="Avocado Cream Field Manual"] .bubble.d {
  background:#2f7654 !important;
  color:#fffdf3 !important;
  border:5px solid #162116 !important;
  box-shadow:12px 12px 0 rgba(22,33,22,.12) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-lead,
body[data-visual-world="Avocado Cream Field Manual"] .bench-caption,
body[data-visual-world="Avocado Cream Field Manual"] .metric-note,
body[data-visual-world="Avocado Cream Field Manual"] .formula-note,
body[data-visual-world="Avocado Cream Field Manual"] .quote-foot {
  color:rgba(22,33,22,.64) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .canvas-cell {
  color: #171915 !important;
  background: rgba(255,250,240,.96) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .canvas-cell b,
body[data-visual-world="Avocado Cream Field Manual"] .day-card b {
  color: #c28a3d !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .track-dot,
body[data-visual-world="Avocado Cream Field Manual"] .gate-core,
body[data-visual-world="Avocado Cream Field Manual"] .map-node::before,
body[data-visual-world="Avocado Cream Field Manual"] .check-item::before,
body[data-visual-world="Avocado Cream Field Manual"] .highlight-box {
  animation: none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .soft-line,
body[data-visual-world="Avocado Cream Field Manual"] .track-line,
body[data-visual-world="Avocado Cream Field Manual"] .scanline,
body[data-visual-world="Avocado Cream Field Manual"] .progress-fill {
  background:#c6863e !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .line {
  background:#c6863e !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .hero-card {
  min-height:390px !important;
  padding:48px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .hero-card small {
  color:#9b6a32 !important;
  font-size:23px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .hero-card strong {
  color:#162116 !important;
  font-size:52px !important;
  line-height:1.15 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .hero-mini {
  border:4px solid #162116 !important;
  border-radius:28px !important;
  box-shadow:9px 9px 0 rgba(22,33,22,.09) !important;
  background:#fffdf3 !important;
  color:#162116 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack .data-number {
  top:22px !important;
  font-size:172px !important;
  letter-spacing:0 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack .data-unit {
  left:430px !important;
  top:92px !important;
  font-size:38px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack .data-lead {
  top:248px !important;
  font-size:32px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack .data-cards {
  top:380px !important;
  gap:18px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack.no-number .data-number {
  left:0 !important;
  right:0 !important;
  top:4px !important;
  font-size:54px !important;
  line-height:1.12 !important;
  text-align:left !important;
  max-width:100% !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack.no-number .data-unit {
  display:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack.no-number .data-lead {
  top:170px !important;
  font-size:30px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack.no-number .data-cards {
  top:292px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack .data-card {
  min-height:132px !important;
  padding:24px !important;
  font-size:28px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .stack-text {
  color:#171915 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .stack-num {
  color:#2f7654 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .data-evidence-stack .data-conclusion {
  top:770px !important;
  min-height:126px !important;
  font-size:32px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .before-after-bench .bench-board {
  top:34px !important;
  gap:22px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .before-after-bench .bench-col {
  min-height:650px !important;
  padding:30px 28px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .before-after-bench .bench-point {
  font-size:30px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .before-after-bench .bench-arrow {
  border:5px solid #162116 !important;
  background:#dfe9bf !important;
  color:#2f7654 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .before-after-bench .bench-caption {
  top:746px !important;
  min-height:126px !important;
  font-size:29px !important;
  border:4px solid #162116 !important;
  background:#fffdf3 !important;
  box-shadow:9px 9px 0 rgba(22,33,22,.09) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-quote-editorial {
  left:0 !important;
  right:0 !important;
  top:0 !important;
  bottom:0 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-quote-editorial .editorial-quote {
  left:0 !important;
  right:34px !important;
  top:28px !important;
  min-height:430px !important;
  text-align:left !important;
  font-family:var(--body-font) !important;
  font-size:82px !important;
  line-height:1.05 !important;
  font-weight:950 !important;
  color:#162116 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-quote-editorial .editorial-quote::first-line {
  color:#162116 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-quote-editorial .editorial-mark {
  display:none !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-quote-editorial .editorial-foot {
  left:0 !important;
  right:0 !important;
  top:520px !important;
  min-height:112px !important;
  border-left:10px solid #c6863e !important;
  border-top:0 !important;
  padding:10px 0 10px 28px !important;
  text-align:left !important;
  color:#344035 !important;
  font-size:36px !important;
  line-height:1.16 !important;
  font-weight:950 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-quote-editorial .editorial-chips {
  position:absolute !important;
  left:0 !important;
  right:0 !important;
  top:690px !important;
  min-height:168px !important;
  padding:28px !important;
  display:grid !important;
  grid-template-columns:repeat(3, 1fr) !important;
  gap:16px !important;
  border:2px solid rgba(22,33,22,.12) !important;
  border-radius:34px !important;
  background:rgba(255,253,243,.78) !important;
  box-shadow:0 20px 54px rgba(47,82,45,.11) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-quote-editorial .editorial-chip {
  display:flex !important;
  align-items:center !important;
  justify-content:center !important;
  min-height:92px !important;
  border-radius:22px !important;
  background:#2f7654 !important;
  color:#fffdf3 !important;
  font-size:31px !important;
  line-height:1.08 !important;
  font-weight:950 !important;
  text-align:center !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-method-notebook {
  position:absolute !important;
  inset:0 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-method-notebook .notebook-sheet {
  left:0 !important;
  right:0 !important;
  top:260px !important;
  min-height:560px !important;
  padding:44px 52px !important;
  border:2px solid rgba(22,33,22,.12) !important;
  border-radius:42px !important;
  background:rgba(255,253,243,.82) !important;
  box-shadow:0 26px 70px rgba(47,82,45,.13) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-method-notebook .notebook-pin {
  width:42px !important;
  height:42px !important;
  right:32px !important;
  top:-21px !important;
  background:#c6863e !important;
  border:3px solid #162116 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-method-notebook .notebook-title {
  color:#162116 !important;
  font-size:48px !important;
  line-height:1.08 !important;
  font-weight:950 !important;
  margin-bottom:26px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-method-notebook .method-row {
  min-height:66px !important;
  padding:12px 0 !important;
  border-bottom:2px solid rgba(22,33,22,.10) !important;
  display:grid !important;
  grid-template-columns:48px 1fr !important;
  align-items:center !important;
  gap:14px !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-method-notebook .method-row b {
  width:34px !important;
  height:34px !important;
  display:flex !important;
  align-items:center !important;
  justify-content:center !important;
  border-radius:50% !important;
  background:#dfe9bf !important;
  color:#2f7654 !important;
  border:2px solid rgba(22,33,22,.18) !important;
  font-size:22px !important;
  font-weight:950 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .creative-method-notebook .method-row span {
  color:#162116 !important;
  font-size:34px !important;
  line-height:1.12 !important;
  font-weight:920 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .reading-margin-notes .reading-quote {
  top:80px !important;
  width:590px !important;
  font-size:50px !important;
  color:#162116 !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .reading-margin-notes .reading-book {
  border:5px solid #162116 !important;
  box-shadow:14px 14px 0 rgba(22,33,22,.11) !important;
}
body[data-visual-world="Avocado Cream Field Manual"] .reading-margin-notes .reading-chip {
  border:4px solid #162116 !important;
  background:#dfe9bf !important;
  box-shadow:8px 8px 0 rgba(22,33,22,.10) !important;
}
body[data-visual-subworld="Avocado Reading Journal"] .frame {
  background:linear-gradient(180deg,#fffdf5 0%,#fff8e8 50%,#f3e6ca 100%) !important;
}
body[data-visual-subworld="Avocado Reading Journal"] .frame::before {
  opacity:.12 !important;
  background-size:64px 64px !important;
}
body[data-visual-subworld="Avocado Reading Journal"] .headline {
  font-size:88px !important;
  line-height:1.04 !important;
  font-family:var(--display-font) !important;
}
body[data-visual-subworld="Avocado Reading Journal"] .stage,
body[data-visual-subworld="Avocado Reading Journal"] .top-note,
body[data-visual-subworld="Avocado Reading Journal"] .track-card,
body[data-visual-subworld="Avocado Reading Journal"] .check-item,
body[data-visual-subworld="Avocado Reading Journal"] .myth,
body[data-visual-subworld="Avocado Reading Journal"] .fact,
body[data-visual-subworld="Avocado Reading Journal"] .spotlight-side {
  font-size:36px !important;
  line-height:1.22 !important;
  color:#111910 !important;
}
body[data-visual-subworld="Avocado Product Lab"] .headline {
  font-size:64px !important;
  line-height:1.10 !important;
  max-height:180px !important;
}
body[data-visual-subworld="Avocado Data Story"] .metric-symbol,
body[data-visual-subworld="Avocado Data Story"] .spotlight-main {
  font-size:132px !important;
  letter-spacing:0 !important;
}
"""

