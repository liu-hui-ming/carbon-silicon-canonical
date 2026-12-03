#!/usr/bin/env python3
"""Export manual-capture pending rows (state.errors) to per-batch + combined xlsx."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "compass-pedal-audit"
LEGION = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
LEGION_PENDING = LEGION / "未采集"
STAMP = "20261202"

HEADERS = [
    "序号",
    "清单标识",
    "发布批次",
    "清单seq",
    "媒体",
    "稿件标题",
    "链接",
    "预定归档目录",
    "失败原因",
    "采集状态",
    "人工备注",
]

BATCHES = [
    {
        "label": "11-23双清单",
        "jobs": OUT / "media-archive-pub-1123-dual.json",
        "state": OUT / "media-archive-pub-1123-dual.state.json",
        "xlsx": OUT / f"待补采集-11-23双清单-{STAMP}.xlsx",
        "sheet": "11-23待补",
    },
    {
        "label": "11-24-11:00",
        "jobs": OUT / "media-archive-pub-1124-1100.json",
        "state": OUT / "media-archive-pub-1124-1100.state.json",
        "xlsx": OUT / f"待补采集-11-24-1100清单-{STAMP}.xlsx",
        "sheet": "11-24-1100待补",
    },
    {
        "label": "11-25-11:00",
        "jobs": OUT / "media-archive-pub-1125-1100.json",
        "state": OUT / "media-archive-pub-1125-1100.state.json",
        "xlsx": OUT / f"待补采集-11-25-1100清单-{STAMP}.xlsx",
        "sheet": "11-25-1100待补",
    },
    {
        "label": "11-26-11:00",
        "jobs": OUT / "media-archive-pub-1126-1100.json",
        "state": OUT / "media-archive-pub-1126-1100.state.json",
        "xlsx": OUT / f"待补采集-11-26-1100清单-{STAMP}.xlsx",
        "sheet": "11-26-1100待补",
    },
    {
        "label": "11-26内容导读",
        "jobs": OUT / "media-archive-pub-1126-guide.json",
        "state": OUT / "media-archive-pub-1126-guide.state.json",
        "xlsx": OUT / f"待补采集-11-26内容导读-{STAMP}.xlsx",
        "sheet": "11-26导读待补",
    },
    {
        "label": "11-26元根十六观面",
        "jobs": OUT / "media-archive-pub-1126-yuangen.json",
        "state": OUT / "media-archive-pub-1126-yuangen.state.json",
        "xlsx": OUT / f"待补采集-11-26元根十六观面-{STAMP}.xlsx",
        "sheet": "11-26元根待补",
    },
    {
        "label": "发布报表fabu",
        "jobs": OUT / "media-archive-fabu-report.json",
        "state": OUT / "media-archive-fabu-report.state.json",
        "xlsx": OUT / f"待补采集-发布报表-{STAMP}.xlsx",
        "sheet": "发布报表待补",
    },
    {
        "label": "11-24-14:00",
        "jobs": OUT / "media-archive-pub-1124-1400.json",
        "state": OUT / "media-archive-pub-1124-1400.state.json",
        "xlsx": OUT / f"待补采集-11-24-1400双清单-{STAMP}.xlsx",
        "sheet": "11-24-1400待补",
    },
    {
        "label": "1126大总表38家",
        "jobs": OUT / "media-archive-settlement-1126.json",
        "state": OUT / "media-archive-settlement-1126.state.json",
        "xlsx": OUT / f"待补采集-1126大总表-{STAMP}.xlsx",
        "sheet": "1126待补",
    },
    {
        "label": "11-27谱系019",
        "jobs": OUT / "media-archive-pub-1127-1100.json",
        "state": OUT / "media-archive-pub-1127-1100.state.json",
        "xlsx": OUT / f"待补采集-11-27-1100谱系019-{STAMP}.xlsx",
        "sheet": "11-27-019待补",
    },
    {
        "label": "11-27谱系020",
        "jobs": OUT / "media-archive-pub-1127-1100-020.json",
        "state": OUT / "media-archive-pub-1127-1100-020.state.json",
        "xlsx": OUT / f"待补采集-11-27-1100谱系020-{STAMP}.xlsx",
        "sheet": "11-27-020待补",
    },
    {
        "label": "11-27谱系021",
        "jobs": OUT / "media-archive-pub-1127-1100-021.json",
        "state": OUT / "media-archive-pub-1127-1100-021.state.json",
        "xlsx": OUT / f"待补采集-11-27-1100谱系021-{STAMP}.xlsx",
        "sheet": "11-27-021待补",
    },
    {
        "label": "11-27全维推演3",
        "jobs": OUT / "media-archive-pub-1127-1100-qw3.json",
        "state": OUT / "media-archive-pub-1127-1100-qw3.state.json",
        "xlsx": OUT / f"待补采集-11-27-1100全维推演3-{STAMP}.xlsx",
        "sheet": "11-27-qw3待补",
    },
    {
        "label": "11-27全维推演4",
        "jobs": OUT / "media-archive-pub-1127-1100-qw4.json",
        "state": OUT / "media-archive-pub-1127-1100-qw4.state.json",
        "xlsx": OUT / f"待补采集-11-27-1100全维推演4-{STAMP}.xlsx",
        "sheet": "11-27-qw4待补",
    },
    {
        "label": "11-30全维推演5",
        "jobs": OUT / "media-archive-pub-1130-1100-qw5.json",
        "state": OUT / "media-archive-pub-1130-1100-qw5.state.json",
        "xlsx": OUT / f"待补采集-11-30-1100全维推演5-{STAMP}.xlsx",
        "sheet": "11-30-qw5待补",
    },
    {
        "label": "11-30全维推演6",
        "jobs": OUT / "media-archive-pub-1130-1100-qw6.json",
        "state": OUT / "media-archive-pub-1130-1100-qw6.state.json",
        "xlsx": OUT / f"待补采集-11-30-1100全维推演6-{STAMP}.xlsx",
        "sheet": "11-30-qw6待补",
    },
    {
        "label": "12-01全维推演7",
        "jobs": OUT / "media-archive-pub-1201-1100-qw7.json",
        "state": OUT / "media-archive-pub-1201-1100-qw7.state.json",
        "xlsx": OUT / f"待补采集-12-01-1100全维推演7-{STAMP}.xlsx",
        "sheet": "12-01-qw7待补",
    },
    {
        "label": "12-01全维推演8",
        "jobs": OUT / "media-archive-pub-1201-1100-qw8.json",
        "state": OUT / "media-archive-pub-1201-1100-qw8.state.json",
        "xlsx": OUT / f"待补采集-12-01-1100全维推演8-{STAMP}.xlsx",
        "sheet": "12-01-qw8待补",
    },
    {
        "label": "12-01全维推演9",
        "jobs": OUT / "media-archive-pub-1201-1100-qw9.json",
        "state": OUT / "media-archive-pub-1201-1100-qw9.state.json",
        "xlsx": OUT / f"待补采集-12-01-1100全维推演9-{STAMP}.xlsx",
        "sheet": "12-01-qw9待补",
    },
]

COMBINED = OUT / f"待补采集-汇总-{STAMP}.xlsx"

ERR_SHORT = re.compile(r"net::ERR_[A-Z0-9_]+|Timeout \d+ms|scrollHeight")


def short_err(msg: str) -> str:
    m = ERR_SHORT.search(msg or "")
    if m:
        return m.group(0)
    return (msg or "").split("\n", 1)[0][:120]


def job_by_url(jobs: list[dict]) -> dict[str, dict]:
    return {j["url"].strip(): j for j in jobs}


def collect_rows(spec: dict) -> list[list]:
    if not spec["jobs"].is_file() or not spec["state"].is_file():
        return []
    jobs = json.loads(spec["jobs"].read_text(encoding="utf-8"))
    state = json.loads(spec["state"].read_text(encoding="utf-8"))
    errors = state.get("errors") or {}
    by_url = job_by_url(jobs)
    rows: list[list] = []
    for url, err in sorted(errors.items(), key=lambda x: by_url.get(x[0], {}).get("seq", 0)):
        job = by_url.get(url, {})
        folder = err.get("folder", "")
        rows.append(
            [
                spec["label"],
                job.get("submit_batch", ""),
                job.get("seq", ""),
                job.get("media", ""),
                job.get("title", ""),
                url,
                f"media_archive/{folder}/" if folder else "",
                short_err(err.get("error", "")),
                "待人工采集",
                "",
            ]
        )
    return rows


def style_header(ws) -> None:
    ws.append(HEADERS)
    for c in range(1, len(HEADERS) + 1):
        cell = ws.cell(row=1, column=c)
        cell.font = Font(bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical="top")


def autosize(ws) -> None:
    for col in ws.columns:
        max_len = 0
        col_letter = col[0].column_letter
        for cell in col:
            if cell.value:
                max_len = max(max_len, min(60, len(str(cell.value))))
        ws.column_dimensions[col_letter].width = max(10, max_len + 2)


def write_workbook(path: Path, sheet: str, data_rows: list[list]) -> int:
    wb = Workbook()
    ws = wb.active
    ws.title = sheet
    style_header(ws)
    for i, body in enumerate(data_rows, start=1):
        ws.append([i, *body])
    autosize(ws)
    wb.save(path)
    return len(data_rows)


def main() -> None:
    all_rows: list[list] = []
    for spec in BATCHES:
        data = collect_rows(spec)
        n = 0
        if spec["xlsx"]:
            n = write_workbook(spec["xlsx"], spec["sheet"], data)
        all_rows.extend(data)
        print(f"{spec['xlsx'].name}: {n} rows")

    wb = Workbook()
    ws = wb.active
    ws.title = "待补汇总"
    style_header(ws)
    for i, body in enumerate(all_rows, start=1):
        ws.append([i, *body])
    autosize(ws)
    wb.save(COMBINED)
    print(f"{COMBINED.name}: {len(all_rows)} rows (combined)")

    if LEGION.is_dir():
        LEGION_PENDING.mkdir(parents=True, exist_ok=True)

        def legion_stable_name(stamped: str) -> str:
            if stamped.endswith(f"-{STAMP}.xlsx"):
                return stamped[: -len(f"-{STAMP}.xlsx")] + ".xlsx"
            return stamped

        for spec in BATCHES:
            legion_name = legion_stable_name(spec["xlsx"].name)
            legion_path = LEGION_PENDING / legion_name
            rows = collect_rows(spec)
            if rows and spec["xlsx"].is_file():
                shutil.copy2(spec["xlsx"], legion_path)
            elif legion_path.is_file():
                legion_path.unlink()
        combined_legion = LEGION_PENDING / legion_stable_name(COMBINED.name)
        if all_rows:
            shutil.copy2(COMBINED, combined_legion)
        elif combined_legion.is_file():
            combined_legion.unlink()
        print(f"legion copies -> {LEGION_PENDING} (stable names, no date stamp)")


if __name__ == "__main__":
    main()