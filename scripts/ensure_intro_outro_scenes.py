#!/usr/bin/env python3
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.domain.ppt_design_system import enrich_design_fields
from video_pipeline.domain.publishing import DEFAULT_PUBLIC_ACCOUNT, ending_cta_for, extract_public_account


GENERATED_FIELDS = {
    "image",
    "audio",
    "audio_speed",
    "motion_video",
    "motion_duration_sec",
    "motion_review",
}


def clean_scene(scene: dict) -> dict:
    cleaned = dict(scene)
    for key in GENERATED_FIELDS:
        cleaned.pop(key, None)
    return cleaned


def make_intro_scene(project_title: str) -> dict:
    short_title = project_title.strip("《》 ")
    voiceover = f"今天娇姐和你聊聊：{short_title}。"
    scene = {
        "scene_kind": "intro",
        "title": "今天娇姐聊聊",
        "voiceover": voiceover,
        "visual_goal": "用温暖高级的开场页建立主题和 IP 识别，第一秒就让用户知道今天聊什么。",
        "frame_role": "hook",
        "core_idea": f"今天娇姐聊聊\n{short_title}",
        "composition": "Quote Editorial。牛油果绿与奶黄底色，大标题居中偏上，左上角保留娇姐姐玩AI，右上角保留页码，底部留字幕安全区。",
        "labels": ["今天娇姐聊聊", short_title],
        "subtitle_text": voiceover,
        "estimated_duration_sec": None,
        "must_keep_info": ["今天娇姐", short_title],
        "must_show_text": ["今天娇姐聊聊", short_title],
        "must_show_entities": [
            {"type": "ip", "value": "娇姐姐玩AI", "render_strategy": "post_overlay"},
            {"type": "topic", "value": short_title, "render_strategy": "html_text"},
        ],
        "screenshot_reason": "片头定调页，适合作为开场停留和封面备选。",
        "visual_task": "呈现清晰主题，不堆信息，不使用旧深色科技风。",
        "layout": "大标题 + 温和留白 + IP 标识 + 页码。",
        "overlay_texts": ["娇姐姐玩AI"],
        "image_prompt": None,
        "frame_type": "Hook",
        "creative_page_type": "Quote Editorial",
        "content_type": "opinion",
        "motion_recipe": "quote-line",
        "template_family_hint": "Quote Poster",
        "template_variant_hint": "C",
        "screen_title": short_title[:24],
        "speaker_point": voiceover,
        "visual_argument": "用一页强封面建立本期主题和观看理由。",
        "visual_argument_short": "先把本期主题和热榜感打出来",
        "caption_line": voiceover[:36],
        "evidence_items": [short_title[:24], "GitHub", "开源项目"],
        "page_type": "封面",
        "layout_intent": "强封面页：大标题、榜单关键词、主题印章。",
        "motion_steps": ["标题先出现", "关键词依次进入", "主题印章落位", "最后稳定停留"],
        "screenshot_value": True,
    }
    scene.update(enrich_design_fields(scene, 0, project_title))
    return scene


def make_outro_scene(public_account: str = DEFAULT_PUBLIC_ACCOUNT, ending_cta: str | None = None) -> dict:
    public_account = str(public_account or "").strip() or extract_public_account(ending_cta, default=DEFAULT_PUBLIC_ACCOUNT)
    voiceover = ending_cta or ending_cta_for(public_account)
    scene = {
        "scene_kind": "outro",
        "title": "更多 AI 干货",
        "voiceover": voiceover,
        "visual_goal": "用清晰片尾页完成关注引导，公众号名称必须准确、可读。",
        "frame_role": "summary",
        "core_idea": f"更多 AI 干货\n关注公众号：{public_account}",
        "composition": "Summary。牛油果绿与奶黄底色，公众号名称大字显示，左上角保留娇姐姐玩AI，右上角保留页码，底部留字幕安全区。",
        "labels": ["更多 AI 干货", f"公众号：{public_account}"],
        "subtitle_text": voiceover,
        "estimated_duration_sec": None,
        "must_keep_info": [f"公众号：{public_account}"],
        "must_show_text": ["更多 AI 干货", f"公众号：{public_account}"],
        "must_show_entities": [
            {"type": "ip", "value": "娇姐姐玩AI", "render_strategy": "post_overlay"},
            {"type": "public_account", "value": public_account, "render_strategy": "html_text"},
        ],
        "screenshot_reason": "片尾关注页，适合截图收藏和账号识别。",
        "visual_task": "突出公众号名称，删除多余小字，保持手机端可读。",
        "layout": "关注提示 + 公众号大字 + 简洁留白。",
        "overlay_texts": ["娇姐姐玩AI", f"公众号：{public_account}"],
        "image_prompt": None,
        "frame_type": "Summary",
        "creative_page_type": "Quote Editorial",
        "content_type": "closing",
        "motion_recipe": "quote-line",
        "template_family_hint": "Summary",
        "template_variant_hint": "C",
        "screen_title": "更多 AI 干货",
        "speaker_point": voiceover,
        "visual_argument": "用干净片尾完成账号识别和关注引导。",
        "visual_argument_short": "最后只保留最重要的关注动作",
        "caption_line": voiceover[:36],
        "evidence_items": ["更多 AI 干货", "公众号", public_account],
        "page_type": "金句",
        "layout_intent": "片尾金句页：公众号名称大字显示，辅助信息克制。",
        "motion_steps": ["标题先出现", "公众号名称放大", "关注提示出现", "最后稳定停留"],
        "screenshot_value": True,
    }
    scene.update(enrich_design_fields(scene, 999, f"更多 AI 干货 公众号 {public_account}"))
    return scene


def renumber(scenes: list[dict]) -> list[dict]:
    total = len(scenes)
    for index, scene in enumerate(scenes, start=1):
        scene["scene_id"] = index
        scene.setdefault("scene_kind", "content")
        scene["page_label"] = f"{index}/{total}"
    return scenes


def main() -> None:
    if len(sys.argv) not in (2, 3):
        print("Usage: ensure_intro_outro_scenes.py <scene_manifest.json> [output_manifest.json]")
        raise SystemExit(1)

    manifest_path = Path(sys.argv[1]).resolve()
    output_path = Path(sys.argv[2]).resolve() if len(sys.argv) == 3 else manifest_path
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    scenes = [clean_scene(scene) for scene in manifest.get("scenes", [])]
    if not scenes:
        raise RuntimeError("scene manifest has no scenes")

    project_title = str(manifest.get("project_title") or "今天这个话题")
    changed = False
    if scenes[0].get("scene_kind") != "intro":
        scenes.insert(0, make_intro_scene(project_title))
        changed = True
    public_account = extract_public_account(
        manifest.get("public_account"),
        manifest.get("ending_cta"),
        " ".join(str(scene.get("voiceover") or scene.get("subtitle_text") or "") for scene in scenes[-3:]),
    )
    ending_cta = str(manifest.get("ending_cta") or "").strip() or None
    if scenes[-1].get("scene_kind") != "outro":
        scenes.append(make_outro_scene(public_account, ending_cta))
        changed = True

    if changed:
        scenes = renumber(scenes)
        manifest["scenes"] = scenes
        manifest["intro_outro_policy"] = {
            "required": True,
            "intro_rule": "first scene must be scene_kind=intro and voiceover starts with 今天娇姐",
            "outro_rule": f"last scene must be scene_kind=outro and mention 公众号：{public_account}",
            "review_required": True,
        }
        output_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"updated: {output_path} ({len(scenes)} scenes)")
    else:
        print(f"already_ok: {output_path} ({len(scenes)} scenes)")


if __name__ == "__main__":
    main()
