#!/usr/bin/env python3
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


W, H = 1080, 1920
BG = (250, 249, 246)
WHITE = (255, 255, 255)
INK = (34, 34, 34)
MUTED = (105, 109, 115)
ORANGE = (232, 123, 38)
BLUE = (58, 126, 184)
RED = (205, 68, 57)
PALE_ORANGE = (255, 244, 230)
PALE_BLUE = (238, 248, 255)
PALE_RED = (255, 237, 234)


def font(size: int, bold: bool = False):
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/System/Library/Fonts/PingFang.ttc",
    ]
    for path in candidates:
        if path and Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def wrap_text(draw, text: str, fnt, max_width: int, max_lines: int) -> list[str]:
    lines = []
    cur = ""
    for ch in text:
        trial = cur + ch
        if text_size(draw, trial, fnt)[0] <= max_width:
            cur = trial
            continue
        if cur:
            lines.append(cur)
        cur = ch
        if len(lines) >= max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) == max_lines and len("".join(lines)) < len(text):
        lines[-1] = lines[-1].rstrip("，。；; ") + "..."
    return lines


def draw_center_text(draw, box, text, fnt, fill=INK, max_lines=2, spacing=10):
    x1, y1, x2, y2 = box
    lines = wrap_text(draw, text, fnt, x2 - x1, max_lines)
    heights = [text_size(draw, line, fnt)[1] for line in lines]
    total_h = sum(heights) + spacing * max(0, len(lines) - 1)
    y = y1 + (y2 - y1 - total_h) / 2
    for line, height in zip(lines, heights):
        width, _ = text_size(draw, line, fnt)
        draw.text((x1 + (x2 - x1 - width) / 2, y), line, font=fnt, fill=fill)
        y += height + spacing


def panel(draw, box, fill=WHITE, outline=INK, width=4, radius=26):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def pill(draw, x, y, text, fill=PALE_ORANGE, outline=ORANGE, text_fill=INK):
    fnt = font(28, True)
    tw, th = text_size(draw, text, fnt)
    box = (x, y, x + tw + 44, y + 58)
    draw.rounded_rectangle(box, radius=22, fill=fill, outline=outline, width=3)
    draw.text((x + 22, y + (58 - th) / 2 - 3), text, font=fnt, fill=text_fill)
    return box[2]


def arrow(draw, start, end, color=ORANGE, width=8):
    draw.line((start, end), fill=color, width=width)
    sx, sy = start
    ex, ey = end
    ang = math.atan2(ey - sy, ex - sx)
    size = 28
    pts = [
        (ex, ey),
        (ex - size * math.cos(ang - 0.55), ey - size * math.sin(ang - 0.55)),
        (ex - size * math.cos(ang + 0.55), ey - size * math.sin(ang + 0.55)),
    ]
    draw.polygon(pts, fill=color)


def draw_header(draw, scene):
    draw.rectangle((0, 0, W, 205), fill=WHITE)
    chapter = scene.get("chapter", "Codex 教程")
    title = scene.get("scene_title") or scene.get("screen_text", "")
    draw.text((64, 54), chapter, font=font(32, True), fill=BLUE)
    draw.text((64, 102), title, font=font(44, True), fill=INK)


def draw_footer(draw, scene):
    draw.rectangle((0, H - 270, W, H), fill=WHITE)
    reason = scene.get("screenshot_reason") or scene.get("callout") or ""
    draw.text((64, 1662), "截图价值", font=font(28, True), fill=ORANGE)
    for i, line in enumerate(wrap_text(draw, reason, font(30), 880, 2)):
        draw.text((64, 1708 + i * 42), line, font=font(30), fill=MUTED)
    draw.text((64, 1812), "媛媛姐玩AI", font=font(28, True), fill=MUTED)


def draw_host_badge(draw):
    cx, cy = 910, 1748
    draw.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=(255, 246, 236), outline=INK, width=3)
    draw.arc((cx - 58, cy - 58, cx + 58, cy + 22), 205, 335, fill=INK, width=4)
    draw.ellipse((cx - 17, cy - 8, cx - 9, cy), fill=INK)
    draw.ellipse((cx + 9, cy - 8, cx + 17, cy), fill=INK)
    draw.arc((cx - 22, cy + 10, cx + 22, cy + 28), 20, 160, fill=ORANGE, width=3)


def draw_callout(draw, scene):
    text = scene.get("callout", "")
    if not text:
        return
    box = (104, 1402, 976, 1588)
    panel(draw, box, fill=PALE_BLUE, outline=BLUE, width=4, radius=28)
    draw.text((142, 1432), "关键理解", font=font(30, True), fill=BLUE)
    y = 1482
    for line in wrap_text(draw, text, font(32, True), 790, 2):
        draw.text((142, y), line, font=font(32, True), fill=INK)
        y += 46


