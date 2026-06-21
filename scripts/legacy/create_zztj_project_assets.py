#!/usr/bin/env python3
import json
import shutil
from pathlib import Path

from brand_assets import find_avatar_asset

PROJECT = Path("projects/zizhitongjian_ai_visualized")


def ensure_dirs() -> None:
    for rel in [
        "working",
        "images/html_frames",
        "html_frames",
        "audio",
        "audio_fast",
        "subtitles",
        "video",
        "delivery",
        "brand",
        "raw/screenshots",
        "input",
    ]:
        (PROJECT / rel).mkdir(parents=True, exist_ok=True)
    avatar = find_avatar_asset(PROJECT)
    if avatar and avatar.exists():
        shutil.copy2(avatar, PROJECT / "brand/jiejie_avatar.jpg")


def scene(
    scene_id: int,
    title: str,
    screen_text: str,
    family: str,
    variant: str,
    intent: str,
    info_type: str,
    must_show: list[str],
    callout: str,
    visual_task: str,
    voiceover: str,
    *,
    render_strategy: str = "html_concept",
    screenshot_asset: str | None = None,
    highlight_focus: str | None = None,
) -> dict:
    return {
        "scene_id": scene_id,
        "scene_title": title,
        "screen_text": screen_text,
        "template_family": family,
        "template_variant": variant,
        "scene_intent": intent,
        "information_type": info_type,
        "render_strategy": render_strategy,
        "screenshot_asset": screenshot_asset,
        "highlight_focus": highlight_focus,
        "screenshot_worthy": True,
        "must_show_text": must_show,
        "callout": callout,
        "visual_task": visual_task,
        "voiceover": voiceover,
    }


