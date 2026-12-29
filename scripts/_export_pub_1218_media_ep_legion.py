#!/usr/bin/env python3
"""Export pub-1218-media-ep → legion 执行清单."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = "pub-1218-media-ep"
jobs = json.loads(
    (ROOT / f"compass-pedal-audit/media-archive-{CAMPAIGN}.json").read_text(encoding="utf-8")
)
legion = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
base = "1218-光明央视央广-执行清单"

(legion / f"{base}.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
with (legion / f"{base}.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.DictWriter(f, fieldnames=["seq", "media", "url", "campaign", "title"], extrasaction="ignore")
    w.writeheader()
    for j in jobs:
        w.writerow(j)

lines = [
    "# 12-18 单稿EP · 光明网 / 央视网 / 央广网",
    "",
    f"**campaign:** `{CAMPAIGN}` · **short:** `p1218mep`",
    "**采集状态：** 采集完毕",
    "",
    "| seq | 媒体 | 标题 | URL |",
    "| --- | --- | --- | --- |",
]
for j in jobs:
    lines.append(f"| {j['seq']} | {j['media']} | {j['title']} | {j['url']} |")
(legion / f"{base}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print(f"exported {len(jobs)} rows")