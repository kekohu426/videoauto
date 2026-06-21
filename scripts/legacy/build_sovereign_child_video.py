#!/usr/bin/env python3
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from brand_assets import find_avatar_asset

BASE = Path(__file__).resolve().parent.parent
PROJECT = BASE / "projects" / "sovereign_child_book"


BOOK_NOTE = """# 《主权儿童》推荐视频资料稿

## 书籍信息

- 中文书名：《主权儿童》
- 作者：亚伦·斯图普尔、洛根·奇普金
- 译者：田宏杰
- 出品方：湛庐文化
- 出版社：浙江科学技术出版社
- 适合人群：父母、教育工作者、对儿童自主性和亲子关系感兴趣的人

## 推荐角度

这本书最值得讲的地方，不是又给父母一套更精细的管教技巧，而是反过来问：

如果孩子也拥有自己的身体、时间、兴趣和选择权，父母到底应该如何重新理解“养育”？

所以这条视频的核心观点是：

《主权儿童》不是一本教你“放任孩子”的书，而是一本提醒父母：不要把控制误认为负责的书。

## 视频讲解主线

1. 开场冲突：很多父母不是不爱孩子，而是太习惯替孩子安排。
2. 概念解释：所谓“主权儿童”，不是小孩想干嘛就干嘛，而是孩子不是父母项目的一部分。
3. 旧模式问题：吃饭、睡觉、学习、兴趣、社交，被大人做成一套 KPI。
4. 新模式关键：父母从指挥者变成环境设计者。
5. 三条实践线：身体主权、时间主权、学习主权。
6. 误区澄清：尊重选择不等于没有边界。
7. 推荐理由：它适合已经厌倦“更会管孩子”的父母。

## 口播调性

温和、专业、有一点反常识。不要攻击父母，不制造内疚，而是把压力从“孩子不听话”转移到“系统设计不合理”上。
"""


def scene(
    scene_id: int,
    title: str,
    screen_text: str,
    family: str,
    variant: str,
    must_show: list[str],
    callout: str,
    visual_task: str,
    voiceover: str,
    *,
    intent: str = "explain",
    information_type: str = "book_recommendation",
) -> dict:
    return {
        "scene_id": scene_id,
        "scene_title": title,
        "screen_text": screen_text,
        "template_family": family,
        "template_variant": variant,
        "scene_intent": intent,
        "information_type": information_type,
        "render_strategy": "html_concept",
        "screenshot_asset": None,
        "highlight_focus": None,
        "screenshot_worthy": scene_id in {1, 3, 6, 8, 11, 12},
        "must_show_text": must_show,
        "callout": callout,
        "visual_task": visual_task,
        "voiceover": voiceover,
        "motion_profile": "subtle",
        "motion_family": family,
        "motion_enabled": True,
    }


