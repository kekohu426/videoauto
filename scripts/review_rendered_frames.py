#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path


MOJIBAKE_MARKERS = [
    "\ufffd",
    "\u6fde\u56e7",
    "\u6fef\u6d98",
    "\u9366\u6d98",
    "\u9438\u751f",
    "\u59af\u00a7\u6f98",
    "\u9225\uff1f",
    "\u9242\uff1f",
    "\u9241\uff1f",
    "\u9983",
]
OLD_VISUAL_MARKERS = ["#0b1016", "#eef7f2", "dark terminal", "cyber", "rgba(25,38,49"]
LEGACY_BLUE_MARKERS = ["#2f7fbd", "--blue", "soft-blue", "blue tech dashboard"]
DESIGN_LEAK_PATTERNS = [
    r"证明[“\"']?",
    r"页面结构",
    r"主视觉模块",
    r"节点足够大",
    r"字幕安全区",
    r"画面要",
    r"\blayout\b",
    r"\btemplate\b",
    r"\bvisual\b",
    r"\brenderer\b",
]

EXPECTED_RENDERERS_BY_PAGE_TYPE = {
    "封面": {"Quote Editorial"},
    "判断": {"Quote Editorial"},
    "对比": {"Before After Board"},
    "流程": {"Timeline Scroll"},
    "链路": {"Timeline Scroll"},
    "清单": {"Method Notebook"},
    "方法": {"Method Notebook"},
    "矩阵": {"Relationship Map"},
    "分类": {"Relationship Map"},
    "表格": {"Method Notebook"},
    "字段": {"Method Notebook"},
    "时间轴": {"Timeline Scroll"},
    "金句": {"Quote Editorial"},
    "总结": {"Quote Editorial"},
}
INTERNAL_NOTE_MARKERS = [
    "用 data",
    "用 method",
    "用 quote",
]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def file_fingerprint(paths: list[Path]) -> list[dict]:
    items = []
    for path in paths:
        if not path.exists():
            items.append({"path": str(path), "missing": True})
            continue
        stat = path.stat()
        items.append({"path": str(path), "size": stat.st_size, "mtime_ns": stat.st_mtime_ns})
    return items


def maybe_use_cached_review(project: Path, fingerprint: list[dict]) -> bool:
    out = project / "working" / "visual_review.json"
    if not out.exists():
        return False
    try:
        review = read_json(out)
    except Exception:
        return False
    if review.get("input_fingerprint") != fingerprint:
        return False
    print(json.dumps(review.get("summary", {}) | {"decision": review.get("decision"), "out": str(out), "cached": True}, ensure_ascii=False, indent=2))
    return True


def file_size_ok(path: Path) -> bool:
    return path.exists() and path.stat().st_size > 20_000


def active_renderer_text(repo_root: Path) -> str:
    parts: list[str] = []
    renderer_dir = repo_root / "video_pipeline" / "renderers" / "html"
    for path in sorted(renderer_dir.glob("*.py")):
        parts.append(path.read_text(encoding="utf-8", errors="ignore"))
    cli_path = repo_root / "scripts" / "render_html_frames.py"
    if cli_path.exists():
        parts.append(cli_path.read_text(encoding="utf-8", errors="ignore"))
    return "\n".join(parts)


def mobile_score(path: Path, expected_texts: list[str]) -> dict:
    try:
        from rapidocr_onnxruntime import RapidOCR
    except Exception:
        return {"ok": False, "reason": "rapidocr_unavailable"}
    ocr = RapidOCR()
    result, _ = ocr(str(path))
    if not result:
        return {"ok": False, "reason": "no_ocr_text"}
    hits = 0
    low_y_hits = 0
    readable = 0
    seen = []
    for box, text, score in result:
        t = str(text).strip()
        if not t:
            continue
        seen.append(t)
        ys = [p[1] for p in box]
        h = max(ys) - min(ys)
        y = min(ys)
        if h >= 18 and score >= 0.45:
            readable += 1
        if y < 1360:
            low_y_hits += 1
        for target in expected_texts:
            target_clean = str(target).replace(" ", "").lower()
            text_clean = t.replace(" ", "").lower()
            if target_clean and (target_clean in text_clean or text_clean in target_clean):
                hits += 1
                break
    return {
        "ok": hits > 0 and readable >= 4,
        "hits": hits,
        "readable": readable,
        "low_y_hits": low_y_hits,
        "sample": seen[:12],
    }


