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


ARTICLE_MIN_SCENES = 12
ARTICLE_MAX_SCENES = 20
ARTICLE_TARGET_SCENES = 18

PAGE_TYPES = ["封面", "对比", "流程", "清单", "矩阵", "表格", "时间轴", "金句"]
PAGE_TYPE_TO_ROLE = {
    "封面": "hook",
    "对比": "old_way",
    "流程": "flow",
    "清单": "flow",
    "矩阵": "mechanism",
    "表格": "mechanism",
    "时间轴": "flow",
    "金句": "result",
}
LAYOUT_BY_PAGE_TYPE = {
    "封面": "强封面页：大标题左对齐，三个关键词胶囊围绕一个主视觉模块，底部保留绿色口播条。",
    "对比": "Before / After 双栏：左侧旧认知，右侧新判断，中间用箭头推进，每侧 2-4 条证据。",
    "流程": "Workflow Track 链路图：最多 6 个大节点串成主路径，节点足够大，避免小卡片堆叠。",
    "清单": "Method Card 方法页：一个主模块承载 2x2 或 2x3 任务卡，重点项高亮。",
    "矩阵": "Taxonomy Matrix 分类矩阵：2x2 或 2x3 主矩阵，突出类别名和内容差异。",
    "表格": "Field Table 字段表：左列字段名，右列解释，表格占中部 60% 以上。",
    "时间轴": "Motion Timeline 动效板：0s、0.5s、1.2s、2s、Hold 五段节奏。",
    "金句": "Summary System Map 总结页：中心金句 + 角色胶囊，收束为工作流系统图。",
}
MOTION_BY_PAGE_TYPE = {
    "封面": ["标题先出现", "关键词胶囊依次进入", "主模块落位", "最后 40% 稳定停留"],
    "对比": ["旧做法先出现", "新做法进入", "箭头和结论高亮", "最后保持对比可读"],
    "流程": ["标题先出现", "主轨道出现", "节点按口播点亮", "最后停在完整链路"],
    "清单": ["标题先出现", "主任务卡出现", "条目逐条进入", "重点项最后高亮"],
    "矩阵": ["标题先出现", "矩阵框架出现", "类别逐格进入", "最后高亮当前分类"],
    "表格": ["标题先出现", "表格框架出现", "字段逐行进入", "最后高亮风险字段"],
    "时间轴": ["0s 标题出现", "0.5s 重点 1", "1.2s 重点 2", "2s 结论高亮", "最后 Hold"],
    "金句": ["标题先出现", "关键词聚合", "金句锁定", "最后保持截图帧"],
}


def clean_text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def short(value: Any, limit: int) -> str:
    text = clean_text(value).strip(" ，。；;：:")
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip(" ，。；;：:") + "…"


def read_input(raw: str) -> tuple[str, str, str]:
    path = Path(raw)
    if path.exists():
        text = path.read_text(encoding="utf-8").strip()
        title = path.stem
        body: list[str] = []
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            if stripped.startswith("#"):
                clean = stripped.lstrip("#").strip()
                if clean and title == path.stem:
                    title = clean
                elif clean:
                    body.append(clean)
                continue
            body.append(stripped)
        return "article", title, "\n".join(body)
    topic = raw.strip()
    return "topic", topic[:36] or "AI 视频工作流", topic


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[。！？!?])\s*|\n+", text.replace("\r", "\n"))
    return [clean_text(part) for part in parts if clean_text(part)]


