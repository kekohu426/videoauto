#!/usr/bin/env python3
import shutil, sys
from pathlib import Path

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: package_project.py <project_dir> <output_zip>")
        raise SystemExit(1)
    project_dir = Path(sys.argv[1]).resolve()
    output_zip = Path(sys.argv[2]).resolve()
    shutil.make_archive(str(output_zip.with_suffix('')), 'zip', root_dir=project_dir)
    print(str(output_zip))