def draw_chat_vs_agent(draw, scene):
    panel(draw, (92, 420, 482, 1120), fill=WHITE, outline=RED, width=5, radius=34)
    panel(draw, (598, 420, 988, 1120), fill=PALE_BLUE, outline=BLUE, width=5, radius=34)
    draw_center_text(draw, (120, 450, 454, 525), "聊天框", font(40, True), fill=RED)
    draw_center_text(draw, (626, 450, 960, 525), "Agent 工作台", font(40, True), fill=BLUE)
    bubbles = ["问一句", "答一句", "再问一句"]
    for i, text in enumerate(bubbles):
        y = 610 + i * 120
        panel(draw, (148, y, 424, y + 74), fill=PALE_RED, outline=RED, width=3, radius=24)
        draw_center_text(draw, (166, y, 406, y + 74), text, font(28, True), fill=INK)
    nodes = ["读项目", "做计划", "执行", "验证"]
    for i, text in enumerate(nodes):
        y = 570 + i * 105
        panel(draw, (662, y, 924, y + 72), fill=WHITE, outline=INK, width=3, radius=22)
        draw_center_text(draw, (680, y, 906, y + 72), text, font(28, True))
        if i < len(nodes) - 1:
            arrow(draw, (793, y + 76), (793, y + 100), width=6)
    arrow(draw, (486, 770), (596, 770), color=ORANGE, width=10)


def draw_route(draw, scene):
    labels = scene.get("must_show_text") or ["入口", "任务", "权限", "验证", "自动化"]
    x = 540
    top = 430
    step = 155
    for i, label in enumerate(labels[:6]):
        y = top + i * step
        panel(draw, (260, y, 820, y + 86), fill=WHITE if i % 2 else PALE_ORANGE, outline=INK, width=4, radius=28)
        draw_center_text(draw, (280, y, 800, y + 86), label, font(34, True))
        if i < min(len(labels), 6) - 1:
            arrow(draw, (x, y + 92), (x, y + step - 10), width=7)


def draw_agent_machine(draw, scene):
    cx, cy = 540, 780
    panel(draw, (355, 590, 725, 970), fill=WHITE, outline=INK, width=6, radius=60)
    draw.ellipse((cx - 88, cy - 88, cx + 88, cy + 88), outline=ORANGE, width=12)
    draw_center_text(draw, (405, 820, 675, 920), "Codex\nAgent", font(38, True), fill=INK, max_lines=2)
    labels = scene.get("must_show_text") or []
    positions = [(180, 555), (740, 555), (180, 1000), (740, 1000)]
    for label, (x, y) in zip(labels[:4], positions):
        panel(draw, (x, y, x + 230, y + 88), fill=PALE_BLUE, outline=BLUE, width=4, radius=24)
        draw_center_text(draw, (x + 12, y, x + 218, y + 88), label, font(30, True))
        arrow(draw, (x + 115, y + 92 if y < cy else y - 4), (cx, cy), color=BLUE, width=6)


def draw_compare(draw, scene):
    labels = scene.get("must_show_text") or ["旧方式", "新方式"]
    panel(draw, (90, 500, 490, 1080), fill=PALE_RED, outline=RED, width=5, radius=34)
    panel(draw, (590, 500, 990, 1080), fill=PALE_BLUE, outline=BLUE, width=5, radius=34)
    draw_center_text(draw, (125, 545, 455, 625), "错误启动", font(36, True), fill=RED)
    draw_center_text(draw, (625, 545, 955, 625), "正确启动", font(36, True), fill=BLUE)
    draw_center_text(draw, (130, 720, 450, 880), labels[0], font(34, True), max_lines=2)
    draw_center_text(draw, (630, 690, 950, 900), labels[1] if len(labels) > 1 else "先计划", font(34, True), max_lines=3)
    arrow(draw, (492, 800), (588, 800), width=10)


def draw_cycle(draw, scene):
    labels = scene.get("must_show_text") or ["Plan", "Execute", "Verify"]
    cx, cy = 540, 820
    r = 330
    points = []
    count = min(len(labels), 6)
    for i in range(count):
        angle = -math.pi / 2 + i * 2 * math.pi / count
        points.append((cx + math.cos(angle) * r, cy + math.sin(angle) * r))
    for i, point in enumerate(points):
        nxt = points[(i + 1) % len(points)]
        arrow(draw, point, nxt, width=7)
    for label, (x, y) in zip(labels, points):
        panel(draw, (int(x - 130), int(y - 48), int(x + 130), int(y + 48)), fill=WHITE, outline=INK, width=4, radius=24)
        draw_center_text(draw, (x - 116, y - 48, x + 116, y + 48), label, font(28, True), max_lines=1)


