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


FIELD_SCENE = "分镜"
FIELD_STATUS = "状态"
FIELD_COMMENT = "修改意见"
REQUIRED_FIELDS = [FIELD_SCENE, FIELD_STATUS, FIELD_COMMENT]
PASS_STATUS = "已通过"
MISSING_ROW_STATUS = "缺少飞书审核行"

# Read-only compatibility for tables created before the encoding fix.
LEGACY_FIELD_ALIASES = {
    FIELD_SCENE: ["鍒嗛暅"],
    FIELD_STATUS: ["鐘舵€?"],
    FIELD_COMMENT: ["淇敼鎰忚"],
}
LEGACY_STATUS_ALIASES = {
    "宸查€氳繃": PASS_STATUS,
    "寰呭鏍?": "待审核",
    "闇€淇敼": "需修改",
}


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


def normalize_status(value: Any) -> str:
    if isinstance(value, list):
        raw = str(value[0]).strip() if value else ""
    else:
        raw = str(value or "").strip()
    return LEGACY_STATUS_ALIASES.get(raw, raw)


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return "；".join(str(x) for x in value if x is not None)
    return str(value).strip()


def load_scene_count(project: Path) -> int | None:
    for path in [project / "working" / "scene_manifest.json", project / "delivery" / "scene_manifest.json"]:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            return len(data.get("scenes", []))
    return None


def fetch_records(base_token: str, table_id: str) -> dict[str, Any]:
    args = [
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
    for field in REQUIRED_FIELDS:
        args.extend(["--field-id", field])
    return run_lark(args)


def resolve_field_indices(fields: list[str]) -> tuple[dict[str, int], list[str]]:
    indices: dict[str, int] = {}
    legacy_used: list[str] = []
    for field in REQUIRED_FIELDS:
        candidates = [field, *LEGACY_FIELD_ALIASES.get(field, [])]
        for candidate in candidates:
            if candidate in fields:
                indices[field] = fields.index(candidate)
                if candidate != field:
                    legacy_used.append(candidate)
                break
    return indices, legacy_used


def missing_field_error(missing_fields: list[str], fields: list[str], legacy_used: list[str]) -> RuntimeError:
    legacy_hint = ""
    legacy_hits = [field for aliases in LEGACY_FIELD_ALIASES.values() for field in aliases if field in fields]
    if legacy_hits or legacy_used:
        legacy_hint = (
            "\nDetected legacy mojibake fields. Please recreate or update the Lark review table "
            "so new fields use readable Chinese names."
        )
    return RuntimeError(
        "Missing required Lark review fields: "
        f"{', '.join(missing_fields)}\n"
        f"Current fields: {', '.join(fields) if fields else '(none)'}"
        f"{legacy_hint}"
    )


def build_feedback(project: Path, base_token: str, table_id: str) -> dict[str, Any]:
    result = fetch_records(base_token, table_id)
    data = result.get("data", {})
    fields = data.get("fields") or []
    rows = data.get("data") or []
    record_ids = data.get("record_id_list") or []
    indices, legacy_used = resolve_field_indices(fields)
    missing_fields = [field for field in REQUIRED_FIELDS if field not in indices]
    if missing_fields:
        raise missing_field_error(missing_fields, fields, legacy_used)

    items: list[dict[str, Any]] = []
    blocked: list[dict[str, Any]] = []
    pass_count = 0
    for record_id, row in zip(record_ids, rows):
        scene = normalize_text(row[indices[FIELD_SCENE]]).zfill(2)
        status = normalize_status(row[indices[FIELD_STATUS]])
        comment = normalize_text(row[indices[FIELD_COMMENT]])
        item = {
            "scene": scene,
            "scene_id": int(scene) if scene.isdigit() else scene,
            "record_id": record_id,
            "status": status,
            "comment": comment,
            "needs_revision": status != PASS_STATUS,
        }
        items.append(item)
        if status == PASS_STATUS:
            pass_count += 1
        else:
            blocked.append(item)

    scene_count = load_scene_count(project)
    expected_count = scene_count or len(items)
    missing_scene_rows = []
    if scene_count:
        existing = {item["scene"] for item in items}
        missing_scene_rows = [f"{idx:02d}" for idx in range(1, scene_count + 1) if f"{idx:02d}" not in existing]
        for scene in missing_scene_rows:
            blocked.append(
                {
                    "scene": scene,
                    "scene_id": int(scene),
                    "record_id": None,
                    "status": MISSING_ROW_STATUS,
                    "comment": "",
                    "needs_revision": True,
                }
            )

    decision = "pass" if not blocked and len(items) >= expected_count else "blocked"
    return {
        "version": "lark-review-v3",
        "synced_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "project_dir": str(project),
        "base_token": base_token,
        "table_id": table_id,
        "base_url": f"https://fcnfwx5opw7x.feishu.cn/base/{base_token}?table={table_id}",
        "required_fields": REQUIRED_FIELDS,
        "legacy_fields_used": legacy_used,
        "pass_status": PASS_STATUS,
        "decision": decision,
        "summary": {
            "expected_scenes": expected_count,
            "records": len(items),
            "passed": pass_count,
            "blocked": len(blocked),
            "missing_scene_rows": missing_scene_rows,
        },
        "items": items,
        "blocked": blocked,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--base-token", required=True)
    parser.add_argument("--table-id", required=True)
    parser.add_argument("--require-pass", action="store_true")
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    feedback = build_feedback(project, args.base_token, args.table_id)
    out = project / "working" / "review_feedback.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(feedback, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(feedback, ensure_ascii=False, indent=2))
    if args.require_pass and feedback["decision"] != "pass":
        blocked = feedback.get("blocked", [])
        print(f"Lark review gate blocked: {len(blocked)} scene(s) not approved.", flush=True)
        raise SystemExit(3)


if __name__ == "__main__":
    main()
