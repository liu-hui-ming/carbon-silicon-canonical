#!/usr/bin/env python3
"""Ingest shots_1229_汇总AI事故案例库3至5及IDC计费二等_15条_20261229.zip · 待补 15 夹手工收口。"""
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

ZIP_GLOB = "shots_1229_汇总AI事故案例库3至5及IDC计费二等_15条_20261229.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-1229-ac03-idc2.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_1229_ac03_idc2_20261229"
LEGION_EXTRACT = Path(
    r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_1229_ac03_idc2_20261229"
)
CAPTURE_TAG = "manual_zip_shots_1229_ac03_idc2"
TZ_CN = timezone(timedelta(hours=8))

ingest_mod.CAPTURE_TAG = CAPTURE_TAG
ingest_mod.AUDIT = AUDIT

ingest_mod.CAMPAIGN_SHORT.update(
    {
        "pub-1223-ai-case03": "p1223ac03",
        "pub-1223-ai-case04": "p1223ac04",
        "pub-1223-ai-case05": "p1223ac05",
        "pub-1224-idc-billing2": "p1224idc2",
        "pub-1228-green-lights": "p1228grn",
    }
)

SHARED = {
    "shots_subdir": "shots_1229_huizong",
    "tsv_suffix": "shots_1229_huizong/result.tsv",
}

JOBS_SPECS = [
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1223-ai-case03.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1223-ai-case03.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1223-ai-case04.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1223-ai-case04.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1223-ai-case05.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1223-ai-case05.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1224-idc-billing2.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1224-idc-billing2.state.json",
    },
    {
        **SHARED,
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1228-green-lights.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1228-green-lights.state.json",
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
    if EXTRACT.is_dir():
        shutil.rmtree(EXTRACT)
    EXTRACT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(
        f"{stamp} 1229 ac03-ac05/idc2/grn manual zip start zip={zip_path}\n",
        encoding="utf-8",
        newline="\n",
    )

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