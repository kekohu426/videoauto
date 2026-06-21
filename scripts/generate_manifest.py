#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.domain.ppt_design_system import enrich_design_fields
from video_pipeline.domain.publishing import (
    DEFAULT_SIGNATURE,
    extract_public_account,
)


DEFAULT_OPENING = "今天我们不只看工具，而是拆一套可以持续生产视频的 AI 工作流。"


def clean_text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def short(value: Any, limit: int) -> str:
    text = clean_text(value).strip(" ，。；;：:")
    return text if len(text) <= limit else text[: limit - 1].rstrip(" ，。；;：:") + "…"


def read_article(path: Path) -> tuple[str, str]:
    raw = path.read_text(encoding="utf-8").strip()
    title = path.stem
    body_lines: list[str] = []
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            clean = stripped.lstrip("#").strip()
            if clean and title == path.stem:
                title = clean
            continue
        body_lines.append(stripped)
    return title, "\n".join(body_lines)


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[。！？!?])\s*|\n+", text.replace("\r", "\n"))
    return [clean_text(part) for part in parts if clean_text(part)]


def keyword_pick(article: str) -> list[str]:
    candidates: list[str] = []
    for token in re.findall(r"[A-Za-z][A-Za-z0-9._+-]{2,}|[\u4e00-\u9fff]{2,12}", article):
        if len(token) > 8 and re.fullmatch(r"[\u4e00-\u9fff]+", token):
            token = token[:8]
        if token not in candidates and len(token) >= 2:
            candidates.append(token)
        if len(candidates) >= 24:
            break
    return candidates


def article_type(article: str) -> str:
    lowered = article.lower()
    if any(x in lowered for x in ["github", "repo", "开源", "项目"]):
        return "single_project"
    if any(x in article for x in ["教程", "步骤", "方法", "怎么做", "如何"]):
        return "tutorial"
    if any(x in article for x in ["周报", "盘点", "本周", "这周"]):
        return "roundup"
    if any(x in article for x in ["趋势", "变化"]):
        return "trend"
    return "other"


def is_preproduction_manifest(path: Path) -> bool:
    if path.suffix.lower() != ".json":
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return False
    return all(key in data for key in ["topic_card", "voiceover_script", "storyboard", "review_scores"])


def frame_type_for_role(role: str) -> str:
    return {
        "hook": "Hook",
        "problem": "Problem / Pain",
        "old_way": "Before vs After",
        "mechanism": "Core Mechanism",
        "flow": "Flow Slice",
        "result": "Result / Outcome",
    }.get(role, "Flow Slice")


def label_from_text(value: Any) -> str:
    clean = clean_text(value)
    if re.fullmatch(r"https?://.*|(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}.*", clean):
        return clean
    if len(clean) > 8 and re.fullmatch(r"[\u4e00-\u9fff]+", clean):
        return clean[:8]
    return clean[:18]


def build_image_prompt(scene: dict[str, Any]) -> str:
    labels = " / ".join(scene.get("labels") or [])
    must_show_text = " / ".join(scene.get("must_show_text") or [])
    motion = " / ".join(scene.get("motion_steps") or [])
    return (
        "Vertical 9:16 Chinese dynamic PPT page, avocado green and cream paper background, "
        "thick black outlines, soft shadow, top-left brand, top-right page number, "
        "large left-aligned title, one main visual module, bottom green caption bar. "
        f"Title: {scene.get('screen_title') or scene.get('title')}. "
        f"Short explanation: {scene.get('visual_argument_short')}. "
        f"Visual argument: {scene.get('visual_argument') or scene.get('visual_goal')}. "
        f"Layout: {scene.get('layout_intent') or scene.get('composition')}. "
        f"Must show exact anchors: {must_show_text or labels}. "
        f"Motion plan: {motion}. "
        "Make the frame screenshot-worthy and readable on a phone."
    )


