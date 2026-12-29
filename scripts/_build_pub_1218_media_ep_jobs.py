#!/usr/bin/env python3
"""12-18 采集 · 光明网变压器 / 央视网机器人赛 / 央广网供应链 · 三单稿."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = "pub-1218-media-ep"
BATCH = "12-16/17 单稿EP · 算力电力 + 人形机器人 + 供应链"

JOBS = [
    {
        "campaign": CAMPAIGN,
        "submit_batch": BATCH,
        "title": "变压器出口数据走高 算力浪潮倒逼电力装备升级",
        "seq": 1,
        "media": "光明网首发",
        "url": "https://share.gmw.cn/economy/2026-12/16/content_39156992.htm",
        "date_row": "2026-12-16",
        "date_prefix": "20261216",
    },
    {
        "campaign": CAMPAIGN,
        "submit_batch": BATCH,
        "title": "2026人形机器人与具身智能实景实训挑战赛在马鞍山落幕",
        "seq": 2,
        "media": "央视网（首发）",
        "url": "https://jingji.cctv.com/2026/12/16/ARTIybTVW0vLgbEzyQ1UCe3P261216.shtml",
        "date_row": "2026-12-16",
        "date_prefix": "20261216",
    },
    {
        "campaign": CAMPAIGN,
        "submit_batch": BATCH,
        "title": "国内机器人供应链制造能力快速成熟",
        "seq": 3,
        "media": "央广网转载",
        "url": "https://www.cnr.cn/shanghai/shzx/zq/20261217/t20261217_527907512.shtml",
        "date_row": "2026-12-17",
        "date_prefix": "20261217",
    },
]


def main() -> None:
    path = ROOT / f"compass-pedal-audit/media-archive-{CAMPAIGN}.json"
    path.write_text(json.dumps(JOBS, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(JOBS)} jobs")


if __name__ == "__main__":
    main()