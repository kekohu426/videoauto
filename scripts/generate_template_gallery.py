#!/usr/bin/env python3
import argparse
import json
import os
from pathlib import Path

from video_pipeline.renderers.html.exporter import render_png, screenshot_scale
from video_pipeline.renderers.html.page_templates import body_for, shell


FAMILIES = [
    "Hero",
    "Track",
    "Split",
    "Loop",
    "Inspection",
    "Gate",
    "Stack",
    "Map",
    "Radar",
    "Case File",
    "Checklist",
    "Summary",
    "Quote Poster",
    "Formula Board",
    "Quadrant",
    "Decision Tree",
    "Funnel",
    "Timeline Film",
    "Leaderboard",
    "Conversation",
    "Evidence Wall",
    "Anatomy",
    "Scorecard",
    "Myth Fact",
    "Pyramid",
    "Canvas Grid",
    "Calendar",
    "Spotlight",
]


SAMPLE_CONTENT = {
    "Hero": {
        "screen_text": "一句话打穿认知",
        "callout": "适合开场、封面、核心观点。",
        "must_show_text": ["认知转折", "旧方法", "新工作流"],
    },
    "Track": {
        "screen_text": "五步跑通一个系统",
        "callout": "适合流程、路线、工作流。",
        "must_show_text": ["发现问题", "建立地图", "拆解任务", "执行验证", "沉淀复用", "反馈迭代"],
    },
    "Split": {
        "screen_text": "错误做法 vs 正确做法",
        "callout": "适合对比、误区纠正、Before / After。",
        "must_show_text": ["只问答案", "没有验证", "定义边界", "形成闭环"],
    },
    "Loop": {
        "screen_text": "增长不是直线",
        "callout": "适合机制、闭环、反馈系统。",
        "must_show_text": ["输入", "验证", "反馈"],
    },
    "Inspection": {
        "screen_text": "真实界面讲解",
        "callout": "适合截图、菜单、产品 UI、网页重点标注。",
        "must_show_text": ["真实截图", "高亮区域", "解释卡片"],
        "screenshot_asset": "plugins_panel.png",
        "highlight_focus": "plugin_list",
    },
    "Gate": {
        "screen_text": "关键风险闸门",
        "callout": "适合权限、风险、限制、审核节点。",
        "must_show_text": ["不能自动放行", "必须确认边界", "通过测试", "再进入下一步"],
    },
    "Stack": {
        "screen_text": "四层能力模型",
        "callout": "适合能力分层、架构、方法论框架。",
        "must_show_text": ["Prompt", "Skill", "Plugin", "Automation"],
    },
    "Map": {
        "screen_text": "关系地图",
        "callout": "适合生态、系统关系、路线图。",
        "must_show_text": ["入口", "任务", "上下文", "验证", "复盘"],
    },
    "Radar": {
        "screen_text": "信号雷达",
        "callout": "适合趋势、热点、机会判断。",
        "must_show_text": ["新鲜度", "讨论量", "痛点强度", "转发价值"],
    },
    "Case File": {
        "screen_text": "案例拆解",
        "callout": "适合复盘、诊断、案例证据链。",
        "must_show_text": ["症状", "根因", "证据", "修复动作"],
    },
    "Checklist": {
        "screen_text": "行动清单",
        "callout": "适合 prompt 模板、步骤、检查清单。",
        "must_show_text": ["先读上下文", "列风险点", "小步执行", "跑测试", "看 diff", "总结归档"],
    },
    "Summary": {
        "screen_text": "最后记住这一句",
        "callout": "适合结尾、路线图、金句总结。",
        "must_show_text": ["新手", "进阶", "高阶"],
    },
    "Quote Poster": {
        "screen_text": "真正的高手不是会问，而是会搭工作流",
        "callout": "适合金句、反常识观点、截图传播。",
        "must_show_text": ["会问", "搭工作流", "高手"],
    },
    "Formula Board": {
        "screen_text": "爆款公式",
        "callout": "适合方法论公式、因果关系、增长模型。",
        "must_show_text": ["痛点", "反差", "转发"],
    },
    "Quadrant": {
        "screen_text": "四象限判断",
        "callout": "适合选择、定位、优先级判断。",
        "must_show_text": ["高价值低成本", "高价值高成本", "低价值低成本", "低价值高成本"],
    },
    "Decision Tree": {
        "screen_text": "该不该自动化？",
        "callout": "适合决策路径、条件判断、选择题。",
        "must_show_text": ["是否重复出现", "是否有明确规则", "是否高风险", "先做半自动"],
    },
    "Funnel": {
        "screen_text": "从信息到行动",
        "callout": "适合筛选、转化、用户路径。",
        "must_show_text": ["信息输入", "筛掉噪音", "形成判断", "输出动作", "复盘"],
    },
    "Timeline Film": {
        "screen_text": "一个任务的生命周期",
        "callout": "适合时间线、版本演进、事件复盘。",
        "must_show_text": ["发现问题", "制定计划", "执行修改", "验证结果", "总结沉淀"],
    },
    "Leaderboard": {
        "screen_text": "优先级排行榜",
        "callout": "适合工具榜单、技巧排序、推荐清单。",
        "must_show_text": ["先读项目", "小步提交", "跑测试", "看 diff", "归档复盘"],
    },
    "Conversation": {
        "screen_text": "新手和高手的区别",
        "callout": "适合角色对话、误区纠正、场景教学。",
        "must_show_text": ["帮我改一下", "先看项目结构", "直接跑吧", "先列风险点"],
    },
    "Evidence Wall": {
        "screen_text": "证据链拆解",
        "callout": "适合案例复盘、观点论证、事实堆叠。",
        "must_show_text": ["现象：效率变高", "证据 A", "证据 B", "证据 C", "结论"],
    },
    "Anatomy": {
        "screen_text": "拆开看一个 Agent",
        "callout": "适合结构拆解、产品 anatomy、系统剖面。",
        "must_show_text": ["Agent 核心", "上下文", "工具", "权限", "验证"],
    },
    "Scorecard": {
        "screen_text": "选题评分卡",
        "callout": "适合评分、审核、质检、对比维度。",
        "must_show_text": ["新鲜度", "痛点", "争议感", "可视化", "转发价值", "账号匹配"],
    },
    "Myth Fact": {
        "screen_text": "误区纠正",
        "callout": "适合破除误解、反常识、错误做法纠偏。",
        "must_show_text": ["Codex 只是聊天框", "Codex 是 Agent 工作台"],
    },
    "Pyramid": {
        "screen_text": "能力金字塔",
        "callout": "适合层级、成长路线、认知结构。",
        "must_show_text": ["战略判断", "工作流", "工具组合", "Prompt", "基础操作"],
    },
    "Canvas Grid": {
        "screen_text": "一页工作画布",
        "callout": "适合商业画布、内容策划、任务拆解。",
        "must_show_text": ["为什么做", "给谁看", "讲什么", "怎么做", "下一步"],
    },
    "Calendar": {
        "screen_text": "7 天行动计划",
        "callout": "适合训练营、打卡、连续内容计划。",
        "must_show_text": ["选题", "资料", "脚本", "分镜", "画面", "发布"],
    },
    "Spotlight": {
        "screen_text": "今天只记住一个动作",
        "callout": "适合单点强调、片头片尾、强 CTA。",
        "must_show_text": ["一个动作", "马上执行"],
    },
}


