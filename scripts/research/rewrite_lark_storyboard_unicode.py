#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any


RECORD_FIELDS = [
    "分镜",
    "状态",
    "生成时间",
    "修改意见",
    "章节",
    "标题",
    "口播稿",
    "画面任务",
    "屏幕文字",
    "必须出现",
    "模板族",
    "模板变体",
    "手机端注意",
    "音频路径",
]


def first_json(text: str) -> dict[str, Any]:
    start = text.find("{")
    if start < 0:
        raise ValueError(text[:500])
    depth = 0
    in_string = False
    escape = False
    for idx, ch in enumerate(text[start:], start):
        if in_string:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return json.loads(text[start : idx + 1])
    raise ValueError(text[:500])


def run_lark(args: list[str]) -> dict[str, Any]:
    exe = shutil.which("lark-cli")
    if not exe:
        raise RuntimeError("lark-cli not found")
    env = os.environ.copy()
    env.pop("OPENCLAW_HOME", None)
    proc = subprocess.run(
        [exe, *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "lark-cli failed\n"
            f"command: lark-cli {' '.join(args)}\n"
            f"stdout: {proc.stdout}\n"
            f"stderr: {proc.stderr}"
        )
    return first_json(proc.stdout)


def delete_existing(base_token: str, table_id: str) -> list[str]:
    result = run_lark(
        [
            "base",
            "+record-list",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--limit",
            "200",
            "--format",
            "json",
            "--as",
            "user",
        ]
    )
    record_ids = result.get("data", {}).get("record_id_list") or []
    if record_ids:
        run_lark(
            [
                "base",
                "+record-delete",
                "--base-token",
                base_token,
                "--table-id",
                table_id,
                "--json",
                json.dumps({"record_id_list": record_ids}, ensure_ascii=False),
                "--yes",
                "--as",
                "user",
            ]
        )
    return record_ids


def scene_rows(project: Path) -> list[list[Any]]:
    manifest = json.loads((project / "working" / "scene_manifest.json").read_text(encoding="utf-8"))
    frame_path = project / "working" / "frame_render_manifest.json"
    frames = {}
    if frame_path.exists():
        frame_data = json.loads(frame_path.read_text(encoding="utf-8"))
        frames = {int(f["scene_id"]): f for f in frame_data.get("frames", [])}
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rows: list[list[Any]] = []
    for scene in manifest.get("scenes", []):
        sid = int(scene.get("scene_id") or len(rows) + 1)
        frame = frames.get(sid, {})
        rows.append(
            [
                f"{sid:02d}",
                "待审核",
                generated_at,
                "",
                scene.get("chapter") or "",
                scene.get("title") or frame.get("scene_title") or f"Scene {sid:02d}",
                scene.get("voiceover") or "",
                scene.get("visual_task") or scene.get("visual_goal") or "",
                scene.get("screen_text") or scene.get("core_idea") or "",
                "\n".join(str(x) for x in scene.get("must_show_text") or scene.get("must_keep_info") or []),
                frame.get("template_family") or scene.get("frame_type") or scene.get("frame_role") or "",
                frame.get("template_variant") or "",
                scene.get("mobile_readability_notes") or "",
                "",
            ]
        )
    return rows


def create_records(base_token: str, table_id: str, rows: list[list[Any]]) -> list[str]:
    result = run_lark(
        [
            "base",
            "+record-batch-create",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--json",
            json.dumps({"fields": RECORD_FIELDS, "rows": rows}, ensure_ascii=False),
            "--as",
            "user",
        ]
    )
    record_ids = result.get("data", {}).get("record_id_list") or []
    if not record_ids:
        records = result.get("data", {}).get("records") or result.get("data", {}).get("data") or []
        record_ids = [r.get("record_id") or r.get("id") for r in records if r.get("record_id") or r.get("id")]
    return record_ids


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--base-token", required=True)
    parser.add_argument("--table-id", required=True)
    args = parser.parse_args()
    project = Path(args.project_dir).resolve()
    deleted = delete_existing(args.base_token, args.table_id)
    rows = scene_rows(project)
    record_ids = create_records(args.base_token, args.table_id, rows)
    payload = {
        "base_token": args.base_token,
        "table_id": args.table_id,
        "table_name": "分镜审核 - AI视频Agent工作流",
        "base_url": f"https://fcnfwx5opw7x.feishu.cn/base/{args.base_token}?table={args.table_id}",
        "project_dir": str(project),
        "deleted_count": len(deleted),
        "record_count": len(record_ids),
        "records": [{"scene_id": i + 1, "record_id": rid} for i, rid in enumerate(record_ids)],
    }
    out = project / "working" / "lark_storyboard_table.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
