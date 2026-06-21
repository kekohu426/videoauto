#!/usr/bin/env python3
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.domain.visual_config import TEMPLATE_FAMILIES
from video_pipeline.domain.storyboard import (
    as_list,
    compact_text,
    extract_keywords,
    find_story_source,
    normalize_scenes,
    read_json,
    write_json,
)
from video_pipeline.domain.ppt_design_system import enrich_design_fields, layout_signature_for
from video_pipeline.domain.visual_matching import (
    content_type_for_intent,
    creative_page_type_for_intent,
    infer_intent,
    motion_recipe_for_page_type,
    template_for_intent,
    variant_for_scene,
)
from video_pipeline.renderers.html.content_blocks import looks_like_internal_note


def explicit_template_family(scene: dict) -> str | None:
    for key in ["template_family_hint", "template_family", "frame_role"]:
        value = str(scene.get(key) or "").strip()
        if value in TEMPLATE_FAMILIES:
            return value
    return None


def explicit_template_variant(scene: dict) -> str | None:
    for key in ["template_variant_hint", "template_variant"]:
        value = str(scene.get(key) or "").strip().upper()
        if value in {"A", "B", "C"}:
            return value
    return None


def normalized_page_type(scene: dict) -> str:
    return str(scene.get("page_type") or "").strip().lower()


def intent_from_page_type(scene: dict) -> str | None:
    page_type = normalized_page_type(scene)
    mapping = {
        "封面": "hook",
        "cover": "hook",
        "判断": "hook",
        "quote": "quote",
        "观点": "quote",
        "对比": "before_after_bench",
        "before after": "before_after_bench",
        "before_after": "before_after_bench",
        "流程": "process",
        "链路": "process",
        "workflow": "process",
        "清单": "checklist",
        "方法": "checklist",
        "checklist": "checklist",
        "矩阵": "framework",
        "分类": "framework",
        "matrix": "framework",
        "表格": "framework",
        "字段": "framework",
        "table": "framework",
        "时间轴": "timeline",
        "timeline": "timeline",
        "金句": "summary",
        "总结": "summary",
        "summary": "summary",
    }
    return mapping.get(page_type)


def template_family_from_page_type(scene: dict) -> str | None:
    page_type = normalized_page_type(scene)
    mapping = {
        "封面": "Quote Poster",
        "cover": "Quote Poster",
        "判断": "Quote Poster",
        "quote": "Quote Poster",
        "观点": "Quote Poster",
        "对比": "Before After Bench",
        "before after": "Before After Bench",
        "before_after": "Before After Bench",
        "流程": "Timeline Film",
        "链路": "Timeline Film",
        "workflow": "Timeline Film",
        "清单": "Checklist",
        "方法": "Checklist",
        "checklist": "Checklist",
        "矩阵": "Map",
        "分类": "Map",
        "matrix": "Map",
        "表格": "Checklist",
        "字段": "Checklist",
        "table": "Checklist",
        "时间轴": "Timeline Film",
        "timeline": "Timeline Film",
        "金句": "Summary",
        "总结": "Summary",
        "summary": "Summary",
    }
    family = mapping.get(page_type)
    return family if family in TEMPLATE_FAMILIES else None


def creative_page_type_from_page_type(scene: dict) -> str | None:
    page_type = normalized_page_type(scene)
    mapping = {
        "封面": "Quote Editorial",
        "cover": "Quote Editorial",
        "判断": "Quote Editorial",
        "quote": "Quote Editorial",
        "观点": "Quote Editorial",
        "对比": "Before After Board",
        "before after": "Before After Board",
        "before_after": "Before After Board",
        "流程": "Timeline Scroll",
        "链路": "Timeline Scroll",
        "workflow": "Timeline Scroll",
        "清单": "Method Notebook",
        "方法": "Method Notebook",
        "checklist": "Method Notebook",
        "矩阵": "Relationship Map",
        "分类": "Relationship Map",
        "matrix": "Relationship Map",
        "表格": "Method Notebook",
        "字段": "Method Notebook",
        "table": "Method Notebook",
        "时间轴": "Timeline Scroll",
        "timeline": "Timeline Scroll",
        "金句": "Quote Editorial",
        "总结": "Quote Editorial",
        "summary": "Quote Editorial",
    }
    return mapping.get(page_type)


