#!/usr/bin/env python3
import json
import os
import shutil
import subprocess


BASE_TOKEN = "UiiFbJ8UBaKuHVsqmvLczBBpnIg"
TABLE_ID = "tblXlEYubc8iFnUH"


def main() -> None:
    exe = shutil.which("lark-cli")
    if not exe:
        raise RuntimeError("lark-cli not found")
    env = os.environ.copy()
    env.pop("OPENCLAW_HOME", None)
    payload = {
        "分镜": "测试",
        "状态": "待审核",
        "章节": "中文测试章节",
        "标题": "中文测试标题",
        "口播稿": "这是一条中文测试，不应该变成问号。",
        "画面任务": "测试飞书中文写入",
        "屏幕文字": "中文正常",
        "必须出现": "中文\nAI 视频",
        "模板族": "Hero",
        "模板变体": "C",
        "手机端注意": "大字清晰",
    }
    proc = subprocess.run(
        [
            exe,
            "base",
            "+record-upsert",
            "--base-token",
            BASE_TOKEN,
            "--table-id",
            TABLE_ID,
            "--json",
            json.dumps(payload, ensure_ascii=False),
            "--as",
            "user",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        check=False,
    )
    print(proc.stdout)
    print(proc.stderr)
    raise SystemExit(proc.returncode)


if __name__ == "__main__":
    main()
