#!/usr/bin/env python3
from __future__ import annotations

import re
from typing import Any


CONTENT_TYPE_KEYWORDS = {
    "ai_tutorial": ["教程", "步骤", "提示词", "如何", "怎么", "操作", "Agent", "Codex", "AI"],
    "tool_review": ["工具", "测评", "功能", "体验", "适合", "产品"],
    "open_source_project": ["GitHub", "开源", "repo", "项目", "URL"],
    "data_story": ["数据", "%", "增长", "下降", "趋势", "指标", "数字"],
    "opinion": ["不是", "而是", "观点", "判断", "核心", "竞争点"],
    "reading_notes": ["读书", "书", "摘录", "批注", "原文", "理解"],
    "case_review": ["案例", "复盘", "事故", "原因", "结果"],
    "business_analysis": ["商业", "市场", "竞品", "价值", "决策"],
    "course_method": ["方法论", "框架", "模型", "清单", "体系"],
    "news_trend": ["新闻", "趋势", "本周", "变化", "影响"],
}

PAGE_TYPE_VISUAL_TASK = {
    "封面": "summarize",
    "判断": "summarize",
    "对比": "compare",
    "流程": "explain",
    "链路": "explain",
    "清单": "guide",
    "方法": "guide",
    "矩阵": "classify",
    "分类": "classify",
    "表格": "prove",
    "字段": "prove",
    "时间轴": "sequence",
    "金句": "summarize",
    "总结": "summarize",
}

LAYOUT_SIGNATURES = {
    "封面": ["cover_statement", "cover_keyword_stack", "cover_system_stamp"],
    "对比": ["compare_split", "compare_old_weak_new_strong", "compare_error_correct"],
    "流程": ["flow_pipeline", "flow_orbit", "flow_layers", "flow_roadmap", "flow_production_line"],
    "清单": ["guide_task_cards", "guide_manual_steps", "guide_check_board"],
    "矩阵": ["matrix_taxonomy", "matrix_tag_wall", "matrix_axis_map"],
    "表格": ["table_field_manual", "table_annotation_form", "table_check_board"],
    "时间轴": ["motion_timeline_board", "motion_sequence_hold", "motion_rhythm_steps"],
    "金句": ["summary_system_map", "summary_role_capsules", "summary_quote_lock"],
}

ART_DIRECTION_BY_METAPHOR = {
    "open_book": {
        "layout_energy": "journal",
        "asymmetry": "low",
        "hero_shape": "book_spread",
        "texture": "reading_note",
    },
    "boundary_line": {
        "layout_energy": "editorial_boundary",
        "asymmetry": "high",
        "hero_shape": "vertical_boundary",
        "texture": "floating_notes",
    },
    "editorial_margin": {
        "layout_energy": "magazine",
        "asymmetry": "high",
        "hero_shape": "large_quote_with_margin_notes",
        "texture": "annotation_marks",
    },
    "concept_constellation": {
        "layout_energy": "organic_system",
        "asymmetry": "high",
        "hero_shape": "constellation_map",
        "texture": "hand_drawn_links",
    },
    "mobile_evidence_poster": {
        "layout_energy": "data_poster",
        "asymmetry": "medium",
        "hero_shape": "giant_metric_with_device_zone",
        "texture": "inspection_stamp",
    },
    "quote_lock": {
        "layout_energy": "finale",
        "asymmetry": "medium",
        "hero_shape": "quote_lock_with_role_ring",
        "texture": "final_stamp",
    },
    "utility_workbench": {
        "layout_energy": "productivity_bench",
        "asymmetry": "high",
        "hero_shape": "tool_drawer",
        "texture": "bench_labels",
    },
    "agent_ledger": {
        "layout_energy": "ledger_dashboard",
        "asymmetry": "medium",
        "hero_shape": "account_book",
        "texture": "tabular_receipts",
    },
    "support_inbox": {
        "layout_energy": "message_hub",
        "asymmetry": "medium",
        "hero_shape": "inbox_stack",
        "texture": "conversation_slips",
    },
    "learning_certificate": {
        "layout_energy": "academy_record",
        "asymmetry": "low",
        "hero_shape": "certificate_sheet",
        "texture": "course_stamp",
    },
    "code_memory_graph": {
        "layout_energy": "knowledge_map",
        "asymmetry": "high",
        "hero_shape": "code_graph",
        "texture": "graph_links",
    },
    "security_scanner": {
        "layout_energy": "risk_inspection",
        "asymmetry": "high",
        "hero_shape": "scan_gate",
        "texture": "warning_tape",
    },
    "inference_accelerator": {
        "layout_energy": "performance_lab",
        "asymmetry": "medium",
        "hero_shape": "speed_gauge",
        "texture": "cache_lanes",
    },
    "token_compressor": {
        "layout_energy": "compression_press",
        "asymmetry": "medium",
        "hero_shape": "squeeze_meter",
        "texture": "before_after_bands",
    },
    "skill_shelf": {
        "layout_energy": "skill_library",
        "asymmetry": "high",
        "hero_shape": "shelf_catalog",
        "texture": "index_cards",
    },
    "social_radar": {
        "layout_energy": "signal_radar",
        "asymmetry": "high",
        "hero_shape": "radar_sweep",
        "texture": "platform_pings",
    },
    "container_engine": {
        "layout_energy": "container_yard",
        "asymmetry": "medium",
        "hero_shape": "stacked_containers",
        "texture": "shipping_marks",
    },
    "research_scope": {
        "layout_energy": "research_scope",
        "asymmetry": "high",
        "hero_shape": "scope_map",
        "texture": "field_notes",
    },
    "marketplace_wall": {
        "layout_energy": "market_wall",
        "asymmetry": "medium",
        "hero_shape": "catalog_wall",
        "texture": "price_tags",
    },
    "notebook_stack": {
        "layout_energy": "notebook_lab",
        "asymmetry": "medium",
        "hero_shape": "stacked_notebooks",
        "texture": "paper_tabs",
    },
}