def build_frame(scene_id: int, family: str, variant: str) -> dict:
    content = SAMPLE_CONTENT[family]
    return {
        "scene_id": scene_id,
        "scene_title": f"{family} / Variant {variant}",
        "screen_text": content["screen_text"],
        "callout": content["callout"],
        "voiceover": content["callout"],
        "visual_task": content["callout"],
        "must_show_text": content["must_show_text"],
        "screenshot_asset": content.get("screenshot_asset"),
        "highlight_focus": content.get("highlight_focus"),
        "template_family": family,
        "template_variant": variant,
        "screenshot_required": bool(content.get("screenshot_asset")),
    }


def make_contact_sheet(images: list[Path], output: Path) -> None:
    from PIL import Image, ImageDraw, ImageOps

    thumbs = []
    for image in images:
        img = Image.open(image).convert("RGB")
        img = ImageOps.contain(img, (216, 384))
        canvas = Image.new("RGB", (246, 438), (10, 16, 23))
        canvas.paste(img, ((246 - img.width) // 2, 14))
        ImageDraw.Draw(canvas).text((14, 406), image.stem, fill=(220, 238, 235))
        thumbs.append(canvas)

    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 246, rows * 438), (8, 13, 19))
    for i, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((i % cols) * 246, (i // cols) * 438))
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output, quality=95)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--variants", default="ABC")
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    html_dir = project / "working" / "template_gallery" / "html"
    image_dir = project / "working" / "template_gallery" / "png"
    screenshot_dir = project / "raw" / "screenshots"
    html_dir.mkdir(parents=True, exist_ok=True)

    html_paths = []
    records = []
    sid = 1
    for family in FAMILIES:
        for variant in args.variants.upper():
            frame = build_frame(sid, family, variant)
            body = body_for(frame, screenshot_dir)
            html_text = shell(frame, body, len(FAMILIES) * len(args.variants), project)
            html_path = html_dir / f"scene{sid:02d}_{family.lower().replace(' ', '_')}_{variant}.html"
            html_path.write_text(html_text, encoding="utf-8")
            html_paths.append(html_path)
            records.append({"scene_id": sid, "family": family, "variant": variant, "html": str(html_path)})
            sid += 1

    images = render_png(html_paths, image_dir, screenshot_scale(os.getenv("AGENT_SCREENSHOT_SCALE")))
    for record, image in zip(records, images):
        record["png"] = str(image)

    index = {
        "project_dir": str(project),
        "html_dir": str(html_dir),
        "image_dir": str(image_dir),
        "frames": records,
    }
    index_path = project / "working" / "template_gallery" / "index.json"
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")

    contact_sheet = project / "delivery" / "template_gallery_contact_sheet.png"
    make_contact_sheet(images, contact_sheet)
    print(json.dumps({"frames": len(records), "contact_sheet": str(contact_sheet), "image_dir": str(image_dir)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
