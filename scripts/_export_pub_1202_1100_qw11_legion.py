#!/usr/bin/env python3
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
jobs = json.loads((ROOT / "compass-pedal-audit/media-archive-pub-1202-1100-qw11.json").read_text(encoding="utf-8"))
legion = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
base = "1202-1100-全维推演11跨尺度全景总卷-执行清单"
(legion / f"{base}.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
with (legion / f"{base}.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.DictWriter(f, fieldnames=["seq", "media", "url", "campaign", "title"], extrasaction="ignore")
    w.writeheader()
    for j in jobs:
        w.writerow(j)
lines = [
    "# 12月2号11:00发布媒体执行清单 · 全维推演（11）跨尺度全景总卷",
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