def draw_cards(draw, scene):
    labels = scene.get("must_show_text") or []
    if not labels:
        labels = [scene.get("screen_text", "Codex")]
    cols = 2 if len(labels) <= 4 else 1
    if cols == 2:
        positions = [(95, 470), (585, 470), (95, 760), (585, 760), (95, 1050), (585, 1050)]
        size = (400, 210)
    else:
        positions = [(160, 430 + i * 150) for i in range(min(len(labels), 7))]
        size = (760, 105)
    for i, label in enumerate(labels[:len(positions)]):
        x, y = positions[i]
        w, h = size
        fill = [PALE_ORANGE, PALE_BLUE, WHITE, PALE_BLUE, PALE_ORANGE, WHITE][i % 6]
        panel(draw, (x, y, x + w, y + h), fill=fill, outline=INK, width=4, radius=26)
        draw_center_text(draw, (x + 22, y + 18, x + w - 22, y + h - 18), label, font(32, True), max_lines=2)


def draw_stairs(draw, scene):
    labels = scene.get("must_show_text") or ["新手", "进阶", "高阶"]
    base_y = 1110
    for i, label in enumerate(labels[:4]):
        x = 140 + i * 210
        y = base_y - i * 150
        panel(draw, (x, y, x + 230, base_y + 120), fill=[WHITE, PALE_BLUE, PALE_ORANGE, WHITE][i % 4], outline=INK, width=4, radius=22)
        draw_center_text(draw, (x + 12, y + 18, x + 218, y + 98), label, font(32, True), max_lines=1)
    arrow(draw, (210, 1220), (865, 575), width=9)


def draw_scene(scene: dict, output: Path):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw_header(draw, scene)

    screen_text = scene.get("screen_text", "")
    draw_center_text(draw, (96, 240, 984, 385), screen_text, font(50, True), fill=INK, max_lines=2)

    sid = int(scene.get("scene_id", 0))
    layout = scene.get("layout", "")
    if sid == 1:
        draw_chat_vs_agent(draw, scene)
    elif "路线图" in screen_text or "从按钮" in screen_text or "11 步" in screen_text or "跑通" in screen_text:
        draw_route(draw, scene)
    elif "coding agent" in screen_text or "Agent 工作台" in screen_text:
        draw_agent_machine(draw, scene)
    elif "vs" in layout or "对比" in layout or "不是要答案" in screen_text or "先理解" in screen_text:
        draw_compare(draw, scene)
    elif "生命周期" in screen_text or "Plan" in screen_text or "checkpoint" in screen_text or "闭环" in layout:
        draw_cycle(draw, scene)
    elif "路线图" in scene.get("scene_title", ""):
        draw_stairs(draw, scene)
    elif "四层" in screen_text or "能力模型" in screen_text:
        draw_stairs(draw, scene)
    else:
        draw_cards(draw, scene)

    labels = scene.get("must_show_text") or []
    x = 82
    for label in labels[:4]:
        x = pill(draw, x, 1245, label[:12], fill=PALE_ORANGE, outline=ORANGE) + 18
        if x > 900:
            break

    draw_callout(draw, scene)
    draw_footer(draw, scene)
    draw_host_badge(draw)
    output.parent.mkdir(parents=True, exist_ok=True)
    img.save(output)


def main():
    if len(sys.argv) != 4:
        print("Usage: render_concept_scenes.py <storyboard.json> <images_dir> <output_index.json>")
        raise SystemExit(1)
    storyboard_path = Path(sys.argv[1]).resolve()
    images_dir = Path(sys.argv[2]).resolve()
    output_index = Path(sys.argv[3]).resolve()
    data = json.loads(storyboard_path.read_text(encoding="utf-8"))
    rendered = []
    skipped = []
    for scene in data.get("scenes", []):
        if scene.get("visual_type") != "concept":
            skipped.append(int(scene["scene_id"]))
            continue
        out = images_dir / f"concept_scene{int(scene['scene_id']):02d}.png"
        draw_scene(scene, out)
        rendered.append({"scene_id": int(scene["scene_id"]), "path": str(out), "title": scene.get("scene_title")})
    output_index.parent.mkdir(parents=True, exist_ok=True)
    output_index.write_text(json.dumps({"rendered": rendered, "skipped": skipped}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"rendered_count": len(rendered), "skipped_count": len(skipped), "index": str(output_index)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
