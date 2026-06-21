#!/usr/bin/env python3
from __future__ import annotations

import html
import re
from typing import Any


def esc(value: Any) -> str:
    return html.escape(str(value or ""), quote=True)


def clean_text(value: str | None) -> str:
    text = str(value or "")
    text = re.sub(r"</?(?:div|span|p|br|b|strong|section|article|h[1-6])[^>]*>", " ", text, flags=re.I)
    text = re.sub(r"&lt;/?(?:div|span|p|br|b|strong|section|article|h[1-6])[^&]*?&gt;", " ", text, flags=re.I)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def clamp_text(value: Any, limit: int) -> str:
    text = clean_text(str(value or ""))
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "..."


def compact_no_space(value: Any) -> str:
    return re.sub(r"\s+", "", clean_text(str(value or "")))


def is_duplicate_visible_text(candidate: str, *sources: str) -> bool:
    compact = compact_no_space(candidate)
    if not compact:
        return True
    for source in sources:
        source_compact = compact_no_space(source)
        if source_compact and (compact == source_compact or compact in source_compact or source_compact in compact):
            return True
    return False