ROLE_PATTERNS = [
    ("url", r"https?://|github\.com|\bURL\b"),
    ("metric", r"\d+(?:\.\d+)?\s*(?:%|秒|分钟|页|个|条|K|w|万)?"),
    ("old", r"^(?:旧问题|旧做法|旧方式|旧认知|以前|过去)|AI 生图|抽象背景|只找|不稳定|错误|错"),
    ("new", r"^(?:新判断|新做法|新方式|新认知|现在|未来)|HTML|CSS|准确|可控|系统|工作流|承载"),
    ("step", r"步骤|第一|第二|第三|输入|拆解|生成|检查|输出|0s|0\.5s|1\.2s|2s|Hold"),
    ("tool", r"\b(?:AI|HTML|CSS|Codex|Agent|GitHub|TTS|PPT|Figma|Canva|PNG|MP4)\b"),
    ("risk", r"风险|不要|不能|挡住|安全区|错误|缺失"),
    ("quote", r"不是|而是|竞争点|记住|核心"),
    ("action", r"检查|生成|匹配|渲染|质检|发布|收藏|转发"),
]


def compact_text(value: Any, limit: int = 34) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip(" ，。；;：:/\\-")
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip(" ，。；;：") + "…"


def normalize_page_type(value: Any) -> str:
    text = str(value or "").strip()
    aliases = {
        "cover": "封面",
        "workflow": "流程",
        "checklist": "清单",
        "matrix": "矩阵",
        "table": "表格",
        "summary": "金句",
        "timeline": "时间轴",
        "before after": "对比",
        "before_after": "对比",
    }
    return aliases.get(text.lower(), text)


def infer_content_type(text: str) -> str:
    haystack = text.lower()
    if "github.com/" in haystack or ("github" in haystack and "开源" in haystack and "项目" in haystack):
        return "open_source_project"
    if any(marker in haystack for marker in ["本周", "盘点", "trending"]) and "项目" in haystack:
        return "open_source_project"
    scores: dict[str, int] = {}
    for content_type, keywords in CONTENT_TYPE_KEYWORDS.items():
        score = 0
        for keyword in keywords:
            if keyword.lower() in haystack:
                score += 1
        if score:
            scores[content_type] = score
    if not scores:
        return "course_method"
    return max(scores.items(), key=lambda item: item[1])[0]


def visual_task_for_page_type(page_type: Any, text: str = "") -> str:
    normalized = normalize_page_type(page_type)
    if normalized in PAGE_TYPE_VISUAL_TASK:
        return PAGE_TYPE_VISUAL_TASK[normalized]
    if any(x in text for x in ["不是", "而是", "vs", "VS", "对比"]):
        return "compare"
    if any(x in text for x in ["步骤", "清单", "检查"]):
        return "guide"
    return "explain"


def density_level_for_items(items: list[str]) -> str:
    total = sum(len(str(x)) for x in items)
    if total > 110 or len(items) >= 7:
        return "high"
    if total > 52 or len(items) >= 4:
        return "medium"
    return "low"


def role_for_text(value: Any, fallback: str = "category") -> str:
    text = str(value or "").strip()
    bare_tool_or_url = re.fullmatch(
        r"(?:https?://\S+|github\.com\S*|URL|GitHub|AI|HTML|CSS|Codex|Agent|TTS|PPT|Figma|Canva|PNG|MP4)",
        text,
        flags=re.I,
    )
    if bare_tool_or_url:
        if re.search(r"https?://|github\.com|\bURL\b", text, flags=re.I):
            return "url"
        return "tool"

    for role in ["old", "new"]:
        for pattern_role, pattern in ROLE_PATTERNS:
            if pattern_role == role and re.search(pattern, text, flags=re.I):
                return role

    for role, pattern in ROLE_PATTERNS:
        if role in {"old", "new"}:
            continue
        if re.search(pattern, text, flags=re.I):
            return role
    return fallback