def frames() -> list[dict]:
    return [
        scene(
            1,
            "这本育儿书，不是教你更会管孩子",
            "《主权儿童》\n不是放任孩子",
            "Hero",
            "B",
            ["《主权儿童》", "不是放任", "是少一点控制", "多一点主权"],
            "它真正挑战的是：父母有没有把“负责”不小心变成了“控制”。",
            "封面级开场，书名、核心反常识和亲子关系冲突同屏。",
            "今天娇姐想推荐一本很适合父母看的书，叫《主权儿童》。注意，它不是教你放任孩子，也不是说孩子想干嘛就干嘛。它真正挑战的是：我们有没有把负责，慢慢变成了控制。",
            intent="hook",
        ),
        scene(
            2,
            "为什么这本书值得看",
            "父母很爱孩子\n但也很容易替孩子活",
            "Split",
            "C",
            ["普通养育", "替孩子安排", "主权养育", "帮孩子拥有自己"],
            "很多亲子冲突，不是爱太少，而是安排太满。",
            "左右对比：一边是替孩子规划，一边是支持孩子拥有选择。",
            "很多父母当然是爱孩子的。但问题在于，我们太习惯替孩子安排：什么时候吃，什么时候睡，学什么，交什么朋友，甚至将来成为什么样的人。很多亲子冲突，不是爱太少，而是安排太满。",
            intent="contrast",
            information_type="conflict",
        ),
        scene(
            3,
            "什么叫主权儿童",
            "孩子不是父母项目\n孩子是一个人",
            "Quote Poster",
            "A",
            ["孩子不是项目", "身体", "时间", "兴趣", "选择权"],
            "主权不是任性，而是孩子对自己生活逐步拥有发言权。",
            "用杂志式金句页解释核心概念，适合截图收藏。",
            "所谓主权儿童，我理解不是让孩子任性，而是承认孩子不是父母的人生项目。他有自己的身体、时间、兴趣、节奏和选择权。父母的任务，不是把孩子雕刻成我们想要的样子，而是帮他慢慢成为他自己。",
            intent="framework",
        ),
        scene(
            4,
            "旧模式的问题",
            "吃饭、睡觉、学习\n都被做成 KPI",
            "Scorecard",
            "B",
            ["吃饭要达标", "睡觉要达标", "成绩要达标", "兴趣要有用", "社交要安全", "未来要可控"],
            "一旦孩子的人生被指标化，孩子就只剩下配合和反抗两种选择。",
            "指标仪表盘，展示传统养育如何把生活拆成任务。",
            "旧模式最典型的样子，是把孩子的生活做成一套 KPI：饭要吃够，觉要按点睡，成绩要上去，兴趣最好有用，社交不能出错，未来还要可控。这样做看起来很负责，但孩子很容易只剩两种反应：配合，或者反抗。",
            intent="risk",
            information_type="old_model",
        ),
        scene(
            5,
            "这本书的转向",
            "从控制孩子\n到设计环境",
            "Loop",
            "A",
            ["少一点命令", "多一点选择", "边界清楚", "环境支持"],
            "父母不是退出，而是换一种更高级的参与方式。",
            "闭环图：命令减少、选择增加、边界清楚、环境支持。",
            "这本书给我的最大启发，是父母并不是退出，而是换一种更高级的参与方式。从控制孩子，变成设计环境。不是每天盯着他说你必须怎样，而是把边界、资源和后果摆清楚，让孩子在真实选择里练习判断。",
            intent="mechanism",
        ),
        scene(
            6,
            "第一条：身体主权",
            "孩子先拥有\n自己的身体感受",
            "Anatomy",
            "A",
            ["身体感受", "饿不饿", "困不困", "冷不冷", "舒服不舒服"],
            "身体主权，是让孩子重新学会相信自己的感受。",
            "中心身体感受，四周展开吃、睡、冷暖、舒适度。",
            "第一条线，是身体主权。很多家庭会把吃饭睡觉变成权力斗争。但孩子需要学会的，不只是听大人安排，而是识别自己的身体感受：我饿不饿，困不困，冷不冷，舒服不舒服。一个总被外部命令覆盖的人，很难长出稳定的自我感。",
            intent="framework",
        ),
        scene(
            7,
            "第二条：时间主权",
            "时间不是填满\n而是学会安排",
            "Timeline Film",
            "C",
            ["自由时间", "无聊时间", "试错时间", "专注时间", "休息时间"],
            "孩子需要拥有一些不被安排的时间，才能发展出主动性。",
            "胶片时间轴，展示孩子一天里需要保留的自主时间。",
            "第二条线，是时间主权。现在很多孩子的时间被排得太满，课内、课外、作业、训练，一格一格填满。可孩子需要一些不被安排的时间，哪怕是无聊、发呆、试错，都是他发展主动性的空间。",
            intent="process",
        ),
        scene(
            8,
            "第三条：学习主权",
            "学习不是被推着跑\n而是找到内在问题",
            "Map",
            "B",
            ["好奇心", "问题感", "探索", "反馈", "自我驱动"],
            "真正长期有效的学习，不是被推着走，而是从自己的问题开始。",
            "关系地图：好奇心到问题感，再到探索、反馈和自驱。",
            "第三条线，是学习主权。真正长期有效的学习，不是被推着跑，而是从自己的问题开始。一个孩子如果永远只是在完成别人布置的任务，他可能很听话，但很难知道自己到底想理解什么、解决什么、创造什么。",
            intent="process",
        ),
        scene(
            9,
            "最大的误解",
            "尊重选择\n不等于没有边界",
            "Gate",
            "B",
            ["尊重选择", "不是放任", "清楚边界", "承担后果"],
            "主权需要边界，否则就会从自由变成混乱。",
            "风险闸门：尊重选择和清楚边界同时存在。",
            "这里最容易被误解的一点是：尊重孩子选择，不等于没有边界。主权儿童不是说孩子不用承担后果。恰恰相反，边界越清楚，孩子越能在边界内练习选择，并且理解选择会带来什么结果。",
            intent="risk",
        ),
        scene(
            10,
            "这本书不适合谁",
            "如果你只想要\n立刻听话的孩子",
            "Myth Fact",
            "A",
            ["我要立刻听话", "我要孩子有主见"],
            "它不提供速效管教术，它更像一次父母心智升级。",
            "误区与真相：立刻听话 vs 长出主见。",
            "所以这本书不太适合只想找速效管教术的人。如果你期待看完就让孩子马上听话，它可能会让你失望。但如果你真正想培养一个有主见、有责任感、有自我判断的人，它会逼你重新看待很多习以为常的养育动作。",
            intent="contrast",
        ),
        scene(
            11,
            "推荐给这三类人",
            "谁最该读\n《主权儿童》",
            "Checklist",
            "B",
            ["经常和孩子拉扯的父母", "害怕放手的父母", "想培养自驱力的人", "教育工作者", "做儿童产品的人", "关注未来教育的人"],
            "如果你已经厌倦了“更会管孩子”，这本书值得一读。",
            "六格清单，明确适合读者，适合视频号收藏。",
            "我尤其推荐三类人看：第一，经常和孩子在吃饭、作业、手机上拉扯的父母；第二，明知道该放手但总是害怕的父母；第三，想培养孩子自驱力，而不是只培养服从力的人。教育工作者和做儿童产品的人，也很适合读。",
            intent="checklist",
        ),
        scene(
            12,
            "娇姐的推荐理由",
            "少一点控制\n孩子才更可能长出自己",
            "Summary",
            "C",
            ["不是放任", "不是失控", "是把主权还给孩子", "把边界留给父母"],
            "好养育不是替孩子过一生，而是让孩子有能力过自己的一生。",
            "结尾总结页：书名、核心观点、关注 CTA。",
            "总结一下，《主权儿童》最打动我的地方，是它没有继续教父母怎样更精细地控制孩子，而是提醒我们：好养育不是替孩子过一生，而是让孩子有能力过自己的一生。如果你也对 AI、教育和未来成长感兴趣，关注公众号娇姐话AI圈。",
            intent="summary",
        ),
    ]


