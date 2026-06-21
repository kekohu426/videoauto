#!/usr/bin/env python3
from __future__ import annotations

import re

from video_pipeline.renderers.html.template_common import item_or, list_items, visible_note
from video_pipeline.renderers.html.text_utils import clean_text, clamp_text, esc


SUPPORTED_METAPHORS = {
    "open_book",
    "boundary_line",
    "editorial_margin",
    "concept_constellation",
    "mobile_evidence_poster",
    "quote_lock",
    "utility_workbench",
    "agent_ledger",
    "support_inbox",
    "learning_certificate",
    "code_memory_graph",
    "security_scanner",
    "inference_accelerator",
    "token_compressor",
    "skill_shelf",
    "social_radar",
    "container_engine",
    "research_scope",
    "marketplace_wall",
    "notebook_stack",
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


def _metric_parts(value: str) -> tuple[str, str]:
    text = clean_text(value)
    star_match = clean_text(text).replace(" ", "")
    if "star" in star_match.lower():
        number = re.sub(r"(?i)stars?", "", star_match).strip()
        return clamp_text(number, 10), "Star"
    for token in [" Star", " star", " stars", " 倍", " 万", " 个", " 种", " 类", "%"]:
        if token.strip() in text:
            if token == "%":
                left = text.split("%", 1)[0] + "%"
                right = text.split("%", 1)[1].strip()
            else:
                left, _, right = text.partition(token)
                left = (left + token).replace(" ", "")
            return clamp_text(left, 12), clamp_text(right or text, 24)
    return clamp_text(text, 14), ""


def _project_name_markup(name: str) -> tuple[str, str]:
    clean = clean_text(name)
    css_class = "normal"
    if "/" in clean and len(clean) > 18:
        left, right = clean.split("/", 1)
        markup = f"{esc(clamp_text(left, 16))}/<br>{esc(clamp_text(right, 18))}"
        css_class = "long"
    elif len(clean) > 18:
        markup = esc(clamp_text(clean, 32))
        css_class = "long"
    else:
        markup = esc(clean)
    if len(clean) > 28:
        css_class = "xlong"
    return markup, css_class


def _project_metric_source(frame: dict, project_name: str) -> str:
    blocks = _blocks(frame, limit=8)
    for block in blocks:
        text = clean_text(block.get("text"))
        if block.get("role") == "metric" and text and text != project_name:
            return text
    for block in blocks:
        text = clean_text(block.get("text"))
        if text and text != project_name and re.search(r"\d|%|倍|万|零\s*API|免费|Star", text, flags=re.I):
            return text
    if any(token in project_name.lower() for token in ["notebook", "skill", "agent", "container"]):
        return "开源项目"
    return "GitHub 项目"


def _project_payload(frame: dict) -> dict[str, object]:
    url = ""
    for block in _blocks(frame, limit=8):
        if block.get("role") == "url":
            url = clean_text(block.get("text", ""))
            break
    project_name = clean_text(frame.get("screen_title") or frame.get("hero_item") or "")
    repo = url.replace("https://github.com/", "") if url else project_name
    metric_source = _project_metric_source(frame, project_name)
    metric, unit = _metric_parts(metric_source)
    if metric_source in {"开源项目", "GitHub 项目"}:
        metric, unit = metric_source.replace("项目", ""), "项目"
    items = [item for item in _items(frame, 4, 30) if item and item != project_name]
    while len(items) < 4:
        items.append(["GitHub", "open source", "project", "watchlist"][len(items)])
    return {
        "project_name": project_name,
        "repo": repo,
        "url": url,
        "metric": metric,
        "unit": unit,
        "items": items[:5],
    }


def _project_art_hero(kind: str, payload: dict[str, object]) -> str:
    items = [str(x) for x in payload["items"]]
    metric = str(payload["metric"])
    unit = str(payload["unit"])
    if kind == "utility_workbench":
        return """
  <div class="art-hero workbench motion-step" style="--step:2">
    <div class="bench-top"></div>
    <div class="tool-slot wide">FancyZones</div><div class="tool-slot">Run</div><div class="tool-slot">OCR</div><div class="tool-slot">Rename</div>
  </div>"""
    if kind == "agent_ledger":
        return f"""
  <div class="art-hero ledger motion-step" style="--step:2">
    <div class="ledger-total"><b>{esc(metric)}</b><span>{esc(unit or "faster")}</span></div>
    {''.join(f'<div class="ledger-row"><span>{esc(label)}</span><b>{i+1:02d}</b></div>' for i, label in enumerate(items[:3]))}
  </div>"""
    if kind == "support_inbox":
        return f"""
  <div class="art-hero inbox motion-step" style="--step:2">
    {''.join(f'<div class="message-card m{i+1}"><b>{esc(["Web","WhatsApp","X"][i])}</b><span>{esc(item)}</span></div>' for i, item in enumerate(items[:3]))}
  </div>"""
    if kind == "learning_certificate":
        return f"""
  <div class="art-hero certificate motion-step" style="--step:2">
    <div class="cert-ribbon">CERTIFICATE</div><div class="cert-seal">{esc(metric)}</div>
    <div class="cert-lines">{''.join(f'<span>{esc(item)}</span>' for item in items[:3])}</div>
  </div>"""
    if kind == "code_memory_graph":
        return f"""
  <div class="art-hero codegraph motion-step" style="--step:2">
    <svg viewBox="0 0 760 430" aria-hidden="true"><path d="M85 225 C205 80 350 110 456 215 C585 345 635 155 710 80"/><path d="M116 310 C270 260 326 386 485 320 C590 270 624 328 705 360"/></svg>
    {''.join(f'<span class="node n{i+1}">{esc(item)}</span>' for i, item in enumerate(items[:4]))}
  </div>"""
    if kind == "security_scanner":
        return f"""
  <div class="art-hero scanner motion-step" style="--step:2">
    <div class="scan-beam"></div><div class="risk-score">{esc(metric)}</div>
    {''.join(f'<span>{esc(item)}</span>' for item in items[:3])}
  </div>"""
    if kind == "inference_accelerator":
        return f"""
  <div class="art-hero accelerator motion-step" style="--step:2">
    <div class="gauge"><b>{esc(metric)}</b><span>{esc(unit or "speed")}</span></div>
    <div class="cache-lanes"><i></i><i></i><i></i><i></i></div>
  </div>"""
    if kind == "token_compressor":
        return f"""
  <div class="art-hero compressor motion-step" style="--step:2">
    <div class="before-block">INPUT</div><div class="press-block">{esc(metric)}</div><div class="after-block">OUTPUT</div>
  </div>"""
    if kind == "social_radar":
        return f"""
  <div class="art-hero radar motion-step" style="--step:2">
    <div class="radar-ring r1"></div><div class="radar-ring r2"></div><div class="radar-sweep"></div>
    {''.join(f'<span class="ping p{i+1}">{esc(item)}</span>' for i, item in enumerate(items[:4]))}
  </div>"""
    if kind == "container_engine":
        return f"""
  <div class="art-hero containers motion-step" style="--step:2">
    {''.join(f'<div class="container-box c{i+1}">{esc(item)}</div>' for i, item in enumerate(items[:4]))}
  </div>"""
    if kind == "research_scope":
        return f"""
  <div class="art-hero scope motion-step" style="--step:2">
    <div class="scope-lens"></div>{''.join(f'<span class="source s{i+1}">{esc(item)}</span>' for i, item in enumerate(items[:4]))}
  </div>"""
    if kind == "marketplace_wall":
        return f"""
  <div class="art-hero marketplace motion-step" style="--step:2">
    {''.join(f'<div class="market-tile">{esc(item)}</div>' for item in items[:5])}
  </div>"""
    if kind == "notebook_stack":
        return f"""
  <div class="art-hero notebooks motion-step" style="--step:2">
    {''.join(f'<div class="notebook nb{i+1}">{esc(item)}</div>' for i, item in enumerate(items[:4]))}
  </div>"""
    return f"""
  <div class="art-hero shelf motion-step" style="--step:2">
    {''.join(f'<div class="shelf-card">{esc(item)}</div>' for item in items[:4])}
  </div>"""


def render_project_art(frame: dict, kind: str) -> str:
    payload = _project_payload(frame)
    project_name = str(payload["project_name"])
    repo = str(payload["repo"])
    metric = str(payload["metric"])
    unit = str(payload["unit"])
    items = [str(x) for x in payload["items"]]
    name_markup, name_class = _project_name_markup(project_name)
    return f"""
<div class="project-art project-art-{esc(kind)}">
  <div class="art-kicker motion-step" style="--step:0">OPEN SOURCE POSTER</div>
  <div class="art-name {name_class} motion-step" style="--step:1">{name_markup}</div>
  {_project_art_hero(kind, payload)}
  <div class="art-metric motion-step" style="--step:3"><b>{esc(metric)}</b><span>{esc(unit or "signal")}</span></div>
  <aside class="art-notes">
    {''.join(f'<article class="motion-step" style="--step:{i+4}"><b>{i+1:02d}</b><span>{esc(item)}</span></article>' for i, item in enumerate(items[:3]))}
  </aside>
  <div class="art-repo motion-step" style="--step:7">{esc(clamp_text(repo, 42))}</div>
</div>"""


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
    if str(frame.get("content_type") or "") == "open_source_project":
        url = ""
        for block in _blocks(frame, limit=8):
            if block.get("role") == "url":
                url = block.get("text", "")
                break
        repo = url.replace("https://github.com/", "") if url else clean_text(frame.get("screen_title"))
        project_name = clean_text(frame.get("screen_title") or repo)
        metric_source = _project_metric_source(frame, project_name)
        metric, unit = _metric_parts(metric_source)
        if metric_source in {"开源项目", "GitHub 项目"}:
            metric, unit = metric_source.replace("项目", ""), "项目"
        name_markup, name_class = _project_name_markup(project_name)
        signature = str(frame.get("layout_signature") or "")
        variant_class = "variant-b" if "check" in signature else "variant-c" if "field" in signature else "variant-a"
        chips = [project_name, "GitHub", metric]
        note_items = [item for item in items if item and item != project_name]
        return f"""
<div class="project-dossier {variant_class}">
  <div class="project-rail motion-step" style="--step:0"></div>
  <div class="project-kicker motion-step" style="--step:0">OPEN SOURCE FILE</div>
  <div class="project-name {name_class} motion-step" style="--step:1">{name_markup}</div>
  <div class="project-metric motion-step" style="--step:2"><b>{esc(metric)}</b><span>{esc(unit or "核心指标")}</span></div>
  <pre class="project-repo motion-step" style="--step:3"><code>repo: {esc(clamp_text(repo, 34))}
url : {esc(clamp_text(url or repo, 38))}</code></pre>
  <aside class="project-notes">
    {''.join(f'<article class="motion-step" style="--step:{i+4}"><b>{i+1:02d}</b><span>{esc(item)}</span></article>' for i, item in enumerate(note_items[:3]))}
  </aside>
  <div class="project-chips">{''.join(f'<span class="motion-step" style="--step:{i+7}">{esc(chip)}</span>' for i, chip in enumerate([x for x in chips if x][:3]))}</div>
</div>"""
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
    metric, unit = _metric_parts(_hero(frame, "一眼看懂"))
    return f"""
<div class="metaphor-mobile-poster">
  <div class="giant-metric motion-step" style="--step:0"><b>{esc(metric)}</b><span>{esc(unit or _hero(frame, "一眼看懂"))}</span></div>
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
    if metaphor in {
        "utility_workbench",
        "agent_ledger",
        "support_inbox",
        "learning_certificate",
        "code_memory_graph",
        "security_scanner",
        "inference_accelerator",
        "token_compressor",
        "skill_shelf",
        "social_radar",
        "container_engine",
        "research_scope",
        "marketplace_wall",
        "notebook_stack",
    }:
        return render_project_art(frame, metaphor)
    return ""
