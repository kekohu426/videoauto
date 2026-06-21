#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.adapters.brand_assets import find_avatar_asset
from video_pipeline.domain.design_dna import load_design_dna
from video_pipeline.renderers.html.theme import STABLE_VISUAL_WORLD


IP_BRAND = "\u5a07\u59d0\u59d0\u73a9AI"
IP_SUBTITLE = "\u51fa\u54c1"
IP_SLOGAN = "AI\u5708 | \u6709\u8da3\u6709\u6599\u6709\u7528"
COVER_TITLE = "AI \u5de5\u4f5c\u6d41\u89c6\u9891"
COVER_SUBTITLE = "\u628a\u4e00\u4e2a\u60f3\u6cd5\u505a\u6210\u53ef\u53d1\u5e03\u7684\u89c6\u9891"
W, H = 1080, 1920


def project_seed(project: Path) -> dict:
    manifest_path = project / "working" / "frame_render_manifest.json"
    dna = load_design_dna(project)
    seed = {
        "visual_world": STABLE_VISUAL_WORLD,
        "visual_subworld": dna.get("visual_subworld") or "Avocado Tech Manual",
        "project_title": project.name.replace("_", " "),
        "design_dna": dna,
    }
    if not manifest_path.exists():
        return seed
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        return seed
    seed.update(data.get("visual_seed") or {})
    seed["design_dna"] = dna
    seed["visual_world"] = STABLE_VISUAL_WORLD
    seed.setdefault("visual_subworld", "Avocado Tech Manual")
    seed.setdefault("project_title", data.get("project_title") or project.name.replace("_", " "))
    frames = data.get("frames") or []
    if frames:
        seed.setdefault("cover_subtitle", frames[0].get("screen_text") or frames[0].get("scene_title") or "")
        seed.setdefault("cover_chips", frames[0].get("must_show_text") or [])
    return seed


def css_url(path: Path) -> str:
    return path.resolve().as_uri()


def avatar_path(project: Path) -> Path | None:
    return find_avatar_asset(project)
