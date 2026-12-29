#!/usr/bin/env python3
"""Export pub-1229-media-ep → legion 执行清单."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = "pub-1229-media-ep"
jobs = json.loads(
    (ROOT / f"compass-pedal-audit/media-archive-{CAMPAIGN}.json").read_text(encoding="utf-8")
)
state_path = ROOT / f"compass-pedal-audit/media-archive-{CAMPAIGN}.state.json"
err_n = len(json.loads(state_path.read_text(encoding="utf-8")).get("errors", {})) if state_path.is_file() else 0
status = "采集完毕" if err_n == 0 and jobs else f"P0 {len(jobs) - err_n}/{len(jobs)} · errors {err_n}"

legion = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
base = "1229-人民网光明网单稿EP-执行清单"

(legion / f"{base}.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
with (legion / f"{base}.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
    w = csv.DictWriter(f, fieldnames=["seq", "media", "url", "campaign", "title"], extrasaction="ignore")
    w.writeheader()
    for j in jobs:
        w.writerow(j)

lines = [
    "# 12-29 单稿EP · 人民网 / 光明网",
    "",
    f"**campaign:** `{CAMPAIGN}` · **short:** `p1229mep`",
    f"**采集状态：** {status}",
    "",
]
for j in jobs:
    lines.append(f"{j['seq']}、{j['media']} · {j['title']} — {j['url']}")
(legion / f"{base}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print(f"exported {len(jobs)} rows · {status}")