def ensure_dirs() -> None:
    for rel in [
        "input",
        "working",
        "html_frames",
        "images/html_frames",
        "audio",
        "subtitles",
        "video/temp",
        "delivery",
        "brand",
        "docs",
    ]:
        (PROJECT / rel).mkdir(parents=True, exist_ok=True)
    avatar = find_avatar_asset(PROJECT)
    if avatar and avatar.exists():
        shutil.copy2(avatar, PROJECT / "brand" / "jiejie_avatar.jpg")


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def build_frame_manifest() -> dict:
    return {
        "version": "v1",
        "project_title": "《主权儿童》推荐：别把控制误认为负责",
        "visual_seed": {
            "visual_world": "Avocado Cream Field Manual",
            "tone": "温和、专业、亲子教育、书籍推荐、反控制但不煽动",
            "palette": "avocado green + cream yellow + warm paper + gentle ink",
            "typography_style": "large readable Chinese display + soft editorial sans",
            "motion_language": "static editorial pages, subtle checklist emphasis",
            "motion_profile": "subtle",
            "motion_budget": "none for final static render",
            "symbols": ["book note", "parent-child boundary", "choice map", "soft gate", "growth path"],
            "template_mix": [
                "Hero",
                "Split",
                "Quote Poster",
                "Scorecard",
                "Loop",
                "Anatomy",
                "Timeline Film",
                "Map",
                "Gate",
                "Myth Fact",
                "Checklist",
                "Summary",
            ],
            "avoid": ["generic AI gradient", "dark tech UI", "cheap cartoon parenting", "dense unreadable text"],
            "motion_avoid": ["flashing", "looping page jumps", "moving whole page"],
        },
        "resolution": "1080x1920",
        "safe_areas": {"top_px": 220, "bottom_px": 390, "core_left_px": 72, "core_right_px": 72},
        "frames": frames(),
    }


