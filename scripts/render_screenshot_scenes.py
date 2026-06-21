#!/usr/bin/env python3
import json
import math
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


W, H = 1080, 1920
BG = (250, 249, 246)
INK = (34, 34, 34)
MUTED = (106, 110, 116)
ORANGE = (232, 123, 38)
BLUE = (58, 126, 184)
RED = (205, 68, 57)
WHITE = (255, 255, 255)


def font(size: int, bold: bool = False):
    candidates = [
        r'C:\Windows\Fonts\msyhbd.ttc' if bold else r'C:\Windows\Fonts\msyh.ttc',
        r'C:\Windows\Fonts\simhei.ttf',
        '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
        '/System/Library/Fonts/PingFang.ttc',
    ]
    for p in candidates:
        if p and Path(p).exists():
            return ImageFont.truetype(p, size=size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, fnt, max_width: int, max_lines: int) -> list[str]:
    lines = []
    cur = ''
    for ch in text:
        test = cur + ch
        if draw.textbbox((0, 0), test, font=fnt)[2] <= max_width:
            cur = test
            continue
        if cur:
            lines.append(cur)
        cur = ch
        if len(lines) >= max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) == max_lines and len(''.join(lines)) < len(text):
        lines[-1] = lines[-1].rstrip('，。；; ') + '...'
    return lines


def draw_text_block(draw, xy, title, body, width):
    x, y = xy
    title_font = font(38, True)
    body_font = font(30)
    draw.text((x, y), title, font=title_font, fill=INK)
    y += 58
    for line in wrap_text(draw, body, body_font, width, 5):
        draw.text((x, y), line, font=body_font, fill=MUTED)
        y += 42


