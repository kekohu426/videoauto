#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any


STATUS_PENDING = "待审核"
STATUS_REVISION = "需修改"
STATUS_APPROVED = "已通过"

STATUS_OPTIONS = [
    {"name": STATUS_PENDING, "hue": "Blue", "lightness": "Lighter"},
    {"name": STATUS_REVISION, "hue": "Orange", "lightness": "Light"},
    {"name": STATUS_APPROVED, "hue": "Green", "lightness": "Light"},
]

BASE_FIELDS = [
    {"type": "text", "name": "分镜"},
    {"type": "select", "name": "状态", "multiple": False, "options": STATUS_OPTIONS},
    {"type": "text", "name": "修改意见"},
    {"type": "text", "name": "口播稿"},
    {"type": "attachment", "name": "画面图片"},
    {"type": "attachment", "name": "画面动效视频"},
    {"type": "text", "name": "标题"},
    {"type": "text", "name": "画面任务"},
    {"type": "text", "name": "屏幕文字"},
    {"type": "text", "name": "必须出现"},
    {"type": "text", "name": "页面类型"},
    {"type": "text", "name": "模板变体"},
    {"type": "text", "name": "截图价值"},
    {"type": "text", "name": "手机端注意"},
    {"type": "text", "name": "静态图本地路径"},
    {"type": "text", "name": "动效视频本地路径"},
    {"type": "text", "name": "HTML路径"},
    {"type": "datetime", "name": "生成时间", "style": {"format": "yyyy-MM-dd HH:mm"}},
]

RECORD_FIELDS = [
    "分镜",
    "状态",
    "修改意见",
    "口播稿",
    "标题",
    "画面任务",
    "屏幕文字",
    "必须出现",
    "页面类型",
    "模板变体",
    "截图价值",
    "手机端注意",
    "静态图本地路径",
    "动效视频本地路径",
    "HTML路径",
    "生成时间",
]

VISIBLE_FIELDS = [
    "分镜",
    "状态",
    "修改意见",
    "口播稿",
    "画面图片",
    "画面动效视频",
    "标题",
    "画面任务",
    "屏幕文字",
    "必须出现",
    "页面类型",
    "模板变体",
    "截图价值",
    "手机端注意",
    "生成时间",
]


def first_json(text: str) -> dict[str, Any]:
    start = text.find("{")
    if start < 0:
        raise ValueError(f"No JSON object found in CLI output: {text[:500]}")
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
    raise ValueError(f"Incomplete JSON object in CLI output: {text[:500]}")


def run_lark(args: list[str]) -> dict[str, Any]:
    exe = shutil.which("lark-cli")
    if not exe:
        raise RuntimeError("lark-cli not found in PATH")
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
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "lark-cli failed\n"
            f"command: lark-cli {' '.join(args)}\n"
            f"stdout: {proc.stdout}\n"
            f"stderr: {proc.stderr}"
        )
    return first_json(proc.stdout)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def text_join(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return "\n".join(str(item) for item in value if item is not None)
    return str(value)


def resolve_path(raw: str | None, base: Path) -> Path | None:
    if not raw:
        return None
    path = Path(raw)
    if path.is_absolute():
        return path
    return (base / path).resolve()


def manifest_path(project: Path) -> Path:
    for candidate in [
        project / "working" / "scene_manifest.json",
        project / "delivery" / "scene_manifest.json",
    ]:
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"Missing scene manifest under {project}")


def load_optional_map(project: Path, rel: str, key: str) -> dict[int, dict[str, Any]]:
    path = project / rel
    if not path.exists():
        return {}
    data = read_json(path)
    items = data.get("frames") or data.get("rendered") or []
    out: dict[int, dict[str, Any]] = {}
    for item in items:
        if key in item:
            out[int(item[key])] = item
        elif "scene_id" in item:
            out[int(item["scene_id"])] = item
    return out


