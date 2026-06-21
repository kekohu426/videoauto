#!/usr/bin/env python3
import shutil
import subprocess
import sys
from pathlib import Path


BASE = Path(__file__).resolve().parent.parent


def run(cmd):
    subprocess.run(cmd, check=True)


def main():
    if len(sys.argv) != 2:
        print('Usage: prepare_codex_tutorial_project.py <project_dir>')
        raise SystemExit(1)
    project = Path(sys.argv[1]).resolve()
    run([sys.executable, str(BASE / 'scripts/init_project.py'), str(project)])
    run([sys.executable, str(BASE / 'scripts/generate_codex_tutorial_docs.py'), str(project)])
    run([sys.executable, str(BASE / 'scripts/generate_screenshot_storyboard.py'), str(project)])

    temp_sources = [
        (Path(r"C:\Users\ke'ko\AppData\Local\Temp\codex-clipboard-31d4f844-025e-4ecc-82f9-c299f04f4dc1.png"), 'sidebar_home.png'),
        (Path(r"C:\Users\ke'ko\AppData\Local\Temp\codex-clipboard-a0562d91-53c1-4402-8df3-ec60a10635b1.png"), 'thread_more_menu.png'),
    ]
    screenshot_dir = project / 'raw' / 'screenshots'
    copied = []
    for src, name in temp_sources:
        if src.exists():
            dst = screenshot_dir / name
            shutil.copy2(src, dst)
            copied.append(str(dst))
    print('Prepared:', project)
    if copied:
        print('Copied screenshots:')
        for path in copied:
            print(path)


if __name__ == '__main__':
    main()
