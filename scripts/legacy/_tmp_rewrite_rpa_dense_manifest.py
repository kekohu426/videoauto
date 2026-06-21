#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1] / "projects" / "rpa_is_dead_codex"
MANIFEST = PROJECT / "working" / "frame_render_manifest.json"

UPDATES = {
    1: {
        "screen_text": "RPA 没死在工具，而是输在入口",
        "must_show_text": [
            "旧入口：点按钮、录路径",
            "新入口：说目标、给约束",
            "关键差异：能否读上下文",
            "分水岭：能否自己检查结果",
            "结论：脚本退后，Agent 上桌",
        ],
        "display_note": "这不是情绪判断，而是自动化入口正在迁移",
    },
    2: {
        "screen_text": "同样叫自动化，底层逻辑换了",
        "must_show_text": [
            "旧做法：点击按钮",
            "旧做法：录制路径",
            "旧做法：页面一变就脆",
            "新做法：描述目标",
            "新做法：读取上下文",
            "新做法：失败后自我修正",
            "新做法：把任务跑到交付",
        ],
        "display_note": "差别不在速度，而在能不能处理变化",
    },
    3: {
        "screen_text": "旧 RPA 为什么脆",
        "must_show_text": [
            "页面一改：入口变了",
            "按钮一换：动作挂了",
            "流程多一步：异常没人判断",
            "维护成本：越用越重",
            "本质：只记路径，不懂目标",
        ],
        "display_note": "不是执行慢，是缺少判断能力",
    },
    4: {
        "screen_text": "Codex 的强，是闭环能力",
        "must_show_text": [
            "目标：你告诉它完成什么",
            "执行：读文件、改代码",
            "验证：跑测试、看错误",
            "修正：根据反馈再来一轮",
            "交付：直到结果可检查",
        ],
        "display_note": "从按步骤做，变成围绕目标推进",
    },
    5: {
        "screen_text": "自动化层级正在上移",
        "must_show_text": [
            "第 1 层：自动化操作",
            "第 2 层：自动化任务",
            "第 3 层：自动化工作流",
            "以前替代手，现在替代一段流程",
            "判断标准：有没有验收闭环",
        ],
        "display_note": "自动化不再只发生在鼠标键盘层",
    },
    6: {
        "screen_text": "它们不是同一种工具",
        "must_show_text": [
            "RPA：固定页面",
            "RPA：固定流程",
            "RPA：固定规则",
            "Codex：变化需求",
            "Codex：上下文判断",
            "Codex：持续迭代",
            "Codex：结果导向",
        ],
        "display_note": "拿 RPA 的尺子看 Codex，会低估 Agent",
    },
    7: {
        "screen_text": "被替代的，是只会照做的自动化",
        "must_show_text": [
            "还会留下：稳定重复流程",
            "正在贬值：脆弱脚本维护",
            "快速增长：Agent 工作台",
            "关键能力：把目标拆成步骤",
            "最终价值：交付可验证结果",
        ],
        "display_note": "未来更贵的不是脚本本身，而是流程设计能力",
    },
    8: {
        "screen_text": "别只学工具，要学拆任务",
        "must_show_text": [
            "目标：到底要交付什么",
            "输入：需要哪些资料和权限",
            "步骤：先做什么后做什么",
            "约束：不能碰哪些边界",
            "检查点：怎么判断做对了",
            "验收标准：什么叫完成",
        ],
        "display_note": "会拆任务的人，才真正吃到 Agent 红利",
    },
    9: {
        "screen_text": "RPA 退到后层，AI Agent 站到前台",
        "must_show_text": [
            "RPA：适合稳定后台流程",
            "Codex：适合复杂知识工作",
            "AI Agent：负责理解目标",
            "人：负责判断边界和验收",
            "新护城河：会设计工作流",
        ],
        "display_note": "不是所有 RPA 都消失，而是主角变了",
    },
    10: {
        "screen_text": "更多 AI 干货，关注娇姐姐玩AI",
        "must_show_text": [
            "今天的判断：自动化入口变了",
            "核心能力：目标拆解 + 检查反馈",
            "下一步：用 Agent 重做工作流",
            "关注公众号：娇姐话AI圈",
        ],
        "display_note": "别只问能不能自动化，要问能不能形成闭环",
    },
}


def main() -> None:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for frame in data["frames"]:
        update = UPDATES.get(int(frame["scene_id"]))
        if update:
            frame.update(update)
    MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