def build_evidence_blocks(items: list[Any], page_type: Any = "", visual_task: str = "") -> list[dict[str, str]]:
    blocks: list[dict[str, str]] = []
    seen: set[str] = set()
    normalized_page_type = normalize_page_type(page_type)
    fallback_role = {
        "流程": "step",
        "清单": "step",
        "矩阵": "category",
        "表格": "category",
        "金句": "quote",
        "封面": "quote",
    }.get(normalized_page_type, "category")
    for raw in items:
        text = compact_text(raw, 42)
        if not text:
            continue
        key = re.sub(r"\s+", "", text).lower()
        if key in seen:
            continue
        seen.add(key)
        role = role_for_text(text, fallback_role)
        if visual_task == "compare" and role == "category":
            role = "old" if not any(b["role"] == "old" for b in blocks) else "new"
        blocks.append({"role": role, "text": text})
        if len(blocks) >= 8:
            break
    return blocks


def choose_hero_item(title: Any, evidence_blocks: list[dict[str, str]], page_type: Any = "") -> str:
    normalized = normalize_page_type(page_type)
    if normalized in {"封面", "金句"}:
        return compact_text(title, 34)
    for preferred in ["metric", "url", "new", "step", "category", "quote"]:
        for block in evidence_blocks:
            if block.get("role") == preferred:
                return compact_text(block.get("text"), 34)
    return compact_text(title or (evidence_blocks[0]["text"] if evidence_blocks else ""), 34)


def layout_signature_for(page_type: Any, visual_task: str, index: int = 0, content_type: str = "", text: str = "") -> str:
    normalized = normalize_page_type(page_type)
    signatures = LAYOUT_SIGNATURES.get(normalized)
    if not signatures:
        if visual_task == "compare":
            signatures = LAYOUT_SIGNATURES["对比"]
        elif visual_task == "guide":
            signatures = LAYOUT_SIGNATURES["清单"]
        elif visual_task == "classify":
            signatures = LAYOUT_SIGNATURES["矩阵"]
        else:
            signatures = LAYOUT_SIGNATURES["流程"]
    if content_type in {"data_story", "open_source_project"} and normalized == "矩阵":
        return "matrix_axis_map"
    if "模板" in text and normalized == "矩阵":
        return "matrix_variant_table"
    return signatures[index % len(signatures)]


def visual_metaphor_for(page_type: Any, visual_task: str, content_type: str = "", text: str = "") -> str:
    normalized = normalize_page_type(page_type)
    haystack = str(text or "").lower()
    if content_type == "open_source_project":
        if normalized in {"封面", "金句", "总结"} or str(visual_task or "") == "summarize":
            return "quote_lock"
        project_metaphors = [
            ("utility_workbench", ["powertoys", "fancyzones", "powerrename", "keyboard manager", "text extractor", "colorpicker"]),
            ("agent_ledger", ["agentsview", "ccusage", "sqlite", "fts5", "claude code", "codex", "cursor"]),
            ("support_inbox", ["chatwoot", "whatsapp", "messenger", "instagram", "inbox", "customer"]),
            ("learning_certificate", ["freecodecamp", "certificate", "certification", "300", "course", "learn"]),
            ("code_memory_graph", ["codebase-memory", "knowledge graph", "mcp", "158", "call graph"]),
            ("security_scanner", ["skillspector", "nvidia", "scan", "vulnerability", "risk", "prompt injection"]),
            ("inference_accelerator", ["lmcache", "kv cache", "vllm", "sglang", "latency", "qwen", "throughput"]),
            ("token_compressor", ["headroom", "compress", "token", "rag chunks", "logs"]),
            ("skill_shelf", ["agent-skills", "addyosmani", "skills"]),
            ("social_radar", ["agent-reach", "twitter", "reddit", "youtube", "b 站", "api"]),
            ("container_engine", ["apple/container", "linux container", "swift", "apple silicon", "container"]),
            ("research_scope", ["last30days", "polymarket", "hacker news", "hn", "topic research"]),
            ("marketplace_wall", ["pm-skills", "product manager", "marketplace"]),
            ("notebook_stack", ["open-notebook", "notebook lm", "notebooklm"]),
        ]
        for metaphor, tokens in project_metaphors:
            if any(token in haystack for token in tokens):
                return metaphor
        if normalized in {"表格", "字段"}:
            return "editorial_margin"
        if normalized in {"矩阵", "分类"}:
            return "concept_constellation"
        return "editorial_margin"
    if normalized in {"\u91d1\u53e5", "\u603b\u7ed3", "閲戝彞", "鎬荤粨"} or str(visual_task or "") == "summarize":
        return "quote_lock"
    if any(marker in haystack for marker in ["html", "css", "ppt", "png", "mp4", "\u53ef\u7f16\u7a0b"]):
        return "editorial_margin"
    if any(marker in haystack for marker in ["mobile", "\u624b\u673a", "\u5b57\u5e55\u5b89\u5168", "\u5b57\u5e55\u98ce\u9669", "\u53ef\u8bfb", "\u8d28\u68c0"]):
        return "mobile_evidence_poster"
    if any(marker in haystack for marker in ["visual dna", "\u89c6\u89c9 dna", "\u89c6\u89c9\u7cfb\u7edf", "\u4e16\u754c\u89c2", "\u5b50\u98ce\u683c"]):
        return "concept_constellation"
    if content_type == "reading_notes":
        return "open_book"
    if normalized in {"\u6e05\u5355", "\u65b9\u6cd5"} and any(marker in haystack for marker in ["\u9884\u751f\u4ea7", "\u5185\u5bb9\u62c6", "\u4e00\u5c4f", "\u89c2\u770b\u7406\u7531"]):
        return "open_book"
    if content_type in {"opinion", "course_method"} and any(
        marker in haystack
        for marker in [
            "\u8fb9\u754c",
            "\u8bef\u533a",
            "\u4e0d\u80fd",
            "\u4e0d\u8981",
            "\u4e0d\u7b49\u4e8e",
        ]
    ):
        return "boundary_line"
    if visual_task == "compare" and any(marker in haystack for marker in ["claim", "evidence", "\u627f\u8f7d", "\u8bf4\u6cd5"]):
        return "boundary_line"
    return ""


