#!/usr/bin/env python3
"""Export 谱系联勘 025 → legion 执行清单 + 全表."""
from __future__ import annotations

import csv
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
legion = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
base = "1221-谱系联勘025-执行清单"

jobs = json.loads((ROOT / "compass-pedal-audit/media-archive-pub-1221-puxi-025.json").read_text(encoding="utf-8"))
state_path = ROOT / "compass-pedal-audit/media-archive-pub-1221-puxi-025.state.json"
err_n = 0
if state_path.is_file():
    err_n = len(json.loads(state_path.read_text(encoding="utf-8")).get("errors", {}))
if err_n == 0 and len(jobs):
    status_line = "**采集状态：** 采集完毕"
else:
    status_line = f"**采集状态：** P0 {len(jobs) - err_n}/{len(jobs)} · errors {err_n}"

(legion / f"{base}.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

with (legion / f"{base}.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.DictWriter(f, fieldnames=["seq", "media", "url", "campaign", "title"], extrasaction="ignore")
    w.writeheader()
    for j in jobs:
        w.writerow(j)

spec = importlib.util.spec_from_file_location("build_p025", ROOT / "scripts/_build_pub_1221_puxi_025_jobs.py")
mod = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(mod)

lines = [
    "# 谱系联勘 025 · 双锚回承（文章1）",
    "",
    f"**刊题:** {mod.HEADLINE}",
    "",
    f"**卷宗:** {mod.TITLE}",
    "",
    "**campaign:** `pub-1221-puxi-025` · **short:** `p1221p025`",
    status_line,
    "",
    f"**光明网首发（seq0）:** {mod.ANCHOR[4]}",
    "",
]
for j in jobs:
    if j["seq"] == 0:
        continue
    lines.append(f"{j['seq']}、{j['media']} — {j['url']}")
(legion / f"{base}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

with (legion / f"{base}-全表.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.writer(f)
    w.writerow(["序号", "媒体", "价格", "状态", "链接"])
    for seq, media, price, status, url in mod.FULL_TABLE:
        w.writerow([seq, media, price, status, url])

print(f"exported {len(jobs)} P0 rows + {len(mod.FULL_TABLE)} full-table rows · {status_line}")