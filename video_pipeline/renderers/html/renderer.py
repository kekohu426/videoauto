#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path


def legacy_renderer_script(repo_root: Path) -> Path:
    return repo_root / "scripts" / "render_html_frames.py"