def create_table(base_token: str, table_name: str) -> str:
    result = run_lark(
        [
            "base",
            "+table-create",
            "--base-token",
            base_token,
            "--name",
            table_name,
            "--fields",
            json.dumps(BASE_FIELDS, ensure_ascii=False),
            "--as",
            "user",
        ]
    )
    data = result.get("data", {})
    table = data.get("table") or data.get("table_info") or data
    table_id = table.get("table_id") or table.get("id")
    if not table_id:
        raise RuntimeError(f"Could not read created table id: {result}")
    return str(table_id)


def ensure_table_name(base_token: str, table_id: str, table_name: str) -> None:
    run_lark(
        [
            "base",
            "+table-update",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--name",
            table_name,
            "--as",
            "user",
        ]
    )


def field_list(base_token: str, table_id: str) -> list[dict[str, Any]]:
    data = run_lark(
        [
            "base",
            "+field-list",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--as",
            "user",
        ]
    )
    return data.get("data", {}).get("fields", [])


def view_list(base_token: str, table_id: str) -> list[dict[str, Any]]:
    data = run_lark(
        [
            "base",
            "+view-list",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--as",
            "user",
        ]
    )
    return data.get("data", {}).get("views", [])


def create_field(base_token: str, table_id: str, payload: dict[str, Any]) -> None:
    run_lark(
        [
            "base",
            "+field-create",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--json",
            json.dumps(payload, ensure_ascii=False),
            "--as",
            "user",
        ]
    )


def update_field(base_token: str, table_id: str, field_id: str, payload: dict[str, Any]) -> None:
    try:
        run_lark(
            [
                "base",
                "+field-update",
                "--base-token",
                base_token,
                "--table-id",
                table_id,
                "--field-id",
                field_id,
                "--json",
                json.dumps(payload, ensure_ascii=False),
                "--yes",
                "--as",
                "user",
            ]
        )
    except RuntimeError as exc:
        if "no operation produced" in str(exc):
            return
        raise


def ensure_schema(base_token: str, table_id: str, table_name: str) -> dict[str, str]:
    ensure_table_name(base_token, table_id, table_name)
    fields = field_list(base_token, table_id)
    by_name = {field["name"]: field for field in fields}
    by_type: dict[str, list[dict[str, Any]]] = {}
    for field in fields:
        by_type.setdefault(field.get("type", ""), []).append(field)
    desired = {field["name"] for field in BASE_FIELDS}

    for payload in BASE_FIELDS:
        if payload["name"] in by_name:
            continue
        reusable = [
            field for field in by_type.get(payload["type"], [])
            if field.get("name") not in desired
        ]
        if reusable:
            update_field(base_token, table_id, reusable[0]["id"], payload)
        else:
            create_field(base_token, table_id, payload)
        fields = field_list(base_token, table_id)
        by_name = {field["name"]: field for field in fields}

    return {field["name"]: field["id"] for field in field_list(base_token, table_id)}


def set_default_view_order(base_token: str, table_id: str) -> None:
    views = view_list(base_token, table_id)
    if not views:
        return
    view_id = views[0].get("id") or views[0].get("view_id") or views[0].get("name")
    if not view_id:
        return
    run_lark(
        [
            "base",
            "+view-set-visible-fields",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--view-id",
            str(view_id),
            "--json",
            json.dumps({"visible_fields": VISIBLE_FIELDS}, ensure_ascii=False),
            "--as",
            "user",
        ]
    )


