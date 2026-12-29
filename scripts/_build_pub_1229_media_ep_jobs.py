#!/usr/bin/env python3
"""12-29 采集 · 人民网启元机器人 / 光明网先进制造集群 · 两单稿."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = "pub-1229-media-ep"
BATCH = "12-29 单稿EP · 人民网 + 光明网"

JOBS = [
    {
        "campaign": CAMPAIGN,
        "submit_batch": BATCH,
        "title": "启元机器人个人机器人实现万台下线",
        "seq": 1,
        "media": "人民网转载",
        "url": "https://app.people.cn/h5/detail/normal/7154632204928000",
        "date_row": "2026-12-29",
        "date_prefix": "20261229",
    },
    {
        "campaign": CAMPAIGN,
        "submit_batch": BATCH,
        "title": "16个先进制造集群扩容 产业培育进入动态评估期",
        "seq": 2,
        "media": "光明网首发",
        "url": "https://economy.gmw.cn/2026-12/24/content_39173633.htm",
        "date_row": "2026-12-24",
        "date_prefix": "20261224",
    },
]


def main() -> None:
    path = ROOT / f"compass-pedal-audit/media-archive-{CAMPAIGN}.json"
    path.write_text(json.dumps(JOBS, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(JOBS)} jobs")


if __name__ == "__main__":
    main()