def build_scenes() -> list[dict]:
    return [
        scene(
            1,
            "294卷，读不完？",
            "294卷《资治通鉴》\n被 AI 拆成一张网",
            "Hero",
            "B",
            "hook",
            "core_opinion",
            ["294卷", "1362年", "720个点", "1812条线"],
            "不是你读不进去，是这本书的信息密度本来就不适合硬啃。",
            "封面级开场：厚书、数据点、关系线和 AI 可视化系统合在一屏。",
            "今天娇姐给你看一个很有意思的开源项目：有人把 294 卷《资治通鉴》，用 AI 拆成了 720 个点和 1812 条线，做成一个可视化网站。你可能不是不想读《资治通鉴》，而是这本书的信息密度，真的不适合从第一页硬啃到最后一页。",
        ),
        scene(
            2,
            "真正门槛不是文言文",
            "真正门槛\n不是故事不好看",
            "Split",
            "C",
            "contrast",
            "comparison",
            ["读到第20卷", "忘了第3卷的人", "人物太多", "关系太乱"],
            "故事很精彩，真正拦住人的，是人物、地名、事件之间的记忆负担。",
            "左右对比：书架上的十六册 vs 脑子里断掉的人物关系。",
            "很多人家里都有一套《资治通鉴》，十六册一摞，很有排面，但翻几次就放回去了。不是内容不精彩，恰恰相反，它比很多宫斗剧还刺激。真正的门槛是：读到第 20 卷的时候，你已经不记得第 3 卷那个人是谁了。",
        ),
        scene(
            3,
            "这个项目做了什么",
            "把史书变成\n可探索数据库",
            "Inspection",
            "A",
            "interface_explain",
            "real_ui",
            ["zizhitongjian", "时间轴", "关系网络", "地图"],
            "真实在线演示：时间轴、关系网络、势力分布、地点、地图。",
            "用真实网站截图展示项目现场，强调这不是概念图，而是已经能打开使用的网站。",
            "GitHub 上有个开源项目，名字就叫 zizhitongjian。它做的事很直接：把《资治通鉴》的文白对照数据和 AI 提取结果，做成一个可以交互探索的历史系统。打开在线演示，第一眼看到的不是一页古文，而是时间轴、关系网络、势力分布、地点和地图。",
            render_strategy="screenshot_composite",
            screenshot_asset="zztj_home.png",
            highlight_focus="whole_menu",
        ),
        scene(
            4,
            "四个数字先立住",
            "720 人物\n1812 关系",
            "Scorecard",
            "B",
            "scorecard",
            "metrics",
            ["人物 720", "事件 1003", "地点 703", "关系 1812", "已提取部分卷次"],
            "全书还没完全拆完，密度已经高到需要数据库来承接。",
            "数据仪表盘，突出四个核心指标和“仍在增长”。",
            "文章里最抓人的，是这组数字：人物 720，事件 1003，地点 703，关系 1812。而且这还只是已经提取的部分卷次。换句话说，不是你记性不行，是这本书的信息结构，本来就不是线性阅读能轻松承接的。",
        ),
        scene(
            5,
            "时间维度",
            "时间轴\n看见历史密度",
            "Timeline Film",
            "C",
            "timeline",
            "timeline",
            ["公元前403年", "三家分晋获封", "9个事件", "事件密度"],
            "空白年份像平静水面，密集红点就是改朝换代的浪。",
            "用电影胶片式时间轴表达事件密度，突出前403年与三家分晋。",
            "第一层是时间维度。1003 个事件被放到可拖动的时间轴上。比如公元前 403 年，三家分晋获封，是司马光起笔的地方。你不只是读到一句话，而是能看到那一年事件为什么密集，历史的形状开始出现了。",
        ),
        scene(
            6,
            "空间维度",
            "古地名\n第一次有了形状",
            "Map",
            "B",
            "process",
            "geo_map",
            ["地点 703", "高德地理编码", "晋阳", "山西太原"],
            "“晋阳”不再只是两个字，而是地图上的一个位置。",
            "抽象地图节点，古地名到现代地图坐标的转换。",
            "第二层是空间维度。项目把地点做了地理编码，映射到现代地图上。比如点开晋阳，你会看到它对应今天山西太原一带。以前“晋阳”只是古文里的两个字，现在它在地图上有了形状。",
        ),
        scene(
            7,
            "人物维度",
            "人物关系\n从名字变成结构",
            "Evidence Wall",
            "B",
            "evidence",
            "relationship_graph",
            ["赵籍", "智伯", "韩康子", "魏桓子", "关系网络"],
            "三家分晋不再是几个名字，而是一张能沿着线走下去的网。",
            "证据墙/关系图，展示人物节点和连接线。",
            "第三层是人物维度。720 个人物和 1812 条关系，被做成了关系网络。你点击赵籍，再看到智伯、韩康子、魏桓子，三家分晋就不再是几个孤立的名字，而是一张能顺着线走下去的结构。",
        ),
        scene(
            8,
            "难点：同一个人很多名字",
            "赵籍 = 赵侯 = 赵烈侯？",
            "Formula Board",
            "C",
            "formula",
            "algorithm",
            ["Union-Find", "实体合并", "赵籍", "赵侯", "赵烈侯"],
            "算法要先判断“多个称呼是不是同一个人”。",
            "公式板，把多个称呼合并为一个人物节点。",
            "但真正难的地方不是做个漂亮页面，而是算法。比如“赵籍”、“赵侯”、“赵烈侯”，可能是同一个人。普通文本处理会把它们拆成三个人，关系网立刻就乱了。项目用 Union-Find 做实体合并，把多个称呼归到同一个节点上。",
        ),
        scene(
            9,
            "难点：人地分离",
            "“赵”到底是人\n还是国？",
            "Gate",
            "B",
            "risk",
            "risk_control",
            ["人地分离", "赵籍", "赵国", "避免污染"],
            "不先清洗实体，人物图谱和地点地图会互相污染。",
            "风险闸门：人名、国名、地名进入不同通道。",
            "还有一个问题叫人地分离。“赵”可能是赵籍这个人，也可能是赵国这个势力。如果不处理，人物和地点会互相污染。你看到的 703 个地点、720 个人物，背后其实有一层很细的实体清洗。",
        ),
        scene(
            10,
            "价值不是翻译",
            "不是替你读\n是让你自己探索",
            "Myth Fact",
            "A",
            "myth_fact",
            "value",
            ["普通科普：别人咀嚼", "这个项目：自己探索", "原始内容", "历史数据库"],
            "它不是把结论塞给你，而是把探索路径交给你。",
            "误区 vs 真相：翻译白话和数据库探索的差异。",
            "这个项目最有价值的地方，不是把古文翻成白话。很多历史科普是在帮你咀嚼内容，而这个项目更像给你一套工具：时间索引、地图坐标、人物图谱、文白对照，让你自己从原始内容里探索。",
        ),
        scene(
            11,
            "新的读法",
            "从一个人物开始\n走进一整个时代",
            "Track",
            "C",
            "process",
            "workflow",
            ["选一个人物", "看关系网", "找事件", "看地图", "回到原文"],
            "读书路径从“从头翻”变成“沿着问题探索”。",
            "五步探索路径，人物 -> 关系 -> 事件 -> 地图 -> 原文。",
            "所以读法会变：你可以先选一个感兴趣的人物，看他的关系网，沿着关系找到他所在的时代，再去地图上看战争发生在哪里，最后回到原文。这就不是翻一本书，而是在一个历史数据库里探索。",
        ),
        scene(
            12,
            "项目入口",
            "开源项目\n直接体验",
            "Checklist",
            "A",
            "summary",
            "cta",
            [
                "GitHub: github.com/JY0284/zizhitongjian",
                "在线体验: zztj.wawuyu.cn",
                "下一步: 对话交互式资治通鉴",
                "更多 AI 干货: 公众号娇姐话AI圈",
            ],
            "点开关系网，随便选一个你认识的历史人物，沿着线走下去。",
            "结尾行动卡，必须清晰展示 GitHub 和在线体验 URL。",
            "这个项目还在继续增长。项目 TODO 里还写着“对话交互式资治通鉴”，以后也许能直接问这本书问题，让 AI 从全书知识库里给你找线索。代码在 GitHub，在线体验也可以直接打开。更多 AI 干货，关注公众号娇姐话AI圈。",
        ),
    ]


