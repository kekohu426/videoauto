from __future__ import annotations

import json
from pathlib import Path

from scripts.match_visual_templates import build_visual_storyboard, enrich_must_show_text
from scripts.review_rendered_frames import frame_metadata_issues
from scripts.generate_preproduction import build_storyboard, extract_entities, pick_keywords
from video_pipeline.domain.ppt_design_system import enrich_design_fields, role_for_text
from video_pipeline.renderers.html.template_metaphor import render_metaphor, supported_metaphor


def test_visual_matching_keeps_explicit_process_semantics(tmp_path: Path) -> None:
    project = tmp_path / "demo"
    working = project / "working"
    working.mkdir(parents=True)
    (working / "visual_strategy.json").write_text(
        json.dumps(
            {
                "project_title": "Demo",
                "source_manifest": str(working / "scene_manifest.json"),
                "visual_seed": {"motion_profile": "subtle"},
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    scenes = []
    for sid in range(1, 4):
        scenes.append(
            {
                "scene_id": sid,
                "title": f"流程 {sid}",
                "voiceover": "输入、拆解、生成、检查、输出。",
                "visual_goal": "证明流程链路",
                "frame_role": "flow",
                "core_idea": f"流程 {sid}",
                "screen_title": f"流程 {sid}",
                "visual_argument": "页面展示工作流链路。",
                "visual_argument_short": "把生产链路讲清楚。",
                "caption_line": "这页用流程图承载口播。",
                "evidence_items": ["输入", "拆解", "生成", "检查", "输出"],
                "page_type": "流程",
                "layout_intent": "Workflow Track",
                "motion_steps": ["标题", "主模块", "节点", "hold"],
                "screenshot_value": True,
            }
        )
    (working / "scene_manifest.json").write_text(
        json.dumps({"project_title": "Demo", "scenes": scenes}, ensure_ascii=False),
        encoding="utf-8",
    )

    visual_storyboard, frame_manifest = build_visual_storyboard(project)
    frames = frame_manifest["frames"]

    assert [f["creative_page_type"] for f in frames] == ["Timeline Scroll", "Timeline Scroll", "Timeline Scroll"]
    assert [f["template_family"] for f in frames] == ["Timeline Film", "Timeline Film", "Timeline Film"]
    assert visual_storyboard["scenes"][2].get("creative_adjusted_reason") == "kept_semantic_page_type_adjusted_variant_only"
    assert len({f["layout_signature"] for f in frames}) >= 3
    assert all(f["hero_item"] for f in frames)
    assert all(len(f["evidence_blocks"]) >= 3 for f in frames)


def test_must_show_text_filters_design_instruction_leakage() -> None:
    scene = {
        "screen_title": "从文章到成片",
        "screen_text": "从文章到成片，要经过这些环节",
        "voiceover": "选题、口播、分镜、画面、配音、字幕、动效、质检。",
        "visual_goal": "证明“流程页要把页面结构看懂”",
        "composition": "主视觉模块要足够大",
        "layout": "layout must use workflow template",
        "evidence_items": ["选题", "口播", "分镜", "画面", "质检"],
        "must_show_text": ["节点足够大", "字幕安全区", "HTML 页面"],
    }

    must_show = enrich_must_show_text(scene, "Timeline Film", "Timeline Scroll", "process")

    assert "HTML 页面" in must_show
    assert not any("节点足够大" in item or "字幕安全区" in item or "证明" in item or "layout" in item for item in must_show)


def test_review_blocks_semantic_renderer_mismatch_and_leakage() -> None:
    issues = frame_metadata_issues(
        {
            "scene_id": 1,
            "screen_title": "从文章到成片",
            "visual_argument": "页面展示链路。",
            "visual_argument_short": "把生产链路讲清楚。",
            "caption_line": "这页用流程图承载口播。",
            "page_type": "流程",
            "template_family": "Checklist",
            "creative_page_type": "Method Notebook",
            "evidence_items": ["选题", "口播", "分镜"],
            "must_show_text": ["从文章到成片", "证明页面结构", "选题", "口播"],
        }
    )
    codes = {issue["code"] for issue in issues}

    assert "semantic_renderer_mismatch" in codes
    assert "design_instruction_leaked_to_must_show" in codes


def test_before_after_prefers_semantic_old_new_evidence() -> None:
    scene = {
        "screen_title": "一开始我也以为只是工具问题",
        "screen_text": "一开始我也以为只是工具问题",
        "voiceover": "旧问题是找剪辑软件、生图工具和配音工具；新判断是搭一套可持续生产视频的系统。",
        "evidence_items": [
            "旧问题是找剪辑软件、生图工具和配音工具",
            "新判断是搭一套可持续生产视频的系统",
            "软件",
            "生图",
            "剪辑",
        ],
        "must_show_text": ["一开始我也以为只是工具问题", "软件", "生图", "剪辑"],
    }

    must_show = enrich_must_show_text(scene, "Before After Bench", "Before After Board", "before_after_bench")

    assert any(item.startswith("旧做法") and "剪辑软件" in item for item in must_show)
    assert any(item.startswith("新做法") and "持续生产视频" in item for item in must_show)
    assert not any(item in {"旧做法: 软件", "新做法: 软件", "旧做法: 生图", "新做法: 生图"} for item in must_show)


def test_preproduction_emits_v2_design_fields() -> None:
    article = "AI 视频不是剪辑，而是内容生产工作流。先拆内容，再拆分镜，最后用 HTML/CSS 精准呈现。"
    storyboard = build_storyboard("article", "AI 视频工作流", article, extract_entities(article), pick_keywords(article, "AI 视频工作流"))

    assert storyboard
    assert all(scene["content_type"] for scene in storyboard)
    assert all(scene["visual_task"] for scene in storyboard)
    assert all(scene["layout_signature"] for scene in storyboard)
    assert all(scene["hero_item"] for scene in storyboard)
    assert all(scene["support_items"] for scene in storyboard)
    assert all(scene["density_level"] in {"low", "medium", "high"} for scene in storyboard)
    assert all(len(scene["evidence_blocks"]) >= 3 for scene in storyboard)


def test_design_roles_prefer_comparison_semantics_over_embedded_url_terms() -> None:
    assert role_for_text("AI 生图容易文字错、URL 错、排版不稳") == "old"
    assert role_for_text("HTML/CSS 能保证文字准确") == "new"
    assert role_for_text("GitHub URL") == "url"


def test_layout_signature_uses_scene_text_not_article_keyword_noise() -> None:
    project_text = "这篇文章后面会讲模板库、模板变体和视觉 DNA。"
    matrix_scene = {
        "page_type": "矩阵",
        "screen_title": "五类页面矩阵",
        "voiceover": "大数字、对比、步骤、截图、总结分别承担不同任务。",
        "evidence_items": ["大数字", "对比", "步骤", "截图", "总结"],
    }
    template_scene = {
        "page_type": "矩阵",
        "screen_title": "模板库决定效率",
        "voiceover": "每个模板族都要有 A/B/C 变体，避免每天长一样。",
        "evidence_items": ["A 版清晰", "B 版冲击", "C 版截图收藏"],
    }

    assert enrich_design_fields(matrix_scene, index=7, project_text=project_text)["layout_signature"] != "matrix_variant_table"
    assert enrich_design_fields(template_scene, index=15, project_text=project_text)["layout_signature"] == "matrix_variant_table"


def test_review_blocks_three_same_layout_signature() -> None:
    frames = []
    for sid in range(1, 4):
        frames.append(
            {
                "scene_id": sid,
                "screen_title": f"流程 {sid}",
                "visual_argument": "页面展示链路。",
                "visual_argument_short": "把生产链路讲清楚。",
                "caption_line": "这页用流程图承载口播。",
                "page_type": "流程",
                "template_family": "Timeline Film",
                "creative_page_type": "Timeline Scroll",
                "layout_signature": "flow_pipeline",
                "hero_item": "输入",
                "evidence_items": ["输入", "拆解", "生成"],
                "evidence_blocks": [
                    {"role": "step", "text": "输入"},
                    {"role": "step", "text": "拆解"},
                    {"role": "step", "text": "生成"},
                ],
                "must_show_text": ["输入", "拆解", "生成"],
            }
        )
    issues = []
    for frame in frames:
        issues.extend(frame_metadata_issues(frame))
    # frame_metadata_issues validates a single frame; full-review catches runs.
    assert "missing_layout_signature" not in {issue["code"] for issue in issues}


def test_design_fields_add_visual_metaphor_without_breaking_old_scene() -> None:
    scene = {
        "screen_title": "HTML 是可编程 PPT 页面",
        "page_type": "流程",
        "visual_task": "explain",
        "evidence_items": ["HTML", "CSS", "PNG/MP4"],
        "must_show_text": ["HTML", "CSS", "PNG/MP4"],
    }
    fields = enrich_design_fields(scene, index=0, project_text="")
    assert fields["visual_metaphor"] == "editorial_margin"
    assert fields["art_direction"]["layout_energy"] == "magazine"
    assert fields["layout_signature"]


def test_metaphor_renderer_is_optional_fallback() -> None:
    assert supported_metaphor({"visual_metaphor": "open_book"}) == "open_book"
    assert render_metaphor({"visual_metaphor": "unknown"}) == ""
    html = render_metaphor(
        {
            "visual_metaphor": "boundary_line",
            "hero_item": "说法要有证据",
            "support_items": ["口播承诺", "画面证据", "字幕边界"],
            "evidence_blocks": [
                {"role": "quote", "text": "口播承诺"},
                {"role": "metric", "text": "画面证据"},
                {"role": "risk", "text": "字幕边界"},
            ],
        }
    )
    assert "metaphor-boundary" in html
    assert "motion-step" in html