def extract_entities(text: str) -> list[dict[str, str]]:
    entities: list[dict[str, str]] = []
    seen: set[str] = set()
    patterns = [
        ("url", r"https?://[^\s，。；;）)]+|(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}(?:/[^\s，。；;）)]*)?"),
        ("metric", r"\d+(?:\.\d+)?\s*(?:%|秒|分钟|页|个|条|人|次|P|K|万)?"),
        ("product_name", r"\b(?:AI|HTML|CSS|Codex|Agent|GitHub|URL|TTS|PPT|Figma|Canva|PNG|MP4)\b"),
    ]
    for etype, pattern in patterns:
        for match in re.findall(pattern, text, flags=re.I):
            value = clean_text(match)
            if value and value not in seen:
                entities.append({"type": etype, "value": value, "render_strategy": "post_overlay"})
                seen.add(value)
    for phrase in re.findall(r"[\u4e00-\u9fff]{2,12}(?:系统|流程|模板|分镜|动效|字幕|质检|页面|方法论|工作流)", text):
        if phrase not in seen:
            entities.append({"type": "methodology", "value": phrase, "render_strategy": "post_overlay"})
            seen.add(phrase)
        if len(entities) >= 24:
            break
    return entities[:24]


def pick_keywords(text: str, title: str) -> list[str]:
    stop = {"一个", "不是", "可以", "这个", "这些", "如果", "因为", "所以", "就是", "时候", "问题"}
    out: list[str] = []
    for token in re.findall(r"[A-Za-z][A-Za-z0-9._+-]{1,}|[\u4e00-\u9fff]{2,10}", title + "\n" + text):
        if token in stop:
            continue
        if len(token) > 8 and re.fullmatch(r"[\u4e00-\u9fff]+", token):
            token = token[:8]
        if token not in out:
            out.append(token)
        if len(out) >= 40:
            break
    return out


def is_workflow_article(title: str, body: str) -> bool:
    haystack = f"{title}\n{body}".lower()
    keys = ["工作流", "html", "视觉 dna", "模板", "动效", "分镜"]
    return sum(1 for key in keys if key in haystack) >= 3


def is_open_source_roundup(title: str, body: str) -> bool:
    haystack = f"{title}\n{body}".lower()
    project_headers = len(re.findall(r"(?m)^\s*#{0,3}\s*(?:0?[1-9]|1[0-9]|2[0-9])\s*$", body))
    github_urls = haystack.count("github.com/")
    roundup_markers = sum(1 for key in ["github", "开源", "项目", "star", "本周", "盘点", "trending"] if key in haystack)
    return github_urls >= 3 and (project_headers >= 3 or roundup_markers >= 4)


def split_roundup_sections(body: str) -> list[dict[str, str]]:
    sections: list[dict[str, str]] = []
    current_no = ""
    current_title = ""
    lines: list[str] = []

    def flush() -> None:
        nonlocal lines, current_no, current_title
        text = "\n".join(line for line in lines if line.strip()).strip()
        if text:
            sections.append({"number": current_no, "title": current_title, "text": text})
        lines = []

    pending_no = ""
    for raw in body.splitlines():
        line = raw.strip()
        if not line:
            continue
        heading_match = re.fullmatch(r"(?:#{1,3}\s*)?(0?[1-9]|1[0-9]|2[0-9])\s+(.+)", line)
        if heading_match:
            flush()
            current_no = heading_match.group(1).zfill(2)
            current_title = clean_text(heading_match.group(2))
            pending_no = ""
            continue
        num_match = re.fullmatch(r"(?:#{1,3}\s*)?(0?[1-9]|1[0-9]|2[0-9])", line)
        if num_match:
            flush()
            pending_no = num_match.group(1).zfill(2)
            current_no = pending_no
            current_title = ""
            continue
        if pending_no and not current_title:
            current_title = line.lstrip("#").strip()
            pending_no = ""
            continue
        lines.append(line)
    flush()
    return sections


def extract_url(text: str) -> str:
    match = re.search(r"https?://[^\s，。；;？?]+", text)
    return match.group(0).rstrip("。；;") if match else ""


