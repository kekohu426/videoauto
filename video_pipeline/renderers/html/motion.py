#!/usr/bin/env python3
from __future__ import annotations

import os


APPROVED_MOTION_RECIPES = {
    "list-step",
    "number-pop",
    "timeline-reveal",
    "screenshot-focus",
    "quote-line",
    "map-node",
    "before-after",
    "case-file-reveal",
    "signal-sweep",
}


def motion_css(seed: dict) -> str:
    profile = str(seed.get("motion_profile") or "subtle")
    if profile == "strong":
        amp = ".95"
        step_gap = ".24"
        start_opacity = ".82"
        blur = ".45px"
    elif profile == "medium":
        amp = ".75"
        step_gap = ".30"
        start_opacity = ".88"
        blur = ".28px"
    else:
        amp = ".55"
        step_gap = ".34"
        start_opacity = ".92"
        blur = ".18px"
    return f"""
body[data-motion-profile="{profile}"] {{
  --motion-amp: {amp};
  --motion-step-gap: {step_gap};
  --motion-start-opacity: {start_opacity};
  --motion-start-blur: {blur};
}}
.motion-step {{
  opacity: 1;
  transform: var(--motion-base-transform, none);
  filter: none;
}}
*, *::before, *::after {{
  animation: none;
}}
"""


def timeline_motion_css() -> str:
    return """
body[data-render-mode="static"] *,
body[data-render-mode="static"] *::before,
body[data-render-mode="static"] *::after {
  animation: none !important;
}
body[data-render-mode="static"] .motion-step {
  opacity: 1 !important;
  transform: var(--motion-base-transform, none) !important;
  filter: none !important;
}
body[data-render-mode="motion"] *,
body[data-render-mode="motion"] *::before,
body[data-render-mode="motion"] *::after {
  animation: none !important;
}
body[data-render-mode="motion"] .motion-step {
  opacity: var(--tl-o, 0) !important;
  transform: var(--motion-base-transform, translateX(0)) translateY(var(--tl-y, 22px)) scale(var(--tl-scale, .985)) !important;
  filter: none !important;
  transition: none !important;
  will-change: opacity, transform, filter;
}
body[data-render-mode="motion"] .motion-step.is-active {
  border-color: color-mix(in srgb, var(--accent, #2f7654) 48%, transparent) !important;
  box-shadow: 0 26px 62px color-mix(in srgb, var(--accent, #2f7654) 16%, transparent), 0 18px 48px rgba(69,82,42,.12) !important;
}
body[data-render-mode="motion"] .metric-bar,
body[data-render-mode="motion"] .score-fill,
body[data-render-mode="motion"] .progress-fill {
  transform-origin: left center;
  transform: scaleX(var(--tl-progress, 1));
}
body[data-render-mode="motion"] .metric-chart .metric-bar,
body[data-render-mode="motion"] .score-item .score-fill,
body[data-render-mode="motion"] .progress-fill {
  transform-origin: center bottom;
  transform: scaleY(var(--tl-draw, 0));
}
body[data-render-mode="motion"] .check-item::before,
body[data-render-mode="motion"] .paper-row::before {
  opacity: var(--tl-o, 0);
  transform: scale(var(--tl-ring-scale, .92));
}
body[data-render-mode="motion"] .motion-line-x {
  opacity: var(--tl-o, 0) !important;
  transform: var(--motion-base-transform, none) scaleX(var(--tl-draw, 0)) !important;
  transform-origin: left center !important;
  filter: none !important;
}
body[data-render-mode="motion"] .motion-line-y {
  opacity: var(--tl-o, 0) !important;
  transform: var(--motion-base-transform, none) scaleY(var(--tl-draw, 0)) !important;
  transform-origin: top center !important;
  filter: none !important;
}
body[data-render-mode="motion"] .motion-scale {
  transform: var(--motion-base-transform, none) scale(var(--tl-ring-scale, .92)) !important;
  opacity: var(--tl-o, 0) !important;
  filter: none !important;
}
"""


