#!/usr/bin/env python3
from __future__ import annotations

from typing import Any

from video_pipeline.domain.visual_config import (
    CREATIVE_PAGE_TYPES,
    MOTION_RECIPES,
    TEMPLATE_FAMILIES,
    TEMPLATE_VARIANTS,
    VISUAL_SUBWORLDS,
    VISUAL_WORLDS,
)


def choose_visual_world(title: str, scenes: list[dict[str, Any]]) -> str:
    return "Avocado Cream Field Manual"


def choose_visual_subworld(title: str, scenes: list[dict[str, Any]], visual_world: str) -> str:
    visual_world = "Avocado Cream Field Manual"
    haystack = " ".join(
        [title]
        + [str(s.get("scene_title", "")) for s in scenes[:12]]
        + [str(s.get("screen_text", "")) for s in scenes[:12]]
        + [str(s.get("voiceover", "")) for s in scenes[:12]]
        + [str(s.get("must_show_text", "")) for s in scenes[:12]]
    ).lower()
    candidates = {
        name: preset
        for name, preset in VISUAL_SUBWORLDS.items()
        if preset.get("parent") == visual_world or visual_world == "Avocado Cream Field Manual"
    }
    if not candidates:
        return visual_world
    scores: dict[str, int] = {}
    for name, preset in candidates.items():
        score = 0
        for keyword in preset.get("fits", []):
            if str(keyword).lower() in haystack:
                score += 1
        scores[name] = score
    best = max(scores, key=scores.get)
    if scores[best]:
        return best
    if visual_world == "Avocado Cream Field Manual":
        return "Avocado Tech Manual"
    return visual_world


def infer_intent(scene: dict[str, Any], total: int) -> str:
    sid = int(scene.get("scene_id", 1))
    text = f"{scene.get('scene_title','')} {scene.get('screen_text','')} {scene.get('voiceover','')} {scene.get('layout','')}".lower()
    if sid == 1:
        return "hook"
    if sid == total:
        return "summary"
    if scene.get("visual_type") == "screenshot" or scene.get("screenshot_asset"):
        return "interface_explain"
    if any(x in text for x in ["三层模型", "表层结果", "表达系统", "生产系统", "层模型", "三层"]):
        return "framework"
    if any(x in text for x in ["真正的原创者", "一直在进化", "金句", "一句话", "记住这句"]):
        return "quote"
    if any(x in text for x in ["以前：", "现在：", "旧做法", "新做法", "错误做法", "正确做法"]):
        return "before_after_bench"
    if any(x in text for x in ["方法", "步骤", "清单", "怎么做", "行动"]):
        return "checklist"
    if any(x in text for x in ["开源", "github", "项目推荐", "工具推荐", "在线体验", "demo", "数据统计", "数据", "数字", "节点", "关系", "人物", "事件", "地点", "stats", "number", "open source", "repository"]):
        return "data_evidence_stack"
    if any(x in text for x in ["旧做法", "新做法", "以前", "现在", "错误做法", "正确做法", "before", "after", "对比", "误区", "纠正", "不要", "应该"]):
        return "before_after_bench"
    if any(x in text for x in ["书", "读书", "阅读", "作者", "章节", "教育", "亲子", "孩子", "父母", "推荐这本", "book", "reading", "education", "parenting"]):
        return "reading_margin_notes"
    if any(x in text for x in [" vs ", "before", "after", "错误", "正确", "对比"]):
        return "contrast"
    if any(x in text for x in ["误区", "误解", "不是", "而是", "别再", "myth", "fact"]):
        return "myth_fact"
    if any(x in text for x in ["公式", "=", "模型公式", "爆款公式", "增长公式", "formula"]):
        return "formula"
    if any(x in text for x in ["四象限", "象限", "优先级", "定位", "quadrant"]):
        return "quadrant"
    if any(x in text for x in ["该不该", "是否", "决策", "判断树", "decision"]):
        return "decision"
    if any(x in text for x in ["漏斗", "筛选", "转化", "funnel"]):
        return "funnel"
    if any(x in text for x in ["排行榜", "排名", "推荐清单", "榜单", "leaderboard"]):
        return "ranking"
    if any(x in text for x in ["对话", "新手", "高手", "conversation"]):
        return "conversation"
    if any(x in text for x in ["证据", "案例证据", "论证", "evidence"]):
        return "evidence"
    if any(x in text for x in ["拆解", "剖面", "组成", "anatomy"]):
        return "anatomy"
    if any(x in text for x in ["评分", "审核", "质检", "scorecard"]):
        return "scorecard"
    if any(x in text for x in ["金字塔", "pyramid"]):
        return "pyramid"
    if any(x in text for x in ["画布", "canvas", "why", "who", "what", "how"]):
        return "canvas"
    if any(x in text for x in ["7 天", "七天", "day ", "日历", "打卡", "calendar"]):
        return "calendar"
    if any(x in text for x in ["金句", "记住", "一句话", "quote"]):
        return "quote"
    if any(x in text for x in ["一个动作", "只记住", "重点强调", "spotlight"]):
        return "spotlight"
    if any(x in text for x in ["风险", "权限", "错误", "警告", "gate", "checkpoint"]):
        return "risk"
    if any(x in text for x in ["闭环", "loop", "循环", "plan", "execute", "verify"]):
        return "mechanism"
    if any(x in text for x in ["四层", "模型", "架构", "层级", "能力"]):
        return "framework"
    if any(x in text for x in ["流程", "步骤", "路线", "工作流", "生命周期", "workflow"]):
        if any(y in text for y in ["时间", "阶段", "版本", "生命周期", "timeline"]):
            return "timeline"
        return "process"
    if any(x in text for x in ["趋势", "信号", "机会", "热点"]):
        return "trend"
    if any(x in text for x in ["清单", "模板", "prompt", "四稳定"]):
        return "checklist"
    return "explain"


