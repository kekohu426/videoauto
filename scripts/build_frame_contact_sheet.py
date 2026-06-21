#!/usr/bin/env python3
import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def choose_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        Path(r"C:\Windows\Fonts\msyh.ttc"),
        Path(r"C:\Windows\Fonts\simhei.ttf"),
        Path(r"C:\Windows\Fonts\arial.ttf"),
    ]
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def build_contact_sheet(project: Path, out_path: Path, columns: int = 4) -> Path:
    frame_dir = project / "images" / "html_frames"
    frames = sorted(frame_dir.glob("scene*.png"))
    if not frames:
        raise FileNotFoundError(f"No scene PNGs found: {frame_dir}")

    thumb_w, thumb_h = 216, 384
    gap = 28
    label_h = 42
    margin = 34
    rows = math.ceil(len(frames) / columns)
    sheet_w = margin * 2 + columns * thumb_w + (columns - 1) * gap
    sheet_h = margin * 2 + rows * (thumb_h + label_h) + (rows - 1) * gap
    sheet = Image.new("RGB", (sheet_w, sheet_h), "#fffaf0")
    draw = ImageDraw.Draw(sheet)
    font = choose_font(24)

    for idx, path in enumerate(frames):
        row, col = divmod(idx, columns)
        x = margin + col * (thumb_w + gap)
        y = margin + row * (thumb_h + label_h + gap)
        img = Image.open(path).convert("RGB")
        img.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        tile = Image.new("RGB", (thumb_w, thumb_h), "#f7f0df")
        tile.paste(img, ((thumb_w - img.width) // 2, (thumb_h - img.height) // 2))
        sheet.paste(tile, (x, y))
        draw.rounded_rectangle([x, y, x + thumb_w, y + thumb_h], radius=10, outline="#263746", width=2)
        label = path.stem.replace("scene", "Scene ")
        draw.text((x + 8, y + thumb_h + 8), label, fill="#2f7654", font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, quality=95)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    parser.add_argument("--out")
    parser.add_argument("--columns", type=int, default=4)
    args = parser.parse_args()

    project = Path(args.project_dir).resolve()
    out = Path(args.out).resolve() if args.out else project / "delivery" / "frame_contact_sheet.png"
    print(build_contact_sheet(project, out, args.columns))


if __name__ == "__main__":
    main()
