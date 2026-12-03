#!/usr/bin/env python3
"""Ingest shots_1203_六批全维推演4至9_32条_20261203.zip · qw4–qw9 手工补档 32 条。"""
from __future__ import annotations

import json
import shutil
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(ROOT / "scripts"))
from ingest_manual_shots_zip_pub_1127_20261201 import (  # noqa: E402
    AUDIT as _,
    CAPTURE_TAG as _ct,
    ingest_block,
    load_tsv_from_zip,
)

ZIP_NAME = "shots_1203_六批全维推演4至9_32条_20261203.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-qw4-qw9-20261203.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_pub_qw4_qw9_20261203"
LEGION_EXTRACT = Path(
    r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_pub_qw4_qw9_20261203"
)
CAPTURE_TAG = "manual_zip_shots_qw4_qw9_20261203"
TZ_CN = timezone(timedelta(hours=8))

# Patch capture tag into ingest module for this run
import ingest_manual_shots_zip_pub_1127_20261201 as ingest_mod

ingest_mod.CAPTURE_TAG = CAPTURE_TAG
ingest_mod.AUDIT = AUDIT

JOBS_SPECS = [
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-qw4.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-qw4.state.json",
        "shots_subdir": "shots_1203_qw4",
        "tsv_suffix": "shots_1203_qw4/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1130-1100-qw5.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1130-1100-qw5.state.json",
        "shots_subdir": "shots_1203_qw5",
        "tsv_suffix": "shots_1203_qw5/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1130-1100-qw6.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1130-1100-qw6.state.json",
        "shots_subdir": "shots_1203_qw6",
        "tsv_suffix": "shots_1203_qw6/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1201-1100-qw7.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1201-1100-qw7.state.json",
        "shots_subdir": "shots_1203_qw7",
        "tsv_suffix": "shots_1203_qw7/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1201-1100-qw8.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1201-1100-qw8.state.json",
        "shots_subdir": "shots_1203_qw8",
        "tsv_suffix": "shots_1203_qw8/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1201-1100-qw9.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1201-1100-qw9.state.json",
        "shots_subdir": "shots_1203_qw9",
        "tsv_suffix": "shots_1203_qw9/result.tsv",
    },
]

ingest_mod.CAMPAIGN_SHORT.update(
    {
        "pub-1127-1100-qw4": "p1127qw4",
        "pub-1130-1100-qw5": "p1130qw5",
        "pub-1130-1100-qw6": "p1130qw6",
        "pub-1201-1100-qw7": "p1201qw7",
        "pub-1201-1100-qw8": "p1201qw8",
        "pub-1201-1100-qw9": "p1201qw9",
    }
)


def resolve_zip() -> Path:
    legion_pending = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集")
    for base in (legion_pending, legion_pending.parent, ROOT / "compass-pedal-audit", ROOT):
        hits = list(base.rglob(ZIP_NAME))
        if hits:
            return hits[0]
    raise SystemExit(f"missing {ZIP_NAME}")


def main() -> int:
    zip_path = resolve_zip()
    EXTRACT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(f"{stamp} qw4-qw9 manual zip start zip={zip_path}\n", encoding="utf-8", newline="\n")

    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(EXTRACT)
        summaries = [ingest_block(zf, EXTRACT, spec, stamp) for spec in JOBS_SPECS]

    if LEGION_EXTRACT.is_dir():
        shutil.rmtree(LEGION_EXTRACT)
    shutil.copytree(EXTRACT, LEGION_EXTRACT)

    out = {"zip": str(zip_path), "summaries": summaries}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    any_fail = any(s["failed"] for s in summaries)
    return 0 if not any_fail else 1


if __name__ == "__main__":
    raise SystemExit(main())