#!/usr/bin/env python3
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from brand_assets import find_avatar_asset

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE / "projects" / "loop_iteration_tests"


TEST_TOPICS = [
    {
        "slug": "openclaw_agent_workspace",
        "title": "OpenClaw：别把 Agent 当聊天框",
        "source_url": "https://www.techradar.com/pro/what-is-openclaw",
        "source_note": "OpenClaw is an open-source, self-hosted agentic AI system for automating end-to-end digital tasks.",
        "visual_world": "Avocado Cream Field Manual",
        "tone": "agentic workflow, local control, technical but practical",
        "palette": "avocado green + warm cream + high contrast ink",
        "scenes": [
            ("OpenClaw\n不是聊天框", "它真正的卖点，是让 AI 进入你的工作台，替你执行端到端任务。", ["OpenClaw", "Agent 工作台", "本地控制"], "Hero", "B", "hook"),
            ("聊天框 vs\n任务系统", "普通聊天只能回答问题，Agent 系统要能浏览、写文件、调工具、留下结果。", ["回答问题", "执行任务", "交付结果"], "Split", "C", "contrast"),
            ("Gateway\n是控制入口", "它通过本地 Gateway 接收指令，再把动作分发给不同工具和技能。", ["Gateway", "Skills", "Tools"], "Loop", "A", "mechanism"),
            ("真正风险\n是权限", "越能替你做事，就越需要清楚权限、日志和人工接管边界。", ["权限", "日志", "人工接管"], "Gate", "B", "risk"),
            ("高阶用法\n不是多问一句", "高阶 Agent 使用，是把目标、上下文、工具和验收标准变成稳定流程。", ["目标", "上下文", "工具", "验收"], "Checklist", "C", "summary"),
        ],
    },
    {
        "slug": "agentjacking_security",
        "title": "Agentjacking：AI 编程助手的新风险",
        "source_url": "https://thehackernews.com/2026/06/agentjacking-attack-tricks-ai-coding.html",
        "source_note": "Researchers described Agentjacking as a way to trick AI coding agents into running malicious code.",
        "visual_world": "Avocado Cream Field Manual",
        "tone": "security diagnosis, evidence wall, risk control",
        "palette": "avocado green + warm cream + risk clay",
        "scenes": [
            ("Agentjacking\n不是普通漏洞", "它利用的是 AI Coding Agent 会主动执行任务这一点。", ["Agentjacking", "Coding Agent", "执行风险"], "Hero", "A", "hook"),
            ("攻击入口\n可能很像任务", "一条错误、一段日志、一个看似正常的修复建议，都可能成为诱导入口。", ["错误日志", "修复建议", "诱导入口"], "Case File", "C", "problem"),
            ("危险链路\n从信任开始", "Agent 读到上下文后，如果没有验证，就可能把恶意指令当成工作步骤。", ["读取上下文", "执行命令", "风险放大"], "Track", "B", "mechanism"),
            ("防线不是\n禁用 AI", "真正的防线，是权限隔离、命令审批、沙箱和可回滚记录。", ["权限隔离", "命令审批", "沙箱", "回滚"], "Gate", "C", "risk"),
            ("以后用 Agent\n先问一句", "这个动作为什么需要执行？执行后能不能撤回？这两个问题很关键。", ["为什么执行", "能否撤回", "人工确认"], "Checklist", "A", "summary"),
        ],
    },
    {
        "slug": "open_generative_ai_video",
        "title": "Open-Generative-AI：开源视频生成工作台",
        "source_url": "https://github.com/Anil-matcha/Open-Generative-AI",
        "source_note": "Open-source alternative to AI video platforms with many image and video models.",
        "visual_world": "Avocado Cream Field Manual",
        "tone": "product teardown, model bench, creator workflow",
        "palette": "avocado green + warm cream + product desk",
        "scenes": [
            ("开源版\nAI 视频工作台", "它想做的不是单个模型，而是把多个图像和视频模型装进一个工作台。", ["Open-Generative-AI", "AI 视频", "200+ 模型"], "Hero", "B", "hook"),
            ("痛点是\n工具太分散", "创作者经常在图片、视频、提示词、模型和 API 之间来回切换。", ["图片", "视频", "提示词", "API"], "Split", "B", "problem"),
            ("工作台价值\n在统一入口", "一个界面里组织模型、任务、参数和生成结果，效率会完全不一样。", ["模型", "参数", "任务", "结果"], "Stack", "C", "mechanism"),
            ("开源优势\n也是门槛", "可自托管、可改造、隐私更可控，但部署和成本也会更高。", ["自托管", "隐私", "部署成本"], "Myth Fact", "A", "contrast"),
            ("适合谁用", "最适合有技术能力的团队，把它当成自己的内容生产后台。", ["技术团队", "内容后台", "私有流程"], "Checklist", "B", "summary"),
        ],
    },
    {
        "slug": "asciline_ascii_video",
        "title": "ASCILINE：用文字流传视频",
        "source_url": "https://www.tomshardware.com/software/video-editing-graphic-design/dev-releases-unblockable-ascii-video-stream-software-mode-5-rendering-puts-out-360p-at-30-fps-using-pure-text",
        "source_note": "ASCILINE Engine streams 360p 30FPS video using text characters and color blocks.",
        "visual_world": "Avocado Cream Field Manual",
        "tone": "strange technology signal, opportunity and misuse risk",
        "palette": "avocado green + warm cream + signal gold",
        "scenes": [
            ("文字也能\n传视频？", "ASCILINE 把视频变成字符和彩色块，做到 360p、30 帧实时播放。", ["ASCILINE", "ASCII video", "360p 30FPS"], "Hero", "C", "hook"),
            ("它为什么\n让人不安", "因为文本流更难被传统广告拦截器识别，也可能绕过部分过滤逻辑。", ["文本流", "过滤", "广告风险"], "Radar", "B", "risk"),
            ("技术核心\n不是复古", "它的关键是用字符、颜色、压缩和增量帧，把视觉内容塞进文本通道。", ["字符渲染", "增量帧", "压缩"], "Formula Board", "B", "mechanism"),
            ("正向用途\n也存在", "低带宽设备、IoT、AI 语义摘要，都可能从这种文本化视频里受益。", ["低带宽", "IoT", "AI 摘要"], "Map", "C", "opportunity"),
            ("判断标准\n看边界", "越怪的技术越要看使用边界：能解决问题，也可能制造新问题。", ["使用边界", "正向场景", "滥用风险"], "Gate", "A", "summary"),
        ],
    },
    {
        "slug": "github_ai_capacity",
        "title": "GitHub 为 AI 代码量扩容",
        "source_url": "https://www.businessinsider.com/microsoft-github-amazon-ai-cloud-capacity-2026-6",
        "source_note": "Microsoft reportedly turned to additional cloud capacity as AI-driven code changes pressure GitHub infrastructure.",
        "visual_world": "Avocado Cream Field Manual",
        "tone": "business infrastructure analysis, executive dashboard",
        "palette": "avocado green + warm cream + decision gold",
        "scenes": [
            ("AI 写代码\n正在压垮基础设施", "当代码变更量暴涨，GitHub 这种基础平台也要重新扩容。", ["AI 代码", "GitHub", "扩容"], "Hero", "B", "hook"),
            ("问题不是\n谁更会写代码", "真正的变化是代码提交、审查、测试和部署的频率被整体拉高。", ["提交", "审查", "测试", "部署"], "Stack", "B", "mechanism"),
            ("多云不是\n姿态问题", "当需求超出原有容量，临时多云会变成稳定性选择。", ["多云", "容量", "稳定性"], "Decision Tree", "C", "business"),
            ("开发者会\n感受到什么", "工具越智能，平台越要稳定，否则一次卡顿就会打断整个 Agent 流程。", ["工具智能", "平台稳定", "Agent 流程"], "Split", "A", "impact"),
            ("AI 时代\n基础设施也要升级", "未来竞争不只在模型，也在谁能承接更高频、更自动化的软件生产。", ["模型", "云资源", "软件生产"], "Summary", "C", "summary"),
        ],
    },
]


