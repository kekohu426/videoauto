#!/usr/bin/env python3
import json
from pathlib import Path


PROJECT = Path(__file__).resolve().parent.parent / "projects" / "ai_video_agent_workflow_article"


ARTICLE = """# 我用 Codex 搭了一套 AI 视频 Agent 工作流

最近我发了几条 AI 视频，很多人问我："这个视频是怎么做的？"

一开始我也以为，大家问的是用什么剪辑软件、用什么 AI 生图、用什么配音工具。但真正做下来我发现，这类视频的核心并不是剪辑，也不是单纯找 AI 生成几张图。

它本质上是一套内容生产工作流。也就是说，你不是在"做一个视频"，而是在搭一个可以持续生产视频的系统。我这段时间就在用 Codex 搭这样一套 AI 视频 Agent。它的目标不是替我点几个按钮，而是把一篇文章、一个选题、一个开源项目，自动拆成选题角度、口播脚本、分镜、画面设计、HTML 页面、配音、字幕、动效、成片检查。

今天这篇就讲讲这个系统背后的思路。不讲太多代码细节，但会把核心逻辑讲清楚。想自己搭类似工作流的人，可以按这个方向去做。
"""


SCENES = [
    {
        "scene_id": 1,
        "chapter": "开场钩子",
        "title": "这不是剪辑问题",
        "voiceover": "最近我发了几条 AI 视频，很多人问我：这个视频到底是怎么做的？后来我发现，答案不是某个剪辑软件，也不是某个生图工具，而是一套可以持续生产视频的工作流。",
        "screen_text": "AI 视频不是“做一条”\n而是搭一套工作流",
        "visual_task": "用强开场讲清核心反差：大家以为是工具问题，实际是系统问题。",
        "must_show_text": ["AI 视频", "不是剪辑软件", "内容生产工作流"],
        "template_family": "Hero",
        "template_variant": "C",
        "mobile_readability_notes": "标题两行以内，正文不超过三块，底部字幕区留空。",
    },
    {
        "scene_id": 2,
        "chapter": "系统全貌",
        "title": "Agent 负责拆流程",
        "voiceover": "我现在用 Codex 搭的这个 AI 视频 Agent，不是替我点几个按钮，而是把一篇文章、一个选题、一个开源项目，自动拆成选题、口播、分镜、画面、配音、字幕、动效和质检。",
        "screen_text": "文章 / 选题 / 项目\n↓\n口播 · 分镜 · 画面 · 配音 · 字幕 · 动效 · 质检",
        "visual_task": "呈现从输入到成片检查的总流程闭环。",
        "must_show_text": ["Codex", "AI 视频 Agent", "口播", "分镜", "HTML 页面", "动效", "质检"],
        "template_family": "Track",
        "template_variant": "C",
        "mobile_readability_notes": "流程节点最多 7 个，使用大字竖向轨道，不放小注释。",
    },
    {
        "scene_id": 3,
        "chapter": "第一步",
        "title": "先拆内容，不急着做图",
        "voiceover": "第一步，不要一上来就问用什么工具生成画面。画面不是第一步，内容结构才是第一步。内容没拆清楚，后面画面再漂亮，也只是包装。",
        "screen_text": "先拆内容\n再做画面",
        "visual_task": "做一个错误路径与正确路径对比：先做图会散，先做预生产稿才稳。",
        "must_show_text": ["不要先做图", "预生产稿", "内容结构"],
        "template_family": "Before After Bench",
        "template_variant": "B",
        "mobile_readability_notes": "左右对比栏要大，避免每栏超过 3 行字。",
    },
    {
        "scene_id": 4,
        "chapter": "预生产稿",
        "title": "生图前必须回答的问题",
        "voiceover": "我的 Agent 会先生成一个预生产稿。它要回答：讲给谁看，观众为什么停下来，核心冲突是什么，看完要记住哪句话，哪些产品名、数字、URL、方法论必须出现。",
        "screen_text": "预生产稿要回答 6 件事",
        "visual_task": "做成清单式页面，逐项列出预生产稿的审核项。",
        "must_show_text": ["讲给谁看", "为什么停下来", "核心冲突", "记住哪句话", "必须出现的信息", "每段对应画面"],
        "template_family": "Checklist",
        "template_variant": "C",
        "mobile_readability_notes": "每个 checklist 项不超过 8 字，分两列或一列大间距。",
    },
    {
        "scene_id": 5,
        "chapter": "观看理由",
        "title": "一屏一个任务",
        "voiceover": "视频不是把文章换成语音，而是重新拆成一屏一屏的观看理由。大数字负责冲击，对比页负责讲变化，步骤页负责让人照着做，截图页负责建立信任。",
        "screen_text": "一屏只承担一个任务",
        "visual_task": "把大数字、对比、步骤、截图、总结五类页面做成节奏卡片。",
        "must_show_text": ["大数字", "Before / After", "步骤", "截图讲解", "总结"],
        "template_family": "Canvas Grid",
        "template_variant": "A",
        "mobile_readability_notes": "五个卡片保持同尺寸，卡片内只放关键词。",
    },
    {
        "scene_id": 6,
        "chapter": "口播到分镜",
        "title": "口播说什么，画面承载什么",
        "voiceover": "第二步，把口播拆成分镜。每个分镜都要写清楚：这一屏讲什么，画面完成什么任务，必须出现哪些关键词，适合什么画面类型，是否有截图价值，字幕会不会挡住核心内容。",
        "screen_text": "口播 → 分镜 → 画面任务",
        "visual_task": "用三段轨道展示口播如何变成分镜字段，再进入画面任务。",
        "must_show_text": ["口播", "分镜", "画面任务", "关键词", "截图价值", "字幕安全"],
        "template_family": "Track",
        "template_variant": "B",
        "mobile_readability_notes": "轨道文字必须大于正文小字，避免底部放关键字段。",
    },
    {
        "scene_id": 7,
        "chapter": "信息一致性",
        "title": "口播和画面不能两张皮",
        "voiceover": "AI 做视频最容易出的问题，就是口播说一套，画面演另一套。比如口播提到 GitHub 地址，画面却没有 URL；口播说 720 个人物、1812 条关系，画面却只是一张抽象背景。",
        "screen_text": "口播重要信息\n画面必须承载",
        "visual_task": "做一个错例与正例对比，突出 URL、数字、产品名必须在画面里准确出现。",
        "must_show_text": ["GitHub URL", "720 个人物", "1812 条关系", "画面必须承载"],
        "template_family": "Myth Fact",
        "template_variant": "B",
        "mobile_readability_notes": "示例数字放大，错例只用短词，不放长段。",
    },
    {
        "scene_id": 8,
        "chapter": "HTML 决策",
        "title": "为什么不用纯 AI 生图",
        "voiceover": "第三步，是我最重要的技术选择：画面用 HTML / CSS 生成，而不是完全依赖 AI 生图。因为 AI 生图很容易文字错、URL 错、中文排版不稳，手机端也不一定看得清。",
        "screen_text": "AI 生图的问题\n文字错 · URL 错 · 排版不稳 · 手机看不清",
        "visual_task": "做风险闸门页面，列出纯 AI 生图的四个风险。",
        "must_show_text": ["文字错", "URL 错", "排版不稳", "手机看不清"],
        "template_family": "Gate",
        "template_variant": "B",
        "mobile_readability_notes": "四个风险必须使用大号标签，红色只用于风险符号。",
    },
    {
        "scene_id": 9,
        "chapter": "HTML 价值",
        "title": "HTML 是可编程 PPT",
        "voiceover": "你可以把 HTML 理解成可编程的 PPT 页面。它不是普通网页，而是一张可以精准控制的竖屏视频帧。文字、字号、颜色、间距和字幕安全区，都可以稳定控制。",
        "screen_text": "HTML/CSS = 可编程 PPT",
        "visual_task": "做公式板：HTML/CSS 带来准确文字、统一字号、稳定布局、手机适配。",
        "must_show_text": ["可编程 PPT", "准确文字", "统一字号", "稳定布局", "手机适配"],
        "template_family": "Formula Board",
        "template_variant": "C",
        "mobile_readability_notes": "等式核心字号最大，四个收益用短标签。",
    },
    {
        "scene_id": 10,
        "chapter": "视觉 DNA",
        "title": "先定视觉 DNA",
        "voiceover": "第四步，画面设计不能每条都让 AI 临时发挥，否则账号会越来越乱。所以我会先生成视觉 DNA：视觉世界、色彩系统、字体风格、版面语言、模板组合、动效风格和禁止事项。",
        "screen_text": "视觉 DNA\n统一账号识别，不统一每一页",
        "visual_task": "用视觉 DNA 框架图呈现色彩、字体、模板、动效、禁忌五个模块。",
        "must_show_text": ["视觉 DNA", "色彩系统", "字体风格", "模板组合", "动效风格", "禁止事项"],
        "template_family": "Stack",
        "template_variant": "C",
        "mobile_readability_notes": "模块最多 5 个，保留明显留白。",
    },
    {
        "scene_id": 11,
        "chapter": "账号风格",
        "title": "牛油果绿 + 奶黄",
        "voiceover": "比如我现在更喜欢牛油果绿加奶黄这一套。它不像传统 AI 视频那种紫蓝渐变，也不是满屏科技光效，而是更像一本高级内容手册，温和、清楚，也适合长期做知识内容。",
        "screen_text": "牛油果绿 + 奶黄\n高级内容手册感",
        "visual_task": "做品牌视觉样张，强调暖色手册、清晰大字、账号识别。",
        "must_show_text": ["牛油果绿", "奶黄", "内容手册", "长期知识内容"],
        "template_family": "Quote Poster",
        "template_variant": "C",
        "mobile_readability_notes": "这一页可作为截图收藏页，主标题必须清晰。",
    },
    {
        "scene_id": 12,
        "chapter": "子风格",
        "title": "同一 DNA 下也要变化",
        "voiceover": "但同样是这套色系，不同内容也不能长得一模一样。AI 教程可以像技术手册，开源项目推荐像产品实验室，读书内容像阅读批注，观点视频像杂志版面。",
        "screen_text": "统一色系 ≠ 同一模板",
        "visual_task": "做四象限页面，展示四类内容对应四种子风格。",
        "must_show_text": ["AI 教程", "开源项目", "读书内容", "观点视频"],
        "template_family": "Quadrant",
        "template_variant": "A",
        "mobile_readability_notes": "每个象限只放内容类型和一个短解释。",
    },
    {
        "scene_id": 13,
        "chapter": "模板库",
        "title": "模板族和变体",
        "voiceover": "第五步，模板库决定效率，模板变体决定不死板。大数字页、对比页、步骤页、截图页、方法论页、总结页，都可以做成模板族；但每个模板族至少要有清晰版、冲击版和截图收藏版。",
        "screen_text": "模板族 × 模板变体",
        "visual_task": "用矩阵展示模板族和 A/B/C 变体关系。",
        "must_show_text": ["大数字页", "对比页", "步骤页", "截图页", "A 清晰", "B 冲击", "C 收藏"],
        "template_family": "Data Evidence Stack",
        "template_variant": "C",
        "mobile_readability_notes": "矩阵不能太密，优先展示 4 类模板和 3 个变体。",
    },
    {
        "scene_id": 14,
        "chapter": "自动匹配",
        "title": "内容决定页面结构",
        "voiceover": "真正稳定的系统应该是：AI 负责判断内容，模板负责承载内容。讲为什么错，用对比或风险模板；讲怎么做，用步骤清单；讲核心机制，用流程闭环；讲数据证据，用大数字页面。",
        "screen_text": "内容语义 → 模板匹配",
        "visual_task": "做决策树页面，让观众理解不同内容类型如何匹配模板。",
        "must_show_text": ["为什么错", "怎么做", "核心机制", "数据证据", "模板匹配"],
        "template_family": "Decision Tree",
        "template_variant": "C",
        "mobile_readability_notes": "树形分支不超过 4 条，避免小字。",
    },
    {
        "scene_id": 15,
        "chapter": "动效原则",
        "title": "动效按口播节奏出现",
        "voiceover": "第七步，动效不是乱闪，而是按口播节奏出现。像动态 PPT 一样，先出主标题，再出第一个重点，再出第二个重点，最后结论高亮，并且留出稳定画面让观众看清楚。",
        "screen_text": "动效不是循环闪\n而是一次性分段出现",
        "visual_task": "做时间轴动效逻辑图，展示 0 秒、0.5 秒、1.2 秒、2 秒和最终 hold 帧。",
        "must_show_text": ["0 秒标题", "0.5 秒重点 1", "1.2 秒重点 2", "2 秒结论", "最终 hold"],
        "template_family": "Timeline Film",
        "template_variant": "B",
        "mobile_readability_notes": "时间点数字要大，不做循环动画。",
    },
    {
        "scene_id": 16,
        "chapter": "手机端质检",
        "title": "真正高清是手机能读",
        "voiceover": "第八步，手机端检查比电脑端更重要。很多视频看起来糊，不一定是分辨率问题，而是小字太多、对比太弱、信息太挤。真正的高清，是设计上就适合手机阅读。",
        "screen_text": "真正的高清\n是手机端能读清楚",
        "visual_task": "做手机端质检清单：大字、高对比、字幕安全区、少小字、前 3 秒可懂。",
        "must_show_text": ["大字", "高对比", "字幕安全区", "少小字", "前 3 秒可懂"],
        "template_family": "Scorecard",
        "template_variant": "C",
        "mobile_readability_notes": "这是质量规则页，所有文字按发布端尺寸设计。",
    },
    {
        "scene_id": 17,
        "chapter": "搭建路线",
        "title": "从低配版开始搭",
        "voiceover": "如果你也想搭一个低配版，可以先用 AI 拆口播和分镜，给每个分镜标注画面类型，做一套自己的视觉风格，再准备 5 到 8 个常用模板，然后配音、字幕、合成、手机检查、持续迭代。",
        "screen_text": "低配版路线\n拆分镜 → 标类型 → 做模板 → 合成 → 手机检查 → 迭代",
        "visual_task": "做闭环路线图，强调从手工到半自动再到自动化。",
        "must_show_text": ["拆分镜", "标类型", "做模板", "合成", "手机检查", "迭代"],
        "template_family": "Loop",
        "template_variant": "C",
        "mobile_readability_notes": "闭环节点不超过 6 个，中心留出结论。",
    },
    {
        "scene_id": 18,
        "chapter": "收尾观点",
        "title": "竞争点是工作流",
        "voiceover": "最后说一句：AI 视频的竞争点，不是会不会生成，而是你能不能把内容组织清楚，把画面设计稳定，把流程持续迭代。不要只研究提示词，更重要的是，开始搭自己的流程。",
        "screen_text": "AI 视频的竞争点\n不是生成，而是工作流",
        "visual_task": "做总结金句页，把 AI、HTML/CSS、模板库、视觉 DNA、动效、手机端检查六个角色收束到工作流。",
        "must_show_text": ["AI", "HTML/CSS", "模板库", "视觉 DNA", "动效", "手机端检查", "工作流"],
        "template_family": "Summary",
        "template_variant": "C",
        "mobile_readability_notes": "结尾适合截图，CTA 放在安全区上方，不和字幕重叠。",
    },
]


