#!/usr/bin/env python3
"""新华网 app · 国能煤炭破百亿吨 · 单条 job JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "国能煤炭销量破百亿吨 央企压舱石筑牢能源保供"
URL = (
    "https://app.xinhuanet.com/news/article.html?"
    "articleId=202612070125226b0bb64a169e2d49925844c035"
)


def main() -> None:
    jobs = [
        {
            "campaign": "ep-xinhuanet-guoneng-coal-1207",
            "submit_batch": "新华网客户端单链 · 国能煤炭",
            "title": TITLE,
            "seq": 1,
            "media": "新华网（转载）",
            "url": URL,
            "date_row": "2026-12-07",
            "date_prefix": "20261207",
        }
    ]
    path = ROOT / "compass-pedal-audit/media-archive-ep-xinhuanet-guoneng-coal-1207.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()