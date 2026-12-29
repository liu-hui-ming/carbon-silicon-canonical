#!/usr/bin/env python3
"""Find any file under project roots mentioning the 20 gap distribution URLs."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEGION = Path(r"e:/hundred-crayfish-legion")
JOBS = json.loads((ROOT / "compass-pedal-audit/media-archive-distribution-1113-1116.json").read_text(encoding="utf-8"))
import media_archive_p0_gate as p0gate  # noqa: E402

BAD = re.compile(r'[\\/:*?"<>|]')
CS = {"satellite-1113": "sat29", "suanli-1116": "suanli", "qiyuan-1116": "qiyuan"}
ARCHIVE = ROOT / "media_archive"
MIN = 50_000


def safe(s: str) -> str:
    return BAD.sub("_", s).strip() or "untitled"


def folder_for(j: dict) -> str:
    h = hashlib.sha256(j["url"].strip().encode()).hexdigest()[:8]
    return f"{j['date_prefix']}_{CS[j['campaign']]}_{j['seq']:04d}_{safe(j['media'])[:24]}_{h}"


def gap_jobs() -> list[dict]:
    out = []
    for j in JOBS:
        if not p0gate.folder_has_valid_p0_dir(ARCHIVE / folder_for(j), MIN):
            out.append(j)
    return out


def scan_text_roots(urls: set[str], roots: list[Path]) -> dict[str, list[str]]:
    hits: dict[str, list[str]] = {u: [] for u in urls}
    needles = {u: re.escape(u) for u in urls}
    for root in roots:
        if not root.is_dir():
            continue
        for p in root.rglob("*"):
            if not p.is_file():
                continue
            if p.suffix.lower() not in {".md", ".html", ".json", ".txt", ".tsv", ".log", ".htm"}:
                continue
            if p.stat().st_size > 5_000_000:
                continue
            try:
                text = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for u, pat in needles.items():
                if pat in text and len(hits[u]) < 8:
                    hits[u].append(str(p.relative_to(root)))
    return hits


def main() -> None:
    gaps = gap_jobs()
    urls = {j["url"] for j in gaps}
    print(f"gap_count={len(gaps)}")
    roots = [ROOT / "compass-pedal-audit", ROOT / "media_archive", LEGION]
    hits = scan_text_roots(urls, roots)
    found = 0
    for j in gaps:
        u = j["url"]
        paths = hits.get(u) or []
        ok = bool(paths)
        if ok:
            found += 1
        print(f"\n{'HIT' if ok else 'MISS'} {j['campaign']} #{j['seq']} {j['media']}")
        print(f"  url {u}")
        print(f"  canonical {folder_for(j)}")
        for rel in paths[:5]:
            print(f"  -> {rel}")
    print(f"\nurls_with_text_hits={found}/{len(gaps)}")


if __name__ == "__main__":
    main()