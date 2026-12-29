#!/usr/bin/env python3
"""Ingest shots_1211_零散国产量子计算机二_2条_20261211.zip · 赛迪+红商 2 条."""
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

ZIP_GLOB = "shots_1211_零散国产量子计算机二_2条_20261211.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-1211-quantum-guoneng2-2-20261211.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_1211_quantum_guoneng2_2_20261211"
LEGION_EXTRACT = Path(
    r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_1211_quantum_guoneng2_2_20261211"
)
CAPTURE_TAG = "manual_zip_shots_1211_quantum_guoneng2_2_20261211"
TZ_CN = timezone(timedelta(hours=8))

ingest_mod.CAPTURE_TAG = CAPTURE_TAG
ingest_mod.AUDIT = AUDIT
ingest_mod.CAMPAIGN_SHORT["pub-1210-quantum-guoneng2"] = "p1210qtm2"

JOBS_PATH = ROOT / "compass-pedal-audit/media-archive-pub-1210-quantum-guoneng2.json"
STATE_PATH = ROOT / "compass-pedal-audit/media-archive-pub-1210-quantum-guoneng2.state.json"
SHOTS_SUBDIR = "shots_1211_lingsan"
TSV_SUFFIX = f"{SHOTS_SUBDIR}/result.tsv"


def resolve_zip() -> Path:
    legion_pending = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集")
    for base in (legion_pending, legion_pending.parent, ROOT / "compass-pedal-audit", ROOT):
        hits = list(base.rglob(ZIP_GLOB))
        if hits:
            return hits[0]
    raise SystemExit(f"missing {ZIP_GLOB}")


def _job_by_url_hash_suffix(row_folder: str, enriched_jobs: list[dict]) -> dict | None:
    suf = row_folder.rsplit("_", 1)[-1]
    for job in enriched_jobs:
        if job["folder"].endswith(suf):
            return job
    return None


def main() -> int:
    zip_path = resolve_zip()
    EXTRACT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(f"{stamp} 1211 quantum guoneng2 zip start {zip_path}\n", encoding="utf-8", newline="\n")

    spec = {
        "jobs_paths": [JOBS_PATH],
        "state_path": STATE_PATH,
        "shots_subdir": SHOTS_SUBDIR,
        "tsv_suffix": TSV_SUFFIX,
    }

    _orig_match = ingest_mod.job_for_row_folder
    ingest_mod.job_for_row_folder = _job_by_url_hash_suffix
    try:
        with zipfile.ZipFile(zip_path) as zf:
            zf.extractall(EXTRACT)
            summary = ingest_mod.ingest_block(zf, EXTRACT, spec, stamp)
    finally:
        ingest_mod.job_for_row_folder = _orig_match

    if LEGION_EXTRACT.is_dir():
        shutil.rmtree(LEGION_EXTRACT)
    shutil.copytree(EXTRACT, LEGION_EXTRACT)

    print(json.dumps({"zip": str(zip_path), "summary": summary}, ensure_ascii=False, indent=2))
    if summary.get("ingested") == 2 and not summary.get("failed"):
        return 0
    return 1 if summary.get("ingested", 0) == 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())