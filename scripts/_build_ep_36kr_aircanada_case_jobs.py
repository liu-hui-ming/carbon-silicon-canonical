#!/usr/bin/env python3
"""碳硅道统案例库 · Air Canada · 36氪官方首发 · 单条 job JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统案例库｜Air Canada案：自动化系统的规则失守与校验启示"
URL = "https://m.36kr.com/p/4097758816568578?channel=wechat"


def main() -> None:
    jobs = [
        {
            "campaign": "ep-36kr-aircanada-1204",
            "submit_batch": "碳硅道统案例库 · 36氪官方首发",
            "title": TITLE,
            "seq": 1,
            "media": "36氪官方首发",
            "url": URL,
            "date_row": "2026-12-04",
            "date_prefix": "20261204",
            "order_no": "01M8ZZ1KD72N9T5BBE7H5V6CH4",
        }
    ]
    path = ROOT / "compass-pedal-audit/media-archive-ep-36kr-aircanada-1204.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()