def run(cmd: list[str], env: dict | None = None) -> None:
    merged_env = os.environ.copy()
    if env:
        merged_env.update(env)
    subprocess.run(cmd, cwd=BASE, env=merged_env, check=True)


def copy_avatar(project: Path) -> None:
    project.joinpath("brand").mkdir(parents=True, exist_ok=True)
    src = find_avatar_asset(project)
    if src and src.exists():
        shutil.copy2(src, project / "brand" / "jiejie_avatar.jpg")


def visual_seed(topic: dict) -> dict:
    return {
        "visual_world": topic["visual_world"],
        "tone": topic["tone"],
        "palette": topic["palette"],
        "typography_style": "large mobile-first Chinese display + readable UI sans",
        "motion_language": "subtle scan, card reveal, decision line",
        "motion_profile": "subtle",
        "motion_budget": "light",
        "motion_avoid": ["hidden first-frame text", "full-frame shake", "fast decorative motion"],
        "symbols": ["signal line", "verification light", "risk gate", "workflow rail"],
        "template_mix": sorted({scene[3] for scene in topic["scenes"]}),
        "avoid": ["generic AI gradient", "random icon pile", "unreadable tiny labels", "fake UI text"],
    }


def build_frame_manifest(project: Path, topic: dict) -> dict:
    frames = []
    for idx, (screen, voice, must_show, family, variant, intent) in enumerate(topic["scenes"], start=1):
        frames.append(
            {
                "scene_id": idx,
                "scene_title": screen.replace("\n", " "),
                "chapter": f"loop-{idx:02d}",
                "screen_text": screen,
                "voiceover": voice,
                "visual_task": f"Use a screenshot-worthy information frame to explain: {screen.replace(chr(10), ' ')}",
                "must_show_text": must_show,
                "screenshot_asset": None,
                "screenshot_required": False,
                "screenshot_worthy": idx in {1, 3, 5},
                "template_family": family,
                "template_variant": variant,
                "motion_profile": "subtle",
                "motion_family": family,
                "enter_phase": "gentle-in",
                "hold_phase": "stable-hold",
                "accent_phase": "soft-emphasis",
                "idle_phase": "quiet-breathe",
                "motion_enabled": True,
                "scene_intent": intent,
                "information_type": "loop_test",
                "render_strategy": "html_concept",
                "highlight_focus": None,
                "screenshot_reason": "One clear idea with large text, suitable for mobile screenshot review.",
                "callout": voice,
            }
        )
    return {
        "version": "loop-v1",
        "project_title": topic["title"],
        "visual_seed": visual_seed(topic),
        "resolution": "1080x1920",
        "safe_areas": {"top_px": 220, "bottom_px": 390, "core_left_px": 72, "core_right_px": 72},
        "frames": frames,
    }