def art_direction_for(visual_metaphor: Any, content_type: str = "", visual_task: str = "") -> dict[str, str]:
    metaphor = str(visual_metaphor or "").strip()
    if metaphor in ART_DIRECTION_BY_METAPHOR:
        return dict(ART_DIRECTION_BY_METAPHOR[metaphor])
    if content_type in {"data_story", "open_source_project"}:
        return {
            "layout_energy": "data_story",
            "asymmetry": "medium",
            "hero_shape": "evidence_anchor",
            "texture": "field_manual",
        }
    if visual_task == "compare":
        return {
            "layout_energy": "conflict",
            "asymmetry": "medium",
            "hero_shape": "two_weighted_sides",
            "texture": "paper_label",
        }
    return {
        "layout_energy": "manual",
        "asymmetry": "medium",
        "hero_shape": "single_hero_module",
        "texture": "paper_stamp",
    }


def enrich_design_fields(scene: dict[str, Any], index: int = 0, project_text: str = "") -> dict[str, Any]:
    scene_text_blob = " ".join(
        str(scene.get(key) or "")
        for key in ["screen_title", "screen_text", "title", "voiceover", "speaker_point", "visual_argument", "layout_intent"]
    )
    project_text_blob = f"{project_text} {scene_text_blob}" if project_text else scene_text_blob
    page_type = normalize_page_type(scene.get("page_type"))
    content_type = str(scene.get("content_type") or infer_content_type(project_text_blob))
    visual_task = str(scene.get("visual_task") or visual_task_for_page_type(page_type, scene_text_blob))
    raw_items = []
    for key in ["evidence_items", "must_show_text", "must_keep_info", "labels"]:
        values = scene.get(key) or []
        if isinstance(values, list):
            raw_items.extend(values)
    evidence_blocks = scene.get("evidence_blocks") or build_evidence_blocks(raw_items, page_type, visual_task)
    title = scene.get("screen_title") or scene.get("screen_text") or scene.get("title") or ""
    hero_item = str(scene.get("hero_item") or choose_hero_item(title, evidence_blocks, page_type))
    support_items = scene.get("support_items") or [b["text"] for b in evidence_blocks if b["text"] != hero_item][:6]
    density_level = str(scene.get("density_level") or density_level_for_items([hero_item, *support_items]))
    layout_signature = str(
        scene.get("layout_signature")
        or layout_signature_for(page_type, visual_task, index, content_type, scene_text_blob)
    )
    visual_metaphor = str(
        scene.get("visual_metaphor")
        or visual_metaphor_for(page_type, visual_task, content_type, scene_text_blob)
    )
    art_direction = scene.get("art_direction") or art_direction_for(visual_metaphor, content_type, visual_task)
    return {
        "page_type": page_type,
        "content_type": content_type,
        "visual_task": visual_task,
        "layout_signature": layout_signature,
        "visual_metaphor": visual_metaphor,
        "art_direction": art_direction,
        "evidence_blocks": evidence_blocks,
        "hero_item": hero_item,
        "support_items": support_items[:6],
        "density_level": density_level,
    }