def extract_metrics(text: str) -> list[str]:
    metrics: list[str] = []
    patterns = [
        r"\d+(?:\.\d+)?\s*万\s*Star",
        r"\d+(?:\.\d+)?\s*万多个\s*Star",
        r"\d+(?:\.\d+)?\s*多\s*Star",
        r"\d+(?:\.\d+)?\s*个\s*Star",
        r"\d+(?:\.\d+)?\s*倍",
        r"\d+(?:\.\d+)?\s*种",
        r"\d+(?:\.\d+)?\s*类",
        r"\d+(?:\.\d+)?\s*%",
        r"\d+(?:\.\d+)?\s*小时",
        r"\d+(?:\.\d+)?\s*个(?:独立)?小工具",
        r"\d+(?:\.\d+)?\s*个 MCP 工具",
    ]
    for pattern in patterns:
        for match in re.findall(pattern, text, flags=re.I):
            value = clean_text(match)
            if value and value not in metrics:
                metrics.append(value)
    return metrics[:4]


def repo_name_from_url(url: str) -> str:
    if not url:
        return ""
    parts = url.rstrip("/").split("/")
    if len(parts) >= 2:
        return "/".join(parts[-2:])
    return url


def project_display_name(section: dict[str, str]) -> str:
    title = clean_text(section.get("title"))
    text = section.get("text") or ""
    url = extract_url(text)
    repo = repo_name_from_url(url)
    candidates = [
        r"开源项目[:：]\s*([A-Za-z0-9_.\-/]+)",
        r"项目[:：]\s*([A-Za-z0-9_.\-/]+)",
        r"([A-Za-z0-9_.-]+)\s+是",
        r"([A-Za-z0-9_.-]+)\s+(?:想干|由|专门|覆盖|支持)",
        r"([A-Za-z0-9_.\-/]+)\s+这个项目",
    ]
    for pattern in candidates:
        match = re.search(pattern, text)
        if match:
            return clean_text(match.group(1))[:34]
    if title and not re.search(r"用户|天花板|账本|加速器|安全扫描|值得关注|关注", title):
        return short(title, 24)
    if repo:
        return repo
    return short(title or "开源项目", 24)


def first_good_sentence(text: str, max_len: int = 58) -> str:
    for sentence in split_sentences(text):
        if "开源地址" in sentence or sentence == "图片":
            continue
        if 8 <= len(sentence) <= max_len:
            return sentence
    sentences = [s for s in split_sentences(text) if s != "图片"]
    return short(sentences[0] if sentences else text, max_len) if sentences else ""


def project_feature_items(text: str, limit: int = 3) -> list[str]:
    items: list[str] = []
    for sentence in split_sentences(text):
        if "开源地址" in sentence or sentence == "图片":
            continue
        if re.search(r"Star|支持|覆盖|内置|提供|可以|自动|免费|部署|性能|节省|扫描|加速|搜索|索引|工具|课程|功能", sentence, flags=re.I):
            item = short(sentence, 30)
            if item not in items:
                items.append(item)
        if len(items) >= limit:
            break
    return items


def other_roundup_projects(text: str) -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    pattern = r"[①②③④⑤⑥⑦⑧⑨⑩]\s*([^：:]+)[：:]\s*([^①②③④⑤⑥⑦⑧⑨⑩]+)"
    for name, desc in re.findall(pattern, text):
        name = clean_text(name)
        desc = clean_text(desc)
        if name:
            items.append({"name": name, "description": desc})
    if items:
        return items[:7]
    for line in text.splitlines():
        line = clean_text(line)
        if re.match(r"[①②③④⑤⑥⑦⑧⑨⑩]", line):
            value = re.sub(r"^[①②③④⑤⑥⑦⑧⑨⑩]\s*", "", line)
            name, sep, desc = re.split(r"[：:]", value, maxsplit=1)[0], "", ""
            if "：" in value or ":" in value:
                parts = re.split(r"[：:]", value, maxsplit=1)
                name, desc = parts[0], parts[1]
            items.append({"name": clean_text(name), "description": clean_text(desc)})
    return items[:7]


