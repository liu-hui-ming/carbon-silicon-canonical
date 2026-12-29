#!/usr/bin/env python3
"""新华网客户端 H5 · 储能产研适配（光明网原发）· 单条 job JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "储能装机迈过1.5亿千瓦之后 产研适配这一环怎么补"
URL = (
    "https://my-h5news.app.xinhuanet.com/h5/article.html?"
    "articleId=202612011d927a06bfb2489d99ae9d331ee068b8"
)


def main() -> None:
    jobs = [
        {
            "campaign": "ep-xinhua-h5-storage-1201",
            "submit_batch": "新华网客户端 H5 单链采集",
            "title": TITLE,
            "seq": 1,
            "media": "新华网客户端（H5）",
            "url": URL,
            "date_row": "2026-12-01",
            "date_prefix": "20261201",
        }
    ]
    path = ROOT / "compass-pedal-audit/media-archive-ep-xinhua-h5-storage-1201.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()