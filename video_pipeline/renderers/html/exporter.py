#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

from video_pipeline.renderers.html.branding import H, W


DEFAULT_SCREENSHOT_SCALE = 3


def screenshot_scale(value: str | None) -> int:
    if not value:
        return DEFAULT_SCREENSHOT_SCALE
    try:
        parsed = int(value)
    except ValueError:
        return DEFAULT_SCREENSHOT_SCALE
    return max(1, min(parsed, 4))


def render_png(html_paths: list[Path], image_dir: Path, scale: int = DEFAULT_SCREENSHOT_SCALE) -> list[Path]:
    from playwright.sync_api import sync_playwright

    image_dir.mkdir(parents=True, exist_ok=True)
    outputs = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=scale)
        for html_path in html_paths:
            sid = re.search(r"scene(\d+)", html_path.stem).group(1)
            out = image_dir / f"scene{sid}.png"
            page.goto(html_path.resolve().as_uri(), wait_until="load")
            page.evaluate("document.fonts && document.fonts.ready")
            page.evaluate("window.prepareStaticFrame && window.prepareStaticFrame()")
            page.screenshot(path=str(out), full_page=False)
            outputs.append(out)
        browser.close()
    return outputs