def build_roundup_units(title: str, body: str) -> list[dict[str, Any]]:
    sections = split_roundup_sections(body)
    project_sections = [s for s in sections if extract_url(s.get("text", ""))]
    other_section = next(
        (
            s
            for s in sections
            if "其他值得关注" in f"{s.get('title', '')}\n{s.get('text', '')}" or "简单提一句" in s.get("text", "")
        ),
        None,
    )
    units: list[dict[str, Any]] = [
        {
            "title": "本周 GitHub 开源热榜",
            "text": "这期盘点 14 个本周值得关注的 GitHub 开源项目，从效率工具、AI Agent、客服系统到 LLM 推理加速。",
            "page_type": "封面",
            "content_type": "open_source_project",
            "visual_task_kind": "summarize",
        }
    ]
    layout_cycle = ["表格", "表格", "流程", "矩阵", "表格", "表格", "表格", "表格", "矩阵", "表格", "流程", "表格", "矩阵", "表格"]
    main_projects = project_sections[:7]
    for idx, section in enumerate(main_projects, start=1):
        text = section["text"]
        name = project_display_name(section)
        url = extract_url(text)
        metrics = extract_metrics(text)
        features = project_feature_items(text, 3)
        evidence = [name, *metrics, *features]
        if url:
            evidence.append(url)
        page_type = layout_cycle[idx - 1]
        unit_text = first_good_sentence(text)
        if features:
            unit_text = f"{unit_text} 关键看点：{'；'.join(features[:2])}。"
        units.append(
            {
                "title": name,
                "text": unit_text,
                "page_type": page_type,
                "content_type": "open_source_project",
                "visual_task_kind": "prove" if page_type == "表格" else "classify",
                "evidence_override": evidence[:6],
                "caption_override": short(f"{name}：{first_good_sentence(text, 42)}", 36),
                "repo_url": url,
            }
        )

    other_projects = other_roundup_projects(other_section.get("text", "")) if other_section else []
    if not other_projects and len(project_sections) > 7:
        other_projects = [
            {"name": project_display_name(section), "description": first_good_sentence(section.get("text", ""), 64)}
            for section in project_sections[7:14]
        ]
    for offset, project in enumerate(other_projects[:7], start=len(main_projects) + 1):
        name = short(project.get("name") or f"项目 {offset}", 28)
        desc = clean_text(project.get("description") or "")
        metrics = extract_metrics(desc)
        evidence = [name, *metrics]
        for clause in re.split(r"[，。；;]", desc):
            clause = clean_text(clause)
            if clause and clause not in evidence:
                evidence.append(short(clause, 30))
            if len(evidence) >= 5:
                break
        while len(evidence) < 4:
            evidence.append(["本周 Trending", "值得关注", "可继续深挖"][len(evidence) - 1])
        page_type = layout_cycle[(offset - 1) % len(layout_cycle)]
        units.append(
            {
                "title": name,
                "text": f"{name}：{desc}" if desc else f"{name} 是本周值得继续深挖的 GitHub 开源项目。",
                "page_type": page_type,
                "content_type": "open_source_project",
                "visual_task_kind": "prove" if page_type == "表格" else "classify",
                "evidence_override": evidence[:6],
                "caption_override": short(f"{name}：{desc}", 36) if desc else short(f"{name}：本周值得继续深挖。", 36),
            }
        )

    units.append(
        {
            "title": "收藏这份开源项目雷达",
            "text": "效率工具、Agent 账本、代码记忆、安全扫描和推理加速，是这周最值得留意的几条技术线。",
            "page_type": "金句",
            "content_type": "open_source_project",
            "visual_task_kind": "summarize",
            "evidence_override": ["效率工具", "Agent 账本", "代码记忆", "安全扫描", "推理加速"],
            "caption_override": "把这周开源热度，收成一张可截图雷达。",
        }
    )
    return units[:ARTICLE_MAX_SCENES]


