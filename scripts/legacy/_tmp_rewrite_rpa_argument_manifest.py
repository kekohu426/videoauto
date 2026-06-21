#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1] / "projects" / "rpa_is_dead_codex"
MANIFEST = PROJECT / "working" / "frame_render_manifest.json"

SCENES = {
    1: {
        "scene_title": "开场判断",
        "screen_text": "RPA 不是立刻消失，而是主角位置变了",
        "display_note": "今天说“RPA 已经死了”，不是说所有 RPA 工具明天都没人用，而是说自动化的主入口，正在从脚本转向 Agent。",
        "must_show_text": [
            "RPA 还会留在稳定后台流程里",
            "但新工作越来越不适合录路径",
            "Codex 代表的是目标驱动的自动化",
            "真正变化：人不再只教机器点哪里",
        ],
    },
    2: {
        "scene_title": "旧自动化的边界",
        "screen_text": "传统 RPA 擅长重复，但害怕变化",
        "display_note": "它最强的地方，是把固定动作重复做；它最脆的地方，也是只能按固定动作做。",
        "must_show_text": [
            "页面结构一变，脚本就可能失效",
            "业务流程多一步，就需要人工维护",
            "异常场景没人判断，只能停下来",
            "所以问题不是慢，而是不够会判断",
        ],
    },
    3: {
        "scene_title": "为什么说 Codex 强",
        "screen_text": "Codex 自动化的不是动作，而是一段任务",
        "display_note": "你不是告诉它点哪个按钮，而是告诉它目标、约束和验收标准，它会围绕结果自己推进。",
        "must_show_text": [
            "它能读项目上下文",
            "它能修改文件并运行命令",
            "它能根据错误继续修正",
            "强点：把任务推进到可验收结果",
        ],
    },
    4: {
        "scene_title": "核心差异",
        "screen_text": "从“照着路径走”，变成“围绕目标闭环”",
        "display_note": "这就是 RPA 和 Agent 最大的分水岭：一个执行步骤，一个理解任务并反复校正。",
        "must_show_text": [
            "目标：先知道要交付什么",
            "执行：拆步骤、用工具、改内容",
            "验证：跑测试、看反馈、再修正",
            "判断：没有闭环，就只是高级脚本",
        ],
    },
    5: {
        "scene_title": "自动化层级",
        "screen_text": "自动化正在从操作层，上移到工作流层",
        "display_note": "以前自动化替代的是手，现在更有价值的自动化，是替你推进一段完整工作。",
        "must_show_text": [
            "第一层：自动化点击和复制",
            "第二层：自动化一个明确任务",
            "第三层：自动化一条工作流",
            "判断标准：有没有反馈和验收",
        ],
    },
    6: {
        "scene_title": "不要用旧尺子看新工具",
        "screen_text": "拿 RPA 的尺子看 Codex，会低估 Agent",
        "display_note": "如果只问它能不能模拟鼠标键盘，就会错过它真正的价值：理解上下文、规划步骤、检查结果。",
        "must_show_text": [
            "RPA 的核心是稳定执行",
            "Codex 的核心是目标推进",
            "Agent 的价值在于处理中间变化",
            "比较对象错了，判断就会偏",
        ],
    },
    7: {
        "scene_title": "真正被替代的是什么",
        "screen_text": "被替代的不是所有 RPA，而是脆弱脚本思维",
        "display_note": "未来不是没有自动化，而是自动化会越来越像一个能协作的工作台，而不是一段只能照做的脚本。",
        "must_show_text": [
            "稳定重复流程仍然有价值",
            "只会录路径的方案会贬值",
            "会拆任务的人会更重要",
            "流程设计能力会变成护城河",
        ],
    },
    8: {
        "scene_title": "普通人怎么用",
        "screen_text": "别只学工具按钮，要学会拆任务",
        "display_note": "AI Agent 的门槛，不是会不会写 prompt，而是能不能把一个模糊目标拆成可执行、可检查的步骤。",
        "must_show_text": [
            "目标：到底要交付什么",
            "资料：需要哪些输入和权限",
            "约束：哪些边界不能碰",
            "验收：什么结果才算完成",
        ],
    },
    9: {
        "scene_title": "结论",
        "screen_text": "RPA 退到后层，AI Agent 站到前台",
        "display_note": "以后真正值钱的，不是会不会写一个自动化脚本，而是能不能设计一条能自己校正的工作流。",
        "must_show_text": [
            "RPA：适合稳定后台流程",
            "Codex：适合复杂知识工作",
            "人：负责判断边界和验收",
            "新护城河：会设计工作流",
        ],
    },
    10: {
        "scene_title": "片尾",
        "screen_text": "别只问能不能自动化，要问能不能形成闭环",
        "display_note": "如果你也在用 AI 改造工作流，真正要练的，是目标拆解、过程检查和复盘迭代。",
        "must_show_text": [
            "今天的判断：自动化入口变了",
            "核心能力：目标拆解 + 检查反馈",
            "下一步：用 Agent 重做工作流",
            "关注公众号：娇姐话AI圈",
        ],
    },
}


def main() -> None:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for frame in data["frames"]:
        update = SCENES[int(frame["scene_id"])]
        frame.update(update)
        frame["creative_page_type"] = "Method Notebook"
        frame["template_family"] = "Argument Card"
        frame["template_variant"] = "A"
        frame["motion_family"] = "Argument Card"
        frame["motion_recipe"] = "staggered-reveal"
        frame["screenshot_worthy"] = True
    MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
