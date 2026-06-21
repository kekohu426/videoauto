#!/usr/bin/env python3
from __future__ import annotations

import os
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def find_avatar_asset(project: Path | None = None) -> Path | None:
    """Resolve the IP avatar from stable locations only."""
    env_avatar = os.getenv("AGENT_AVATAR_PATH", "").strip()
    if env_avatar:
        candidate = Path(env_avatar)
        if candidate.exists():
            return candidate.resolve()

    if project is not None:
        candidate = Path(project) / "brand" / "jiejie_avatar.jpg"
        if candidate.exists():
            return candidate.resolve()

    candidate = repo_root() / "assets" / "brand" / "jiejie_avatar.jpg"
    if candidate.exists():
        return candidate.resolve()

    return None
