#!/usr/bin/env python3
import sys
from pathlib import Path

from workflow_contract import ensure_project_dirs, write_project_readme

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: init_project.py <project_dir>')
        raise SystemExit(1)
    root = Path(sys.argv[1]).resolve()
    ensure_project_dirs(root)
    write_project_readme(root)
    print(str(root))