def repeated_visible_texts(html_path: Path) -> list[str]:
    if not html_path.exists():
        return []
    html = html_path.read_text(encoding="utf-8", errors="ignore")
    html = re.sub(r"<script[\s\S]*?</script>", " ", html, flags=re.I)
    html = re.sub(r"<style[\s\S]*?</style>", " ", html, flags=re.I)
    texts = []
    ignored = {"旧做法", "新做法", "EDITORIAL NOTE", "书籍推荐", "值得打开", "信号判断"}
    for raw in re.findall(r">([^<>]{2,80})<", html):
        text = re.sub(r"\s+", " ", raw).strip()
        if not text or text in ignored:
            continue
        if re.fullmatch(r"[\d/ .:-]+", text):
            continue
        texts.append(text)
    counts = Counter(texts)
    return [text for text, count in counts.items() if count >= 2 and len(text) >= 4]


def frame_text_blob(frame: dict) -> str:
    return " ".join(
        str(value or "")
        for value in [
            frame.get("screen_text"),
            frame.get("scene_title"),
            frame.get("visual_task"),
            frame.get("layout"),
            frame.get("layout_intent"),
            frame.get("screen_title"),
            frame.get("speaker_point"),
            frame.get("visual_argument"),
            frame.get("callout"),
            frame.get("display_note"),
            " ".join(str(x) for x in frame.get("must_show_text", [])),
            " ".join(str(x) for x in frame.get("evidence_items", [])),
        ]
    )


def leaked_design_texts(values: list[str]) -> list[str]:
    leaked: list[str] = []
    for value in values:
        text = str(value or "").strip()
        if text and any(re.search(pattern, text, flags=re.I) for pattern in DESIGN_LEAK_PATTERNS):
            leaked.append(text)
    return leaked


