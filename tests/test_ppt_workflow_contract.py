#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

from scripts.generate_manifest import generate_from_preproduction
from scripts.generate_preproduction import build_storyboard, extract_entities, pick_keywords
from scripts.match_visual_templates import build_visual_storyboard
from scripts.review_rendered_frames import frame_metadata_issues


ARTICLE = """
一开始我也以为，大家问的是用什么剪辑软件、用什么 AI 生图、用什么配音工具。
但真正做下来我发现，这类视频的核心并不是剪辑，也不是单纯找 AI 生成几张图。
它本质上是一套内容生产工作流。
也就是说，你不是在做一个视频，而是在搭一个可以持续生产视频的系统。
从文章到成片，要经过选题角度、口播脚本、分镜、画面设计、HTML 页面、配音、字幕、动效、成片检查。
第一步：先把内容拆清楚，不要一上来做画面。
预生产稿里要包括讲给谁看、为什么会停下来、核心冲突、记住哪句话、必须出现信息。
视频不是文章换成语音，而是把内容重新拆成一屏一屏的观看理由。
第二步：把口播拆成分镜。
每个分镜都要有口播、画面任务、关键词、页面类型、截图价值和字幕风险。
口播说一套，画面不能演另一套。
第三步：为什么我用 HTML 做画面，而不是完全依赖 AI 生图。
HTML 是可编程的 PPT 页面，可以精准控制文字、字号、布局和字幕安全区。
第四步：画面设计不是随机生成，而是先生成视觉 DNA。
统一，但不能每条都长一样。
模板库决定效率，模板变体决定不死板。
动效不是乱闪，而是按口播节奏出现。
最后，AI 视频的竞争点不是会不会生成，而是能不能把内容组织清楚，把画面设计稳定，把流程持续迭代。
"""


def test_preproduction_long_article_generates_ppt_pages() -> None:
    entities = extract_entities(ARTICLE)
    keywords = pick_keywords(ARTICLE, "AI 视频工作流")
    storyboard = build_storyboard("article", "AI 视频工作流", ARTICLE, entities, keywords)

    assert 12 <= len(storyboard) <= 20
    assert len({scene["page_type"] for scene in storyboard}) >= 5
    assert all(scene["screen_title"] for scene in storyboard)
    assert all(len(scene["evidence_items"]) >= 3 for scene in storyboard)
    assert all(len(scene["motion_steps"]) >= 3 for scene in storyboard)
    assert all(scene["visual_argument_short"] for scene in storyboard)
    assert all(scene["caption_line"] for scene in storyboard)


def test_generate_manifest_preserves_ppt_fields(tmp_path: Path) -> None:
    preprod = {
        "project_title": "AI 视频工作流",
        "topic_card": {
            "topic": "AI 视频工作流",
            "title_candidates": ["AI 视频不是剪辑，是系统"],
            "one_sentence_opinion": "把文章变成可讲的 PPT 页面",
        },
        "voiceover_script": {"sections": [{"text": "开场"}]},
        "review_scores": {"decision": "pass"},
        "storyboard": [
            {
                "scene_id": 1,
                "frame_role": "hook",
                "voiceover": "AI 视频不是剪辑，是系统。",
                "visual_task": "证明系统判断",
                "layout": "强封面页",
                "screen_text": "AI 视频不是剪辑，是系统",
                "screen_title": "AI 视频不是剪辑，是系统",
                "speaker_point": "核心不是剪辑，而是工作流。",
                "visual_argument": "画面要证明它是一套系统。",
                "visual_argument_short": "先给判断，让观众知道为什么值得看",
                "caption_line": "核心不是剪辑，而是工作流。",
                "evidence_items": ["内容", "画面", "流程"],
                "page_type": "封面",
                "layout_intent": "大标题加三个关键词",
                "motion_steps": ["标题先出现", "关键词进入", "稳定停留"],
                "screenshot_value": True,
                "must_show_text": ["AI 视频不是剪辑，是系统", "内容", "画面", "流程"],
                "must_show_entities": [],
                "screenshot_reason": "可截图",
                "image_prompt_brief": "强封面页",
            }
        ],
    }
    source = tmp_path / "preproduction.json"
    out = tmp_path / "scene_manifest.json"
    source.write_text(json.dumps(preprod, ensure_ascii=False), encoding="utf-8")

    generate_from_preproduction(source, out)
    scene = json.loads(out.read_text(encoding="utf-8"))["scenes"][0]

    assert scene["screen_title"] == "AI 视频不是剪辑，是系统"
    assert scene["evidence_items"] == ["内容", "画面", "流程"]
    assert scene["page_type"] == "封面"
    assert scene["motion_steps"] == ["标题先出现", "关键词进入", "稳定停留"]
    assert scene["visual_argument_short"] == "先给判断，让观众知道为什么值得看"
    assert scene["caption_line"] == "核心不是剪辑，而是工作流。"


def test_visual_matching_uses_page_type_and_evidence_items(tmp_path: Path) -> None:
    project = tmp_path / "demo"
    working = project / "working"
    working.mkdir(parents=True)
    (working / "visual_strategy.json").write_text(
        json.dumps({
            "project_title": "Demo",
            "source_manifest": str(working / "scene_manifest.json"),
            "visual_seed": {"motion_profile": "subtle"},
        }, ensure_ascii=False),
        encoding="utf-8",
    )
    (working / "scene_manifest.json").write_text(
        json.dumps({
            "project_title": "Demo",
            "scenes": [
                {
                    "scene_id": 1,
                    "title": "为什么用 HTML",
                    "voiceover": "HTML 是可编程 PPT 页面。",
                    "visual_goal": "解释精准可控",
                    "frame_role": "mechanism",
                    "core_idea": "为什么用 HTML",
                    "composition": "Before / After",
                    "subtitle_text": "HTML 是可编程 PPT 页面。",
                    "must_keep_info": ["AI 生图不稳定", "HTML 精准可控", "手机端可读"],
                    "screen_title": "为什么用 HTML",
                    "visual_argument": "证明 HTML 比纯生图稳定。",
                    "visual_argument_short": "把旧认知和新判断放在同一屏",
                    "caption_line": "HTML 是可编程 PPT 页面。",
                    "evidence_items": ["AI 生图不稳定", "HTML 精准可控", "手机端可读"],
                    "page_type": "对比",
                    "layout_intent": "Before / After 对比",
                    "motion_steps": ["旧方式", "新方式", "结论"],
                    "screenshot_value": True,
                }
            ],
        }, ensure_ascii=False),
        encoding="utf-8",
    )

    _, frame_manifest = build_visual_storyboard(project)
    frame = frame_manifest["frames"][0]

    assert frame["template_family"] == "Before After Bench"
    assert frame["creative_page_type"] == "Before After Board"
    assert frame["evidence_items"] == ["AI 生图不稳定", "HTML 精准可控", "手机端可读"]
    assert set(frame["evidence_items"]).issubset(set(frame["must_show_text"]))
    assert frame["visual_argument_short"] == "把旧认知和新判断放在同一屏"
    assert frame["caption_line"] == "HTML 是可编程 PPT 页面。"


def test_review_blocks_missing_ppt_design_fields() -> None:
    codes = {issue["code"] for issue in frame_metadata_issues({"scene_id": 1, "must_show_text": ["标题"]})}

    assert "missing_screen_title" in codes
    assert "missing_visual_argument" in codes
    assert "missing_page_type" in codes
    assert "insufficient_evidence_items" in codes
    assert "missing_visual_argument_short" in codes
    assert "missing_caption_line" in codes
