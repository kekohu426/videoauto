#!/usr/bin/env python3
import json
import math
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


W, H = 1080, 1920
BG = (250, 249, 246)
INK = (34, 34, 34)
MUTED = (108, 112, 116)
ORANGE = (232, 123, 38)
RED = (205, 68, 57)
BLUE = (58, 126, 184)
CODEX_HOME = Path(os.environ.get('CODEX_HOME', str(Path.home() / '.codex')))
IMAGE_GEN_CLI = CODEX_HOME / 'skills' / '.system' / 'imagegen' / 'scripts' / 'image_gen.py'
MODEL_IMAGE_SIZE = os.environ.get('AGENT_IMAGE_SIZE', '1536x2752')
MODEL_IMAGE_QUALITY = os.environ.get('AGENT_IMAGE_QUALITY', 'high')
MODEL_IMAGE_MODEL = os.environ.get('AGENT_IMAGE_MODEL', 'gpt-image-2')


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
    chars = list(text)
    lines = []
    cur = ''
    for ch in chars:
        test = cur + ch
        if draw.textbbox((0, 0), test, font=fnt)[2] <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = ch
        if len(lines) >= max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) == max_lines and len(''.join(lines)) < len(text):
        lines[-1] = lines[-1].rstrip('，,。；; ') + '...'
    return lines


def centered_text(draw, y, text, fnt, fill=INK, max_width=820, max_lines=3, spacing=12):
    lines = wrap_text(draw, text, fnt, max_width, max_lines)
    total_h = sum(draw.textbbox((0, 0), line, font=fnt)[3] for line in lines) + spacing * (len(lines) - 1)
    cy = y - total_h // 2
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=fnt)
        x = (W - (bbox[2] - bbox[0])) // 2
        draw.text((x, cy), line, font=fnt, fill=fill)
        cy += (bbox[3] - bbox[1]) + spacing


def pill(draw, xy, text, fill, outline=None):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=28, fill=fill, outline=outline, width=3 if outline else 1)
    f = font(30)
    bbox = draw.textbbox((0, 0), text, font=f)
    draw.text(((x1 + x2 - bbox[2]) / 2, (y1 + y2 - bbox[3]) / 2 - 4), text, font=f, fill=INK)


def hand_label(draw, center, text, fill=(255, 255, 255), outline=INK):
    cx, cy = center
    f = font(36, True)
    bbox = draw.textbbox((0, 0), text, font=f)
    w = max(170, bbox[2] - bbox[0] + 42)
    h = 66
    xy = (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)
    draw.rounded_rectangle(xy, radius=16, fill=fill, outline=outline, width=5)
    draw.text((cx - (bbox[2] - bbox[0]) / 2, cy - (bbox[3] - bbox[1]) / 2 - 4), text, font=f, fill=INK)


def sticky_note(draw, xy, text, fill=(255, 246, 210), ink=RED):
    x1, y1, x2, y2 = xy
    draw.polygon([(x1, y1 + 8), (x2 - 10, y1), (x2, y2 - 8), (x1 + 8, y2)], fill=fill, outline=ink)
    f = font(28, True)
    lines = wrap_text(draw, text, f, int(x2 - x1 - 24), 2)
    y = y1 + 10
    for line in lines:
        draw.text((x1 + 12, y), line, font=f, fill=ink)
        y += 32


def draw_host(draw):
    draw_host_at(draw, 710, 900, 0.92)