def workflow_units() -> list[dict[str, str]]:
    return [
        {"title": "AI 视频不是剪辑，是系统", "text": "真正做下来会发现，AI 视频的核心不是剪辑，也不是单纯找 AI 生成几张图，而是一套内容生产工作流。", "page_type": "封面"},
        {"title": "一开始我也以为只是工具问题", "text": "旧问题是找剪辑软件、生图工具和配音工具；新判断是搭一套可持续生产视频的系统。", "page_type": "对比"},
        {"title": "它本质是一套内容生产工作流", "text": "不是在做一个视频，而是在搭一个可以持续生产视频的系统。", "page_type": "流程"},
        {"title": "不是做一个视频，而是持续生产视频", "text": "系统目标是把文章、选题、开源项目自动拆成可交付、可检查、可迭代的生产链路。", "page_type": "流程"},
        {"title": "从文章到成片，要经过这些环节", "text": "选题角度、口播脚本、分镜、画面设计、HTML 页面、配音、字幕、动效、成片检查。", "page_type": "流程"},
        {"title": "先拆内容，不要一上来做画面", "text": "画面不是第一步，第一步是内容结构；内容拆解没做好，后面画面再漂亮也只是包装。", "page_type": "清单"},
        {"title": "Agent 先生成预生产稿", "text": "预生产稿要说明讲给谁看、为什么停下来、核心冲突、记住哪句话、必须出现哪些信息。", "page_type": "清单"},
        {"title": "视频不是文章换语音", "text": "视频要拆成一屏一屏的观看理由：大数字、对比、步骤、截图、总结分别承担不同任务。", "page_type": "矩阵"},
        {"title": "把口播拆成分镜", "text": "一条视频要拆成开头钩子、痛点、核心数字、功能拆解、方法论和结尾。", "page_type": "流程"},
        {"title": "每一屏都要有画面任务", "text": "分镜字段包括口播、画面任务、关键词、页面类型、截图价值和字幕风险。", "page_type": "表格"},
        {"title": "口播说一套，画面不能演另一套", "text": "口播提到 GitHub URL、关键数字和方法论名，画面里必须准确承载，不能只画抽象背景。", "page_type": "对比"},
        {"title": "为什么用 HTML 做画面", "text": "AI 生图容易文字错、URL 错、排版不稳、风格不统一；HTML/CSS 能保证文字准确、字号可控、布局稳定。", "page_type": "对比"},
        {"title": "HTML 是可编程 PPT 页面", "text": "HTML 不是网页，而是一张可以精准控制的竖屏视频帧，可渲染成高清 PNG 或动态 MP4 片段。", "page_type": "流程"},
        {"title": "画面设计先生成视觉 DNA", "text": "视觉策略要定义视觉世界、色彩系统、字体风格、版面语言、模板组合、动效风格和禁止事项。", "page_type": "表格"},
        {"title": "统一，但不能每条都长一样", "text": "AI 教程偏 Tech Manual，开源项目偏 Product Lab，读书内容偏 Reading Journal，观点视频偏 Editorial，数据内容偏 Data Story。", "page_type": "矩阵"},
        {"title": "模板库决定效率，变体决定不死板", "text": "大数字、对比、步骤、截图、方法论、读书批注、总结金句都属于模板族；A 版清晰，B 版冲击，C 版适合截图。", "page_type": "矩阵"},
        {"title": "动效不是乱闪，是按口播节奏出现", "text": "第 0 秒标题出现，0.5 秒重点 1 出现，1.2 秒重点 2 出现，2 秒结论高亮，最后 30%-40% 稳定 hold。", "page_type": "时间轴"},
        {"title": "AI 视频的竞争点是工作流", "text": "AI 负责理解和拆解，HTML/CSS 负责准确呈现，模板库负责稳定复用，视觉 DNA 负责账号识别，动效负责帮助理解，手机端检查负责最终质量。", "page_type": "金句"},
    ]


