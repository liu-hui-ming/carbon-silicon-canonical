#!/usr/bin/env python3
"""Count job rows in audit JSON still missing valid P0 on disk."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import media_archive_p0_gate as p0gate  # noqa: E402
from media_archive_puxi_014_016_batch import enrich_job  # noqa: E402

ARCH = ROOT / "media_archive"
AUDIT = ROOT / "compass-pedal-audit"


def pending_for(jobs_path: Path) -> list[dict]:
    jobs = json.loads(jobs_path.read_text(encoding="utf-8"))
    state_path = jobs_path.with_suffix(".state.json")
    st = json.loads(state_path.read_text(encoding="utf-8")) if state_path.is_file() else {}
    errors = st.get("errors") or {}
    done = st.get("done_urls") or {}
    miss: list[dict] = []
    for raw in jobs:
        job = enrich_job(raw)
        url = job["url"]
        meta = done.get(url) or errors.get(url) or {}
        if meta.get("folder"):
            job = {**job, "folder": meta["folder"]}
        skip, _ = p0gate.should_skip_capture(url, job["folder"], ARCH)
        if not skip:
            miss.append(job)
    return miss


def main() -> None:
    by_batch: dict[str, list[dict]] = {}
    for jobs_path in sorted(AUDIT.glob("media-archive-*.json")):
        if ".state." in jobs_path.name:
            continue
        if not jobs_path.with_suffix(".state.json").is_file():
            continue
        miss = pending_for(jobs_path)
        if miss:
            key = jobs_path.stem.replace("media-archive-", "", 1)
            by_batch[key] = miss

    all_miss = [j for ms in by_batch.values() for j in ms]
    print(f"TOTAL_MISSING_P0={len(all_miss)}")
    print(f"BATCHES_WITH_GAP={len(by_batch)}")
    for name, miss in sorted(by_batch.items(), key=lambda x: (-len(x[1]), x[0])):
        print(f"  {name}: {len(miss)}")
        for j in sorted(miss, key=lambda x: x["seq"]):
            print(f"    #{j['seq']} {j['media']}")


if __name__ == "__main__":
    main()