def information_type(scene: dict, intent: str) -> str:
    if scene.get("visual_type") == "screenshot" or scene.get("screenshot_asset"):
        return "real_ui"
    return {
        "hook": "core_opinion",
        "contrast": "comparison",
        "process": "workflow",
        "mechanism": "system_mechanism",
        "risk": "risk_control",
        "framework": "framework",
        "trend": "signal",
        "checklist": "action_steps",
        "summary": "route_map",
    }.get(intent, "explanation")


def template_family_for_creative_type(scene: dict, intent: str, fallback: str) -> str:
    explicit = explicit_template_family(scene)
    if explicit:
        return explicit
    page_family = template_family_from_page_type(scene)
    if page_family:
        return page_family
    page_type = creative_page_type_for_intent(intent, scene)
    if page_type == "Data Poster":
        return "Data Evidence Stack"
    if page_type == "Annotated Desk":
        return "Inspection"
    if page_type == "Research Card":
        return "Case File"
    if page_type == "Timeline Scroll":
        return "Timeline Film"
    if page_type == "Relationship Map":
        return "Map"
    if page_type == "Method Notebook":
        if intent in {"process", "mechanism"}:
            return fallback
        return "Checklist" if fallback in {"Map", "Track"} else fallback
    if page_type == "Quote Editorial":
        return "Quote Poster" if intent != "summary" else "Summary"
    if page_type == "Before After Board":
        return "Before After Bench"
    if page_type == "Case File":
        return "Case File"
    if page_type == "Signal Board":
        return "Radar"
    return fallback


def text_density(scene: dict) -> str:
    count = len(str(scene.get("screen_text", ""))) + sum(len(x) for x in scene.get("must_show_text", []))
    if count > 80:
        return "high"
    if count > 38:
        return "medium"
    return "low"


def risk_level(scene: dict) -> str:
    text = " ".join([str(scene.get(k, "")) for k in ["screen_text", "scene_title", "visual_task", "layout"]])
    if scene.get("visual_type") == "screenshot":
        return "high" if not scene.get("screenshot_asset") else "medium"
    if any(x in text.lower() for x in ["url", "api", "key", "权限", "风险", "错误"]):
        return "medium"
    return "low"


def clean_piece(value: object) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    return text.strip(" ，,。；;：:.、|/\\-")


def add_unique(items: list[str], value: object, limit: int = 34) -> None:
    text = clean_piece(value)
    if not text:
        return
    if len(text) > limit:
        text = text[: limit - 1].rstrip() + "..."
    compact = re.sub(r"\s+", "", text).lower()
    for item in items:
        other = re.sub(r"\s+", "", item).lower()
        if compact == other:
            return
    items.append(text)


def short_clauses(text: object) -> list[str]:
    raw = clean_piece(text)
    if not raw:
        return []
    parts = re.split(r"[。；;！!？?\n]+|(?:，|,)(?=[^，,]{2,18}(?:，|,|。|$))", raw)
    out: list[str] = []
    for part in parts:
        part = clean_piece(part)
        if 2 <= len(part) <= 26 and not re.search(r"(画面|布局|使用|呈现|visual|template)", part, flags=re.I):
            out.append(part)
    return out


def concise_keywords(scene: dict) -> list[str]:
    text = " ".join(
        str(scene.get(key) or "")
        for key in ["screen_text", "core_idea", "voiceover"]
    )
    return [x for x in extract_keywords(text) if 2 <= len(x) <= 12]


