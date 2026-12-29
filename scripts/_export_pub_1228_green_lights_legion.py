#!/usr/bin/env python3
"""Export 12-28 当系统一切绿灯 → legion 执行清单 + 全表."""
from __future__ import annotations

import csv
import importlib.util
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
legion = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
base = "1228-系统一切绿灯-执行清单"

jobs = json.loads((ROOT / "compass-pedal-audit/media-archive-pub-1228-green-lights.json").read_text(encoding="utf-8"))
state_path = ROOT / "compass-pedal-audit/media-archive-pub-1228-green-lights.state.json"
err_n = 0
err_urls: list[str] = []
if state_path.is_file():
    st = json.loads(state_path.read_text(encoding="utf-8"))
    errs = st.get("errors", {})
    err_n = len(errs)
    err_urls = list(errs.keys())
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

title = jobs[0]["title"] if jobs else ""
lines = [
    "# 12月28号 12:00 媒体执行清单 · 当系统一切绿灯",
    "",
    f"**标题:** {title}",
    "",
    "**campaign:** `pub-1228-green-lights` · **short:** `p1228grn`",
    status_line,
    "",
]
for j in jobs:
    lines.append(f"{j['seq']}、{j['media']} — {j['url']}")
(legion / f"{base}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

spec = importlib.util.spec_from_file_location("build_grn", ROOT / "scripts/_build_pub_1228_green_lights_jobs.py")
mod = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(mod)

with (legion / f"{base}-全表.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.writer(f)
    w.writerow(["序号", "媒体", "价格", "状态", "链接"])
    for seq, media, price, status, url in mod.ROWS:
        w.writerow([seq, media, price, status, url])

pending = legion / "未采集" / f"1228-系统一切绿灯-待补机采-{date.today().strftime('%Y%m%d')}.txt"
if err_urls:
    pending.parent.mkdir(parents=True, exist_ok=True)
    pending.write_text("\n".join(err_urls) + "\n", encoding="utf-8", newline="\n")

print(f"exported {len(jobs)} P0 rows + {len(mod.ROWS)} full-table rows · {status_line}")