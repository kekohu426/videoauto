#!/usr/bin/env python3
from __future__ import annotations

from video_pipeline.domain.visual_matching import (
    build_template_system,
    choose_visual_subworld,
    choose_visual_world,
    content_type_for_intent,
    creative_page_type_for_intent,
    infer_intent,
    motion_recipe_for_page_type,
    template_for_intent,
    variant_for_scene,
)


def test_visual_matching_keeps_world_inside_avocado_system() -> None:
    scenes = [{"screen_text": "GitHub 开源项目推荐", "voiceover": "一个 AI 工具"}]

    assert choose_visual_world("任意标题", scenes) == "Avocado Cream Field Manual"
    assert choose_visual_subworld("GitHub 工具推荐", scenes, "Anything") == "Avocado Product Lab"


def test_infer_intent_for_core_content_types() -> None:
    assert infer_intent({"scene_id": 1, "screen_text": "开场"}, 5) == "hook"
    assert infer_intent({"scene_id": 5, "screen_text": "总结"}, 5) == "summary"
    assert infer_intent({"scene_id": 2, "screenshot_asset": "demo.png"}, 5) == "interface_explain"
    assert infer_intent({"scene_id": 2, "screen_text": "三层模型：表层结果、表达系统、生产系统"}, 5) == "framework"
    assert infer_intent({"scene_id": 2, "screen_text": "720 个人物，1812 条关系"}, 5) == "data_evidence_stack"
    assert infer_intent({"scene_id": 2, "screen_text": "旧做法 vs 新做法"}, 5) == "before_after_bench"


def test_template_page_type_and_motion_mapping() -> None:
    assert template_for_intent("data_evidence_stack") == "Data Evidence Stack"
    assert template_for_intent("before_after_bench") == "Before After Bench"
    assert content_type_for_intent("interface_explain", {"screenshot_asset": "a.png"}) == "screenshot"
    assert creative_page_type_for_intent("data_evidence_stack") == "Data Poster"
    assert creative_page_type_for_intent("before_after_bench") == "Before After Board"
    assert motion_recipe_for_page_type("Data Poster") == "number-pop"
    assert motion_recipe_for_page_type("Unknown") == "list-step"


def test_variant_and_template_system_contract() -> None:
    assert variant_for_scene({"screenshot_worthy": True}, "Track", 0) == "C"
    assert variant_for_scene({}, "Radar", 0) == "B"
    assert variant_for_scene({}, "Checklist", 1) == "B"

    system = build_template_system()
    assert system["visual_worlds"]["Avocado Cream Field Manual"]
    assert system["anti_repetition"]["max_same_variant_run"] == 2
    assert "Data Evidence Stack" in system["families"]