def draw_host_at(draw, cx, cy, scale=1.0):
    head = int(92 * scale)
    draw.ellipse((cx - head, cy - int(210 * scale), cx + head, cy - int(26 * scale)), outline=INK, width=max(4, int(6 * scale)), fill=(255, 246, 236))
    draw.arc((cx - int(115 * scale), cy - int(230 * scale), cx + int(115 * scale), cy + int(10 * scale)), 200, 340, fill=INK, width=max(6, int(10 * scale)))
    draw.ellipse((cx - int(42 * scale), cy - int(128 * scale), cx - int(24 * scale), cy - int(110 * scale)), fill=INK)
    draw.ellipse((cx + int(24 * scale), cy - int(128 * scale), cx + int(42 * scale), cy - int(110 * scale)), fill=INK)
    draw.arc((cx - int(42 * scale), cy - int(100 * scale), cx + int(42 * scale), cy - int(54 * scale)), 20, 160, fill=ORANGE, width=max(3, int(4 * scale)))
    draw.rounded_rectangle((cx - int(120 * scale), cy - int(28 * scale), cx + int(120 * scale), cy + int(185 * scale)), radius=int(55 * scale), outline=INK, width=max(4, int(6 * scale)), fill=(237, 246, 255))
    draw.line((cx - int(20 * scale), cy + int(4 * scale), cx - int(46 * scale), cy + int(88 * scale)), fill=BLUE, width=max(4, int(6 * scale)))
    draw.line((cx + int(20 * scale), cy + int(4 * scale), cx + int(50 * scale), cy + int(88 * scale)), fill=BLUE, width=max(4, int(6 * scale)))