def scene_rows(project: Path) -> tuple[list[list[Any]], list[dict[str, Any]], dict[str, Any]]:
    scene_path = manifest_path(project)
    manifest = read_json(scene_path)
    frame_map = load_optional_map(project, "working/frame_render_manifest.json", "scene_id")
    html_map = load_optional_map(project, "html_frames/index.json", "scene_id")
    motion_map = load_optional_map(project, "video/motion_scenes/index.json", "scene_id")
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows: list[list[Any]] = []
    assets: list[dict[str, Any]] = []
    for scene in manifest.get("scenes", []):
        sid = int(scene.get("scene_id") or len(rows) + 1)
        frame = frame_map.get(sid, {})
        html = html_map.get(sid, {})
        motion = motion_map.get(sid, {})
        image_path = (
            resolve_path(scene.get("image"), scene_path.parent)
            or project / "images" / "html_frames" / f"scene{sid:02d}.png"
        )
        motion_path = (
            resolve_path(scene.get("motion_video"), scene_path.parent)
            or resolve_path(motion.get("motion_video"), project)
            or project / "video" / "motion_scenes" / f"scene{sid:02d}_motion.mp4"
        )
        html_path = (
            resolve_path(html.get("html"), project)
            if html.get("html")
            else project / "html_frames" / f"scene{sid:02d}.html"
        )
        rows.append(
            [
                f"{sid:02d}",
                STATUS_PENDING,
                "",
                scene.get("voiceover") or scene.get("subtitle_text") or "",
                scene.get("title") or scene.get("scene_title") or f"Scene {sid:02d}",
                scene.get("visual_task") or scene.get("visual_goal") or "",
                scene.get("screen_text") or scene.get("core_idea") or "",
                text_join(scene.get("must_show_text") or scene.get("must_keep_info")),
                frame.get("creative_page_type") or frame.get("template_family") or scene.get("frame_type") or "",
                frame.get("layout_variant") or frame.get("template_variant") or "",
                scene.get("screenshot_reason") or "",
                scene.get("mobile_readability_notes") or scene.get("mobile_notes") or "",
                str(image_path) if image_path.exists() else "",
                str(motion_path) if motion_path.exists() else "",
                str(html_path) if html_path.exists() else "",
                generated_at,
            ]
        )
        assets.append({"scene_id": sid, "image": image_path, "motion": motion_path})
    return rows, assets, manifest


def create_records(base_token: str, table_id: str, rows: list[list[Any]]) -> list[str]:
    body = {"fields": RECORD_FIELDS, "rows": rows}
    result = run_lark(
        [
            "base",
            "+record-batch-create",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--json",
            json.dumps(body, ensure_ascii=False),
            "--as",
            "user",
        ]
    )
    record_ids = result.get("data", {}).get("record_id_list") or []
    if not record_ids:
        records = result.get("data", {}).get("records") or result.get("data", {}).get("data") or []
        for record in records:
            rid = record.get("record_id") or record.get("id")
            if rid:
                record_ids.append(rid)
    if len(record_ids) != len(rows):
        raise RuntimeError(f"Expected {len(rows)} record IDs, got {len(record_ids)}: {result}")
    return record_ids


def upsert_record(base_token: str, table_id: str, row: list[Any], record_id: str | None = None) -> str:
    payload = {field: value for field, value in zip(RECORD_FIELDS, row)}
    args = [
        "base",
        "+record-upsert",
        "--base-token",
        base_token,
        "--table-id",
        table_id,
        "--json",
        json.dumps(payload, ensure_ascii=False),
        "--as",
        "user",
    ]
    if record_id:
        args.extend(["--record-id", record_id])
    result = run_lark(args)
    data = result.get("data", {})
    record_ids = data.get("record_id_list") or []
    if record_ids:
        return str(record_ids[0])
    record = data.get("record") or data.get("record_info") or data
    record_ids = record.get("record_id_list") or []
    if record_ids:
        return str(record_ids[0])
    rid = record.get("record_id") or record.get("id")
    if not rid and record_id:
        rid = record_id
    if not rid:
        raise RuntimeError(f"Could not read upserted record id: {result}")
    return str(rid)


def existing_record_ids(base_token: str, table_id: str) -> dict[str, str]:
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
    data = result.get("data", {})
    fields = data.get("fields") or []
    rows = data.get("data") or []
    record_ids = data.get("record_id_list") or []
    try:
        scene_col = fields.index("分镜")
    except ValueError:
        return {}
    out: dict[str, str] = {}
    for record_id, row in zip(record_ids, rows):
        if scene_col < len(row) and row[scene_col]:
            out[str(row[scene_col]).zfill(2)] = record_id
    return out


