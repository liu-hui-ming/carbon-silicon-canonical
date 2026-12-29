#!/usr/bin/env python3
"""Ingest shots_1209_三批国能煤炭二计量二及谱系022_7条_20261209.zip · 手工补档 7 条。"""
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

ZIP_GLOB = "shots_1209_三批国能煤炭二计量二及谱系022_7条_20261209.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-1209-gnmt-jl-p022-20261209.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_1209_gnmt_jl_p022_20261209"
LEGION_EXTRACT = Path(
    r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_1209_gnmt_jl_p022_20261209"
)
CAPTURE_TAG = "manual_zip_shots_1209_gnmt_jl_p022_20261209"
TZ_CN = timezone(timedelta(hours=8))

ingest_mod.CAPTURE_TAG = CAPTURE_TAG
ingest_mod.AUDIT = AUDIT

ingest_mod.CAMPAIGN_SHORT.update(
    {
        "pub-1207-guoneng-coal2": "p1207gn2",
        "pub-1207-metrology2": "p1207jl2",
        "pub-1208-puxi-022": "p1208p022",
    }
)

JOBS_SPECS = [
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1207-guoneng-coal2.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1207-guoneng-coal2.state.json",
        "shots_subdir": "shots_1209_gnmt2",
        "tsv_suffix": "shots_1209_gnmt2/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1207-metrology2.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1207-metrology2.state.json",
        "shots_subdir": "shots_1209_jl2",
        "tsv_suffix": "shots_1209_jl2/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1208-puxi-022.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1208-puxi-022.state.json",
        "shots_subdir": "shots_1209_px022",
        "tsv_suffix": "shots_1209_px022/result.tsv",
    },
]


def resolve_zip() -> Path:
    legion_pending = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集")
    for base in (legion_pending, legion_pending.parent, ROOT / "compass-pedal-audit", ROOT):
        hits = list(base.rglob(ZIP_GLOB))
        if hits:
            return hits[0]
    raise SystemExit(f"missing {ZIP_GLOB}")


def main() -> int:
    zip_path = resolve_zip()
    EXTRACT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(f"{stamp} 1209 gnmt/jl/p022 zip start {zip_path}\n", encoding="utf-8", newline="\n")

    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(EXTRACT)
        summaries = [ingest_mod.ingest_block(zf, EXTRACT, spec, stamp) for spec in JOBS_SPECS]

    if LEGION_EXTRACT.is_dir():
        shutil.rmtree(LEGION_EXTRACT)
    shutil.copytree(EXTRACT, LEGION_EXTRACT)

    out = {"zip": str(zip_path), "summaries": summaries}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    total = sum(s.get("ingested", 0) for s in summaries)
    hard = [f for s in summaries for f in s.get("failed", [])]
    return 0 if total == 7 and not hard else 1 if total == 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())