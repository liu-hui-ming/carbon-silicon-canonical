#!/usr/bin/env python3
"""Ingest shots_1208_huizong_成功24条_20261208.zip · 待补汇总 24 夹手工收口。"""
from __future__ import annotations

import json
import shutil
import zipfile
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(ROOT / "scripts"))
import ingest_manual_shots_zip_pub_1127_20261201 as ingest_mod  # noqa: E402

ZIP_GLOB = "shots_1208_huizong_成功24条_20261208.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-huizong-20261208.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_huizong_20261208"
LEGION_EXTRACT = Path(
    r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_huizong_20261208"
)
CAPTURE_TAG = "manual_zip_shots_huizong_20261208"
TZ_CN = timezone(timedelta(hours=8))

ingest_mod.CAPTURE_TAG = CAPTURE_TAG
ingest_mod.AUDIT = AUDIT

ingest_mod.CAMPAIGN_SHORT.update(
    {
        "fabu-report": "faburpt",
        "pub-1203-aircanada-case": "p1203airac",
        "pub-1203-getty-stability-case": "p1203getty",
        "pub-1203-uber-az-case": "p1203uber",
        "pub-1204-1100-uber": "p1204uber",
        "pub-1204-1100-uber2": "p1204ubr2",
        "pub-1204-1100-workday": "p1204wd",
        "pub-1207-guoneng-coal2": "p1207gn2",
    }
)

SHARED = {
    "shots_subdir": "shots_1208_huizong",
    "tsv_suffix": "shots_1208_huizong/result.tsv",
}

JOBS_SPECS = [
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-fabu-report.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-fabu-report.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1203-aircanada-case.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1203-aircanada-case.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1203-getty-stability-case.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1203-getty-stability-case.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1203-uber-az-case.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1203-uber-az-case.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-uber.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-uber.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-uber2.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-uber2.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-workday.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-workday.state.json",
    },
]


def resolve_zip() -> Path:
    legion_pending = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集")
    for base in (legion_pending, legion_pending.parent, ROOT / "compass-pedal-audit", ROOT):
        hits = list(base.rglob(ZIP_GLOB))
        if hits:
            return hits[0]
    raise SystemExit(f"missing {ZIP_GLOB}")


def ingest_block_filtered(zf: zipfile.ZipFile, extract_root: Path, spec: dict, stamp: str) -> dict:
    rows = ingest_mod.load_tsv_from_zip(zf, spec["tsv_suffix"])
    raw_jobs = json.loads(spec["jobs_paths"][0].read_text(encoding="utf-8"))
    enriched = [ingest_mod.enrich_job(j) for j in raw_jobs]
    matched = []
    for row in rows:
        folder = (row.get("folder") or "").strip()
        if ingest_mod.job_for_row_folder(folder, enriched):
            matched.append(row)
    spec_copy = {**spec, "tsv_suffix": spec["tsv_suffix"]}

    orig_load = ingest_mod.load_tsv_from_zip

    def _fake_load(_zf, _suffix):
        return matched

    ingest_mod.load_tsv_from_zip = _fake_load
    try:
        return ingest_mod.ingest_block(zf, extract_root, spec_copy, stamp)
    finally:
        ingest_mod.load_tsv_from_zip = orig_load


def main() -> int:
    zip_path = resolve_zip()
    EXTRACT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(f"{stamp} huizong manual zip start zip={zip_path}\n", encoding="utf-8", newline="\n")

    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(EXTRACT)
        summaries = [ingest_block_filtered(zf, EXTRACT, spec, stamp) for spec in JOBS_SPECS]

    if LEGION_EXTRACT.is_dir():
        shutil.rmtree(LEGION_EXTRACT)
    shutil.copytree(EXTRACT, LEGION_EXTRACT)

    out = {"zip": str(zip_path), "summaries": summaries}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    hard_fail = [
        f
        for s in summaries
        for f in s.get("failed", [])
        if not (f.startswith("no job") or f.startswith("no shot dir"))
    ]
    total = sum(s.get("ingested", 0) for s in summaries)
    return 0 if not hard_fail else 1 if total == 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())