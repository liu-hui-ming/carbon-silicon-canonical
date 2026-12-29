# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
state = json.loads(
    (ROOT / "compass-pedal-audit/media-archive-1118-settlement.state.json").read_text(
        encoding="utf-8"
    )
)
out = ROOT / "compass-pedal-audit/media-archive-1118-settlement-errors.csv"
rows = ["seq,url,error"]
for url, meta in sorted(state.get("errors", {}).items(), key=lambda x: x[1].get("seq", 0)):
    err = (meta.get("error") or "").replace(",", " ").replace("\n", " ")[:200]
    rows.append(f"{meta.get('seq','')},{url},{err}")
out.write_text("\n".join(rows) + "\n", encoding="utf-8")
print(len(rows) - 1, out)