def build_preproduction() -> dict:
    return {
        "project_title": "我用 Codex 搭了一套 AI 视频 Agent 工作流",
        "source": {"kind": "article", "text": ARTICLE},
        "topic_card": {
            "topic": "用 Codex 搭建 AI 视频 Agent 工作流",
            "target_audience": "正在做 AI 内容、公众号、视频号、开源项目推荐和知识视频的创作者",
            "viral_angle": "把“做视频”升级成“搭系统”，分享一套可复用的 AI 视频生产方法论",
            "core_conflict": "很多人以为 AI 视频难在工具和提示词，实际难在内容拆解、视觉系统、审核和持续迭代",
            "one_sentence_opinion": "AI 视频的竞争点不是会不会生成，而是能不能把内容变成可复用的工作流。",
            "why_watch": "看完能理解一条 AI 视频从文章到成片的完整生产链路。",
            "why_share": "适合转给想做 AI 内容但卡在流程、画面和质量控制的人。",
            "risk_points": ["过多工程细节会劝退普通创作者", "画面如果像模板套壳会削弱高级感", "字幕和信息区必须为视频号手机端让位"],
            "title_candidates": ["我用 Codex 搭了一套 AI 视频 Agent 工作流", "AI 视频不是生成几张图，而是一套生产系统", "别再只研究提示词了，AI 视频真正难的是工作流"],
            "opening_candidates": ["最近很多人问我：这些 AI 视频到底怎么做的？", "如果你以为 AI 视频靠剪辑软件，那可能只看到了最后一步。", "我这段时间最大的体会是：AI 视频不是做一条，而是搭一套。"],
        },
        "voiceover_script": {
            "target_duration_sec": 70,
            "sections": [{"time_range": "long-form", "role": s["chapter"], "text": s["voiceover"]} for s in SCENES],
            "full_text": "\n".join(s["voiceover"] for s in SCENES),
        },
        "storyboard": [
            {
                "scene_id": s["scene_id"],
                "frame_role": s["template_family"],
                "chapter": s["chapter"],
                "section_title": s["title"],
                "voiceover": s["voiceover"],
                "visual_task": s["visual_task"],
                "layout": f"使用 {s['template_family']} / {s['template_variant']}，保持牛油果绿+奶黄色系，大字号、少小字、底部字幕安全区。",
                "screen_text": s["screen_text"],
                "must_show_text": s["must_show_text"],
                "must_show_entities": [{"type": "keyword", "value": x, "render_strategy": "post_overlay"} for x in s["must_show_text"]],
                "screenshot_reason": "这一屏能独立讲清一个方法论节点，适合作为视频号截图收藏。",
                "image_prompt_brief": s["visual_task"],
                "template_family_hint": s["template_family"],
                "template_variant_hint": s["template_variant"],
                "mobile_readability_notes": s["mobile_readability_notes"],
                "visual_type": "concept",
            }
            for s in SCENES
        ],
        "visual_facts": [
            {"type": "keyword", "value": "Codex", "required_scene_ids": [2], "render_strategy": "post_overlay"},
            {"type": "methodology", "value": "视觉 DNA", "required_scene_ids": [10, 12, 18], "render_strategy": "post_overlay"},
            {"type": "methodology", "value": "HTML/CSS", "required_scene_ids": [8, 9, 18], "render_strategy": "post_overlay"},
            {"type": "methodology", "value": "动态 PPT", "required_scene_ids": [15], "render_strategy": "post_overlay"},
        ],
        "review_scores": {
            "freshness": 8,
            "controversy": 7,
            "audience_pain": 9,
            "visualization": 9,
            "share_value": 9,
            "account_fit": 10,
            "topic_heat": 8,
            "hook_strength": 8,
            "conflict_strength": 8,
            "visual_information_completeness": 9,
            "decision": "pass",
            "notes": ["这是方法论长视频，时长不按 70 秒限制，后续按真实语速自动估算。", "飞书审核通过前不生成正式画面和视频。"],
        },
    }