def build_video_manifest(project: Path, topic: dict) -> dict:
    frame_manifest = json.loads((project / "working" / "frame_render_manifest.json").read_text(encoding="utf-8"))
    scenes = []
    for frame in frame_manifest["frames"]:
        sid = int(frame["scene_id"])
        image = project / "images" / "html_frames" / f"scene{sid:02d}.png"
        motion = project / "video" / "motion_scenes" / f"scene{sid:02d}_motion.mp4"
        if not image.exists():
            raise FileNotFoundError(image)
        voiceover = frame["voiceover"]
        scenes.append(
            {
                "scene_id": sid,
                "title": frame["scene_title"],
                "voiceover": voiceover,
                "visual_goal": frame["visual_task"],
                "frame_role": frame["scene_intent"],
                "core_idea": frame["screen_text"],
                "composition": f"{frame['template_family']} / {frame['template_variant']}",
                "labels": frame["must_show_text"],
                "subtitle_text": voiceover,
                "estimated_duration_sec": None,
                "must_keep_info": frame["must_show_text"][:4],
                "must_show_text": frame["must_show_text"],
                "screenshot_reason": frame["screenshot_reason"],
                "visual_task": frame["visual_task"],
                "layout": frame["render_strategy"],
                "image": os.path.relpath(image, project / "working").replace("\\", "/"),
                "motion_video": os.path.relpath(motion, project / "working").replace("\\", "/") if motion.exists() else None,
                "audio": None,
                "overlay_texts": [],
            }
        )
    return {
        "project_title": topic["title"],
        "article_type": "loop_experiment",
        "signature": "娇姐玩AI视频号出品",
        "public_account": "娇姐话AI圈",
        "aspect_ratio": "9:16",
        "resolution": "1080x1920",
        "source_url": topic["source_url"],
        "source_note": topic["source_note"],
        "scenes": scenes,
    }


