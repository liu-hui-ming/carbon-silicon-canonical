#!/usr/bin/env python3
"""Remove _tmp probe scripts and stale dated pending xlsx (keep latest STAMP)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEGION = Path(r"e:/hundred-crayfish-legion")
AUDIT = ROOT / "compass-pedal-audit"
KEEP_PENDING_STAMP = "20261204"
KEEP_PROGRESS_STAMP = "20261205"

TMP_GLOBS = [
    ROOT / "_tmp*.py",
    ROOT / "scripts" / "_tmp*.py",
    LEGION / "_tmp*.py",
    LEGION / "scripts" / "_tmp*.py",
    LEGION / "_tmp*.sh",
    LEGION / "scripts" / "_tmp*.sh",
]

STALE_XLSX_RE = re.compile(
    r"^(待补采集-.+-(\d{8})|待补采集-汇总-(\d{8})|采集进度总结-(\d{8}))\.xlsx$"
)


def unlink(path: Path, log: list[str]) -> None:
    if path.is_file():
        path.unlink()
        log.append(f"DEL {path}")


def main() -> None:
    log: list[str] = []
    for pattern in TMP_GLOBS:
        parent = pattern.parent
        glob_part = pattern.name
        if parent.is_dir():
            for p in parent.glob(glob_part):
                unlink(p, log)

    # Empty stub
    stub = LEGION / "scripts" / "merge_media_evidence_catalog.py"
    if stub.is_file() and stub.read_text(encoding="utf-8").strip() == "":
        unlink(stub, log)

    if AUDIT.is_dir():
        for p in AUDIT.glob("*.xlsx"):
            m = STALE_XLSX_RE.match(p.name)
            if not m:
                continue
            stamp = m.group(2) or m.group(3) or m.group(4)
            if p.name.startswith("采集进度总结-"):
                if stamp != KEEP_PROGRESS_STAMP:
                    unlink(p, log)
            elif stamp != KEEP_PENDING_STAMP:
                unlink(p, log)

    print("\n".join(log) if log else "(nothing deleted)")
    print(f"deleted {len(log)} items")


if __name__ == "__main__":
    main()