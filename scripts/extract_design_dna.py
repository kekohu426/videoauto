#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.domain.design_dna import design_dna_path, ensure_design_dna


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir")
    args = parser.parse_args()
    project = Path(args.project_dir).resolve()
    ensure_design_dna(project)
    print(design_dna_path(project))


if __name__ == "__main__":
    main()

