#!/usr/bin/env python3
"""Build Playwright jobs from 1126 settlement entries (38 URLs)."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENTRIES = ROOT / "compass-pedal-audit/media-archive-1126-settlement-entries.json"
OUT = ROOT / "compass-pedal-audit/media-archive-settlement-1126.json"
CAMPAIGN = "settlement-1126"
SUBMIT = "创立人结算·1126大总表38家"


def date_from_submit_batch(batch: str) -> tuple[str, str]:
    m = re.search(r"11月(\d{1,2})", batch or "")
    if not m:
        return "2026-11-26", "20261126"
    day = int(m.group(1))
    date_row = f"2026-11-{day:02d}"
    return date_row, f"202611{day:02d}"


def main() -> None:
    rows = json.loads(ENTRIES.read_text(encoding="utf-8"))
    jobs: list[dict] = []
    for r in rows:
        url = (r.get("url") or "").strip()
        if not url:
            continue
        date_row, date_prefix = date_from_submit_batch(r.get("submit_batch", ""))
        jobs.append(
            {
                "campaign": CAMPAIGN,
                "submit_batch": r.get("submit_batch") or SUBMIT,
                "title": r["title"],
                "seq": r["seq"],
                "media": r["media"],
                "url": url,
                "date_row": date_row,
                "date_prefix": date_prefix,
            }
        )
    OUT.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(jobs)} jobs -> {OUT}")


if __name__ == "__main__":
    main()