def rounded_panel(draw, xy, fill=WHITE, outline=INK, width=4, radius=28):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def paste_contain(canvas: Image.Image, src: Image.Image, box: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    x1, y1, x2, y2 = box
    max_w, max_h = x2 - x1, y2 - y1
    scale = min(max_w / src.width, max_h / src.height)
    new_w = max(1, int(src.width * scale))
    new_h = max(1, int(src.height * scale))
    resized = src.resize((new_w, new_h), Image.Resampling.LANCZOS)
    px = x1 + (max_w - new_w) // 2
    py = y1 + (max_h - new_h) // 2
    canvas.paste(resized, (px, py))
    return (px, py, px + new_w, py + new_h)


def focus_box(focus: str, placed: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    x1, y1, x2, y2 = placed
    w, h = x2 - x1, y2 - y1
    if focus == 'left_sidebar':
        return (x1 + int(w * 0.02), y1 + int(h * 0.05), x1 + int(w * 0.42), y1 + int(h * 0.72))
    if focus == 'menu_top':
        return (x1 + int(w * 0.06), y1 + int(h * 0.04), x2 - int(w * 0.06), y1 + int(h * 0.42))
    if focus == 'menu_middle':
        return (x1 + int(w * 0.06), y1 + int(h * 0.35), x2 - int(w * 0.06), y1 + int(h * 0.78))
    return (x1 + int(w * 0.12), y1 + int(h * 0.12), x2 - int(w * 0.12), y2 - int(h * 0.12))


def draw_arrow(draw, start, end, color=ORANGE, width=9):
    draw.line((start, end), fill=color, width=width)
    sx, sy = start
    ex, ey = end
    angle = math.atan2(ey - sy, ex - sx)
    size = 28
    p1 = (ex, ey)
    p2 = (ex - size * math.cos(angle - 0.5), ey - size * math.sin(angle - 0.5))
    p3 = (ex - size * math.cos(angle + 0.5), ey - size * math.sin(angle + 0.5))
    draw.polygon([p1, p2, p3], fill=color)


def draw_tiny_host_badge(draw, cx=928, cy=1468, scale=0.55):
    head = int(48 * scale)
    draw.ellipse((cx - head, cy - head, cx + head, cy + head), outline=INK, width=3, fill=(255, 246, 236))
    draw.arc((cx - int(62 * scale), cy - int(68 * scale), cx + int(62 * scale), cy + int(40 * scale)), 205, 335, fill=INK, width=4)
    draw.ellipse((cx - int(18 * scale), cy - int(8 * scale), cx - int(10 * scale), cy), fill=INK)
    draw.ellipse((cx + int(10 * scale), cy - int(8 * scale), cx + int(18 * scale), cy), fill=INK)
    draw.arc((cx - int(22 * scale), cy + int(8 * scale), cx + int(22 * scale), cy + int(26 * scale)), 20, 160, fill=ORANGE, width=2)


def render_scene(scene: dict, screenshot_dir: Path, output: Path) -> bool:
    asset = scene.get('screenshot_asset')
    if not asset:
        return False
    src_path = screenshot_dir / asset
    if not src_path.exists():
        return False

    src = Image.open(src_path).convert('RGB')
    canvas = Image.new('RGB', (W, H), BG)
    draw = ImageDraw.Draw(canvas)

    draw.rectangle((0, 0, W, 190), fill=WHITE)
    draw.rectangle((0, H - 300, W, H), fill=WHITE)
    draw.text((64, 58), scene.get('section', 'Codex 教程'), font=font(34, True), fill=BLUE)
    draw.text((64, 104), scene.get('title', ''), font=font(42, True), fill=INK)

    screenshot_box = (70, 235, 1010, 1035)
    rounded_panel(draw, screenshot_box, fill=WHITE, outline=(225, 225, 225), width=3, radius=34)
    placed = paste_contain(canvas, src, (94, 260, 986, 1010))
    draw.rounded_rectangle(placed, radius=18, outline=(220, 220, 220), width=2)

    focus = (scene.get('zoom') or {}).get('focus', '')
    hi = focus_box(focus, placed)
    draw.rounded_rectangle(hi, radius=18, outline=ORANGE, width=9)

    crop = src.crop(_map_back_to_src(hi, placed, src.size))
    zoom_panel = (94, 1095, 620, 1435)
    rounded_panel(draw, zoom_panel, fill=WHITE, outline=INK, width=5, radius=28)
    zplaced = paste_contain(canvas, crop, (120, 1124, 594, 1402))
    draw.rounded_rectangle(zplaced, radius=14, outline=ORANGE, width=6)
    draw.text((120, 1046), '局部放大', font=font(30, True), fill=ORANGE)

    callout = scene.get('callout') or {}
    note_panel = (650, 1095, 1008, 1462)
    rounded_panel(draw, note_panel, fill=(239, 248, 255), outline=BLUE, width=5, radius=28)
    draw_text_block(draw, (682, 1130), callout.get('headline', ''), callout.get('body', ''), 290)

    draw_arrow(draw, ((hi[0] + hi[2]) // 2, hi[3] + 8), (230, 1090))
    draw_tiny_host_badge(draw)

    labels = scene.get('labels') or []
    x = 78
    for label in labels[:4]:
        tw = draw.textbbox((0, 0), label, font=font(26, True))[2]
        draw.rounded_rectangle((x, 1500, x + tw + 42, 1562), radius=18, fill=(255, 243, 229), outline=ORANGE, width=3)
        draw.text((x + 21, 1512), label, font=font(26, True), fill=INK)
        x += tw + 58

    draw.text((74, 1625), scene.get('core_idea', ''), font=font(38, True), fill=INK)
    draw.text((74, 1682), scene.get('screenshot_reason', '')[:34], font=font(28), fill=MUTED)

    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output)
    return True


def _map_back_to_src(box, placed, src_size):
    x1, y1, x2, y2 = box
    px1, py1, px2, py2 = placed
    sw, sh = src_size
    rw, rh = px2 - px1, py2 - py1
    def mx(x):
        return int(max(0, min(sw, (x - px1) / rw * sw)))
    def my(y):
        return int(max(0, min(sh, (y - py1) / rh * sh)))
    return (mx(x1), my(y1), mx(x2), my(y2))


def main():
    if len(sys.argv) != 4:
        print('Usage: render_screenshot_scenes.py <storyboard.json> <screenshots_dir> <images_dir>')
        raise SystemExit(1)
    storyboard = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    screenshot_dir = Path(sys.argv[2]).resolve()
    images_dir = Path(sys.argv[3]).resolve()
    rendered = []
    missing = []
    for scene in storyboard.get('scenes', []):
        out = images_dir / f"screenshot_scene{int(scene['scene_id']):02d}.png"
        if render_scene(scene, screenshot_dir, out):
            rendered.append(str(out))
        else:
            missing.append(scene.get('screenshot_asset', f"scene {scene.get('scene_id')}"))
    result = {'rendered': rendered, 'missing': missing}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if missing:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
