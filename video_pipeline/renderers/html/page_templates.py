#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from video_pipeline.renderers.html.templates import renderer_name_for
from video_pipeline.renderers.html.template_common import creative_type
from video_pipeline.renderers.html.template_shell import shell, template_css
from video_pipeline.renderers.html.template_core import *  # noqa: F401,F403
from video_pipeline.renderers.html.template_inspection import *  # noqa: F401,F403
from video_pipeline.renderers.html.template_content import *  # noqa: F401,F403
from video_pipeline.renderers.html.template_data import *  # noqa: F401,F403
from video_pipeline.renderers.html.template_metaphor import render_metaphor


def body_for(frame: dict, screenshot_dir: Path) -> str:
    metaphor_body = render_metaphor(frame)
    if metaphor_body:
        return metaphor_body
    page_type = creative_type(frame)
    renderer_name, needs_screenshot_dir = renderer_name_for(page_type, frame.get("template_family"))
    renderer = globals()[renderer_name]
    if needs_screenshot_dir:
        return renderer(frame, screenshot_dir)
    return renderer(frame)
