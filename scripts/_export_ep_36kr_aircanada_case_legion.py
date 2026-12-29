#!/usr/bin/env python3
"""Export 36氪 Air Canada 案例单条 → legion 执行清单."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
jobs = json.loads(
    (ROOT / "compass-pedal-audit/media-archive-ep-36kr-aircanada-1204.json").read_text(encoding="utf-8")
)
legion = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
base = "1204-36氪-AirCanada案例库-执行清单"

(legion / f"{base}.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
with (legion / f"{base}.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.DictWriter(f, fieldnames=["seq", "media", "url", "campaign", "title"], extrasaction="ignore")
    w.writeheader()
    for j in jobs:
        w.writerow(j)

lines = [
    "# 碳硅道统案例库 · 36氪官方首发 · Air Canada",
    "",
    f"**标题:** {jobs[0]['title']}",
    "",
    "| seq | 媒体 | URL |",
    "| --- | --- | --- |",
]
for j in jobs:
    lines.append(f"| {j['seq']} | {j['media']} | {j['url']} |")
(legion / f"{base}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print(f"exported {len(jobs)} rows")