def split_contrast_claim(scene: dict) -> tuple[str, str]:
    texts = [clean_piece(scene.get(key)) for key in ["speaker_point", "voiceover", "screen_text", "core_idea"]]
    for text in texts:
        explicit = re.search(r"旧(?:问题|做法|方式|认知)是?(.+?)[；;。]\s*新(?:判断|做法|方式|认知)是?(.+?)(?:[。；;]|$)", text)
        if explicit:
            return clean_piece(explicit.group(1)), clean_piece(explicit.group(2))
        ai_html = re.search(r"(AI\s*生图.+?)[；;]\s*((?:HTML|HTML/CSS).+?)(?:[。；;]|$)", text, flags=re.I)
        if ai_html:
            return clean_piece(ai_html.group(1)), clean_piece(ai_html.group(2))
    text = clean_piece(" ".join(texts))
    match = re.search(r"不是(.+?)[，,；;]\s*(?:而是|是)(.+)", text)
    if match:
        return clean_piece(match.group(1)), clean_piece(match.group(2))
    match = re.search(r"(.+?)\s+(?:vs|VS|Vs)\s+(.+)", text)
    if match:
        return clean_piece(match.group(1)), clean_piece(match.group(2))
    return "", ""


def classify_contrast_item(value: object) -> tuple[str | None, str]:
    text = clean_piece(value)
    if not text:
        return None, ""
    if text in {"AI", "HTML", "CSS", "URL", "软件", "生图", "剪辑"}:
        return None, text
    embedded = re.search(r"旧(?:问题|做法|方式|认知)是?(.+?)[；;。]\s*新(?:判断|做法|方式|认知)是?(.+?)(?:[。；;]|$)", text)
    if embedded:
        return "both", f"{clean_piece(embedded.group(1))}|||{clean_piece(embedded.group(2))}"
    ai_html = re.search(r"(AI\s*生图.+?)[；;]\s*((?:HTML|HTML/CSS).+?)(?:[。；;]|$)", text, flags=re.I)
    if ai_html:
        return "both", f"{clean_piece(ai_html.group(1))}|||{clean_piece(ai_html.group(2))}"
    old_match = re.match(r"^(?:旧问题|旧做法|旧方式|旧认知|以前|过去|Before|Old)是?\s*[:：]?\s*(.+)", text, flags=re.I)
    if old_match:
        return "old", clean_piece(old_match.group(1))
    new_match = re.match(r"^(?:新判断|新做法|新方式|新认知|现在|未来|After|New)是?\s*[:：]?\s*(.+)", text, flags=re.I)
    if new_match:
        return "new", clean_piece(new_match.group(1))
    if any(marker in text for marker in ["AI 生图", "文字错", "URL 错", "排版不稳", "风格不统一", "抽象背景", "只找", "工具问题", "演另一套"]):
        return "old", text
    if any(marker in text for marker in ["HTML", "CSS", "精准", "可控", "准确承载", "工作流", "搭系统", "持续生产", "关键数字", "方法论名", "GitHub URL"]):
        return "new", text
    return None, text


def contrast_fallbacks(scene: dict) -> tuple[list[str], list[str]]:
    blob = " ".join(
        str(scene.get(key) or "")
        for key in ["screen_title", "screen_text", "core_idea", "voiceover", "speaker_point"]
    )
    blob += " " + " ".join(str(x) for x in as_list(scene.get("evidence_items")))
    if "HTML" in blob or "CSS" in blob:
        return ["AI 生图文字和 URL 不稳", "排版和风格不统一"], ["HTML/CSS 精准可控", "字号、布局、安全区稳定"]
    if "口播" in blob and "画面" in blob:
        return ["口播和画面脱节", "抽象背景没有证据"], ["URL/数字准确上屏", "关键词由 HTML 承载"]
    if "工具" in blob or "系统" in blob:
        return ["只找剪辑/生图/配音工具", "做完一条就结束"], ["搭内容生产系统", "持续生成、检查、迭代"]
    return ["只看表面问题", "画面缺少证据"], ["用系统承载内容", "信息准确上屏"]


def frame_min_items(family: str, creative_page_type: str) -> int:
    if family == "Before After Bench" or creative_page_type == "Before After Board":
        return 4
    if family in {"Checklist", "Track", "Stack", "Loop"} or creative_page_type == "Method Notebook":
        return 4
    if family in {"Quote Poster", "Summary"}:
        return 3
    return 3


