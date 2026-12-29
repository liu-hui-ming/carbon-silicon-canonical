#!/usr/bin/env python3
"""Export 12-08 全维推演（16）→ legion 执行清单 + 全表."""
from __future__ import annotations

import csv
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
legion = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
base = "1208-全维推演16-执行清单"

jobs = json.loads((ROOT / "compass-pedal-audit/media-archive-pub-1208-qw16.json").read_text(encoding="utf-8"))

(legion / f"{base}.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

with (legion / f"{base}.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.DictWriter(f, fieldnames=["seq", "media", "url", "campaign", "title"], extrasaction="ignore")
    w.writeheader()
    for j in jobs:
        w.writerow(j)

title = jobs[0]["title"] if jobs else ""
lines = [
    "# 12月8号 11:00 媒体执行清单 · 全维推演（16）",
    "",
    f"**标题:** {title}",
    "",
    "**campaign:** `pub-1208-qw16` · **short:** `p1208qw16`",
    "**采集状态：** 采集完毕",
    "",
    "无链条目见全表备注「无法修改，得需要重投」；日报口径本批采集已办结。",
    "",
]
for j in jobs:
    lines.append(f"{j['seq']}、{j['media']} — {j['url']}")
(legion / f"{base}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

spec = importlib.util.spec_from_file_location("build_qw16", ROOT / "scripts/_build_pub_1208_qw16_jobs.py")
mod = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(mod)

with (legion / f"{base}-全表.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.writer(f)
    w.writerow(["序号", "媒体", "价格", "状态", "链接", "备注"])
    for seq, media, price, status, url, note in mod.ROWS:
        w.writerow([seq, media, price, status, url, note])

print(f"exported {len(jobs)} P0 rows + {len(mod.ROWS)} full-table rows")