def speech_bubble(draw, xy, text):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=26, fill=(255, 255, 255), outline=INK, width=4)
    draw.polygon([(x1 + 55, y2 - 2), (x1 + 80, y2 + 32), (x1 + 105, y2 - 2)], fill=(255, 255, 255), outline=INK)
    centered_text(draw, (y1 + y2) // 2 + 4, text, font(30, True), max_width=x2 - x1 - 35, max_lines=1)


def draw_doc(draw, x, y, w=95, h=126, label=''):
    draw.polygon([(x, y), (x + w - 22, y), (x + w, y + 22), (x + w, y + h), (x, y + h)], fill=(255, 255, 255), outline=INK)
    draw.line((x + w - 22, y, x + w - 22, y + 22, x + w, y + 22), fill=INK, width=3)
    for i in range(4):
        draw.line((x + 18, y + 38 + i * 20, x + w - 18, y + 38 + i * 20), fill=MUTED, width=3)
    if label:
        centered_text(draw, y + h + 32, label, font(24, True), max_width=w + 50, max_lines=1)


def draw_arrow_down(draw, x, y1, y2, color=ORANGE, width=12):
    draw.line((x, y1, x, y2 - 34), fill=color, width=width)
    draw.polygon([(x, y2), (x - 28, y2 - 46), (x + 28, y2 - 46)], fill=color)


def draw_arrow_right(draw, x1, y, x2, color=ORANGE, width=10):
    draw.line((x1, y, x2 - 38, y), fill=color, width=width)
    draw.polygon([(x2, y), (x2 - 52, y - 28), (x2 - 52, y + 28)], fill=color)


def draw_loop(draw, cx, cy, r, label, color=ORANGE):
    draw.arc((cx - r, cy - r, cx + r, cy + r), 20, 315, fill=INK, width=5)
    ang = math.radians(22)
    ax = cx + math.cos(ang) * r
    ay = cy + math.sin(ang) * r
    draw.polygon([(ax, ay), (ax - 34, ay - 2), (ax - 12, ay + 30)], fill=color)
    centered_text(draw, cy, label, font(26, True), max_width=r * 2 - 20, max_lines=2)


def draw_mini_bot(draw, cx, cy, scale=1.0):
    w, h = int(95 * scale), int(78 * scale)
    draw.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), radius=int(22 * scale), outline=INK, width=max(3, int(5 * scale)), fill=(255, 255, 255))
    draw.rounded_rectangle((cx - int(34 * scale), cy - int(18 * scale), cx + int(34 * scale), cy + int(18 * scale)), radius=int(10 * scale), fill=INK)
    draw.ellipse((cx - int(19 * scale), cy - int(6 * scale), cx - int(12 * scale), cy + int(2 * scale)), fill=(255, 255, 255))
    draw.ellipse((cx + int(12 * scale), cy - int(6 * scale), cx + int(19 * scale), cy + int(2 * scale)), fill=(255, 255, 255))
    draw.line((cx - w // 2 - int(10 * scale), cy - int(10 * scale), cx - w // 2, cy), fill=INK, width=max(2, int(4 * scale)))
    draw.line((cx + w // 2 + int(10 * scale), cy - int(10 * scale), cx + w // 2, cy), fill=INK, width=max(2, int(4 * scale)))


def draw_problem(draw):
    cx, cy = 540, 880
    draw.rounded_rectangle((cx - 210, cy - 160, cx + 210, cy + 160), radius=44, outline=INK, width=7, fill=(255, 255, 255))
    for i in range(4):
        y = cy - 100 + i * 58
        draw.line((cx - 140, y, cx + 70, y), fill=MUTED, width=5)
        draw.line((cx + 90, y - 13, cx + 125, y + 22), fill=RED, width=7)
        draw.line((cx + 125, y - 13, cx + 90, y + 22), fill=RED, width=7)
    for angle in range(0, 360, 45):
        r1, r2 = 270, 330
        x1 = cx + math.cos(math.radians(angle)) * r1
        y1 = cy + math.sin(math.radians(angle)) * r1
        x2 = cx + math.cos(math.radians(angle)) * r2
        y2 = cy + math.sin(math.radians(angle)) * r2
        draw.line((x1, y1, x2, y2), fill=RED, width=5)
    sticky_note(draw, (650, 1000, 790, 1070), '卡住', fill=(255, 236, 232), ink=RED)


def draw_chat_trap(draw):
    hand_label(draw, (305, 650), '问一句')
    hand_label(draw, (305, 820), '答一句')
    hand_label(draw, (305, 990), '再问')
    draw_arrow_down(draw, 305, 690, 780)
    draw_arrow_down(draw, 305, 860, 950)
    draw_arrow_down(draw, 305, 1030, 1135, RED)
    sticky_note(draw, (210, 1130, 390, 1205), '任务变长', fill=(255, 236, 232), ink=RED)
    draw_host_at(draw, 705, 950, 0.78)
    speech_bubble(draw, (600, 610, 880, 700), '像聊天')
    draw_mini_bot(draw, 865, 785, 0.7)
    draw_mini_bot(draw, 855, 1110, 0.7)


def draw_compare(draw):
    y = 820
    draw.rounded_rectangle((120, y - 170, 480, y + 180), radius=46, outline=INK, width=7, fill=(255, 255, 255))
    draw.rounded_rectangle((600, y - 170, 960, y + 180), radius=46, outline=INK, width=7, fill=(239, 248, 255))
    pill(draw, (185, y - 250, 415, y - 185), '旧方式', (255, 236, 232), RED)
    pill(draw, (665, y - 250, 895, y - 185), '新机制', (232, 244, 255), BLUE)
    for i in range(3):
        draw.line((190, y - 90 + i * 70, 400, y - 90 + i * 70), fill=MUTED, width=6)
    draw.line((760, y - 65, 760, y + 80), fill=ORANGE, width=10)
    draw.polygon([(760, y + 135), (720, y + 70), (800, y + 70)], fill=ORANGE)


def draw_scattered_context(draw):
    positions = [(210, 645, '资料'), (390, 760, '目标'), (245, 960, '约束'), (515, 1030, '文件'), (690, 820, '结果')]
    for x, y, label in positions:
        draw_doc(draw, x, y, 105, 135, label)
    draw.line((260, 720, 440, 810, 320, 1028, 570, 1080, 735, 895), fill=RED, width=5)
    sticky_note(draw, (560, 620, 760, 700), '上下文散了', fill=(255, 236, 232), ink=RED)
    draw_mini_bot(draw, 805, 1080, 0.74)


def draw_mechanism(draw):
    cx, cy = 540, 850
    draw.rounded_rectangle((cx - 170, cy - 150, cx + 170, cy + 150), radius=54, outline=INK, width=7, fill=(255, 255, 255))
    draw.ellipse((cx - 65, cy - 65, cx + 65, cy + 65), outline=ORANGE, width=12)
    draw.line((cx - 330, cy, cx - 185, cy), fill=BLUE, width=9)
    draw.polygon([(cx - 185, cy), (cx - 235, cy - 30), (cx - 235, cy + 30)], fill=BLUE)
    draw.line((cx + 185, cy, cx + 330, cy), fill=ORANGE, width=9)
    draw.polygon([(cx + 330, cy), (cx + 280, cy - 30), (cx + 280, cy + 30)], fill=ORANGE)
    pill(draw, (105, cy - 45, 270, cy + 45), '输入', (237, 246, 255), BLUE)
    pill(draw, (810, cy - 45, 975, cy + 45), '输出', (255, 241, 226), ORANGE)


def draw_agent_machine(draw):
    cy = 880
    for i, label in enumerate(['目标', '资料', '约束']):
        hand_label(draw, (190, 660 + i * 150), label)
        draw_arrow_right(draw, 285, 660 + i * 150, 405, BLUE, 7)
    draw.rounded_rectangle((410, 625, 700, 1085), radius=60, fill=(255, 255, 255), outline=INK, width=7)
    draw.ellipse((485, 735, 625, 875), outline=ORANGE, width=10)
    centered_text(draw, 960, 'Agent\n工作流', font(38, True), max_width=220, max_lines=2)
    draw_arrow_right(draw, 700, cy, 875, ORANGE, 12)
    hand_label(draw, (910, cy), '交付文件')
    draw_mini_bot(draw, 555, 560, 0.72)


def draw_flow(draw):
    cx = 540
    ys = [610, 790, 970, 1150]
    labels = ['理解', '拆解', '调用', '保存']
    for i, y in enumerate(ys):
        draw.ellipse((cx - 95, y - 65, cx + 95, y + 65), outline=INK, width=6, fill=(255, 255, 255))
        centered_text(draw, y + 2, labels[i], font(34, True), max_width=150, max_lines=1)
        if i < len(ys) - 1:
            draw.line((cx, y + 72, cx, ys[i + 1] - 76), fill=ORANGE, width=8)
            draw.polygon([(cx, ys[i + 1] - 70), (cx - 26, ys[i + 1] - 112), (cx + 26, ys[i + 1] - 112)], fill=ORANGE)
    draw_mini_bot(draw, 820, 720, 0.72)
    draw_mini_bot(draw, 820, 1040, 0.72)


def draw_reuse_flow(draw):
    x = 510
    steps = ['风格', '格式', '检查', '目录']
    for i, label in enumerate(steps):
        y = 610 + i * 160
        hand_label(draw, (x, y), label)
        if i < len(steps) - 1:
            draw_arrow_down(draw, x, y + 40, y + 130)
    draw_host_at(draw, 245, 960, 0.62)
    sticky_note(draw, (685, 900, 870, 970), '不用重讲', fill=(232, 244, 255), ink=BLUE)
    draw_mini_bot(draw, 805, 720, 0.68)
    draw_mini_bot(draw, 805, 1110, 0.68)


def draw_result(draw):
    cx, cy = 540, 860
    draw.ellipse((cx - 240, cy - 240, cx + 240, cy + 240), outline=ORANGE, width=12, fill=(255, 250, 242))
    draw.line((cx - 105, cy + 10, cx - 20, cy + 95), fill=BLUE, width=16)
    draw.line((cx - 20, cy + 95, cx + 145, cy - 95), fill=BLUE, width=16)
    for x in [280, 800]:
        draw.arc((x - 80, cy - 360, x + 80, cy - 200), 30, 300, fill=MUTED, width=4)


def draw_video_pipeline(draw):
    x = 540
    labels = ['文章', '分镜', '画面', '口播', '视频']
    for i, label in enumerate(labels):
        y = 550 + i * 145
        hand_label(draw, (x, y), label)
        if i < len(labels) - 1:
            draw_arrow_down(draw, x, y + 42, y + 118)
    draw_mini_bot(draw, 790, 760, 0.7)
    sticky_note(draw, (210, 1060, 390, 1130), '可复用', fill=(232, 244, 255), ink=BLUE)


def draw_scene(scene: dict, output: Path):
    img = Image.new('RGB', (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, 215), fill=(255, 255, 255))
    draw.rectangle((0, H - 335, W, H), fill=(255, 255, 255))
    role_label = {
        'hook': '开场',
        'problem': '问题',
        'old_way': '旧方式',
        'mechanism': '机制',
        'flow': '流程',
        'result': '结果',
    }.get(scene.get('frame_role'), '镜头')
    pill(draw, (64, 56, 252, 122), role_label, (255, 243, 229), ORANGE)
    role = scene.get('frame_role')
    core = scene.get('core_idea', '')
    if role == 'hook':
        draw_chat_trap(draw)
    elif role == 'problem':
        draw_problem(draw)
    elif role == 'old_way':
        draw_scattered_context(draw)
    elif role == 'mechanism':
        draw_agent_machine(draw)
    elif role == 'result':
        draw_video_pipeline(draw)
    elif '重新解释' in core or '不可复用' in core:
        draw_reuse_flow(draw)
    else:
        draw_flow(draw)

    centered_text(draw, 385, scene.get('core_idea', ''), font(36, True), max_width=820, max_lines=2)
    labels = scene.get('labels') or []
    note_positions = [(148, 1250), (365, 1328), (625, 1258), (835, 1348)]
    for label, pos in zip(labels[:4], note_positions):
        sticky_note(draw, (pos[0] - 72, pos[1] - 34, pos[0] + 88, pos[1] + 38), str(label)[:6], fill=(232, 244, 255), ink=BLUE)

    centered_text(draw, 1500, '娇姐姐玩AI', font(38, True), fill=MUTED, max_width=500, max_lines=1)
    output.parent.mkdir(parents=True, exist_ok=True)
    img.save(output)


def should_use_model_imagegen() -> bool:
    return bool(os.getenv('OPENAI_API_KEY')) and IMAGE_GEN_CLI.exists()


def generate_scene_with_model(scene: dict, output: Path) -> bool:
    prompt = scene.get('image_prompt') or ''
    if not prompt:
        return False
    env = os.environ.copy()
    if not env.get('OPENAI_BASE_URL') and env.get('OPENAI_API_BASE'):
        env['OPENAI_BASE_URL'] = env['OPENAI_API_BASE']
    cmd = [
        sys.executable,
        str(IMAGE_GEN_CLI),
        'generate',
        '--model',
        MODEL_IMAGE_MODEL,
        '--size',
        MODEL_IMAGE_SIZE,
        '--quality',
        MODEL_IMAGE_QUALITY,
        '--prompt',
        prompt,
        '--out',
        str(output),
        '--no-augment',
        '--force',
    ]
    try:
        subprocess.run(cmd, check=True, env=env)
        return True
    except Exception as exc:
        print(f'Warning: model image generation failed for {output.name}: {exc}', file=sys.stderr)
        return False


def main():
    if len(sys.argv) not in (4, 5):
        print('Usage: generate_local_images.py <manifest.json> <images_dir> <output_manifest.json> [--require-model]')
        raise SystemExit(1)
    require_model = len(sys.argv) == 5 and sys.argv[4] == '--require-model'
    if len(sys.argv) == 5 and not require_model:
        print(f'Unknown option: {sys.argv[4]}', file=sys.stderr)
        raise SystemExit(1)
    manifest_path = Path(sys.argv[1]).resolve()
    images_dir = Path(sys.argv[2]).resolve()
    output_manifest = Path(sys.argv[3]).resolve()
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    model_available = should_use_model_imagegen()
    if require_model and not model_available:
        print(
            'Model image generation is required for this flow, but OPENAI_API_KEY or image_gen.py is unavailable.',
            file=sys.stderr,
        )
        raise SystemExit(3)
    for scene in manifest['scenes']:
        path = images_dir / f"scene{scene['scene_id']:02d}.png"
        ok = False
        if model_available:
            ok = generate_scene_with_model(scene, path)
        if require_model and not ok:
            print(f'Model image generation failed for scene {scene["scene_id"]}; refusing placeholder fallback.', file=sys.stderr)
            raise SystemExit(3)
        if not ok:
            draw_scene(scene, path)
        scene['image'] = Path(os.path.relpath(path, output_manifest.parent)).as_posix()
    output_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(str(output_manifest))


if __name__ == '__main__':
    main()
