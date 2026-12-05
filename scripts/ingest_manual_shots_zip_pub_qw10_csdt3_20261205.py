#!/usr/bin/env python3
"""Ingest shots_1205_六批全维推演10至12及碳硅道统1至3_37条_20261205.zip · 手工补档 37 条。"""
from __future__ import annotations

import json
import shutil
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(ROOT / "scripts"))
from ingest_manual_shots_zip_pub_1127_20261201 import ingest_block  # noqa: E402

ZIP_NAME = "shots_1205_六批全维推演10至12及碳硅道统1至3_37条_20261205.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-qw10-csdt3-20261205.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_pub_qw10_csdt3_20261205"
LEGION_EXTRACT = Path(
    r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_pub_qw10_csdt3_20261205"
)
CAPTURE_TAG = "manual_zip_shots_qw10_csdt3_20261205"
TZ_CN = timezone(timedelta(hours=8))

import ingest_manual_shots_zip_pub_1127_20261201 as ingest_mod

ingest_mod.CAPTURE_TAG = CAPTURE_TAG
ingest_mod.AUDIT = AUDIT

JOBS_SPECS = [
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1202-1100-qw10.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1202-1100-qw10.state.json",
        "shots_subdir": "shots_1205_qw10",
        "tsv_suffix": "shots_1205_qw10/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1202-1100-qw11.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1202-1100-qw11.state.json",
        "shots_subdir": "shots_1205_qw11",
        "tsv_suffix": "shots_1205_qw11/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-qw12.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-qw12.state.json",
        "shots_subdir": "shots_1205_qw12",
        "tsv_suffix": "shots_1205_qw12/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-csdt1.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-csdt1.state.json",
        "shots_subdir": "shots_1205_csdt1",
        "tsv_suffix": "shots_1205_csdt1/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-csdt2.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-csdt2.state.json",
        "shots_subdir": "shots_1205_csdt2",
        "tsv_suffix": "shots_1205_csdt2/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-csdt3.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1203-1100-csdt3.state.json",
        "shots_subdir": "shots_1205_csdt3",
        "tsv_suffix": "shots_1205_csdt3/result.tsv",
    },
]

ingest_mod.CAMPAIGN_SHORT.update(
    {
        "pub-1202-1100-qw10": "p1202qw10",
        "pub-1202-1100-qw11": "p1202qw11",
        "pub-1203-1100-qw12": "p1203qw12",
        "pub-1203-1100-csdt1": "p1203csdt1",
        "pub-1203-1100-csdt2": "p1203csdt2",
        "pub-1203-1100-csdt3": "p1203csdt3",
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
    AUDIT.write_text(f"{stamp} qw10-csdt3 manual zip start zip={zip_path}\n", encoding="utf-8", newline="\n")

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