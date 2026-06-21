#!/usr/bin/env python3
from __future__ import annotations

from video_pipeline.renderers.html.template_common import item_or, list_items, visible_note
from video_pipeline.renderers.html.text_utils import clean_text, clamp_text, esc


SUPPORTED_METAPHORS = {
    "open_book",
    "boundary_line",
    "editorial_margin",
    "concept_constellation",
    "mobile_evidence_poster",
    "quote_lock",
}


def supported_metaphor(frame: dict) -> str:
    value = str(frame.get("visual_metaphor") or "").strip()
    return value if value in SUPPORTED_METAPHORS else ""


def _items(frame: dict, min_count: int = 4, limit: int = 22) -> list[str]:
    support = [clamp_text(x, limit) for x in frame.get("support_items", []) if clean_text(x)]
    if len(support) >= min_count:
        return support[: max(min_count, 6)]
    for item in list_items(frame, min_count, limit):
        if item not in support:
            support.append(item)
    return support[: max(min_count, 6)]


def _blocks(frame: dict, role: str | None = None, limit: int = 6) -> list[dict[str, str]]:
    blocks = [b for b in frame.get("evidence_blocks", []) if isinstance(b, dict) and clean_text(b.get("text"))]
    if role:
        blocks = [b for b in blocks if str(b.get("role") or "") == role]
    if not blocks:
        blocks = [{"role": "category", "text": item} for item in _items(frame, 4, 24)]
    return blocks[:limit]


def _hero(frame: dict, fallback: str = "") -> str:
    return clamp_text(
        frame.get("hero_item")
        or frame.get("screen_text")
        or frame.get("scene_title")
        or item_or(_items(frame, 1, 28), 0, fallback),
        38,
    )


def render_open_book(frame: dict) -> str:
    items = _items(frame, 3, 24)
    quote = clamp_text(visible_note(frame, frame.get("visual_argument_short") or _hero(frame)), 48)
    return f"""
<div class="metaphor-open-book">
  <div class="book-sheet motion-step" style="--step:0">
    <section class="book-page book-left">
      <div class="book-mark">“</div>
      <div class="book-quote">{esc(quote)}</div>
      <div class="book-underline"></div>
    </section>
    <div class="book-fold"></div>
    <section class="book-page book-right">
      {''.join(f'<article class="book-note n{i+1} motion-step" style="--step:{i+1}"><b>{i+1:02d}</b><span>{esc(item)}</span></article>' for i, item in enumerate(items[:3]))}
    </section>
  </div>
</div>"""


def render_boundary_line(frame: dict) -> str:
    blocks = _blocks(frame, limit=3)
    while len(blocks) < 3:
        blocks.append({"role": "category", "text": ["说法", "证据", "边界"][len(blocks)]})
    labels = ["说法", "证据", "边界"]
    return f"""
<div class="metaphor-boundary">
  <div class="boundary-hero motion-step" style="--step:0">{esc(_hero(frame, "说法要有证据"))}</div>
  <div class="boundary-spine"></div>
  {''.join(f'<article class="boundary-note b{i+1} motion-step" style="--step:{i+1}"><b>{esc(labels[i])}</b><span>{esc(block["text"])}</span></article>' for i, block in enumerate(blocks[:3]))}
  <div class="boundary-take motion-step" style="--step:5">{esc(clamp_text(visible_note(frame, frame.get("caption_line") or ""), 36))}</div>
</div>"""