def generate_from_preproduction(preprod_path: Path, output_path: Path) -> None:
    preprod = json.loads(preprod_path.read_text(encoding="utf-8"))
    review = preprod.get("review_scores", {})
    if review.get("decision") != "pass":
        raise RuntimeError("preproduction review did not pass; refusing to generate scene manifest")
    topic = preprod["topic_card"]["topic"]
    scenes: list[dict[str, Any]] = []
    project_text = str(preprod.get("source", {}).get("text") or preprod.get("project_title") or "")
    public_account = extract_public_account(
        preprod.get("public_account"),
        preprod.get("ending_cta"),
        project_text,
    )
    for scene_index, item in enumerate(preprod.get("storyboard", [])):
        evidence_items = [clean_text(x) for x in item.get("evidence_items", []) if clean_text(x)]
        must_show_text = [clean_text(x) for x in (item.get("must_show_text") or evidence_items) if clean_text(x)]
        if not must_show_text:
            raise RuntimeError(f"scene {item.get('scene_id')} missing must_show_text")
        screen_title = item.get("screen_title") or item.get("screen_text") or f"Scene {item['scene_id']}"
        speaker_point = item.get("speaker_point") or item.get("voiceover") or ""
        visual_argument = item.get("visual_argument") or item.get("visual_task") or ""
        visual_argument_short = item.get("visual_argument_short") or short(visual_argument or speaker_point, 28)
        caption_line = item.get("caption_line") or short(speaker_point or item.get("voiceover"), 36)
        layout_intent = item.get("layout_intent") or item.get("layout") or "screenshot-worthy vertical PPT page"
        role = item.get("frame_role") or "flow"
        labels: list[str] = []
        for value in [screen_title, *evidence_items, *must_show_text]:
            label = label_from_text(value)
            if label and label not in labels:
                labels.append(label)
            if len(labels) >= 6:
                break
        post_overlay = [
            entity["value"]
            for entity in item.get("must_show_entities", [])
            if entity.get("render_strategy") == "post_overlay"
        ]
        design_fields = enrich_design_fields(
            {
                **item,
                "screen_title": screen_title,
                "screen_text": screen_title,
                "voiceover": item.get("voiceover") or speaker_point,
                "speaker_point": speaker_point,
                "visual_argument": visual_argument,
                "layout_intent": layout_intent,
                "evidence_items": evidence_items or must_show_text[:4],
                "must_show_text": must_show_text,
                "page_type": item.get("page_type"),
            },
            scene_index,
            project_text,
        )
        scene = {
            "scene_id": item["scene_id"],
            "title": screen_title,
            "voiceover": item.get("voiceover") or speaker_point,
            "visual_goal": visual_argument or item.get("visual_task") or screen_title,
            "frame_role": role,
            "core_idea": screen_title,
            "composition": layout_intent,
            "labels": labels,
            "subtitle_text": item.get("voiceover") or speaker_point,
            "estimated_duration_sec": None,
            "must_keep_info": evidence_items[:4] or must_show_text[:4],
            "must_show_text": must_show_text,
            "must_show_entities": item.get("must_show_entities", []),
            "screenshot_reason": item.get("screenshot_reason"),
            "visual_task": item.get("visual_task") or visual_argument,
            "layout": item.get("layout") or layout_intent,
            "screen_text": screen_title,
            "screen_title": screen_title,
            "speaker_point": speaker_point,
            "visual_argument": visual_argument,
            "visual_argument_short": visual_argument_short,
            "caption_line": caption_line,
            "evidence_items": evidence_items or must_show_text[:4],
            "page_type": item.get("page_type"),
            "layout_intent": layout_intent,
            "motion_steps": item.get("motion_steps") or [],
            "screenshot_value": bool(item.get("screenshot_value")),
            **design_fields,
            "overlay_texts": [x for x in post_overlay if x],
            "image_prompt": None,
            "image": None,
            "audio": None,
            "frame_type": frame_type_for_role(role),
        }
        for key in ["visual_type", "screenshot_asset", "highlight", "zoom", "callout", "chapter", "section_title", "creative_page_type", "template_family_hint", "template_variant_hint"]:
            if key in item:
                scene[key] = item[key]
        scene["image_prompt"] = build_image_prompt(scene)
        scenes.append(scene)

    manifest = {
        "project_title": preprod.get("project_title") or topic,
        "article_type": "trend",
        "signature": DEFAULT_SIGNATURE,
        "public_account": public_account,
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": preprod["voiceover_script"]["sections"][0]["text"],
        "ending_cta": preprod.get("ending_cta") or f"更多 AI 干货，关注公众号：{public_account}。",
        "ip_reference_image": None,
        "preproduction_manifest": str(preprod_path),
        "cover": {
            "cover_title": preprod["topic_card"]["title_candidates"][0][:18],
            "cover_subtitle": preprod["topic_card"]["one_sentence_opinion"][:24],
            "cover_prompt": None,
            "final_cover_image": None,
        },
        "scenes": scenes,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(output_path))


