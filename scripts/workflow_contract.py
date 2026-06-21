#!/usr/bin/env python3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.domain.workflow_contract import *  # noqa: F401,F403