def build_preproduction(frame_manifest: dict) -> dict:
    storyboard = []
    visual_facts = [
        {"type": "product_name", "value": "《主权儿童》", "required_scene_ids": [1, 3, 11, 12], "render_strategy": "post_overlay"},
        {"type": "keyword", "value": "身体主权", "required_scene_ids": [6], "render_strategy": "post_overlay"},
        {"type": "keyword", "value": "时间主权", "required_scene_ids": [7], "render_strategy": "post_overlay"},
        {"type": "keyword", "value": "学习主权", "required_scene_ids": [8], "render_strategy": "post_overlay"},
        {"type": "keyword", "value": "边界", "required_scene_ids": [9, 12], "render_strategy": "post_overlay"},
    ]
    for frame in frame_manifest["frames"][:8]:
        storyboard.append(
            {
                "scene_id": frame["scene_id"],
                "frame_role": frame["scene_intent"],
                "voiceover": frame["voiceover"],
                "visual_task": frame["visual_task"],
                "layout": f'{frame["template_family"]} / {frame["template_variant"]}',
                "screen_text": frame["screen_text"],
                "must_show_text": frame["must_show_text"],
                "must_show_entities": [
                    {"type": "keyword", "value": text, "render_strategy": "post_overlay"}
                    for text in frame["must_show_text"][:2]
                ],
                "screenshot_reason": "一屏一个育儿观点，适合父母截图复盘。",
                "image_prompt_brief": frame["visual_task"],
            }
        )
    return {
        "project_title": frame_manifest["project_title"],
        "source": {"kind": "topic", "text": BOOK_NOTE},
        "topic_card": {
            "topic": "《主权儿童》书籍推荐",
            "target_audience": "父母、教育从业者、关注儿童自主性和未来教育的人",
            "viral_angle": "这本书不是教你放任孩子，而是提醒父母别把控制误认为负责。",
            "core_conflict": "父母越想负责，越容易把孩子的人生变成一套 KPI。",
            "one_sentence_opinion": "好养育不是替孩子过一生，而是让孩子有能力过自己的一生。",
            "why_watch": "观众能快速理解这本书的核心观点，并知道自己适不适合读。",
            "why_share": "视频把身体主权、时间主权、学习主权和边界讲清楚，适合父母收藏转发。",
            "risk_points": ["避免把主权儿童讲成放任孩子", "避免制造父母内疚", "必须强调尊重选择和清楚边界同时存在"],
            "title_candidates": [
                "《主权儿童》：别把控制误认为负责",
                "这本育儿书，不是教你更会管孩子",
                "孩子不是父母项目：推荐《主权儿童》",
            ],
            "opening_candidates": [
                "这本书不是教你放任孩子，而是挑战父母的控制感。",
                "很多父母很爱孩子，但也很容易替孩子活。",
                "如果孩子也拥有自己的主权，父母该怎么重新理解养育？",
            ],
        },
        "voiceover_script": {
            "target_duration_sec": 70,
            "sections": [
                {"time_range": "0-8s", "role": "hook", "text": frame_manifest["frames"][0]["voiceover"]},
                {"time_range": "8-20s", "role": "conflict", "text": frame_manifest["frames"][1]["voiceover"]},
                {"time_range": "20-36s", "role": "concept", "text": frame_manifest["frames"][2]["voiceover"]},
                {"time_range": "36-56s", "role": "mechanism", "text": frame_manifest["frames"][4]["voiceover"]},
                {"time_range": "56-70s", "role": "closing", "text": frame_manifest["frames"][-1]["voiceover"]},
            ],
            "full_text": "\n".join(frame["voiceover"] for frame in frame_manifest["frames"]),
        },
        "storyboard": storyboard,
        "visual_facts": visual_facts,
        "review_scores": {
            "freshness": 8,
            "controversy": 8,
            "audience_pain": 9,
            "visualization": 8,
            "share_value": 8,
            "account_fit": 8,
            "topic_heat": 7,
            "hook_strength": 8,
            "conflict_strength": 8,
            "visual_information_completeness": 9,
            "decision": "pass",
            "notes": ["书籍推荐采用深度拆解版，视频长度由配音实际时长决定。"],
        },
    }


