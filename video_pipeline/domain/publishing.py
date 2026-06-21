#!/usr/bin/env python3
from __future__ import annotations

import re
from typing import Any


DEFAULT_SIGNATURE = "娇姐玩AI"
DEFAULT_PUBLIC_ACCOUNT = "娇姐话AI圈"
DEFAULT_CTA = f"想看更完整的拆解和实操，欢迎关注公众号：{DEFAULT_PUBLIC_ACCOUNT}。"


def clean_text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def extract_public_account(*values: Any, default: str = DEFAULT_PUBLIC_ACCOUNT) -> str:
    text = "\n".join(clean_text(value) for value in values if clean_text(value))
    if not text:
        return default

    patterns = [
        r"微信公众号[:：]\s*([A-Za-z0-9_\-\u4e00-\u9fff ]{2,24})",
        r"公众号[:：]\s*([A-Za-z0-9_\-\u4e00-\u9fff ]{2,24})",
        r"关注微信公众号[:：]?\s*([A-Za-z0-9_\-\u4e00-\u9fff ]{2,24})",
        r"关注公众号[:：]?\s*([A-Za-z0-9_\-\u4e00-\u9fff ]{2,24})",
    ]
    for pattern in patterns:
        matches = re.findall(pattern, text)
        if not matches:
            continue
        account = clean_text(matches[-1]).strip(" ，。；;：:")
        if account:
            return account
    return default


def ending_cta_for(public_account: str | None) -> str:
    account = clean_text(public_account) or DEFAULT_PUBLIC_ACCOUNT
    return f"更多 AI 干货，关注公众号：{account}。"