def enriched_display_note(scene: dict, intent: str) -> str:
    for key in ["visual_argument_short", "display_note", "callout"]:
        value = clean_piece(scene.get(key))
        if value and not looks_like_internal_note(value):
            return compact_text(value, 32)
    voice_clauses = short_clauses(scene.get("voiceover"))
    if voice_clauses:
        return compact_text(voice_clauses[0], 32)
    return ""


def enrich_must_show_text(scene: dict, family: str, creative_page_type: str, intent: str) -> list[str]:
    items: list[str] = []
    for key in ["screen_title", "evidence_items"]:
        for value in as_list(scene.get(key)):
            add_unique(items, value, limit=34)
    for key in ["must_show_text", "must_keep_info", "labels"]:
        for value in as_list(scene.get(key)):
            add_unique(items, value)
    for entity in scene.get("must_show_entities") or []:
        if isinstance(entity, dict):
            add_unique(items, entity.get("value"))
        else:
            add_unique(items, entity)
    add_unique(items, scene.get("screen_text") or scene.get("core_idea"), limit=30)

    clauses: list[str] = []
    for key in ["voiceover"]:
        clauses.extend(short_clauses(scene.get(key)))

    if family == "Before After Bench" or creative_page_type == "Before After Board":
        old_claim, new_claim = split_contrast_claim(scene)
        old_items: list[str] = []
        new_items: list[str] = []
        if old_claim:
            add_unique(old_items, old_claim, limit=26)
        if new_claim:
            add_unique(new_items, new_claim, limit=26)
        labels = [clean_piece(x) for x in as_list(scene.get("labels")) if clean_piece(x)]
        must_keep = [clean_piece(x) for x in as_list(scene.get("must_keep_info")) if clean_piece(x)]
        evidence = [clean_piece(x) for x in as_list(scene.get("evidence_items")) if clean_piece(x)]
        current_must = [clean_piece(x) for x in as_list(scene.get("must_show_text")) if clean_piece(x)]
        pool = evidence + must_keep + labels + current_must + clauses
        for value in pool:
            side, text = classify_contrast_item(value)
            if side == "both":
                old_text, new_text = text.split("|||", 1)
                add_unique(old_items, old_text, limit=26)
                add_unique(new_items, new_text, limit=26)
            elif side == "old":
                add_unique(old_items, text, limit=26)
            elif side == "new":
                add_unique(new_items, text, limit=26)
        fallback_old, fallback_new = contrast_fallbacks(scene)
        for value in fallback_old:
            if len(old_items) >= 2:
                break
            add_unique(old_items, value, limit=26)
        for value in fallback_new:
            if len(new_items) >= 2:
                break
            add_unique(new_items, value, limit=26)
        contrast_items: list[str] = []
        for value in old_items[:3]:
            add_unique(contrast_items, f"旧做法: {value}", limit=30)
        for value in new_items[:3]:
            add_unique(contrast_items, f"新做法: {value}", limit=30)
        for value in contrast_items:
            add_unique(items, value, limit=28)
        if contrast_items:
            prioritized: list[str] = []
            for value in contrast_items + items:
                add_unique(prioritized, value, limit=28)
            items = prioritized
        old_visible = any(re.match(r"^(旧做法|以前|过去|Before|Old)\s*[:：]", x, flags=re.I) for x in items)
        new_visible = any(re.match(r"^(新做法|现在|未来|After|New)\s*[:：]", x, flags=re.I) for x in items)
        if not old_visible:
            items.insert(0, "旧做法：只找工具")
        if not new_visible:
            items.insert(1, "新做法：搭系统")
    else:
        for value in clauses:
            add_unique(items, value, limit=30)
        for value in concise_keywords(scene):
            add_unique(items, value, limit=18)

    min_count = frame_min_items(family, creative_page_type)
    fallback_labels = {
        "hook": ["争议判断", "为什么要看", "新旧自动化冲突"],
        "process": ["触发变化", "流程断点", "结果卡住", "需要重设"],
        "mechanism": ["给目标", "读上下文", "执行验证", "继续修复"],
        "framework": ["底层操作", "中层任务", "上层工作流", "交付闭环"],
        "checklist": ["步骤", "约束", "检查点", "验收标准"],
        "summary": ["底层能力", "理解目标", "调用工具", "持续交付"],
    }
    for value in fallback_labels.get(intent, ["观点", "证据", "动作", "结论"]):
        if len(items) >= min_count:
            break
        add_unique(items, value, limit=18)
    protected: list[str] = []
    for key in ["screen_title", "evidence_items"]:
        for value in as_list(scene.get(key)):
            add_unique(protected, value, limit=34)
    if protected:
        ordered: list[str] = []
        for value in protected + items:
            add_unique(ordered, value, limit=34)
        items = ordered
    if family == "Before After Bench" or creative_page_type == "Before After Board":
        old_item = next((x for x in items if re.match(r"^(旧做法|以前|过去|Before|Old)\s*[:：]", x, flags=re.I)), "旧做法：只找工具")
        new_item = next((x for x in items if re.match(r"^(新做法|现在|未来|After|New)\s*[:：]", x, flags=re.I)), "新做法：搭系统")
        ordered = []
        for value in [old_item, new_item] + items:
            add_unique(ordered, value, limit=34)
        items = ordered
    visible_items = filter_visible_content_items(items)
    if creative_page_type == "Timeline Scroll" and intent == "process":
        title_compact = re.sub(r"\s+", "", clean_piece(scene.get("screen_title") or scene.get("screen_text"))).lower()
        process_items = [
            item
            for item in visible_items
            if re.sub(r"\s+", "", clean_piece(item)).lower() != title_compact
        ]
        return (process_items or visible_items)[:6]
    return visible_items[:8]