def timeline_motion_script() -> str:
    hold = hold_ratio()
    hold_starts = 1 - hold
    template = """
<script>
(function(){
  function clamp(x, a, b){ return Math.max(a, Math.min(b, x)); }
  function smooth(x){ x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }
  function numericStep(el){
    var raw = el.style.getPropertyValue('--step') || getComputedStyle(el).getPropertyValue('--step') || '0';
    var parsed = Number(String(raw).trim());
    return Number.isFinite(parsed) ? parsed : 0;
  }
  var timelineDurationSec = 1;
  function applyTimeline(elapsedSec, totalSec){
    totalSec = Math.max(0.65, Number(totalSec) || timelineDurationSec || 1);
    elapsedSec = clamp(Number(elapsedSec) || 0, 0, totalSec);
    timelineDurationSec = totalSec;
    var progress = clamp(elapsedSec / totalSec, 0, 1);
    document.body.dataset.progress = progress.toFixed(4);
    document.body.dataset.motionHoldRatio = "__HOLD_RATIO__";
    document.body.dataset.motionDurationSec = totalSec.toFixed(3);
    var steps = Array.from(document.querySelectorAll('.motion-step'));
    var maxStep = steps.reduce(function(max, el){ return Math.max(max, numericStep(el)); }, 0);
    var holdStarts = __HOLD_STARTS__;
    var holdStartSec = totalSec * holdStarts;
    var revealBudgetSec = Math.max(0.25, holdStartSec);
    var stepCount = Math.max(maxStep + 1, 1);
    var slotSec = revealBudgetSec / Math.max(stepCount, 1);
    var revealWindowSec = clamp(slotSec * 0.68, 0.22, 0.95);
    steps.forEach(function(el){
      var step = numericStep(el);
      var startSec = step === 0 ? 0 : Math.min(holdStartSec - revealWindowSec, 0.12 + step * slotSec);
      startSec = Math.max(0, startSec);
      var r = smooth((elapsedSec - startSec) / revealWindowSec);
      if (elapsedSec >= holdStartSec) r = 1;
      var active = elapsedSec >= startSec && elapsedSec < startSec + revealWindowSec + Math.min(0.45, slotSec * 0.35) && elapsedSec < holdStartSec;
      el.style.setProperty('--tl-o', r.toFixed(4));
      el.style.setProperty('--tl-y', ((1 - r) * 22).toFixed(2) + 'px');
      el.style.setProperty('--tl-scale', (0.985 + r * 0.015).toFixed(4));
      el.style.setProperty('--tl-blur', ((1 - r) * 0.55).toFixed(2) + 'px');
      el.style.setProperty('--tl-sat', (0.92 + r * 0.08).toFixed(3));
      el.style.setProperty('--tl-draw', r.toFixed(4));
      el.style.setProperty('--tl-ring-scale', (0.92 + r * 0.08).toFixed(4));
      el.classList.toggle('is-active', active);
    });
    document.documentElement.style.setProperty('--tl-progress', String(progress));
  }
  function setProgress(progress){
    progress = clamp(Number(progress) || 0, 0, 1);
    applyTimeline(progress * timelineDurationSec, timelineDurationSec);
  }
  window.setProgress = setProgress;
  window.setMotionTimelineDuration = function(totalSec){
    timelineDurationSec = Math.max(0.65, Number(totalSec) || 1);
    document.body.dataset.motionDurationSec = timelineDurationSec.toFixed(3);
  };
  window.setTimelineTime = function(elapsedSec, totalSec){
    applyTimeline(elapsedSec, totalSec);
  };
  window.prepareMotionTimeline = function(){
    document.body.dataset.renderMode = 'motion';
    applyTimeline(0, timelineDurationSec);
  };
  window.prepareStaticFrame = function(){
    document.body.dataset.renderMode = 'static';
    applyTimeline(timelineDurationSec, timelineDurationSec);
  };
  if (!document.body.dataset.renderMode) {
    window.prepareStaticFrame();
  }
})();
</script>"""
    return template.replace("__HOLD_RATIO__", f"{hold:.4f}").replace("__HOLD_STARTS__", f"{hold_starts:.4f}")


def normalize_motion_recipe(value: str | None) -> str:
    if value in APPROVED_MOTION_RECIPES:
        return str(value)
    return "list-step"


def hold_ratio() -> float:
    raw = os.environ.get("AGENT_MOTION_HOLD_RATIO", "").strip()
    if not raw:
        return 0.12
    try:
        value = float(raw)
    except ValueError:
        return 0.12
    return max(0.05, min(0.40, value))
