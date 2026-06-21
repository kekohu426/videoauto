#!/usr/bin/env python3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.quality.workflow_contract_check import main


if __name__ == "__main__":
    raise SystemExit(main())
