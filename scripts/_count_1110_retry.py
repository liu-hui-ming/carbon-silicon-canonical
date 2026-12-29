#!/usr/bin/env python3
import hashlib
import json
import re
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "media_archive"
MIN = 50_000
BAD = re.compile(r'[\\/:*?"<>|]')


def valid(folder: str) -> bool:
    d = ARCH / folder
    if not d.is_dir():
        return False
    if not list(d.glob("*.md")) or not (d / "manifest.fragment.json").is_file():
        return False
    ev = d / "evidence-snapshots"
    if not ev.is_dir():
        return False
    pngs = list(ev.glob("*.png"))
    return bool(pngs) and max(p.stat().st_size for p in pngs) >= MIN


def folder_name(seq: int, media: str, url: str) -> str:
    uh = hashlib.sha256(url.encode()).hexdigest()[:8]
    ms = BAD.sub("_", media)[:24]
    return f"20261110_{seq:04d}_{ms}_{uh}"


def main() -> None:
    state = json.loads(
        (ROOT / "compass-pedal-audit/media-archive-1110-settlement.state.json").read_text(encoding="utf-8")
    )
    wb = openpyxl.load_workbook(r"e:/hundred-crayfish-legion/1110结算.xlsx", read_only=True, data_only=True)
    ws = wb["大总表"]
    it = ws.iter_rows(values_only=True)
    next(it)
    next(it)
    valid_n = retry_n = 0
    for row in it:
        if not row or row[0] is None:
            continue
        s = str(row[0]).strip().rstrip("、")
        if not s.isdigit():
            continue
        seq = int(s)
        media = (row[3] or "").strip()
        url = (row[4] or "").strip()
        if not url:
            continue
        folder = folder_name(seq, media, url)
        if valid(folder):
            valid_n += 1
        else:
            retry_n += 1
    wb.close()
    print(
        json.dumps(
            {
                "valid_p0": valid_n,
                "retry_queue": retry_n,
                "errors_in_state": len(state.get("errors", {})),
                "done_in_state": len(state.get("done_urls", {})),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
