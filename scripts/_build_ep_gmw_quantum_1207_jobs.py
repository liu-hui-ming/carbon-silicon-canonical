#!/usr/bin/env python3
"""光明网经济 · 国产量子计算机商用交付 · 单条 job JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "从样机到商用交付：国产量子计算机重塑高端算力产业经济版图"
URL = "https://economy.gmw.cn/2026-12/07/content_39142669.htm"


def main() -> None:
    jobs = [
        {
            "campaign": "ep-gmw-quantum-1207",
            "submit_batch": "光明网经济首发 · 国产量子计算机",
            "title": TITLE,
            "seq": 1,
            "media": "光明网首发",
            "url": URL,
            "date_row": "2026-12-07",
            "date_prefix": "20261207",
            "order_no": "01M977Q0J9RCRKEQV9MJ81AJJK",
        }
    ]
    path = ROOT / "compass-pedal-audit/media-archive-ep-gmw-quantum-1207.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()