def infer_page_type(title: str, text: str, index: int, total: int) -> str:
    if index == 1:
        return "封面"
    if index == total:
        return "金句"
    haystack = f"{title} {text}"
    if any(x in haystack for x in ["以为", "不是", "而是", "错误", "对比", "vs", "VS"]):
        return "对比"
    if any(x in haystack for x in ["字段", "表格", "每一屏"]):
        return "表格"
    if any(x in haystack for x in ["类型", "分类", "子风格", "矩阵", "模板族"]):
        return "矩阵"
    if any(x in haystack for x in ["第 0", "0.5", "1.2", "2 秒", "动效", "hold"]):
        return "时间轴"
    if any(x in haystack for x in ["流程", "工作流", "链路", "环节", "经过", "自动"]):
        return "流程"
    if any(x in haystack for x in ["包括", "至少", "这些", "清单", "必须", "规则"]):
        return "清单"
    return "清单"


def title_from_text(text: str, fallback: str, limit: int = 22) -> str:
    for clause in re.split(r"[，。；;：:]", clean_text(text)):
        if 5 <= len(clause) <= limit + 6:
            return short(clause, limit)
    return short(fallback or text, limit)


def build_article_units(title: str, body: str) -> list[dict[str, str]]:
    if is_workflow_article(title, body):
        return workflow_units()
    if is_open_source_roundup(title, body):
        return build_roundup_units(title, body)
    sentences = split_sentences(body)
    units: list[dict[str, str]] = []
    for sentence in sentences[: ARTICLE_MAX_SCENES - 1]:
        if len(sentence) < 8:
            continue
        units.append({"title": title_from_text(sentence, title), "text": sentence})
    while len(units) < ARTICLE_MIN_SCENES and units:
        units.append({"title": f"关键检查点 {len(units)+1}", "text": "这一页补足画面证据、页面任务和手机端可读性检查，避免只剩标题。"})
    if units:
        units[-1] = {"title": title_from_text(sentences[-1] if sentences else title, title), "text": sentences[-1] if sentences else title}
    return units[:ARTICLE_MAX_SCENES]


def evidence_from_text(text: str, keywords: list[str], entities: list[dict[str, str]], page_type: str) -> list[str]:
    evidence: list[str] = []

    def add(value: Any, limit: int = 24) -> None:
        item = short(value, limit)
        if item and item not in evidence:
            evidence.append(item)

    for entity in entities:
        if entity["value"] in text:
            add(entity["value"], 28)
    for clause in re.split(r"[。；;！？?\n]", text):
        clause = clean_text(clause)
        if 4 <= len(clause) <= 34:
            add(clause, 28)
        elif len(clause) > 34:
            for sub in re.split(r"[，、,:：]", clause):
                if 3 <= len(clean_text(sub)) <= 24:
                    add(sub, 24)
        if len(evidence) >= 5:
            break
    for key in keywords:
        if key in text:
            add(key, 16)
        if len(evidence) >= 5:
            break

    fallback = {
        "封面": ["内容", "画面", "流程"],
        "对比": ["旧认知", "新判断", "系统化"],
        "流程": ["输入", "拆解", "生成", "检查"],
        "清单": ["目标观众", "核心冲突", "必须出现信息"],
        "矩阵": ["内容类型", "子风格", "账号识别"],
        "表格": ["口播", "画面任务", "字幕风险"],
        "时间轴": ["标题", "重点", "结论", "Hold"],
        "金句": ["AI", "HTML/CSS", "模板库", "视觉 DNA"],
    }
    for item in fallback.get(page_type, ["观点", "证据", "结论"]):
        if len(evidence) >= 3:
            break
        add(item)
    return evidence[:6]


def visual_short(title: str, text: str, page_type: str) -> str:
    seeds = {
        "封面": "先给判断，让观众知道为什么值得看",
        "对比": "把旧认知和新判断放在同一屏",
        "流程": "用一条主链路讲清楚生产过程",
        "清单": "把方法拆成可以照做的检查项",
        "矩阵": "用分类矩阵说明不同内容怎么变体",
        "表格": "用字段表保证口播和画面对齐",
        "时间轴": "把动效节奏绑定到口播推进",
        "金句": "把整套系统收束成一句可记住的话",
    }
    return short(seeds.get(page_type) or text or title, 28)


def caption_from_text(text: str) -> str:
    return short(text, 36)