DESIGN_LEAK_PATTERNS = [
    r"证明[“\"']?",
    r"页面结构",
    r"主视觉模块",
    r"节点足够大",
    r"字幕安全区",
    r"画面要",
    r"layout",
    r"template",
    r"visual",
    r"renderer",
]


def is_design_instruction_text(value: object) -> bool:
    text = clean_piece(value)
    if not text:
        return True
    return any(re.search(pattern, text, flags=re.I) for pattern in DESIGN_LEAK_PATTERNS)


def filter_visible_content_items(items: list[str]) -> list[str]:
    out: list[str] = []
    for item in items:
        if is_design_instruction_text(item):
            continue
        add_unique(out, item, limit=34)
    return out


def avoid_three_same_variants(scenes: list[dict]) -> None:
    for i in range(2, len(scenes)):
        prev2 = scenes[i - 2 : i + 1]
        combos = [(s["template_family"], s["template_variant"]) for s in prev2]
        if len(set(combos)) == 1:
            scenes[i]["template_variant"] = {"A": "B", "B": "C", "C": "A"}[scenes[i]["template_variant"]]
            scenes[i]["variant_adjusted_reason"] = "avoid_three_identical_template_variants"


def diversify_creative_runs(scenes: list[dict]) -> None:
    page_type_counts: Counter[str] = Counter()
    for i in range(2, len(scenes)):
        if (
            scenes[i].get("creative_page_type")
            and scenes[i].get("creative_page_type") == scenes[i - 1].get("creative_page_type") == scenes[i - 2].get("creative_page_type")
        ):
            scenes[i]["template_variant"] = {"A": "B", "B": "C", "C": "A"}.get(str(scenes[i].get("template_variant") or "A"), "B")
            scenes[i]["creative_adjusted_reason"] = "kept_semantic_page_type_adjusted_variant_only"
    for scene in scenes:
        page_type = str(scene.get("page_type") or "")
        visual_task = str(scene.get("visual_task") or scene.get("scene_intent") or "")
        content_type = str(scene.get("content_type") or "")
        text = " ".join(str(scene.get(key) or "") for key in ["screen_title", "screen_text", "voiceover"])
        if not scene.get("layout_signature"):
            scene["layout_signature"] = layout_signature_for(page_type, visual_task, page_type_counts[page_type], content_type, text)
        page_type_counts[page_type] += 1


