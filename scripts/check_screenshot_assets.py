#!/usr/bin/env python3
import json
import sys
from pathlib import Path

from PIL import Image


REQUIRED = [
    'sidebar_home.png',
    'thread_more_menu.png',
    'search_panel.png',
    'plugins_panel.png',
    'automations_panel.png',
    'side_chat.png',
    'branch_menu.png',
    'project_thread_list.png',
]
OPTIONAL = ['new_window_example.png']


def inspect(path: Path) -> dict:
    if not path.exists():
        return {'exists': False}
    try:
        img = Image.open(path)
        return {
            'exists': True,
            'width': img.width,
            'height': img.height,
            'ok_size': img.width >= 500 and img.height >= 350,
        }
    except Exception as exc:
        return {'exists': True, 'error': str(exc), 'ok_size': False}


def main():
    if len(sys.argv) != 2:
        print('Usage: check_screenshot_assets.py <project_dir>')
        raise SystemExit(1)
    project = Path(sys.argv[1]).resolve()
    screenshot_dir = project / 'raw' / 'screenshots'
    result = {
        'screenshot_dir': str(screenshot_dir),
        'required': {name: inspect(screenshot_dir / name) for name in REQUIRED},
        'optional': {name: inspect(screenshot_dir / name) for name in OPTIONAL},
    }
    missing = [name for name, info in result['required'].items() if not info.get('exists')]
    too_small = [name for name, info in result['required'].items() if info.get('exists') and not info.get('ok_size')]
    result['missing_required'] = missing
    result['too_small'] = too_small
    out = project / 'working' / 'screenshot_asset_check.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if missing:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
