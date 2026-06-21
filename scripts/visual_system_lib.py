#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from video_pipeline.domain.storyboard import (
    compact_text,
    extract_keywords,
    find_story_source,
    normalize_scenes,
    project_title,
    read_json,
    write_json,
)
from video_pipeline.domain.visual_matching import (
    build_template_system,
    choose_visual_subworld,
    choose_visual_world,
    content_type_for_intent,
    creative_page_type_for_intent,
    infer_intent,
    motion_recipe_for_page_type,
    template_for_intent,
    variant_for_scene,
)