def motion_profile_for_scene(scene: dict, family: str, strategy: dict) -> str:
    seed = strategy.get("visual_seed") or {}
    base = seed.get("motion_profile") or "subtle"
    if scene.get("visual_type") == "screenshot" or scene.get("screenshot_asset"):
        return "subtle"
    if family in {"Hero", "Track", "Inspection", "Loop", "Radar"}:
        return "medium" if base != "subtle" else "subtle"
    if family in {"Split", "Gate", "Checklist", "Summary"}:
        return "subtle"
    return base


def motion_phases_for_scene(family: str, motion_profile: str) -> dict:
    if motion_profile == "subtle":
        return {
            "enter_phase": "gentle-in",
            "hold_phase": "stable-hold",
            "accent_phase": "soft-emphasis",
            "idle_phase": "quiet-breathe",
        }
    if family == "Inspection":
        return {
            "enter_phase": "focus-reveal",
            "hold_phase": "scan-hold",
            "accent_phase": "highlight-pulse",
            "idle_phase": "scan-breathe",
        }
    if family == "Track":
        return {
            "enter_phase": "node-entry",
            "hold_phase": "rail-hold",
            "accent_phase": "step-pulse",
            "idle_phase": "light-drift",
        }
    if family == "Loop":
        return {
            "enter_phase": "orbit-entry",
            "hold_phase": "cycle-hold",
            "accent_phase": "ring-pulse",
            "idle_phase": "slow-orbit",
        }
    if family == "Hero":
        return {
            "enter_phase": "title-lock",
            "hold_phase": "stable-hero",
            "accent_phase": "headline-glow",
            "idle_phase": "soft-bg-drift",
        }
    return {
        "enter_phase": "gentle-in",
        "hold_phase": "stable-hold",
        "accent_phase": "soft-emphasis",
        "idle_phase": "quiet-breathe",
    }