def main() -> None:
    ensure_dirs()
    article = (
        "294 卷《资治通鉴》，被 AI 分成 720 个点和 1812 条线，拆解成可视化网站，让你快速读懂。\n"
        "项目 GitHub: https://github.com/JY0284/zizhitongjian\n"
        "在线体验: https://zztj.wawuyu.cn\n"
    )
    (PROJECT / "input/source_article.md").write_text(article, encoding="utf-8")

    scenes = build_scenes()
    visual_seed = {
        "visual_world": "Avocado Cream Field Manual",
        "tone": "历史档案、数据图谱、开源项目拆解，克制但有技术感",
        "palette": "avocado green + warm cream + archive accent",
        "typography_style": "bold Chinese display + readable UI sans",
        "motion_language": "timeline scan, relationship pulse, map coordinate reveal",
        "symbols": ["archive file", "timeline dot", "relation line", "map coordinate", "algorithm gate"],
        "template_mix": [
            "Hero",
            "Split",
            "Inspection",
            "Scorecard",
            "Timeline Film",
            "Map",
            "Evidence Wall",
            "Formula Board",
            "Gate",
            "Myth Fact",
            "Track",
            "Checklist",
        ],
        "avoid": ["generic AI gradient", "cheap history parchment", "random ancient illustration", "unreadable dense text"],
    }
    frame_manifest = {
        "version": "v1",
        "project_title": "294卷《资治通鉴》，被 AI 拆成可视化网站",
        "visual_seed": visual_seed,
        "resolution": "1080x1920",
        "safe_areas": {"top_px": 150, "bottom_px": 270, "core_left_px": 72, "core_right_px": 72},
        "frames": scenes,
    }
    (PROJECT / "working/frame_render_manifest.json").write_text(json.dumps(frame_manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (PROJECT / "working/visual_storyboard.json").write_text(
        json.dumps(
            {
                "version": "v1",
                "project_title": frame_manifest["project_title"],
                "visual_seed": visual_seed,
                "scenes": scenes,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (PROJECT / "working/visual_strategy.json").write_text(
        json.dumps(
            {
                "version": "v1",
                "project_title": frame_manifest["project_title"],
                "content_understanding": {
                    "video_type": "open_source_project_explainer",
                    "target_audience": "喜欢 AI、历史、开源项目和知识可视化的人",
                    "scene_count": len(scenes),
                    "key_entities": ["资治通鉴", "zizhitongjian", "GitHub", "Union-Find", "高德地图", "关系网络"],
                },
                "visual_seed": visual_seed,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(PROJECT.resolve())
    print(f"frames={len(scenes)}")


if __name__ == "__main__":
    main()