def build_video_manifest(frame_manifest: dict) -> dict:
    scenes = []
    for frame in frame_manifest["frames"]:
        sid = int(frame["scene_id"])
        image = PROJECT / "images" / "html_frames" / f"scene{sid:02d}.png"
        motion = PROJECT / "video" / "motion_scenes" / f"scene{sid:02d}_motion.mp4"
        scenes.append(
            {
                "scene_id": sid,
                "title": frame["scene_title"],
                "voiceover": frame["voiceover"],
                "visual_goal": frame["visual_task"],
                "frame_role": frame["scene_intent"],
                "core_idea": frame["screen_text"],
                "composition": f'{frame["template_family"]} / {frame["template_variant"]}',
                "labels": frame["must_show_text"][:6],
                "subtitle_text": frame["voiceover"],
                "estimated_duration_sec": None,
                "must_keep_info": frame["must_show_text"][:4],
                "must_show_text": frame["must_show_text"],
                "screenshot_reason": "书籍推荐关键观点页，适合截图收藏。",
                "visual_task": frame["visual_task"],
                "layout": frame["template_family"],
                "image": os.path.relpath(image, PROJECT / "working").replace("\\", "/"),
                "motion_video": os.path.relpath(motion, PROJECT / "working").replace("\\", "/") if motion.exists() else None,
                "audio": None,
                "overlay_texts": [],
            }
        )
    return {
        "project_title": frame_manifest["project_title"],
        "article_type": "other",
        "signature": "娇姐姐玩AI",
        "public_account": "娇姐话AI圈",
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": scenes[0]["voiceover"],
        "ending_cta": scenes[-1]["voiceover"],
        "cover": {
            "cover_title": "《主权儿童》",
            "cover_subtitle": "别把控制误认为负责",
            "final_cover_image": "../cover/cover.png",
        },
        "scenes": scenes,
    }


def run(cmd: list[str], env: dict | None = None) -> None:
    subprocess.run(cmd, check=True, cwd=BASE, env=env)


def main() -> None:
    ensure_dirs()
    (PROJECT / "docs" / "book_recommendation_notes.md").write_text(BOOK_NOTE, encoding="utf-8")
    frame_manifest = build_frame_manifest()
    write_json(PROJECT / "working" / "frame_render_manifest.json", frame_manifest)
    write_json(PROJECT / "working" / "preproduction_manifest.json", build_preproduction(frame_manifest))

    run([sys.executable, str(BASE / "scripts" / "render_html_frames.py"), str(PROJECT)])
    run([sys.executable, str(BASE / "scripts" / "render_motion_scenes.py"), str(PROJECT)])

    video_manifest = build_video_manifest(frame_manifest)
    write_json(PROJECT / "working" / "scene_manifest.json", video_manifest)

    env = dict(os.environ)
    env.setdefault("AGENT_TTS_RATE", "+50%")
    env.setdefault("AGENT_TTS_PROVIDER", "auto")
    run([sys.executable, str(BASE / "scripts" / "generate_tts.py"), str(PROJECT / "working" / "scene_manifest.json"), str(PROJECT / "audio"), str(PROJECT / "working" / "scene_manifest.json")], env=env)
    run([sys.executable, str(BASE / "scripts" / "build_srt.py"), str(PROJECT / "working" / "scene_manifest.json"), str(PROJECT / "subtitles" / "final.srt")])

    render_env = dict(env)
    render_env.setdefault(
        "AGENT_SUBTITLE_FORCE_STYLE",
        "FontName=Microsoft YaHei,Bold=0,FontSize=8,PrimaryColour=&H00FFFFFF,BackColour=&H553F5F37,OutlineColour=&H553F5F37,BorderStyle=3,Outline=5,Shadow=0,Alignment=2,MarginV=56",
    )
    run(
        [
            sys.executable,
            str(BASE / "scripts" / "render_video.py"),
            str(PROJECT / "working" / "scene_manifest.json"),
            str(PROJECT / "subtitles" / "final.srt"),
            str(PROJECT / "video" / "final_video.mp4"),
            str(PROJECT / "video" / "temp"),
        ],
        env=render_env,
    )

    delivery = PROJECT / "delivery"
    shutil.copy2(PROJECT / "video" / "final_video.mp4", delivery / "sovereign_child_recommendation.mp4")
    shutil.copy2(PROJECT / "subtitles" / "final.srt", delivery / "subtitles.srt")
    shutil.copy2(PROJECT / "working" / "scene_manifest.json", delivery / "scene_manifest.json")
    shutil.copy2(PROJECT / "working" / "preproduction_manifest.json", delivery / "preproduction_manifest.json")
    cover = PROJECT / "cover" / "codex_advanced_tutorial_cover.png"
    if cover.exists():
        shutil.copy2(cover, delivery / "cover.png")

    print(PROJECT)
    print(delivery / "sovereign_child_recommendation.mp4")


if __name__ == "__main__":
    main()