def build_visual_storyboard(project: Path) -> tuple[dict, dict]:
    working = project / "working"
    strategy_path = working / "visual_strategy.json"
    if not strategy_path.exists():
        raise FileNotFoundError(f"Missing visual_strategy.json. Run design-visuals first: {strategy_path}")
    strategy = read_json(strategy_path)
    source = Path(strategy.get("source_manifest") or find_story_source(project))
    data = read_json(source)
    scenes = normalize_scenes(data)
    enriched = []
    total = len(scenes)
    for idx, scene in enumerate(scenes):
        intent = intent_from_page_type(scene) or infer_intent(scene, total)
        design_fields = enrich_design_fields(scene, idx, str(data.get("project_title") or ""))
        scene = {**scene, **{k: scene.get(k) or v for k, v in design_fields.items()}}
        fallback_family = template_for_intent(intent)
        family = template_family_for_creative_type(scene, intent, fallback_family)
        variant = explicit_template_variant(scene) or variant_for_scene(scene, family, idx)
        content_type = str(scene.get("content_type") or content_type_for_intent(intent, scene))
        creative_page_type = str(scene.get("creative_page_type") or creative_page_type_from_page_type(scene) or creative_page_type_for_intent(intent, scene))
        motion_recipe = str(scene.get("motion_recipe") or motion_recipe_for_page_type(creative_page_type))
        motion_profile = motion_profile_for_scene(scene, family, strategy)
        motion_phases = motion_phases_for_scene(family, motion_profile)
        screenshot_required = scene.get("visual_type") == "screenshot" or bool(scene.get("screenshot_asset"))
        must_show = enrich_must_show_text(scene, family, creative_page_type, intent)
        item = {
            **scene,
            "scene_intent": intent,
            "content_type": content_type,
            "creative_page_type": creative_page_type,
            "information_type": information_type(scene, intent),
            "visual_role": family.lower().replace(" ", "_"),
            "screenshot_required": screenshot_required,
            "text_density": text_density(scene),
            "screenshot_worthy": bool(scene.get("screenshot_reason")) or family in {"Hero", "Summary", "Checklist", "Stack"},
            "risk_level": risk_level(scene),
            "template_family": family,
            "template_variant": variant,
            "motion_profile": motion_profile,
            "motion_family": family,
            "motion_recipe": motion_recipe,
            **motion_phases,
            "render_strategy": "screenshot_composite" if screenshot_required else "html_concept",
            "must_show_text": must_show,
            "render_notes": compact_text(scene.get("layout") or scene.get("visual_task") or scene.get("screen_text")),
            "display_note": enriched_display_note(scene, intent),
        }
        enriched.append(item)
    avoid_three_same_variants(enriched)
    diversify_creative_runs(enriched)
    family_counts = Counter(s["template_family"] for s in enriched)
    visual_storyboard = {
        "version": "v1",
        "project_title": strategy["project_title"],
        "visual_seed": strategy["visual_seed"],
        "source_manifest": str(source),
        "scenes": enriched,
        "template_family_counts": dict(family_counts),
    }
    frame_manifest = {
        "version": "v1",
        "project_title": strategy["project_title"],
        "visual_seed": strategy["visual_seed"],
        "resolution": "1080x1920",
        "safe_areas": {"top_px": 220, "bottom_px": 390, "core_left_px": 72, "core_right_px": 72},
        "frames": [
            {
                "scene_id": s["scene_id"],
                "scene_kind": s.get("scene_kind", ""),
                "scene_title": s["scene_title"],
                "chapter": s.get("chapter", ""),
                "screen_text": s.get("screen_text", ""),
                "screen_title": s.get("screen_title") or s.get("screen_text", ""),
                "speaker_point": s.get("speaker_point", ""),
                "visual_argument": s.get("visual_argument", ""),
                "visual_argument_short": s.get("visual_argument_short", ""),
            "caption_line": s.get("caption_line", ""),
            "evidence_items": s.get("evidence_items", []),
                "evidence_blocks": s.get("evidence_blocks", []),
                "hero_item": s.get("hero_item", ""),
                "support_items": s.get("support_items", []),
                "density_level": s.get("density_level", ""),
                "visual_metaphor": s.get("visual_metaphor", ""),
                "art_direction": s.get("art_direction", {}),
                "page_type": s.get("page_type", ""),
                "layout_intent": s.get("layout_intent", ""),
                "layout_signature": s.get("layout_signature", ""),
            "motion_steps": s.get("motion_steps", []),
                "screenshot_value": bool(s.get("screenshot_value")),
                "voiceover": s.get("voiceover", ""),
                "visual_task": s.get("visual_task", ""),
                "must_show_text": s.get("must_show_text", []),
                "screenshot_asset": s.get("screenshot_asset"),
                "screenshot_required": s["screenshot_required"],
                "screenshot_worthy": s["screenshot_worthy"],
                "content_type": s.get("content_type"),
                "creative_page_type": s.get("creative_page_type"),
                "template_family": s["template_family"],
                "template_variant": s["template_variant"],
                "motion_profile": s.get("motion_profile", "subtle"),
                "motion_family": s.get("motion_family", s["template_family"]),
                "motion_recipe": s.get("motion_recipe", "list-step"),
                "enter_phase": s.get("enter_phase", "gentle-in"),
                "hold_phase": s.get("hold_phase", "stable-hold"),
                "accent_phase": s.get("accent_phase", "soft-emphasis"),
                "idle_phase": s.get("idle_phase", "quiet-breathe"),
                "motion_enabled": s.get("motion_profile", "subtle") != "none",
                "scene_intent": s["scene_intent"],
                "information_type": s["information_type"],
                "render_strategy": s["render_strategy"],
                "highlight_focus": s.get("highlight_focus"),
                "screenshot_reason": s.get("screenshot_reason", ""),
                "display_note": s.get("display_note") or s.get("callout") or "",
                "callout": s.get("callout") or s.get("display_note") or "",
            }
            for s in enriched
        ],
    }
    return visual_storyboard, frame_manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    args = parser.parse_args()
    project = Path(args.project_dir).resolve()
    visual_storyboard, frame_manifest = build_visual_storyboard(project)
    write_json(project / "working" / "visual_storyboard.json", visual_storyboard)
    write_json(project / "working" / "frame_render_manifest.json", frame_manifest)
    print(project / "working" / "visual_storyboard.json")
    print(project / "working" / "frame_render_manifest.json")


if __name__ == "__main__":
    main()
