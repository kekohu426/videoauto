#!/usr/bin/env python3
from __future__ import annotations


FRAME_WIDTH = 1080
FRAME_HEIGHT = 1920
SUBTITLE_SAFE_HEIGHT = 390
TOP_BRAND_Y = 188
MIN_BODY_FONT_SIZE = 34
MAX_SUBTITLE_CHARS = 24


def is_inside_subtitle_safe_zone(y: int) -> bool:
    return y >= FRAME_HEIGHT - SUBTITLE_SAFE_HEIGHT


def mobile_text_density(total_chars: int) -> str:
    if total_chars > 90:
        return "high"
    if total_chars > 46:
        return "medium"
    return "low"


def base_css() -> str:
    return """
* { box-sizing: border-box; }
html, body {
  width: 1080px;
  height: 1920px;
  margin: 0;
  overflow: hidden;
  background: var(--bg2, #f7f0df);
  color: var(--ink, #eef7f2);
  font-family: var(--body-font);
}
.frame {
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background:
    radial-gradient(circle at 16% 7%, color-mix(in srgb, var(--accent2, #2f7654) 20%, transparent), transparent 360px),
    radial-gradient(circle at 86% 18%, color-mix(in srgb, var(--accent3, #efcd8f) 12%, transparent), transparent 420px),
    radial-gradient(circle at 52% 56%, color-mix(in srgb, var(--accent, #dfe9bf) 10%, transparent), transparent 640px),
    linear-gradient(180deg, var(--bg1, #fffaf0) 0%, var(--bg0, #fbf8ef) 54%, var(--bg2, #f7f0df) 100%);
}
.frame::before {
  content: "";
  position: absolute;
  inset: 0;
  background:
    linear-gradient(var(--grid, rgba(213,238,239,.052)) 1px, transparent 1px),
    linear-gradient(90deg, var(--grid, rgba(213,238,239,.044)) 1px, transparent 1px);
  background-size: 72px 72px;
  mask-image: linear-gradient(180deg, transparent 0, #000 82px, #000 1640px, transparent 100%);
}
.frame::after {
  content: "";
  position: absolute;
  left: 32px;
  right: 32px;
  top: 32px;
  bottom: 32px;
  border: 1px solid color-mix(in srgb, var(--accent2, #2f7654) 16%, transparent);
  border-radius: 66px;
  box-shadow: inset 0 0 76px color-mix(in srgb, var(--accent2, #2f7654) 4%, transparent);
  pointer-events: none;
}
.brand-head {
  position: absolute;
  left: 76px;
  right: 76px;
  top: 74px;
  height: 74px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  z-index: 5;
}
.brand-left { display: flex; align-items: center; gap: 18px; }
.avatar {
  width: 62px;
  height: 62px;
  border-radius: 50%;
  overflow: hidden;
  background: rgba(255,255,255,.08);
  border: 1px solid color-mix(in srgb, var(--accent, #dfe9bf) 44%, transparent);
  box-shadow: 0 0 26px color-mix(in srgb, var(--accent2, #2f7654) 18%, transparent);
}
.avatar img { width: 100%; height: 100%; object-fit: cover; }
.brand-name {
  color: var(--accent2, #2f7654);
  font-size: 28px;
  line-height: 1;
  font-weight: 950;
}
.brand-sub {
  margin-top: 6px;
  color: var(--muted, rgba(238,247,242,.62));
  font-size: 14px;
  line-height: 1.1;
  font-weight: 800;
  letter-spacing: .08em;
}
.progress { display: flex; align-items: center; gap: 12px; color: var(--accent, #dfe9bf); font-size: 20px; font-weight: 950; }
.progress .total { color: var(--muted, rgba(238,247,242,.55)); }
.progress-line { width: 132px; height: 4px; border-radius: 99px; overflow: hidden; background: color-mix(in srgb, var(--ink, #eef7f2) 13%, transparent); }
.progress-fill { height: 100%; width: var(--progress); background: linear-gradient(90deg, var(--accent2, #2f7654), var(--accent, #dfe9bf), var(--accent3, #efcd8f)); }
.headline {
  position: absolute;
  left: 94px;
  right: 94px;
  top: 222px;
  margin: 0;
  color: var(--ink, #eef7f2);
  font-size: 58px;
  line-height: 1.12;
  font-weight: 950;
  letter-spacing: 0;
}
.headline span { color: var(--accent, #dfe9bf); text-shadow: 0 0 28px color-mix(in srgb, var(--accent, #dfe9bf) 16%, transparent); }
.top-note {
  position: absolute;
  left: 96px;
  right: 96px;
  top: 430px;
  min-height: 92px;
  display: grid;
  grid-template-columns: 30px 1fr;
  gap: 20px;
  align-items: start;
}
.top-note .bar {
  width: 18px;
  height: 3px;
  margin-top: 23px;
  border-radius: 99px;
  background: var(--accent3, #efcd8f);
  box-shadow: 0 0 22px color-mix(in srgb, var(--accent3, #efcd8f) 34%, transparent);
}
.top-note .text {
  color: var(--muted, rgba(238,247,242,.78));
  font-size: 29px;
  line-height: 1.28;
  font-weight: 720;
}
.stage {
  position: absolute;
  left: 86px;
  right: 86px;
  top: 620px;
  height: 780px;
  z-index: 2;
}
.caption-safe {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 390px;
  pointer-events: none;
  background: linear-gradient(180deg, transparent, color-mix(in srgb, var(--bg2, #f7f0df) 28%, transparent));
}
.stage, .panel, .track-card, .route-step, .loop-card, .inspection-card, .gate-card,
.stack-text, .map-node, .check-item, .metric-title, .case-card, .summary-lane,
.formula-part, .quad-cell, .decision-branch, .funnel-row, .film-frame, .rank-row,
.bubble, .evidence-card, .anatomy-label, .score-title, .myth, .fact, .pyramid-level,
.canvas-cell, .day-card, .spotlight-side {
  text-rendering: geometricPrecision;
}
.panel {
  background:
    linear-gradient(180deg, rgba(255,255,255,.066), rgba(255,255,255,.022)),
    color-mix(in srgb, var(--panel, rgba(25, 38, 49, .66)) 100%, transparent);
  border: 1px solid color-mix(in srgb, var(--accent2, #2f7654) 16%, transparent);
  box-shadow: 0 18px 44px rgba(16,18,22,.12), inset 0 1px 0 rgba(255,255,255,.84);
  backdrop-filter: blur(12px);
  color: var(--panel-ink, var(--ink, #eef7f2));
}
.soft-line { background: linear-gradient(90deg, var(--accent2, #2f7654), var(--accent, #dfe9bf), var(--accent3, #efcd8f)); }
.label-row, .label, .chapter, .template-name { display: none; }
"""


