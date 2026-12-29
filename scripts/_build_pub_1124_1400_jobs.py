#!/usr/bin/env python3
"""Build batch jobs for 11-24 14:00 kunlun + shuangmiao lists."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "compass-pedal-audit"

SPECS = [
    (
        "pub-1124-1400-kunlun",
        "11月24号14:00发布媒体执行清单·昆仑新材",
        AUDIT / "media-archive-pub-1124-1400-kunlun.json",
    ),
    (
        "pub-1124-1400-shuangmiao",
        "11月24号14:00发布媒体执行清单·双锚017",
        AUDIT / "media-archive-pub-1124-1400-shuangmiao.json",
    ),
]

OUT = AUDIT / "media-archive-pub-1124-1400.json"


def main() -> None:
    jobs: list[dict] = []
    for campaign, batch, path in SPECS:
        rows = json.loads(path.read_text(encoding="utf-8"))
        for r in rows:
            url = (r.get("url") or "").strip()
            if not url or r.get("publisher_status", "").startswith("已退稿"):
                continue
            jobs.append(
                {
                    "campaign": campaign,
                    "submit_batch": batch,
                    "title": r["title"],
                    "seq": r["seq"],
                    "media": r["media"],
                    "url": url,
                    "date_row": "2026-11-24",
                    "date_prefix": "20261124",
                }
            )
    OUT.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(jobs)} jobs -> {OUT}")


if __name__ == "__main__":
    main()