def pick_scene_labels(sentence: str, article_keywords: list[str]) -> list[str]:
    labels: list[str] = []
    for token in re.findall(r"[A-Za-z][A-Za-z0-9._+-]{2,}|[\u4e00-\u9fff]{2,8}", sentence):
        if len(token) > 8 and re.fullmatch(r"[\u4e00-\u9fff]+", token):
            token = token[:8]
        if token not in labels:
            labels.append(token)
        if len(labels) >= 4:
            break
    for token in article_keywords:
        if token not in labels:
            labels.append(token)
        if len(labels) >= 4:
            break
    return labels


def build_scene(i: int, total: int, sentence: str, article_keywords: list[str], article_title: str) -> dict[str, Any]:
    role = "hook" if i == 0 else "result" if i == total - 1 else "flow"
    if i == 1:
        role = "problem"
    elif any(x in sentence for x in ["不是", "而是", "以为", "对比"]):
        role = "old_way"
    elif any(x in sentence for x in ["机制", "系统", "方法", "字段"]):
        role = "mechanism"
    labels = pick_scene_labels(sentence, article_keywords)
    screen_title = short(sentence, 22) or short(article_title, 22)
    evidence = labels[:3] if len(labels) >= 3 else [screen_title, *labels, "画面承载"][:3]
    page_type = "封面" if i == 0 else "金句" if i == total - 1 else "对比" if role == "old_way" else "流程"
    visual_argument = f"证明“{screen_title}”有清晰画面任务。"
    scene = {
        "scene_id": i + 1,
        "title": screen_title,
        "voiceover": sentence,
        "visual_goal": f"把“{screen_title}”做成一页可截图 PPT，而不是只放一句标题。",
        "frame_role": role,
        "core_idea": screen_title,
        "composition": "Avocado cream vertical PPT page with one main visual module and bottom green caption bar.",
        "labels": labels,
        "subtitle_text": sentence,
        "estimated_duration_sec": None,
        "must_keep_info": evidence,
        "must_show_text": [screen_title, *evidence],
        "screen_text": screen_title,
        "screen_title": screen_title,
        "speaker_point": sentence,
        "visual_argument": visual_argument,
        "visual_argument_short": "这一页必须像 PPT 一样讲清任务",
        "caption_line": short(sentence, 36),
        "evidence_items": evidence,
        "page_type": page_type,
        "layout_intent": "一个主视觉模块承载标题、证据和结论，底部留绿色口播条。",
        "motion_steps": ["标题先出现", "主模块出现", "证据逐条进入", "最后稳定停留"],
        "screenshot_value": True,
        "image": None,
        "audio": None,
        "frame_type": frame_type_for_role(role),
    }
    scene.update(enrich_design_fields(scene, i, article_title))
    scene["image_prompt"] = build_image_prompt(scene)
    return scene


def main() -> None:
    if len(sys.argv) != 4:
        print("Usage: generate_manifest.py <article.md|preproduction.json> <output_manifest.json> <project_dir>")
        raise SystemExit(1)
    source_path = Path(sys.argv[1]).resolve()
    output_path = Path(sys.argv[2]).resolve()
    if is_preproduction_manifest(source_path):
        generate_from_preproduction(source_path, output_path)
        return

    article_title, article = read_article(source_path)
    sentences = split_sentences(article)
    if not sentences:
        raise RuntimeError("article is empty")
    kw = keyword_pick(article)
    title = article_title or source_path.stem
    public_account = extract_public_account(article)
    total = min(max(len(sentences), 12), 20)
    picked = sentences[:total]
    if len(picked) < total:
        picked += [picked[-1]] * (total - len(picked))
    scenes = [build_scene(i, total, sentence, kw, title) for i, sentence in enumerate(picked)]
    manifest = {
        "project_title": title,
        "article_type": article_type(article),
        "signature": DEFAULT_SIGNATURE,
        "public_account": public_account,
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": DEFAULT_OPENING,
        "ending_cta": f"更多 AI 干货，关注公众号：{public_account}。",
        "ip_reference_image": None,
        "cover": {
            "cover_title": title[:18] or "文章转视频",
            "cover_subtitle": None,
            "cover_prompt": None,
            "final_cover_image": None,
        },
        "scenes": scenes,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(output_path))


if __name__ == "__main__":
    main()
