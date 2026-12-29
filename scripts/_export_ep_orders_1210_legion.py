#!/usr/bin/env python3
"""Export 光明网量子 + 36氪四条订单 → legion 合并执行清单."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEGION = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
BASE = "1210-订单EP-光明网与36氪-执行清单"

def load_jobs(name: str) -> list[dict]:
    return json.loads((ROOT / f"compass-pedal-audit/{name}").read_text(encoding="utf-8"))


def main() -> None:
    rows: list[dict] = []
    for fname in (
        "media-archive-ep-gmw-quantum-1207.json",
        "media-archive-ep-36kr-orders-1210.json",
        "media-archive-ep-36kr-aircanada-1204.json",
    ):
        p = ROOT / "compass-pedal-audit" / fname
        if p.is_file():
            rows.extend(json.loads(p.read_text(encoding="utf-8")))
    rows.sort(key=lambda j: j.get("order_no", ""))

    (LEGION / f"{BASE}.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    fields = ["order_no", "seq", "media", "title", "url", "campaign"]
    with (LEGION / f"{BASE}.csv").open("w", encoding="utf-8-sig", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for j in rows:
            w.writerow(j)

    lines = [
        "# 订单 EP · 光明网 + 36氪官方首发",
        "",
        "| 订单号 | 媒体 | 标题 |",
        "| --- | --- | --- |",
    ]
    for j in rows:
        t = j["title"].replace("|", "\\|")
        lines.append(f"| {j.get('order_no', '')} | {j['media']} | {t} |")
    (LEGION / f"{BASE}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"exported {len(rows)} rows")


if __name__ == "__main__":
    main()