#!/usr/bin/env python3
import os
import platform
import shutil
import sys
from pathlib import Path

CHECKS = ['ffmpeg', 'ffprobe', 'python3']
REQUIRED_CHECKS = {'ffmpeg'}
WARN_CHECKS = {'ffprobe'}
FONTS = {
    'Windows': [r'C:\Windows\Fonts\msyh.ttc', r'C:\Windows\Fonts\simhei.ttf'],
    'Linux': ['/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'],
    'Darwin': ['/System/Library/Fonts/PingFang.ttc']
}

if __name__ == '__main__':
    print('Platform:', platform.system())
    ok = True
    for cmd in CHECKS:
        found = shutil.which(cmd)
        if found:
            print(f'{cmd}: {found}')
        elif cmd in REQUIRED_CHECKS:
            print(f'{cmd}: MISSING (required for stable video/audio duration handling)')
        elif cmd in WARN_CHECKS:
            print(f'{cmd}: MISSING (recommended; ffmpeg duration fallback will be used)')
        else:
            print(f'{cmd}: MISSING')
        if cmd in REQUIRED_CHECKS and not found:
            ok = False
    found_font = None
    env_font = os.getenv('AGENT_FONT')
    if env_font and Path(env_font).exists():
        found_font = env_font
    if not found_font:
        for p in FONTS.get(platform.system(), []):
            if Path(p).exists():
                found_font = p
                break
    print('font:', found_font or 'NOT FOUND')
    try:
        import jsonschema  # noqa
        print('jsonschema: OK')
    except Exception:
        print('jsonschema: MISSING')
        ok = False
    raise SystemExit(0 if ok else 2)
