#!/usr/bin/env python3
"""Build capture jobs from state.errors + enrich title/date from 碳硅道统-发布报表.xlsx."""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
REPORT = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集/碳硅道统-发布报表.xlsx")
STATE_GLOBS = (
    "media-archive-pub-1125-1100.state.json",
    "media-archive-pub-1126-1100.state.json",
    "media-archive-pub-1126-guide.state.json",
    "media-archive-pub-1126-yuangen.state.json",
)
JOBS_GLOBS = (
    "media-archive-pub-1125-1100.json",
    "media-archive-pub-1126-1100.json",
    "media-archive-pub-1126-guide.json",
    "media-archive-pub-1126-yuangen.json",
)
OUT = ROOT / "compass-pedal-audit/media-archive-fabu-pending-continue.json"
CAMPAIGN = "fabu-pending-continue"


def norm_url(u: str) -> str:
    return (u or "").strip().rstrip("#").rstrip()


def load_report_index() -> dict[str, dict]:
    if not REPORT.is_file():
        return {}
    wb = openpyxl.load_workbook(REPORT, read_only=True, data_only=True)
    idx: dict[str, dict] = {}
    for sn in wb.sheetnames:
        ws = wb[sn]
        headers = list(next(ws.iter_rows(max_row=1, values_only=True)))
        for row in ws.iter_rows(min_row=2, values_only=True):
            if not row:
                continue
            d = dict(zip(headers, row))
            u = d.get("链接")
            if not isinstance(u, str) or not u.strip().startswith("http"):
                continue
            u = norm_url(u)
            dt = d.get("日期")
            if hasattr(dt, "strftime"):
                date_row = dt.strftime("%Y-%m-%d")
                date_prefix = dt.strftime("%Y%m%d")
            else:
                date_row = str(dt)[:10] if dt else ""
                date_prefix = date_row.replace("-", "") if date_row else "20261129"
            idx[u] = {
                "title": (d.get("标题") or "（发布报表）").strip(),
                "media": (d.get("媒体") or "").strip(),
                "date_row": date_row,
                "date_prefix": date_prefix or "20261129",
                "submit_batch": f"碳硅道统-发布报表·{sn}",
            }
    wb.close()
    return idx


def load_job_index() -> dict[str, dict]:
    audit = ROOT / "compass-pedal-audit"
    by_url: dict[str, dict] = {}
    for name in JOBS_GLOBS:
        p = audit / name
        if not p.is_file():
            continue
        for j in json.loads(p.read_text(encoding="utf-8")):
            by_url[norm_url(j["url"])] = j
    return by_url


def main() -> None:
    audit = ROOT / "compass-pedal-audit"
    report = load_report_index()
    jobs_by_url = load_job_index()
    pending_urls: dict[str, dict] = {}
    for sf in STATE_GLOBS:
        p = audit / sf
        if not p.is_file():
            continue
        errs = json.loads(p.read_text(encoding="utf-8")).get("errors") or {}
        pending_urls.update(errs)

    out_jobs: list[dict] = []
    seq = 0
    for url, err in sorted(pending_urls.items(), key=lambda x: jobs_by_url.get(norm_url(x[0]), {}).get("seq", 0)):
        url = norm_url(url)
        base = jobs_by_url.get(url)
        enrich = report.get(url, {})
        if base:
            title = base["title"]
            media = base["media"]
            date_row = base.get("date_row", "")
            date_prefix = base.get("date_prefix", "")
            submit = base.get("submit_batch", "")
            orig_seq = base.get("seq", 0)
            orig_campaign = base.get("campaign", "")
        else:
            title = enrich.get("title", "（待补 P0）")
            media = enrich.get("media", "未知媒体")
            date_row = enrich.get("date_row", "2026-11-29")
            date_prefix = enrich.get("date_prefix", "20261129")
            submit = enrich.get("submit_batch", "碳硅道统-发布报表")
            orig_seq = 0
            orig_campaign = ""
        seq += 1
        out_jobs.append(
            {
                "campaign": CAMPAIGN,
                "submit_batch": submit or "发布报表·待补继续",
                "title": title,
                "seq": seq,
                "media": media,
                "url": url,
                "date_row": date_row,
                "date_prefix": date_prefix,
                "source_campaign": orig_campaign,
                "source_seq": orig_seq,
                "prior_error": (err.get("error", "") if isinstance(err, dict) else str(err))[:200],
            }
        )

    OUT.write_text(json.dumps(out_jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{OUT.name}: {len(out_jobs)} jobs (report index {len(report)} urls, matched report {sum(1 for j in out_jobs if norm_url(j['url']) in report)})")


if __name__ == "__main__":
    main()