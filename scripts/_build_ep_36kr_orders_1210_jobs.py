#!/usr/bin/env python3
"""36氪官方首发 · 订单 EP 三条（3D-MIND / Uber / Getty）· job JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ROWS = [
    {
        "order_no": "01M8ZZ2W3GC9Y9M6HNPZ6DASY7",
        "title": "碳硅道统｜全维推演（13）‑生物‑电子混合介质勘伪：3D‑MIND实验、碳硅异构构想与证据隔离标尺",
        "url": "https://36kr.com/p/4105950447748869?channel=wechat",
        "seq": 1,
    },
    {
        "order_no": "01M8ZZ2W3GC9Y9M6HNPZ6DASY7",
        "title": "碳硅道统｜Uber亚利桑那州自动驾驶致死案：​当算法在生死边缘“犹豫”",
        "url": "https://m.36kr.com/p/4104880716072710?channel=wechat",
        "seq": 2,
    },
    {
        "order_no": "01M8ZYV2C73GAZQ54C3TX66QBR",
        "title": "碳硅道统｜Getty诉Stability AI案复盘：​当“术”的狂奔撞上“道”的滞后",
        "url": "https://m.36kr.com/p/4103208253588995?channel=wechat",
        "seq": 3,
    },
]


def main() -> None:
    jobs = [
        {
            "campaign": "ep-36kr-orders-1210",
            "submit_batch": "36氪官方首发 · 订单 EP",
            "title": r["title"],
            "seq": r["seq"],
            "media": "36氪官方首发",
            "url": r["url"],
            "date_row": "2026-12-10",
            "date_prefix": "20261210",
            "order_no": r["order_no"],
        }
        for r in ROWS
    ]
    path = ROOT / "compass-pedal-audit/media-archive-ep-36kr-orders-1210.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()