def build_scene_manifest() -> dict:
    return {
        "project_title": "我用 Codex 搭了一套 AI 视频 Agent 工作流",
        "article_type": "tutorial",
        "signature": "娇姐姐玩AI",
        "public_account": "娇姐话AI圈",
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "opening_line": "今天娇姐和你聊聊，我是怎么用 Codex 搭 AI 视频 Agent 工作流的。",
        "ending_cta": "更多 AI 干货，关注公众号娇姐话AI圈。",
        "ip_reference_image": None,
        "cover": {
            "cover_title": "AI 视频不是生成几张图",
            "cover_subtitle": "而是一套可复用的工作流",
            "cover_prompt": None,
            "final_cover_image": None,
        },
        "scenes": [
            {
                "scene_id": s["scene_id"],
                "chapter": s["chapter"],
                "title": s["title"],
                "voiceover": s["voiceover"],
                "visual_goal": s["visual_task"],
                "frame_role": s["template_family"],
                "core_idea": s["screen_text"],
                "composition": f"{s['template_family']} {s['template_variant']} layout, avocado cream visual DNA, mobile-first large text, bottom subtitle safe area",
                "labels": s["must_show_text"][:5],
                "subtitle_text": s["voiceover"],
                "estimated_duration_sec": None,
                "must_keep_info": s["must_show_text"][:4],
                "must_show_text": s["must_show_text"],
                "must_show_entities": [{"type": "keyword", "value": x, "render_strategy": "post_overlay"} for x in s["must_show_text"]],
                "screenshot_reason": "这一屏能独立讲清一个方法论节点，适合作为视频号截图收藏。",
                "visual_task": s["visual_task"],
                "layout": f"使用 {s['template_family']} / {s['template_variant']}，保持牛油果绿+奶黄色系，大字号、少小字、底部字幕安全区。",
                "screen_text": s["screen_text"],
                "mobile_readability_notes": s["mobile_readability_notes"],
                "image_prompt": None,
                "image": None,
                "audio": None,
                "frame_type": s["template_family"],
            }
            for s in SCENES
        ],
    }


def main() -> None:
    (PROJECT / "input").mkdir(parents=True, exist_ok=True)
    (PROJECT / "working").mkdir(parents=True, exist_ok=True)
    (PROJECT / "input" / "source.md").write_text(ARTICLE, encoding="utf-8")
    (PROJECT / "working" / "preproduction_manifest.json").write_text(
        json.dumps(build_preproduction(), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (PROJECT / "working" / "scene_manifest.json").write_text(
        json.dumps(build_scene_manifest(), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(PROJECT / "working" / "preproduction_manifest.json")
    print(PROJECT / "working" / "scene_manifest.json")


if __name__ == "__main__":
    main()
