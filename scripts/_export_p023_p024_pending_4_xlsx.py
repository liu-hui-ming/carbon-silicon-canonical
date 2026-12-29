#!/usr/bin/env python3
"""Export 谱系 023/024 待补 4 条 → 汇总表 + 明细表 xlsx."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "compass-pedal-audit"
LEGION = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集")
STAMP = "20261210"
FILE = OUT / f"待补采集-12-09-谱系023024-4条-{STAMP}.xlsx"
LEGION_FILE = LEGION / "待补采集-12-09-谱系023024-4条.xlsx"

def summary_rows(detail_count: int) -> list[tuple[str, int, str]]:
    if detail_count == 0:
        return [("12-09 谱系 023", 0, "已满编（含 1210 手工 2 条）"), ("12-09 谱系 024", 0, "已满编（含 1210 手工 2 条）")]
    return [
        ("12-09 谱系 023", 2, "#6 红商网 · #15 赛迪网"),
        ("12-09 谱系 024", 2, "#13 赛迪网 · #23 红商网"),
    ]

SPECS = [
    ("12-09 谱系 023", OUT / "media-archive-pub-1209-puxi-023.json", OUT / "media-archive-pub-1209-puxi-023.state.json"),
    ("12-09 谱系 024", OUT / "media-archive-pub-1209-puxi-024.json", OUT / "media-archive-pub-1209-puxi-024.state.json"),
]

DETAIL_HEADERS = ["序号", "批次", "清单seq", "媒体", "链接", "预定归档目录", "失败原因"]


def short_err(msg: str) -> str:
    for key in ("ERR_CONNECTION_TIMED_OUT", "ERR_BLOCKED_BY_CLIENT"):
        if key in (msg or ""):
            return key
    return (msg or "").split("\n", 1)[0][:80]


def detail_rows() -> list[list]:
    rows: list[list] = []
    n = 0
    for batch_label, jobs_path, state_path in SPECS:
        jobs = json.loads(jobs_path.read_text(encoding="utf-8"))
        state = json.loads(state_path.read_text(encoding="utf-8"))
        by_url = {j["url"].strip(): j for j in jobs}
        for url, err in sorted((state.get("errors") or {}).items(), key=lambda x: by_url.get(x[0], {}).get("seq", 0)):
            job = by_url.get(url, {})
            folder = err.get("folder", "")
            n += 1
            rows.append(
                [
                    n,
                    batch_label,
                    job.get("seq", ""),
                    job.get("media", ""),
                    url,
                    f"media_archive/{folder}/" if folder else "",
                    short_err(err.get("error", "")),
                ]
            )
    return rows


def autosize(ws) -> None:
    for col in ws.columns:
        max_len = max((min(60, len(str(c.value or ""))) for c in col), default=8)
        ws.column_dimensions[col[0].column_letter].width = max(10, max_len + 2)


def main() -> None:
    details = detail_rows()
    summary = summary_rows(len(details))
    wb = Workbook()
    ws0 = wb.active
    ws0.title = "汇总"
    ws0.append(["批次", "条数", "明细"])
    for c in range(1, 4):
        ws0.cell(row=1, column=c).font = Font(bold=True)
    for row in summary:
        ws0.append(list(row))
    ws0.append([])
    if details:
        ws0.append(["合计", len(details), "赛迪网/红商网机采超时待手工"])
    else:
        ws0.append(["合计", 0, "shots_1210 手工 zip 已收口"])
    autosize(ws0)

    ws1 = wb.create_sheet("明细")
    ws1.append(DETAIL_HEADERS)
    for c in range(1, len(DETAIL_HEADERS) + 1):
        ws1.cell(row=1, column=c).font = Font(bold=True)
    for row in details:
        ws1.append(row)
    for row in ws1.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    autosize(ws1)

    wb.save(FILE)
    LEGION.mkdir(parents=True, exist_ok=True)
    if details:
        shutil.copy2(FILE, LEGION_FILE)
    elif LEGION_FILE.is_file():
        LEGION_FILE.unlink()
    print(f"wrote {FILE.name} ({FILE})")
    print(f"legion {LEGION_FILE}")


if __name__ == "__main__":
    main()