def upsert_records_by_scene(base_token: str, table_id: str, rows: list[list[Any]]) -> list[str]:
    by_scene = existing_record_ids(base_token, table_id)
    record_ids: list[str] = []
    for row in rows:
        scene_key = str(row[0]).zfill(2)
        record_ids.append(upsert_record(base_token, table_id, row, by_scene.get(scene_key)))
    return record_ids


def cli_file_path(file_path: Path) -> str:
    resolved = file_path.resolve()
    cwd = Path.cwd().resolve()
    try:
        return str(resolved.relative_to(cwd))
    except ValueError:
        return str(resolved)


def upload_attachment(
    base_token: str,
    table_id: str,
    record_id: str,
    field_id: str,
    file_path: Path,
) -> dict[str, Any] | None:
    if not file_path or not file_path.exists():
        return None
    return run_lark(
        [
            "base",
            "+record-upload-attachment",
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--record-id",
            record_id,
            "--field-id",
            field_id,
            "--file",
            cli_file_path(file_path),
            "--as",
            "user",
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--base-token", required=True)
    parser.add_argument("--table-id")
    parser.add_argument("--table-name")
    parser.add_argument("--skip-attachments", action="store_true")
    parser.add_argument("--attach-existing", action="store_true")
    parser.add_argument("--upsert-existing", action="store_true")
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    title = project.name
    try:
        manifest = read_json(manifest_path(project))
        title = manifest.get("project_title") or title
    except Exception:
        manifest = {}
    table_name = args.table_name or f"分镜审核 - {title}"
    table_id = args.table_id or create_table(args.base_token, table_name)
    fields = ensure_schema(args.base_token, table_id, table_name)
    set_default_view_order(args.base_token, table_id)

    rows, assets, manifest = scene_rows(project)
    if args.upsert_existing:
        record_ids = upsert_records_by_scene(args.base_token, table_id, rows)
    elif args.attach_existing:
        by_scene = existing_record_ids(args.base_token, table_id)
        record_ids = []
        missing = []
        for asset in assets:
            key = f"{asset['scene_id']:02d}"
            record_id = by_scene.get(key)
            if record_id:
                record_ids.append(record_id)
            else:
                missing.append(key)
        if missing:
            raise RuntimeError(f"Missing existing records for scenes: {', '.join(missing)}")
    else:
        record_ids = create_records(args.base_token, table_id, rows)

    uploaded: list[dict[str, Any]] = []
    if not args.skip_attachments:
        image_field = fields["画面图片"]
        motion_field = fields["画面动效视频"]
        for record_id, asset in zip(record_ids, assets):
            image_result = upload_attachment(args.base_token, table_id, record_id, image_field, asset["image"])
            motion_result = upload_attachment(args.base_token, table_id, record_id, motion_field, asset["motion"])
            uploaded.append(
                {
                    "scene_id": asset["scene_id"],
                    "record_id": record_id,
                    "image": str(asset["image"]),
                    "motion": str(asset["motion"]),
                    "image_uploaded": image_result is not None,
                    "motion_uploaded": motion_result is not None,
                }
            )

    out = project / "working" / "lark_storyboard_table.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "base_token": args.base_token,
        "table_id": table_id,
        "table_name": table_name,
        "base_url": f"https://fcnfwx5opw7x.feishu.cn/base/{args.base_token}?table={table_id}",
        "project_title": manifest.get("project_title"),
        "project_dir": str(project),
        "review_gate": {
            "enabled": True,
            "pass_status": STATUS_APPROVED,
            "must_pass_before": ["generate-audio", "build-subtitles", "render-publish"],
        },
        "record_count": len(record_ids),
        "records": [{"scene_id": assets[i]["scene_id"], "record_id": rid} for i, rid in enumerate(record_ids)],
        "uploaded": uploaded,
        "field_ids": fields,
    }
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
