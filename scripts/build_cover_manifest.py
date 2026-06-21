#!/usr/bin/env python3
import json, sys
from pathlib import Path

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: build_cover_manifest.py <project_title> <output.json>")
        raise SystemExit(1)
    project_title, out = sys.argv[1], Path(sys.argv[2])
    data = {
        "project_title": project_title,
        "signature": "娇姐姐玩AI",
        "cover_title": project_title,
        "cover_subtitle": None,
        "layout_type": "IP人物 + 标题信息型",
        "title_style": "强结论短标题",
        "palette": "浅底高级感",
        "ip_reference_image": None,
        "cover_prompt": None,
        "final_cover_image": None
    }
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(str(out))
