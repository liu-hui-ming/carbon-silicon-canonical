#!/usr/bin/env python3
"""Remove dropped URLs from jobs queues and state.errors."""
from __future__ import annotations

import json
from pathlib import Path

from capture_drop_urls import DROP_URLS, DROP_NOTE

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "compass-pedal-audit/capture-drops-20261209.json"

TARGETS = [
    ROOT / "compass-pedal-audit/media-archive-fabu-report.json",
    ROOT / "compass-pedal-audit/media-archive-fabu-report.state.json",
    ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-uber.json",
    ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-uber.state.json",
]


def main() -> None:
    dropped_audit: list[dict] = []

    jobs_path = ROOT / "compass-pedal-audit/media-archive-fabu-report.json"
    if jobs_path.is_file():
        jobs = json.loads(jobs_path.read_text(encoding="utf-8"))
        kept = [j for j in jobs if j["url"].strip() not in DROP_URLS]
        removed = [j for j in jobs if j["url"].strip() in DROP_URLS]
        jobs_path.write_text(json.dumps(kept, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        dropped_audit.extend({"campaign": "fabu-report", **j} for j in removed)

    for state_name in (
        "media-archive-fabu-report.state.json",
        "media-archive-pub-1204-1100-uber.state.json",
    ):
        sp = ROOT / "compass-pedal-audit" / state_name
        if not sp.is_file():
            continue
        state = json.loads(sp.read_text(encoding="utf-8"))
        errors = state.get("errors") or {}
        for u in list(errors):
            if u.strip() in DROP_URLS:
                dropped_audit.append({"state": state_name, "url": u, "error": errors.pop(u)})
        sp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    AUDIT.write_text(
        json.dumps({"note": DROP_NOTE, "urls": sorted(DROP_URLS), "removed": dropped_audit}, ensure_ascii=False, indent=2)
        + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"dropped {len(dropped_audit)} queue/error entries -> {AUDIT.name}")


if __name__ == "__main__":
    main()