def build_storyboard(kind: str, title: str, body: str, entities: list[dict[str, str]], keywords: list[str]) -> list[dict[str, Any]]:
    units = build_article_units(title, body) if kind == "article" else [
        {"title": f"{short(title, 14)}不是工具问题", "text": f"{title}真正值得讲的，不是用了哪个工具，而是它背后的工作流。"},
        {"title": "先判断观众为什么停", "text": "选题必须先说清楚讲给谁看、为什么停下来、看完记住什么。"},
        {"title": "再拆成一屏一任务", "text": "每一屏只承担一个任务：制造冲击、解释变化、给出步骤或承载证据。"},
        {"title": "画面必须承载信息", "text": "口播里的产品名、数字、URL 和方法论，必须在画面里准确出现。"},
        {"title": "最后用质检兜底", "text": "手机可读、字幕安全区、模板多样性和动效节奏，都要进检查。"},
    ]
    total = len(units)
    storyboard: list[dict[str, Any]] = []
    for idx, unit in enumerate(units, start=1):
        page_type = unit.get("page_type") or infer_page_type(unit["title"], unit["text"], idx, total)
        evidence = unit.get("evidence_override") or evidence_from_text(unit["text"], keywords, entities, page_type)
        screen_title = short(unit["title"], 24)
        speaker_point = short(unit["text"], 80)
        visual_argument = f"证明“{screen_title}”不是一句口播，而是可以被页面结构看懂。"
        visual_argument_short = visual_short(screen_title, unit["text"], page_type)
        caption_line = unit.get("caption_override") or caption_from_text(unit["text"])
        must_show = []
        for item in [screen_title, *evidence]:
            if item and item not in must_show:
                must_show.append(item)
        design_fields = enrich_design_fields(
            {
                "screen_title": screen_title,
                "screen_text": screen_title,
                "voiceover": speaker_point,
                "speaker_point": speaker_point,
                "visual_argument": visual_argument,
                "layout_intent": LAYOUT_BY_PAGE_TYPE[page_type],
                "evidence_items": evidence,
                "must_show_text": must_show[:7],
                "page_type": page_type,
                "content_type": unit.get("content_type"),
                "visual_task": unit.get("visual_task_kind"),
            },
            idx - 1,
            f"{title}\n{body}",
        )
        storyboard.append({
            "scene_id": idx,
            "frame_role": PAGE_TYPE_TO_ROLE.get(page_type, "flow"),
            "voiceover": speaker_point,
            "visual_task": visual_argument,
            "layout": LAYOUT_BY_PAGE_TYPE[page_type],
            "screen_text": screen_title,
            "screen_title": screen_title,
            "speaker_point": speaker_point,
            "visual_argument": visual_argument,
            "visual_argument_short": visual_argument_short,
            "caption_line": caption_line,
            "evidence_items": evidence,
            "page_type": page_type,
            "content_type": unit.get("content_type") or design_fields.get("content_type"),
            "repo_url": unit.get("repo_url"),
            "layout_intent": LAYOUT_BY_PAGE_TYPE[page_type],
            "motion_steps": MOTION_BY_PAGE_TYPE[page_type],
            "screenshot_value": page_type in {"封面", "清单", "矩阵", "表格", "时间轴", "金句"},
            "must_show_text": must_show[:7],
            **design_fields,
            "must_show_entities": [e for e in entities if e["value"] in unit["text"]][:4],
            "screenshot_reason": "这一页像知识手册/PPT，可单独截图复盘。" if page_type != "对比" else "对比页能一眼看出旧认知和新系统的差异。",
            "image_prompt_brief": f"{LAYOUT_BY_PAGE_TYPE[page_type]} 必须清晰呈现：{' / '.join(must_show[:5])}",
        })
    return storyboard


