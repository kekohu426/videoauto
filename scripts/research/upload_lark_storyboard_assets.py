#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any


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


def field_ids(base_token: str, table_id: str) -> dict[str, str]:
    result = run_lark(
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
    return {field["name"]: field["id"] for field in result.get("data", {}).get("fields", [])}


def cli_file_path(file_path: Path) -> str:
    resolved = file_path.resolve()
    cwd = Path.cwd().resolve()
    try:
        return str(resolved.relative_to(cwd))
    except ValueError:
        return str(resolved)


def upload(base_token: str, table_id: str, record_id: str, field_id: str, file_path: Path) -> bool:
    if not file_path.exists():
        return False
    run_lark(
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
    return True


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    args = parser.parse_args()
    project = Path(args.project_dir).resolve()
    config_path = project / "working" / "lark_storyboard_table.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    base_token = config["base_token"]
    table_id = config["table_id"]
    fields = field_ids(base_token, table_id)
    image_field = fields["画面图片"]
    motion_field = fields["画面动效视频"]
    uploaded: list[dict[str, Any]] = []
    for record in config["records"]:
        sid = int(record["scene_id"])
        record_id = record["record_id"]
        image_path = project / "images" / "html_frames" / f"scene{sid:02d}.png"
        motion_path = project / "video" / "motion_scenes" / f"scene{sid:02d}_motion.mp4"
        image_ok = upload(base_token, table_id, record_id, image_field, image_path)
        motion_ok = upload(base_token, table_id, record_id, motion_field, motion_path)
        uploaded.append(
            {
                "scene_id": sid,
                "record_id": record_id,
                "image": str(image_path),
                "motion": str(motion_path),
                "image_uploaded": image_ok,
                "motion_uploaded": motion_ok,
            }
        )
        print(json.dumps(uploaded[-1], ensure_ascii=False), flush=True)
    config["uploaded"] = uploaded
    config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"uploaded_count": len(uploaded), "config": str(config_path)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