def render_editorial_margin(frame: dict) -> str:
    items = _items(frame, 3, 28)
    tools = [x for x in ["HTML", "CSS", "PNG/MP4"] if x.lower() in " ".join(items).lower()]
    if len(tools) < 3:
        tools = ["HTML", "CSS", "PNG/MP4"]
    return f"""
<div class="metaphor-editorial">
  <div class="editorial-rule motion-step" style="--step:0"></div>
  <div class="editorial-statement motion-step" style="--step:1">{esc(_hero(frame, "可编程的视频帧"))}</div>
  <pre class="editorial-code motion-step" style="--step:2"><code>&lt;frame&gt;
  title
  evidence
  caption
&lt;/frame&gt;</code></pre>
  <aside class="editorial-notes">
    {''.join(f'<article class="motion-step" style="--step:{i+3}"><b>{esc(item.split("，")[0][:8] or f"N{i+1}")}</b><span>{esc(item)}</span></article>' for i, item in enumerate(items[:3]))}
  </aside>
  <div class="editorial-tools">{''.join(f'<span class="motion-step" style="--step:{i+6}">{esc(tool)}</span>' for i, tool in enumerate(tools[:3]))}</div>
</div>"""


def render_concept_constellation(frame: dict) -> str:
    blocks = _blocks(frame, limit=5)
    while len(blocks) < 5:
        blocks.append({"role": "category", "text": ["色彩", "字体", "版面", "动效", "禁区"][len(blocks)]})
    return f"""
<div class="metaphor-constellation">
  <svg class="constellation-lines" viewBox="0 0 928 870" aria-hidden="true">
    <path d="M464 365 C310 275 205 305 118 170" />
    <path d="M464 365 C624 245 735 268 824 150" />
    <path d="M464 365 C300 475 220 610 130 710" />
    <path d="M464 365 C650 488 710 620 802 728" />
    <path d="M464 365 C500 190 450 95 480 40" />
  </svg>
  <div class="dna-core motion-step" style="--step:0"><small>VISUAL DNA</small><b>{esc(_hero(frame, "统一识别，不等于统一模板"))}</b></div>
  {''.join(f'<article class="orbit o{i+1} motion-step" style="--step:{i+1}"><b>{esc(block.get("role") or f"{i+1:02d}")}</b><span>{esc(block["text"])}</span></article>' for i, block in enumerate(blocks[:5]))}
</div>"""


def render_mobile_evidence_poster(frame: dict) -> str:
    items = _items(frame, 4, 18)
    return f"""
<div class="metaphor-mobile-poster">
  <div class="giant-metric motion-step" style="--step:0"><b>3s</b><span>{esc(_hero(frame, "一眼看懂"))}</span></div>
  <div class="phone-outline motion-step" style="--step:1">
    <div class="phone-top">SAFE READ</div>
    <div class="phone-main"></div>
    <div class="phone-caption-zone">CAPTION SAFE ZONE</div>
  </div>
  <div class="inspection-marks">
    {''.join(f'<article class="mark m{i+1} motion-step" style="--step:{i+2}"><b>{i+1:02d}</b><span>{esc(item)}</span></article>' for i, item in enumerate(items[:4]))}
  </div>
</div>"""


def render_quote_lock(frame: dict) -> str:
    items = _items(frame, 6, 16)
    return f"""
<div class="metaphor-quote-lock">
  <div class="quote-lock-main motion-step" style="--step:0">{esc(_hero(frame, "竞争点是工作流"))}</div>
  <div class="quote-lock-axis"></div>
  <div class="quote-lock-roles">
    {''.join(f'<div class="role-token motion-step" style="--step:{i+1}">{esc(item)}</div>' for i, item in enumerate(items[:6]))}
  </div>
  <div class="quote-lock-foot motion-step" style="--step:8">{esc(clamp_text(visible_note(frame, frame.get("caption_line") or ""), 34))}</div>
</div>"""


def render_metaphor(frame: dict) -> str:
    metaphor = supported_metaphor(frame)
    if metaphor == "open_book":
        return render_open_book(frame)
    if metaphor == "boundary_line":
        return render_boundary_line(frame)
    if metaphor == "editorial_margin":
        return render_editorial_margin(frame)
    if metaphor == "concept_constellation":
        return render_concept_constellation(frame)
    if metaphor == "mobile_evidence_poster":
        return render_mobile_evidence_poster(frame)
    if metaphor == "quote_lock":
        return render_quote_lock(frame)
    return ""