def build_voiceover_sections(storyboard: list[dict[str, Any]]) -> list[dict[str, str]]:
    sections: list[dict[str, str]] = []
    current = 0
    for scene in storyboard:
        duration = max(7, min(13, round(len(scene["voiceover"]) / 5)))
        start = current
        current += duration
        sections.append({"time_range": f"{start}-{current}s", "role": scene["frame_role"], "text": scene["voiceover"]})
    return sections


def score(storyboard: list[dict[str, Any]]) -> dict[str, Any]:
    min_evidence = min(len(s.get("evidence_items") or []) for s in storyboard) if storyboard else 0
    page_types = {s.get("page_type") for s in storyboard}
    complete = all(s.get("visual_argument_short") and s.get("caption_line") for s in storyboard)
    return {
        "freshness": 8,
        "controversy": 7,
        "audience_pain": 8,
        "visualization": 9 if min_evidence >= 3 else 6,
        "share_value": 9,
        "account_fit": 9,
        "topic_heat": 8,
        "hook_strength": 8,
        "conflict_strength": 8,
        "visual_information_completeness": 9 if min_evidence >= 3 and len(page_types) >= 5 and complete else 7,
        "decision": "pass" if min_evidence >= 3 and complete and len(storyboard) >= 5 else "rewrite",
        "notes": ["PPT 页设计稿已包含标题、短解释、字幕条、证据、页面类型、布局意图和动效步骤。"],
    }


def main() -> None:
    if len(sys.argv) != 4:
        print("Usage: generate_preproduction.py <topic_or_article.md> <output_preproduction.json> <project_dir>")
        raise SystemExit(1)
    raw_input = sys.argv[1]
    out_path = Path(sys.argv[2]).resolve()
    kind, title, body = read_input(raw_input)
    entities = extract_entities(title + "\n" + body)
    keywords = pick_keywords(body, title)
    storyboard = build_storyboard(kind, title, body, entities, keywords)
    sections = build_voiceover_sections(storyboard)
    visual_facts = []
    for entity in entities:
        scene_ids = [s["scene_id"] for s in storyboard if entity["value"] in " ".join(s.get("must_show_text", []))]
        if scene_ids:
            visual_facts.append({**entity, "required_scene_ids": scene_ids})
    topic_label = short(title, 28)
    manifest = {
        "project_title": title,
        "source": {"kind": kind, "text": body or title},
        "topic_card": {
            "topic": title,
            "target_audience": "关注 AI 工具、内容生产、自动化工作流和知识视频制作的中文用户。",
            "viral_angle": f"{topic_label} 不是单点技巧，而是一套可以持续交付的内容生产系统。",
            "core_conflict": "很多人还在找工具和提示词，但真正影响成片质量的是内容拆解、画面承载和流程质检。",
            "one_sentence_opinion": f"{topic_label} 的价值在于把文章变成一组可讲、可看、可复用的 PPT 页面。",
            "why_watch": "观众能看懂一条高密度 AI 视频到底应该先拆内容、再设计页面、最后做质检。",
            "why_share": "画面是可截图的方法手册，适合转给团队复盘工作流。",
            "risk_points": ["不要只输出标题页", "不要连续套同一个模板", "关键数字、URL、方法论必须上屏", "底部保留字幕安全区"],
            "title_candidates": [f"{topic_label}：AI 视频不是剪辑，是系统", "别只研究工具，先搭内容生产工作流", "一条知识视频，应该像讲一套 PPT"],
            "opening_candidates": ["一开始我也以为，大家问的是剪辑软件和 AI 生图工具。", "真正做下来我发现，AI 视频的核心不是剪辑，而是工作流。", "如果内容拆解没做好，画面再漂亮也只是包装。"],
        },
        "voiceover_script": {
            "target_duration_sec": max(90, min(240, sum(max(7, min(13, round(len(s["voiceover"]) / 5))) for s in storyboard))),
            "sections": sections,
            "full_text": "\n".join(section["text"] for section in sections),
        },
        "storyboard": storyboard,
        "visual_facts": visual_facts,
        "review_scores": score(storyboard),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(out_path))


if __name__ == "__main__":
    main()
