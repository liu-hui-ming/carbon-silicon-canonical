#!/usr/bin/env python3
"""Build Playwright jobs for 碳硅道统-发布报表.xlsx rows missing valid P0."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import media_archive_p0_gate as p0gate  # noqa: E402
from capture_drop_urls import is_dropped  # noqa: E402
from media_archive_puxi_014_016_batch import enrich_job  # noqa: E402

REPORTS = [
    Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集/碳硅道统-发布报表.xlsx"),
    Path(r"e:/hundred-crayfish-legion/碳硅道统-发布报表.xlsx"),
]
OUT = ROOT / "compass-pedal-audit/media-archive-fabu-report.json"
ARCHIVE = ROOT / "media_archive"
CAMPAIGN = "fabu-report"


def norm_url(u: str) -> str:
    return (u or "").strip().rstrip("#").strip()


def url_in_archive(url: str) -> bool:
    url = norm_url(url)
    if not url:
        return True
    for m in ARCHIVE.glob("**/manifest.fragment.json"):
        try:
            j = json.loads(m.read_text(encoding="utf-8"))
        except Exception:
            continue
        if norm_url(j.get("url", "")) != url:
            continue
        base = m.parent
        skip, _ = p0gate.should_skip_capture(url, base.name, ARCHIVE)
        if skip:
            return True
    return False


def load_rows() -> list[dict]:
    path = next((p for p in REPORTS if p.is_file()), None)
    if not path:
        raise SystemExit("missing 碳硅道统-发布报表.xlsx")
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows: list[dict] = []
    seen: set[str] = set()
    global_seq = 0
    for sn in wb.sheetnames:
        ws = wb[sn]
        headers = list(next(ws.iter_rows(max_row=1, values_only=True)))
        for row in ws.iter_rows(min_row=2, values_only=True):
            if not row or not row[0]:
                continue
            d = dict(zip(headers, row))
            u = d.get("链接")
            if not isinstance(u, str) or not norm_url(u).startswith("http"):
                continue
            u = norm_url(u)
            if is_dropped(u):
                continue
            if u in seen:
                continue
            seen.add(u)
            global_seq += 1
            dt = d.get("日期")
            if hasattr(dt, "strftime"):
                date_row = dt.strftime("%Y-%m-%d")
                date_prefix = dt.strftime("%Y%m%d")
            else:
                s = str(dt)[:10]
                date_row = s if re.match(r"\d{4}-\d{2}-\d{2}", s) else "2026-09-10"
                date_prefix = date_row.replace("-", "")
            title = (d.get("标题") or "碳硅道统").strip()
            title = re.sub(r"\s+", " ", title)
            media = (d.get("媒体") or "媒体").strip()
            rows.append(
                {
                    "campaign": CAMPAIGN,
                    "submit_batch": f"碳硅道统-发布报表·{sn}",
                    "title": title,
                    "seq": global_seq,
                    "media": media,
                    "url": u,
                    "date_row": date_row,
                    "date_prefix": date_prefix,
                    "sheet": sn,
                }
            )
    wb.close()
    return rows


def main() -> None:
    all_rows = load_rows()
    need = [r for r in all_rows if not url_in_archive(r["url"])]
    OUT.write_text(json.dumps(need, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"report rows {len(all_rows)} need capture {len(need)} skip已有P0 {len(all_rows)-len(need)}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()