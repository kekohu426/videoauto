#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 3:
        print("Usage: export_skill_frame_prompts.py <manifest.json> <output_dir>")
        raise SystemExit(1)

    manifest_path = Path(sys.argv[1]).resolve()
    output_dir = Path(sys.argv[2]).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    output_dir.mkdir(parents=True, exist_ok=True)

    index = []
    markdown_lines = [
        "# tech-article-video-frames Prompt Pack",
        "",
        "Use these prompts with the image generation skill for final concept frames.",
        "Do not use deterministic placeholder drawings for these scenes.",
        "",
    ]

    for scene in manifest.get("scenes", []):
        sid = int(scene["scene_id"])
        title = scene.get("title", f"Scene {sid}")
        prompt = scene.get("image_prompt", "")
        filename = f"scene{sid:02d}_{slug(title)}.prompt.txt"
        path = output_dir / filename
        path.write_text(prompt, encoding="utf-8")
        index.append(
            {
                "scene_id": sid,
                "title": title,
                "prompt_file": str(path),
                "expected_output": str(output_dir.parent / "images" / "skill_final" / f"scene{sid:02d}.png"),
            }
        )
        markdown_lines.extend(
            [
                f"## Scene {sid:02d}: {title}",
                "",
                f"Prompt file: `{path}`",
                "",
                "```text",
                prompt.strip(),
                "```",
                "",
            ]
        )

    (output_dir / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    (output_dir / "PROMPTS.md").write_text("\n".join(markdown_lines), encoding="utf-8")
    print(json.dumps({"count": len(index), "dir": str(output_dir)}, ensure_ascii=False, indent=2))


def slug(value: str) -> str:
    out = []
    for ch in value.lower():
        if ch.isascii() and ch.isalnum():
            out.append(ch)
        elif ch in (" ", "-", "_"):
            out.append("_")
        elif "\u4e00" <= ch <= "\u9fff":
            out.append(ch)
    text = "".join(out).strip("_")
    while "__" in text:
        text = text.replace("__", "_")
    return text[:36] or "frame"


if __name__ == "__main__":
    main()