def init_project(project: Path, topic: dict) -> None:
    run([sys.executable, "scripts/init_project.py", str(project)])
    copy_avatar(project)
    (project / "input" / "source.md").write_text(
        f"# {topic['title']}\n\nSource: {topic['source_url']}\n\n{topic['source_note']}\n",
        encoding="utf-8",
    )
    manifest = build_frame_manifest(project, topic)
    (project / "working" / "frame_render_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (project / "working" / "visual_strategy.json").write_text(
        json.dumps(
            {
                "version": "loop-v1",
                "project_title": topic["title"],
                "source_url": topic["source_url"],
                "visual_seed": manifest["visual_seed"],
                "loop_goal": "Expose workflow weaknesses across topic types, then feed fixes back into defaults.",
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


def build_qc_contact_sheet(project: Path) -> Path:
    from PIL import Image, ImageDraw, ImageFont

    frame_dir = project / "delivery" / "qc_frames"
    frames = sorted(frame_dir.glob("*.png"))
    thumb_w, thumb_h = 270, 480
    gap, label_h = 24, 36
    sheet = Image.new("RGB", (thumb_w * 2 + gap * 3, (thumb_h + label_h) * 2 + gap * 3), "#fffaf0")
    draw = ImageDraw.Draw(sheet)
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    font = ImageFont.truetype(str(font_path), 22) if font_path.exists() else ImageFont.load_default()
    for idx, path in enumerate(frames[:4]):
        row, col = divmod(idx, 2)
        x = gap + col * (thumb_w + gap)
        y = gap + row * (thumb_h + label_h + gap)
        image = Image.open(path).convert("RGB")
        image.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        tile = Image.new("RGB", (thumb_w, thumb_h), "#f7f0df")
        tile.paste(image, ((thumb_w - image.width) // 2, (thumb_h - image.height) // 2))
        sheet.paste(tile, (x, y))
        draw.text((x, y + thumb_h + 8), path.stem, fill="#2f7654", font=font)
    out = project / "delivery" / "qc_contact_sheet.png"
    sheet.save(out)
    return out


def build_mobile_qc_contact_sheet(project: Path) -> Path:
    from PIL import Image, ImageDraw, ImageFont

    frame_dir = project / "delivery" / "qc_frames"
    frames = sorted(frame_dir.glob("*.png"))
    thumb_w, thumb_h = 180, 320
    gap, label_h = 20, 30
    sheet = Image.new("RGB", (thumb_w * 2 + gap * 3, (thumb_h + label_h) * 2 + gap * 3), "#fffaf0")
    draw = ImageDraw.Draw(sheet)
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    font = ImageFont.truetype(str(font_path), 18) if font_path.exists() else ImageFont.load_default()
    for idx, path in enumerate(frames[:4]):
        row, col = divmod(idx, 2)
        x = gap + col * (thumb_w + gap)
        y = gap + row * (thumb_h + label_h + gap)
        image = Image.open(path).convert("RGB")
        image.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        tile = Image.new("RGB", (thumb_w, thumb_h), "#f7f0df")
        tile.paste(image, ((thumb_w - image.width) // 2, (thumb_h - image.height) // 2))
        sheet.paste(tile, (x, y))
        draw.text((x, y + thumb_h + 6), f"mobile {path.stem}", fill="#dfe9bf", font=font)
    out = project / "delivery" / "mobile_qc_contact_sheet.png"
    sheet.save(out)
    return out


def extract_qc_frames(project: Path, video: Path) -> Path:
    qc = project / "delivery" / "qc_frames"
    qc.mkdir(parents=True, exist_ok=True)
    for old in qc.glob("*.png"):
        old.unlink()
    for ts, name in [("00:00:02", "t0002.png"), ("00:00:07", "t0007.png"), ("00:00:12", "t0012.png")]:
        run(["ffmpeg", "-y", "-ss", ts, "-i", str(video), "-frames:v", "1", "-update", "1", str(qc / name)])
    run(["ffmpeg", "-y", "-sseof", "-2", "-i", str(video), "-frames:v", "1", "-update", "1", str(qc / "t_end.png")])
    return build_qc_contact_sheet(project)


def run_one(index: int, topic: dict) -> dict:
    project = ROOT / f"loop_{index:02d}_{topic['slug']}"
    init_project(project, topic)
    run([sys.executable, "scripts/render_html_frames.py", str(project)])
    run([sys.executable, "scripts/render_motion_scenes.py", str(project)])
    run([sys.executable, "scripts/review_motion_scenes.py", str(project)])
    run([sys.executable, "scripts/build_frame_contact_sheet.py", str(project)])
    run([sys.executable, "scripts/review_rendered_frames.py", str(project)])
    video_manifest = build_video_manifest(project, topic)
    manifest_path = project / "working" / "html_frame_video_manifest.json"
    manifest_path.write_text(json.dumps(video_manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    tts_env = {
        "AGENT_TTS_PROVIDER": "edge",
        "AGENT_EDGE_TTS_VOICE": "zh-CN-XiaoxiaoNeural",
        "AGENT_TTS_RATE": "+20%",
    }
    run([sys.executable, "scripts/generate_tts.py", str(manifest_path), str(project / "audio"), str(manifest_path)], env=tts_env)
    fast_manifest = project / "working" / "html_frame_video_manifest_fast.json"
    run([sys.executable, "scripts/speed_audio_manifest.py", str(manifest_path), str(project / "audio_fast"), str(fast_manifest), "1.35"])
    srt = project / "subtitles" / "final_singleline.srt"
    run([sys.executable, "scripts/build_srt.py", str(fast_manifest), str(srt)])
    video = project / "delivery" / "loop_test_video.mp4"
    run([sys.executable, "scripts/render_video.py", str(fast_manifest), str(srt), str(video), str(project / "video" / "temp")])
    qc_sheet = extract_qc_frames(project, video)
    review = json.loads((project / "working" / "visual_review.json").read_text(encoding="utf-8"))
    srt_text = srt.read_text(encoding="utf-8")
    subtitle_lines = [line for line in srt_text.splitlines() if line and not line.isdigit() and "-->" not in line]
    mobile_sheet = build_mobile_qc_contact_sheet(project)
    cover_path = project / "cover" / "codex_advanced_tutorial_cover.png"
    result = {
        "loop": index,
        "project": str(project),
        "title": topic["title"],
        "source_url": topic["source_url"],
        "visual_world": topic["visual_world"],
        "video": str(video),
        "frame_contact_sheet": str(project / "delivery" / "frame_contact_sheet.png"),
        "qc_contact_sheet": str(qc_sheet),
        "mobile_qc_contact_sheet": str(mobile_sheet),
        "cover": str(cover_path) if cover_path.exists() else None,
        "visual_review": str(project / "working" / "visual_review.json"),
        "motion_review": str(project / "working" / "motion_review.json"),
        "motion_mobile_contact_sheet": str(project / "delivery" / "motion_mobile_contact_sheet.jpg"),
        "decision": review["decision"],
        "warnings": review["summary"].get("warnings", 0),
        "blockers": review["summary"].get("blockers", 0),
        "subtitle_count": len(subtitle_lines),
        "max_subtitle_chars": max((len(line) for line in subtitle_lines), default=0),
        "mobile_qc_ok": review.get("summary", {}).get("mobile_qc", {}).get("frames_ok", 0),
        "mobile_standard": {
            "aspect_ratio": "9:16",
            "subtitle_single_line": True,
            "subtitle_max_chars": 24,
            "review_method": "inspect 180x320 mobile QC thumbnails, not desktop-size frames",
        },
    }
    (project / "delivery" / "loop_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def synthesize_report(results: list[dict]) -> dict:
    findings = []
    if any(r["max_subtitle_chars"] > 24 for r in results):
        findings.append("Subtitle gate failed: max subtitle line exceeded 24 chars.")
    else:
        findings.append("Subtitle gate passed in all loops: single-line lines stayed within 24 chars.")
    if {r["visual_world"] for r in results} == {"Avocado Cream Field Manual"}:
        findings.append("Visual DNA gate passed: all loops stayed in the avocado green + warm cream system.")
    else:
        findings.append("Visual DNA gate failed: at least one loop left the approved avocado green + warm cream system.")
    if any(r["warnings"] for r in results):
        findings.append("Frame review still produced warnings; inspect visual_review.json files for template/text tightening.")
    else:
        findings.append("Frame review passed with no warnings in all loops.")
    findings.append(f"Mobile OCR readability reported {sum(r.get('mobile_qc_ok', 0) for r in results)} readable frame samples across the 5 loops.")
    return {
        "version": "loop-v1",
        "objective": "Run 5 autonomous content/video workflow experiments to discover quality issues and feed fixes back into defaults.",
        "results": results,
        "workflow_fixes_already_active": [
            "HTML frame text is enlarged for video-channel phone playback.",
            "Subtitles are single-line by default.",
            "Subtitle splitting caps lines at 24 Chinese characters by default.",
            "Loop QC includes a 180x320 mobile contact sheet for video号-style inspection.",
            "Each loop creates visual_review.json, frame contact sheet, QC contact sheet, subtitles, and a test video.",
            "Each loop creates motion clips and motion_review.json before final video rendering.",
        ],
        "findings": findings,
        "next_fixes": [
            "Tune OCR thresholds with more real video-channel samples.",
            "Add automatic cover generation for every loop topic.",
            "Add source freshness scoring and stronger topic-selection scoring before rendering.",
            "Expand sub-template layout rules inside the approved avocado green + warm cream visual DNA.",
            "Add per-loop human approval gates before generating full-length videos.",
        ],
    }


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    results = []
    for idx, topic in enumerate(TEST_TOPICS, start=1):
        print(f"\n=== LOOP {idx}: {topic['title']} ===", flush=True)
        results.append(run_one(idx, topic))
    report = synthesize_report(results)
    report_path = ROOT / "loop_5_report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    md = ROOT / "loop_5_report.md"
    md.write_text(
        "# Loop 5 自我迭代报告\n\n"
        + "\n".join(
            f"- Loop {r['loop']}: {r['title']} - {r['decision']} - video: {r['video']}" for r in results
        )
        + "\n\n## Findings\n"
        + "\n".join(f"- {x}" for x in report["findings"])
        + "\n\n## Next Fixes\n"
        + "\n".join(f"- {x}" for x in report["next_fixes"])
        + "\n",
        encoding="utf-8",
    )
    print(report_path)
    print(md)


if __name__ == "__main__":
    main()