def template_for_intent(intent: str) -> str:
    return {
        "hook": "Hero",
        "summary": "Summary",
        "interface_explain": "Inspection",
        "contrast": "Split",
        "myth_fact": "Myth Fact",
        "formula": "Formula Board",
        "quadrant": "Quadrant",
        "decision": "Decision Tree",
        "funnel": "Funnel",
        "timeline": "Timeline Film",
        "ranking": "Leaderboard",
        "conversation": "Conversation",
        "evidence": "Evidence Wall",
        "data_evidence_stack": "Data Evidence Stack",
        "before_after_bench": "Before After Bench",
        "reading_margin_notes": "Reading Margin Notes",
        "anatomy": "Anatomy",
        "scorecard": "Scorecard",
        "pyramid": "Pyramid",
        "canvas": "Canvas Grid",
        "calendar": "Calendar",
        "quote": "Quote Poster",
        "spotlight": "Spotlight",
        "risk": "Gate",
        "process": "Track",
        "mechanism": "Loop",
        "framework": "Stack",
        "trend": "Radar",
        "checklist": "Checklist",
        "case": "Case File",
        "explain": "Map",
    }.get(intent, "Map")


def content_type_for_intent(intent: str, scene: dict[str, Any] | None = None) -> str:
    scene = scene or {}
    if scene.get("visual_type") == "screenshot" or scene.get("screenshot_asset"):
        return "screenshot"
    return {
        "hook": "opinion",
        "summary": "closing",
        "interface_explain": "screenshot",
        "contrast": "comparison",
        "myth_fact": "myth_fact",
        "formula": "method",
        "quadrant": "method",
        "decision": "method",
        "funnel": "process",
        "timeline": "history",
        "ranking": "tool_review",
        "conversation": "tutorial",
        "evidence": "evidence",
        "data_evidence_stack": "data_story",
        "before_after_bench": "comparison",
        "reading_margin_notes": "book_recommendation",
        "anatomy": "system_map",
        "scorecard": "evidence",
        "pyramid": "method",
        "canvas": "method",
        "calendar": "tutorial_steps",
        "quote": "quote",
        "spotlight": "opinion",
        "risk": "correction",
        "process": "process",
        "mechanism": "process",
        "framework": "method",
        "trend": "trend",
        "checklist": "checklist",
        "case": "case",
        "explain": "system_map",
    }.get(intent, "method")


def creative_page_type_for_intent(intent: str, scene: dict[str, Any] | None = None) -> str:
    content_type = content_type_for_intent(intent, scene)
    if content_type in {"data_story", "project_metric", "evidence"}:
        return "Data Poster"
    if content_type in {"screenshot", "product_walkthrough"}:
        return "Annotated Desk"
    if content_type in {"project_recommendation", "book_recommendation", "tool_review"}:
        return "Research Card"
    if content_type in {"history", "development"}:
        return "Timeline Scroll"
    if content_type in {"relationship", "system_map", "knowledge_graph"}:
        return "Relationship Map"
    if content_type in {"method", "checklist", "tutorial_steps", "tutorial", "process"}:
        return "Method Notebook"
    if content_type in {"quote", "opinion", "closing"}:
        return "Quote Editorial"
    if content_type in {"comparison", "myth_fact", "correction"}:
        return "Before After Board"
    if content_type in {"case", "diagnosis", "review"}:
        return "Case File"
    if content_type in {"trend", "hot_topic", "opportunity"}:
        return "Signal Board"
    return "Method Notebook"


def motion_recipe_for_page_type(page_type: str) -> str:
    return CREATIVE_PAGE_TYPES.get(page_type, {}).get("motion_recipe", "list-step")


