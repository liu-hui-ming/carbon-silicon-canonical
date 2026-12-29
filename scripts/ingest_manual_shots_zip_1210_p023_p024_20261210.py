#!/usr/bin/env python3
"""Ingest shots_1210_谱系联勘023及024_4条_20261210.zip · 手工补档 4 条（023×2 + 024×2）。"""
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

ZIP_GLOB = "shots_1210_谱系联勘023及024_4条_20261210.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-1210-p023-p024-20261210.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_1210_p023_p024_20261210"
LEGION_EXTRACT = Path(
    r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_1210_p023_p024_20261210"
)
CAPTURE_TAG = "manual_zip_shots_1210_p023_p024_20261210"
TZ_CN = timezone(timedelta(hours=8))

ingest_mod.CAPTURE_TAG = CAPTURE_TAG
ingest_mod.AUDIT = AUDIT
ingest_mod.CAMPAIGN_SHORT.update(
    {
        "pub-1209-puxi-023": "p1209p023",
        "pub-1209-puxi-024": "p1209p024",
    }
)

STATE_BY_CAMPAIGN = {
    "pub-1209-puxi-023": ROOT / "compass-pedal-audit/media-archive-pub-1209-puxi-023.state.json",
    "pub-1209-puxi-024": ROOT / "compass-pedal-audit/media-archive-pub-1209-puxi-024.state.json",
}

SHOTS_SUBDIR = "shots_1210_p023024"
TSV_SUFFIX = f"{SHOTS_SUBDIR}/result.tsv"


def resolve_zip() -> Path:
    legion_pending = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集")
    for base in (legion_pending, legion_pending.parent, ROOT / "compass-pedal-audit", ROOT):
        hits = list(base.rglob(ZIP_GLOB))
        if hits:
            return hits[0]
    raise SystemExit(f"missing {ZIP_GLOB}")


def load_states() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for camp, path in STATE_BY_CAMPAIGN.items():
        if path.is_file():
            out[camp] = json.loads(path.read_text(encoding="utf-8"))
        else:
            out[camp] = {"done_urls": {}, "errors": {}}
    return out


def save_states(states: dict[str, dict]) -> None:
    for camp, path in STATE_BY_CAMPAIGN.items():
        path.write_text(json.dumps(states[camp], ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def ingest_merged(zf: zipfile.ZipFile, extract_root: Path, stamp: str) -> dict:
    jobs_paths = [
        ROOT / "compass-pedal-audit/media-archive-pub-1209-puxi-023.json",
        ROOT / "compass-pedal-audit/media-archive-pub-1209-puxi-024.json",
    ]
    raw_jobs = []
    for p in jobs_paths:
        raw_jobs.extend(json.loads(p.read_text(encoding="utf-8")))
    enriched = [ingest_mod.enrich_job(j) for j in raw_jobs]
    states = load_states()
    shots_root = extract_root / SHOTS_SUBDIR
    rows = ingest_mod.load_tsv_from_zip(zf, TSV_SUFFIX)
    ok = 0
    fail: list[str] = []

    with AUDIT.open("a", encoding="utf-8", newline="\n") as audit:
        audit.write(f"\n{stamp} merged p023+p024 rows={len(rows)}\n")
        for row in rows:
            folder = (row.get("folder") or "").strip()
            job = ingest_mod.job_for_row_folder(folder, enriched)
            if not job:
                fail.append(f"no job folder={folder}")
                continue
            camp = job["campaign"]
            state = states[camp]
            shot_dir = ingest_mod.find_shot_dir(shots_root, folder)
            if not shot_dir:
                fail.append(f"no shot dir folder={folder}")
                continue
            png_src = ingest_mod.pick_png(shot_dir, row.get("verdict", ""), row.get("shot", ""))
            if not png_src:
                fail.append(f"no png folder={folder}")
                continue
            dom = ingest_mod.pick_dom(shot_dir)
            if dom and dom.suffix in {".txt", ".html"}:
                body = (
                    dom.read_text(encoding="utf-8", errors="replace")
                    if dom.suffix == ".txt"
                    else ingest_mod.html_to_text(dom)
                )
            else:
                body = ingest_mod.html_to_text(dom) if dom else ""
            note = f"手动四要素补档 {CAPTURE_TAG}（{row.get('verdict', 'OK')} · {row.get('shot', '')}）"
            base = ingest_mod.ARCHIVE_ROOT / job["folder"]
            ev = base / "evidence-snapshots"
            ev.mkdir(parents=True, exist_ok=True)
            png_dst = ev / job["png_name"]
            shutil.copy2(png_src, png_dst)
            md_path = ingest_mod.write_md(base, job, body, note)
            md_h = ingest_mod.sha256_file(md_path)
            png_h = ingest_mod.sha256_file(png_dst)
            ingest_mod.write_manifest(base, job, md_h, png_h, md_path.stat().st_size, png_dst.stat().st_size)
            ingest_mod.append_index(job, md_h, png_h)
            done = state.setdefault("done_urls", {})
            errors = state.setdefault("errors", {})
            done[job["url"]] = {
                "folder": job["folder"],
                "md_sha256": md_h,
                "png_sha256": png_h,
                "manual_zip": CAPTURE_TAG,
            }
            errors.pop(job["url"], None)
            ok += 1
            audit.write(f"ok camp={camp} folder={job['folder']} url={job['url']}\n")

    save_states(states)
    return {"ingested": ok, "rows": len(rows), "failed": fail}


def main() -> int:
    zip_path = resolve_zip()
    EXTRACT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(f"{stamp} 1210 p023+p024 zip start {zip_path}\n", encoding="utf-8", newline="\n")

    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(EXTRACT)
        summary = ingest_merged(zf, EXTRACT, stamp)

    if LEGION_EXTRACT.is_dir():
        shutil.rmtree(LEGION_EXTRACT)
    shutil.copytree(EXTRACT, LEGION_EXTRACT)

    print(json.dumps({"zip": str(zip_path), "summary": summary}, ensure_ascii=False, indent=2))
    if summary.get("ingested") == 4 and not summary.get("failed"):
        return 0
    return 1 if summary.get("ingested", 0) == 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())