def frame_metadata_issues(frame: dict) -> list[dict]:
    sid = frame.get("scene_id")
    issues: list[dict] = []
    text_blob = frame_text_blob(frame)
    lower = text_blob.lower()
    if any(marker.lower() in lower for marker in INTERNAL_NOTE_MARKERS):
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "internal_note_leaked",
                "message": "Internal template/design note leaked into visible frame fields.",
            }
        )
    if any(marker.lower() in lower for marker in ["agent control room", "blue tech dashboard", "generic ai gradient"]):
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "old_visual_style_leaked",
                "message": "Old dark/blue visual style leaked into frame fields.",
            }
        )
    visible_texts = [
        str(frame.get("screen_text") or "").strip(),
        str(frame.get("scene_title") or "").strip(),
        *[str(x).strip() for x in frame.get("must_show_text", [])],
    ]
    repeated = sorted({text for text in visible_texts if text and visible_texts.count(text) > 1})
    if repeated:
        issues.append(
            {
                "scene_id": sid,
                "severity": "warning",
                "code": "duplicate_frame_text",
                "message": f"Repeated frame text: {', '.join(repeated[:4])}",
            }
        )
    if len(str(frame.get("screen_text", ""))) > 28:
        issues.append(
            {
                "scene_id": sid,
                "severity": "warning",
                "code": "long_screen_text",
                "message": "Screen text may be too dense for mobile.",
            }
        )
    must_show = [str(x).strip() for x in frame.get("must_show_text", []) if str(x).strip()]
    evidence_items = [str(x).strip() for x in frame.get("evidence_items", []) if str(x).strip()]
    evidence_blocks = [x for x in frame.get("evidence_blocks", []) if isinstance(x, dict) and str(x.get("text") or "").strip()]
    layout_signature = str(frame.get("layout_signature") or "").strip()
    hero_item = str(frame.get("hero_item") or "").strip()
    leaked = leaked_design_texts(must_show)
    if leaked:
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "design_instruction_leaked_to_must_show",
                "message": f"Visible must_show_text contains design instructions: {', '.join(leaked[:3])}",
            }
        )
    if not str(frame.get("screen_title") or frame.get("screen_text") or "").strip():
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_screen_title",
                "message": "PPT page is missing a strong screen_title.",
            }
        )
    if not str(frame.get("visual_argument") or frame.get("visual_task") or "").strip():
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_visual_argument",
                "message": "PPT page is missing visual_argument: what the page proves visually.",
            }
        )
    if not str(frame.get("visual_argument_short") or frame.get("display_note") or "").strip():
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_visual_argument_short",
                "message": "PPT page is missing a short explanation line under the title.",
            }
        )
    if not str(frame.get("caption_line") or frame.get("speaker_point") or frame.get("voiceover") or "").strip():
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_caption_line",
                "message": "PPT page is missing caption_line for the bottom green narration bar.",
            }
        )
    if not str(frame.get("page_type") or "").strip():
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_page_type",
                "message": "PPT page is missing page_type, so template choice cannot be content-driven.",
            }
        )
    if len(evidence_items) < 3:
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "insufficient_evidence_items",
                "message": f"PPT page has only {len(evidence_items)} evidence_items; each page needs at least 3 on-screen information anchors.",
            }
        )
    if not layout_signature:
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_layout_signature",
                "message": "Frame is missing layout_signature, so design diversity cannot be controlled.",
            }
        )
    if not hero_item:
        issues.append(
            {
                "scene_id": sid,
                "severity": "warning",
                "code": "missing_hero_item",
                "message": "Frame is missing hero_item; renderer may fall back to an average card layout.",
            }
        )
    if len(evidence_blocks) < 3:
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "missing_evidence_blocks",
                "message": f"Frame has only {len(evidence_blocks)} evidence_blocks; v2 renderer needs role-tagged evidence.",
            }
        )
    family = str(frame.get("template_family") or "")
    creative = str(frame.get("creative_page_type") or "")
    page_type = str(frame.get("page_type") or "").strip()
    expected_creatives = EXPECTED_RENDERERS_BY_PAGE_TYPE.get(page_type)
    if expected_creatives and creative not in expected_creatives:
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "semantic_renderer_mismatch",
                "message": f"page_type={page_type} should render as {sorted(expected_creatives)}, got {creative or family}.",
            }
        )
    if page_type == "流程":
        node_like = [x for x in must_show if not any(marker in x for marker in ["旧做法", "新做法"])]
        if len(node_like) > 6:
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "warning",
                    "code": "workflow_node_count_high",
                    "message": f"Workflow page has {len(node_like)} visible anchors; renderer should compress to 5-6 large nodes.",
                }
            )
    roles = [str(x.get("role") or "") for x in evidence_blocks]
    if page_type == "对比" and not ("old" in roles and "new" in roles):
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "compare_missing_old_new_blocks",
                "message": "Comparison page needs evidence_blocks with both old and new roles.",
            }
        )
    if page_type == "矩阵" and not any(role in roles for role in ["category", "tool", "metric"]):
        issues.append(
            {
                "scene_id": sid,
                "severity": "warning",
                "code": "matrix_missing_category_blocks",
                "message": "Matrix page should include category/tool/metric evidence blocks.",
            }
        )
    min_items = 4 if family in {"Before After Bench", "Checklist", "Track", "Stack", "Loop"} or creative in {"Before After Board", "Method Notebook"} else 3
    if len(must_show) < min_items:
        issues.append(
            {
                "scene_id": sid,
                "severity": "blocker",
                "code": "low_information_density",
                "message": f"Frame has only {len(must_show)} must_show_text items; {family or creative} needs at least {min_items}.",
            }
        )
    if family == "Before After Bench":
        old_hits = [x for x in must_show if re.match(r"^(旧做法|以前|过去|RPA|Old|Before)\s*[:：]", x, flags=re.I)]
        new_hits = [x for x in must_show if re.match(r"^(新做法|现在|未来|Codex|Agent|New|After)\s*[:：]", x, flags=re.I)]
        if len(must_show) < 4 or not (old_hits and new_hits):
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "blocker",
                    "code": "weak_before_after_structure",
                    "message": "Before After Bench must include enough old-side and new-side evidence, not just a title pair.",
                }
            )
    return issues


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    args = parser.parse_args()
    project = Path(args.project_dir).resolve()
    manifest_path = project / "working" / "frame_render_manifest.json"
    index_path = project / "html_frames" / "index.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Missing frame_render_manifest.json: {manifest_path}")
    if not index_path.exists():
        raise FileNotFoundError(f"Missing html frame index. Run render-html-frames first: {index_path}")

    manifest = read_json(manifest_path)
    index = read_json(index_path)
    fingerprint_paths = [manifest_path, index_path]
    for record in index.get("rendered", []):
        for key in ("html", "png"):
            path = Path(str(record.get(key) or ""))
            if path.exists():
                fingerprint_paths.append(path)
    renderer_dir = Path(__file__).resolve().parents[1] / "video_pipeline" / "renderers" / "html"
    fingerprint_paths.extend(sorted(renderer_dir.glob("*.py")))
    fingerprint = file_fingerprint(fingerprint_paths)
    if maybe_use_cached_review(project, fingerprint):
        return
    issues = []
    repo_root = Path(__file__).resolve().parents[1]
    renderer_text = active_renderer_text(repo_root)
    for marker in MOJIBAKE_MARKERS:
        if marker in renderer_text:
            issues.append(
                {
                    "scene_id": None,
                    "severity": "blocker",
                    "code": "renderer_mojibake_literal",
                    "message": f"Renderer still contains mojibake marker: {marker}",
                }
            )
            break
    old_hits = [m for m in OLD_VISUAL_MARKERS if m in renderer_text]
    if old_hits:
        issues.append(
            {
                "scene_id": None,
                "severity": "warning",
                "code": "legacy_visual_literals",
                "message": f"Renderer still contains legacy visual tokens: {', '.join(old_hits[:4])}",
            }
        )
    blue_hits = [m for m in LEGACY_BLUE_MARKERS if m in renderer_text]
    if blue_hits:
        issues.append(
            {
                "scene_id": None,
                "severity": "warning",
                "code": "legacy_blue_style_literals",
                "message": f"Legacy blue style tokens are still present somewhere in renderer/scripts: {', '.join(blue_hits[:4])}",
            }
        )

    rendered_records = {int(r["scene_id"]): r for r in index.get("rendered", [])}
    skipped_records = {int(r["scene_id"]): r for r in index.get("skipped", [])}
    frames = manifest.get("frames", [])
    passed = []
    families = []
    variants = []
    creative_types = []
    layout_signatures = []
    visual_metaphors = []
    art_direction_count = 0
    non_card_layout_hits = 0
    missing_creative_type = []
    screenshot_worthy = 0
    mobile_qc = {}
    caption_bar_present = 0
    module_scale_hits = 0

    for frame in frames:
        sid = int(frame["scene_id"])
        issues.extend(frame_metadata_issues(frame))
        family = frame.get("template_family")
        variant = frame.get("template_variant")
        creative_page_type = frame.get("creative_page_type")
        layout_signature = str(frame.get("layout_signature") or "")
        visual_metaphor = str(frame.get("visual_metaphor") or "").strip()
        families.append(family)
        variants.append((family, variant))
        if layout_signature:
            layout_signatures.append(layout_signature)
        if visual_metaphor:
            visual_metaphors.append(visual_metaphor)
        else:
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "warning",
                    "code": "missing_visual_metaphor",
                    "message": "Frame is missing visual_metaphor; renderer may rely on older template logic.",
                }
            )
        if isinstance(frame.get("art_direction"), dict) and frame.get("art_direction"):
            art_direction_count += 1
        else:
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "warning",
                    "code": "missing_art_direction",
                    "message": "Frame is missing art_direction; poster-like composition may be less specific.",
                }
            )
        if visual_metaphor in {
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
        }:
            non_card_layout_hits += 1
        if creative_page_type:
            creative_types.append(str(creative_page_type))
        else:
            missing_creative_type.append(sid)
        if frame.get("screenshot_worthy"):
            screenshot_worthy += 1
        if sid in skipped_records:
            severity = "blocker" if frame.get("screenshot_required") else "warning"
            issues.append(
                {
                    "scene_id": sid,
                    "severity": severity,
                    "code": "missing_render",
                    "message": skipped_records[sid].get("error", "frame was skipped"),
                }
            )
            continue
        record = rendered_records.get(sid)
        if not record:
            issues.append({"scene_id": sid, "severity": "blocker", "code": "missing_png", "message": "No rendered PNG record."})
            continue
        png = Path(record.get("png", ""))
        if not file_size_ok(png):
            issues.append({"scene_id": sid, "severity": "blocker", "code": "tiny_or_missing_png", "message": str(png)})
            continue
        html_path = Path(record.get("html", ""))
        html_text = html_path.read_text(encoding="utf-8", errors="ignore") if html_path.exists() else ""
        if 'class="caption-bar' in html_text:
            caption_bar_present += 1
        else:
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "warning",
                    "code": "missing_caption_bar",
                    "message": "Rendered HTML has no page takeaway bar; final burned subtitles should be the only narration layer.",
                }
            )
        if any(
            token in html_text
            for token in [
                "ppt-workflow-track",
                "taxonomy-board",
                "motion-board",
                "paper-table",
                "task-cards",
                "before-after-bench",
                "summary-roles",
                "creative-quote-editorial",
                "metaphor-open-book",
                "metaphor-boundary",
                "metaphor-editorial",
                "metaphor-constellation",
                "metaphor-mobile-poster",
                "metaphor-quote-lock",
                "project-art-",
            ]
        ):
            module_scale_hits += 1
        repeated = repeated_visible_texts(html_path)
        if repeated:
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "warning",
                    "code": "repeated_visible_text",
                    "message": f"Repeated visible text in HTML: {', '.join(repeated[:4])}",
                }
            )
        if not frame.get("must_show_text"):
            issues.append({"scene_id": sid, "severity": "warning", "code": "missing_must_show_text", "message": "No must_show_text anchors."})
        screen_text = str(frame.get("screen_text", ""))
        must_text = " ".join(str(x) for x in frame.get("must_show_text", []))
        family = str(frame.get("template_family", ""))
        creative = str(frame.get("creative_page_type", ""))
        text_blob = screen_text + must_text
        if any(x in text_blob for x in ["真正的原创者", "一直在进化", "金句"]) and family in {"Before After Bench", "Case File"}:
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "blocker",
                    "code": "semantic_template_mismatch",
                    "message": "Quote/closing content must not render with comparison or case-file templates.",
                }
            )
        if any(x in text_blob for x in ["三层模型", "表层结果", "表达系统", "生产系统"]) and creative == "Research Card":
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "blocker",
                    "code": "semantic_template_mismatch",
                    "message": "Framework/model content must not render as a research/book card.",
                }
            )
        mobile = mobile_score(png, list(frame.get("must_show_text", [])) + [screen_text, frame.get("voiceover", "")])
        mobile_qc[str(sid)] = mobile
        if not mobile.get("ok"):
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "warning",
                    "code": "mobile_readability",
                    "message": mobile.get("reason") or f"hits={mobile.get('hits', 0)}, readable={mobile.get('readable', 0)}",
                }
            )
        if mobile.get("low_y_hits", 0) > 2:
            issues.append(
                {
                    "scene_id": sid,
                    "severity": "warning",
                    "code": "subtitle_collision_risk",
                    "message": "OCR found many low-area text hits; subtitle may collide with content.",
                }
            )
        passed.append(sid)

    for i in range(2, len(variants)):
        if variants[i] == variants[i - 1] == variants[i - 2]:
            issues.append(
                {
                    "scene_id": frames[i]["scene_id"],
                    "severity": "warning",
                    "code": "template_repetition",
                    "message": f"Three consecutive frames use {variants[i][0]} / {variants[i][1]}.",
                }
            )
    creative_layouts = [
        (
            str(frame.get("creative_page_type") or ""),
            str(frame.get("template_variant") or ""),
        )
        for frame in frames
    ]
    for i in range(2, len(creative_layouts)):
        if creative_layouts[i] == creative_layouts[i - 1] == creative_layouts[i - 2] and creative_layouts[i][0]:
            issues.append(
                {
                    "scene_id": frames[i]["scene_id"],
                    "severity": "blocker",
                    "code": "three_consecutive_same_layout",
                    "message": f"Three consecutive frames use the same creative page type and variant: {creative_layouts[i][0]} / {creative_layouts[i][1]}.",
                }
            )
    for i in range(2, len(frames)):
        current = str(frames[i].get("layout_signature") or "")
        if current and current == str(frames[i - 1].get("layout_signature") or "") == str(frames[i - 2].get("layout_signature") or ""):
            issues.append(
                {
                    "scene_id": frames[i]["scene_id"],
                    "severity": "blocker",
                    "code": "three_consecutive_same_layout_signature",
                    "message": f"Three consecutive frames use the same layout_signature: {current}.",
                }
            )
        current_combo = (
            str(frames[i].get("visual_metaphor") or ""),
            str(frames[i].get("layout_signature") or ""),
        )
        if (
            current_combo[0]
            and current_combo == (
                str(frames[i - 1].get("visual_metaphor") or ""),
                str(frames[i - 1].get("layout_signature") or ""),
            )
            and current_combo == (
                str(frames[i - 2].get("visual_metaphor") or ""),
                str(frames[i - 2].get("layout_signature") or ""),
            )
        ):
            issues.append(
                {
                    "scene_id": frames[i]["scene_id"],
                    "severity": "blocker",
                    "code": "three_consecutive_same_visual_metaphor",
                    "message": f"Three consecutive frames use the same visual_metaphor/layout_signature: {current_combo[0]} / {current_combo[1]}.",
                }
            )

    family_count = Counter(families)
    creative_type_count = Counter(creative_types)
    layout_signature_count = Counter(layout_signatures)
    visual_metaphor_count = Counter(visual_metaphors)
    screenshot_ratio = screenshot_worthy / max(len(frames), 1)
    if len(frames) < 12:
        issues.append(
            {
                "scene_id": None,
                "severity": "warning",
                "code": "short_ppt_deck",
                "message": f"Only {len(frames)} frames; article-style PPT videos should usually have 12-20 pages.",
            }
        )
    if missing_creative_type:
        issues.append(
            {
                "scene_id": None,
                "severity": "warning",
                "code": "missing_creative_page_type",
                "message": f"Frames missing creative_page_type: {missing_creative_type[:8]}",
            }
        )
    if len(family_count) < 4 and len(frames) >= 8:
        issues.append(
            {
                "scene_id": None,
                "severity": "warning",
                "code": "low_template_diversity",
                "message": f"Only {len(family_count)} template families used.",
            }
        )
    if len(creative_type_count) < 4 and len(frames) >= 8:
        issues.append(
            {
                "scene_id": None,
                "severity": "warning",
                "code": "low_creative_type_diversity",
                "message": f"Only {len(creative_type_count)} creative page types used.",
            }
        )
    if screenshot_ratio < 0.30:
        issues.append(
            {
                "scene_id": None,
                "severity": "warning",
                "code": "low_screenshot_value",
                "message": f"Screenshot-worthy ratio is {screenshot_ratio:.0%}; target is at least 30%.",
            }
        )

    blockers = [x for x in issues if x["severity"] == "blocker"]
    total = max(len(frames), 1)
    caption_ratio = caption_bar_present / total
    module_scale_score = round(module_scale_hits / total, 3)
    layout_diversity_score = round(min(len(family_count), 6) / 6, 3)
    layout_signature_diversity = round(min(len(layout_signature_count), 8) / 8, 3)
    visual_metaphor_diversity = round(min(len(visual_metaphor_count), 10) / 10, 3)
    art_direction_coverage = round(art_direction_count / total, 3)
    non_card_layout_ratio = round(non_card_layout_hits / total, 3)
    ppt_density_score = round(sum(1 for f in frames if len(f.get("evidence_items") or []) >= 3 and f.get("visual_argument_short")) / total, 3)
    hero_module_ratio = round(sum(1 for f in frames if f.get("hero_item") and f.get("layout_signature")) / total, 3)
    screenshot_worthiness_score = round(
        sum(1 for f in frames if f.get("screenshot_value") or f.get("screenshot_worthy") or len(f.get("evidence_blocks") or []) >= 3) / total,
        3,
    )
    visual_hierarchy_score = round(
        sum(1 for f in frames if f.get("screen_title") and f.get("visual_argument_short") and f.get("hero_item") and f.get("caption_line")) / total,
        3,
    )
    semantic_score = round(
        sum(
            1
            for f in frames
            if str(f.get("creative_page_type") or "") in EXPECTED_RENDERERS_BY_PAGE_TYPE.get(str(f.get("page_type") or "").strip(), {str(f.get("creative_page_type") or "")})
        )
        / total,
        3,
    )
    leakage_score = round(sum(1 for f in frames if not leaked_design_texts([str(x) for x in f.get("must_show_text", [])])) / total, 3)
    mvp_alignment_score = round((caption_ratio + module_scale_score + layout_diversity_score + ppt_density_score + semantic_score + leakage_score + layout_signature_diversity + hero_module_ratio + visual_hierarchy_score) / 9, 3)
    review = {
        "version": "v3_mobile_renderer_scan",
        "project_dir": str(project),
        "decision": "pass" if not blockers else "needs_assets_or_fix",
        "summary": {
            "total_frames": len(frames),
            "rendered_frames": len(rendered_records),
            "skipped_frames": len(skipped_records),
            "passed_frame_ids": passed,
            "template_family_counts": dict(family_count),
            "creative_page_type_counts": dict(creative_type_count),
            "layout_signature_counts": dict(layout_signature_count),
            "visual_metaphor_counts": dict(visual_metaphor_count),
            "screenshot_worthy_ratio": round(screenshot_ratio, 3),
            "blockers": len(blockers),
            "warnings": len([x for x in issues if x["severity"] == "warning"]),
            "mobile_qc": {
                "frames_checked": len(mobile_qc),
                "frames_ok": sum(1 for v in mobile_qc.values() if v.get("ok")),
            },
            "mvp_alignment_score": mvp_alignment_score,
            "module_scale_score": module_scale_score,
            "caption_bar_present": round(caption_ratio, 3),
            "layout_diversity_score": layout_diversity_score,
            "layout_signature_diversity": layout_signature_diversity,
            "visual_metaphor_diversity": visual_metaphor_diversity,
            "art_direction_coverage": art_direction_coverage,
            "non_card_layout_ratio": non_card_layout_ratio,
            "ppt_density_score": ppt_density_score,
            "semantic_mapping_score": semantic_score,
            "visible_content_clean_score": leakage_score,
            "hero_module_ratio": hero_module_ratio,
            "screenshot_worthiness_score": screenshot_worthiness_score,
            "visual_hierarchy_score": visual_hierarchy_score,
        },
        "quality_gates": {
            "text_accuracy": "exact text is rendered by HTML/CSS; screenshot UI text requires real screenshots",
            "subtitle_safe_area": "reserved bottom safe area in the renderer",
            "template_repetition": "checked",
            "creative_page_types": "checked",
            "avocado_cream_dna": "active renderer package scan",
            "screenshot_assets": "checked",
            "critical_entities": "must_show_text present check",
            "mobile_readability": "OCR on rendered PNGs and phone-first readability",
        },
        "mobile_qc": mobile_qc,
        "issues": issues,
        "input_fingerprint": fingerprint,
        "next_actions": [
            "Add missing screenshot assets under raw/screenshots before rendering skipped Inspection scenes.",
            "Manually inspect sample PNGs on mobile-sized thumbnails before batch rendering a full video.",
            "Tighten any long screen_text to keep frames screenshot-ready.",
        ],
    }
    out = project / "working" / "visual_review.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(review, ensure_ascii=False, indent=2), encoding="utf-8")
    delivery = project / "delivery"
    delivery.mkdir(parents=True, exist_ok=True)
    (delivery / "visual_review.json").write_text(json.dumps(review, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(review["summary"] | {"decision": review["decision"], "out": str(out)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