def variant_for_scene(scene: dict[str, Any], family: str, index: int) -> str:
    if scene.get("screenshot_reason") or scene.get("screenshot_worthy") or family in {"Hero", "Summary"}:
        return "C"
    if family in {"Split", "Gate", "Radar", "Before After Bench"}:
        return "B"
    if family in {"Data Evidence Stack", "Reading Margin Notes"}:
        return "C"
    return ["A", "B", "C"][index % 3]


def build_template_system() -> dict[str, Any]:
    family_motion_language = {
        "Hero": "title lock, background drift, focal glow",
        "Track": "staged entry, node pulse, rail sweep",
        "Split": "side reveal, balance line, comparison emphasis",
        "Loop": "cycle ring, feedback pulse, gentle orbit",
        "Inspection": "scan line, highlight box, focus zoom",
        "Gate": "warning pulse, barrier glow, checkpoint settle",
        "Stack": "layer rise, depth reveal, tier emphasis",
        "Map": "node pop, route trace, coordinate settle",
        "Radar": "sweep line, signal pulse, heat reveal",
        "Case File": "stamp reveal, evidence pin, diagnosis settle",
        "Checklist": "step stamp, item reveal, completion tick",
        "Summary": "collect, settle, resolve",
        "Quote Poster": "quote lock, margin glow",
        "Formula Board": "equation draw, term emphasis",
        "Quadrant": "axis reveal, quadrant settle",
        "Decision Tree": "branch reveal, decision focus",
        "Funnel": "stage compression, center focus",
        "Timeline Film": "frame-by-frame reveal, timeline drift",
        "Leaderboard": "rank rise, score pulse",
        "Conversation": "bubble float, reply emphasis",
        "Evidence Wall": "pin reveal, evidence connect",
        "Data Evidence Stack": "big number lock, evidence cards reveal, conclusion hold",
        "Anatomy": "core lock, label orbit",
        "Scorecard": "meter rise, score settle",
        "Myth Fact": "correction flip, contrast settle",
        "Before After Bench": "left-right staged reveal, center arrow emphasis, final comparison hold",
        "Reading Margin Notes": "quote reveal, margin note reveal, collectible hold",
        "Pyramid": "tier build, apex lock",
        "Canvas Grid": "cell-by-cell reveal, planning board settle",
        "Calendar": "day stamp, sequential reveal",
        "Spotlight": "single focus, surrounding fade",
    }
    return {
        "version": "v1",
        "layers": ["visual_world", "template_family", "template_variant"],
        "families": {
            family: {
                "purpose": family,
                "motion_language": family_motion_language.get(family, "gentle entry, emphasis, settle"),
                "variants": TEMPLATE_VARIANTS,
                "required_fields": [
                    "scene_id",
                    "scene_intent",
                    "screen_text",
                    "must_show_text",
                    "screenshot_required",
                    "template_family",
                    "template_variant",
                ],
            }
            for family in TEMPLATE_FAMILIES
        },
        "matching_rules": {
            "观点/开场": "Hero",
            "流程/步骤/路线": "Track",
            "对比/错误 vs 正确": "Split",
            "核心机制/闭环": "Loop",
            "截图/UI/菜单": "Inspection",
            "风险/权限/限制": "Gate",
            "方法论/能力分层": "Stack",
            "路线图/生态/关系": "Map",
            "趋势/信号/机会": "Radar",
            "案例/复盘/诊断": "Case File",
            "行动清单/Prompt 模板": "Checklist",
            "总结/路线图/收尾": "Summary",
            "金句/反常识/截图传播": "Quote Poster",
            "公式/因果/增长模型": "Formula Board",
            "四象限/定位/优先级": "Quadrant",
            "决策/条件判断": "Decision Tree",
            "漏斗/筛选/转化": "Funnel",
            "时间线/生命周期/版本演进": "Timeline Film",
            "榜单/排序/推荐清单": "Leaderboard",
            "角色对话/新手高手": "Conversation",
            "证据链/论证/事实墙": "Evidence Wall",
            "结构拆解/产品剖面": "Anatomy",
            "评分/审核/质检": "Scorecard",
            "误区纠正/不是而是": "Myth Fact",
            "金字塔/成长路线": "Pyramid",
            "工作画布/策划画布": "Canvas Grid",
            "日历/打卡/连续计划": "Calendar",
            "单点强调/强 CTA": "Spotlight",
        },
        "visual_worlds": VISUAL_WORLDS,
        "visual_subworlds": VISUAL_SUBWORLDS,
        "creative_page_types": CREATIVE_PAGE_TYPES,
        "motion_recipes": MOTION_RECIPES,
        "anti_repetition": {
            "max_same_variant_run": 2,
            "min_template_families_per_video": 4,
            "sample_frames_before_batch": 5,
        },
    }
