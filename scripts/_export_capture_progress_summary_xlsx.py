#!/usr/bin/env python3
"""Export P0 capture progress summary + pending detail to Excel."""
from __future__ import annotations

import json
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "compass-pedal-audit"
LEGION = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报")
LEGION_PENDING = LEGION / "未采集"
STAMP = datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%d")
SUMMARY_XLSX = OUT / f"采集进度总结-{STAMP}.xlsx"

# Reuse pending export logic
import sys

sys.path.insert(0, str(ROOT / "scripts"))
from _export_manual_capture_pending_xlsx import (  # noqa: E402
    BATCHES,
    HEADERS,
    autosize,
    collect_rows,
    style_header,
)

TRACKED = [
    {"清单": "11-23双清单", "jobs": OUT / "media-archive-pub-1123-dual.json", "state": OUT / "media-archive-pub-1123-dual.state.json"},
    {"清单": "11-24-11:00", "jobs": OUT / "media-archive-pub-1124-1100.json", "state": OUT / "media-archive-pub-1124-1100.state.json"},
    {"清单": "11-24-14:00", "jobs": OUT / "media-archive-pub-1124-1400.json", "state": OUT / "media-archive-pub-1124-1400.state.json"},
    {"清单": "1126大总表", "jobs": OUT / "media-archive-settlement-1126.json", "state": OUT / "media-archive-settlement-1126.state.json"},
    {"清单": "11-25-11:00", "jobs": OUT / "media-archive-pub-1125-1100.json", "state": OUT / "media-archive-pub-1125-1100.state.json"},
    {"清单": "11-26根公理", "jobs": OUT / "media-archive-pub-1126-1100.json", "state": OUT / "media-archive-pub-1126-1100.state.json"},
    {"清单": "11-26导读", "jobs": OUT / "media-archive-pub-1126-guide.json", "state": OUT / "media-archive-pub-1126-guide.state.json"},
    {"清单": "11-26元根", "jobs": OUT / "media-archive-pub-1126-yuangen.json", "state": OUT / "media-archive-pub-1126-yuangen.state.json"},
    {"清单": "发布报表", "jobs": OUT / "media-archive-fabu-report.json", "state": OUT / "media-archive-fabu-report.state.json"},
    {"清单": "11-27谱系019", "jobs": OUT / "media-archive-pub-1127-1100.json", "state": OUT / "media-archive-pub-1127-1100.state.json"},
    {"清单": "11-27谱系020", "jobs": OUT / "media-archive-pub-1127-1100-020.json", "state": OUT / "media-archive-pub-1127-1100-020.state.json"},
    {"清单": "11-27谱系021", "jobs": OUT / "media-archive-pub-1127-1100-021.json", "state": OUT / "media-archive-pub-1127-1100-021.state.json"},
    {"清单": "11-27全维推演3", "jobs": OUT / "media-archive-pub-1127-1100-qw3.json", "state": OUT / "media-archive-pub-1127-1100-qw3.state.json"},
    {"清单": "11-27全维推演4", "jobs": OUT / "media-archive-pub-1127-1100-qw4.json", "state": OUT / "media-archive-pub-1127-1100-qw4.state.json"},
    {"清单": "11-30全维推演5", "jobs": OUT / "media-archive-pub-1130-1100-qw5.json", "state": OUT / "media-archive-pub-1130-1100-qw5.state.json"},
    {"清单": "11-30全维推演6", "jobs": OUT / "media-archive-pub-1130-1100-qw6.json", "state": OUT / "media-archive-pub-1130-1100-qw6.state.json"},
    {"清单": "12-01全维推演7", "jobs": OUT / "media-archive-pub-1201-1100-qw7.json", "state": OUT / "media-archive-pub-1201-1100-qw7.state.json"},
    {"清单": "12-01全维推演8", "jobs": OUT / "media-archive-pub-1201-1100-qw8.json", "state": OUT / "media-archive-pub-1201-1100-qw8.state.json"},
    {"清单": "12-01全维推演9", "jobs": OUT / "media-archive-pub-1201-1100-qw9.json", "state": OUT / "media-archive-pub-1201-1100-qw9.state.json"},
    {"清单": "12-02全维推演10", "jobs": OUT / "media-archive-pub-1202-1100-qw10.json", "state": OUT / "media-archive-pub-1202-1100-qw10.state.json"},
    {"清单": "12-02全维推演11", "jobs": OUT / "media-archive-pub-1202-1100-qw11.json", "state": OUT / "media-archive-pub-1202-1100-qw11.state.json"},
    {"清单": "12-03全维推演12", "jobs": OUT / "media-archive-pub-1203-1100-qw12.json", "state": OUT / "media-archive-pub-1203-1100-qw12.state.json"},
    {"清单": "12-03碳硅道统1", "jobs": OUT / "media-archive-pub-1203-1100-csdt1.json", "state": OUT / "media-archive-pub-1203-1100-csdt1.state.json"},
    {"清单": "12-03碳硅道统2", "jobs": OUT / "media-archive-pub-1203-1100-csdt2.json", "state": OUT / "media-archive-pub-1203-1100-csdt2.state.json"},
    {"清单": "12-03碳硅道统3", "jobs": OUT / "media-archive-pub-1203-1100-csdt3.json", "state": OUT / "media-archive-pub-1203-1100-csdt3.state.json"},
    {"清单": "12-03案例库AirCanada", "jobs": OUT / "media-archive-pub-1203-aircanada-case.json", "state": OUT / "media-archive-pub-1203-aircanada-case.state.json"},
    {"清单": "12-03案例GettyStability", "jobs": OUT / "media-archive-pub-1203-getty-stability-case.json", "state": OUT / "media-archive-pub-1203-getty-stability-case.state.json"},
    {"清单": "12-03案例UberAZ", "jobs": OUT / "media-archive-pub-1203-uber-az-case.json", "state": OUT / "media-archive-pub-1203-uber-az-case.state.json"},
    {"清单": "12-04-1100-Uber", "jobs": OUT / "media-archive-pub-1204-1100-uber.json", "state": OUT / "media-archive-pub-1204-1100-uber.state.json"},
    {"清单": "12-04-1100-Uber2", "jobs": OUT / "media-archive-pub-1204-1100-uber2.json", "state": OUT / "media-archive-pub-1204-1100-uber2.state.json"},
    {"清单": "12-04-1100-Workday", "jobs": OUT / "media-archive-pub-1204-1100-workday.json", "state": OUT / "media-archive-pub-1204-1100-workday.state.json"},
    {"清单": "12-07国能煤炭二", "jobs": OUT / "media-archive-pub-1207-guoneng-coal2.json", "state": OUT / "media-archive-pub-1207-guoneng-coal2.state.json"},
    {"清单": "12-07计量重点项目二", "jobs": OUT / "media-archive-pub-1207-metrology2.json", "state": OUT / "media-archive-pub-1207-metrology2.state.json"},
    {"清单": "12-08谱系联勘022", "jobs": OUT / "media-archive-pub-1208-puxi-022.json", "state": OUT / "media-archive-pub-1208-puxi-022.state.json"},
    {"清单": "12-09谱系联勘023", "jobs": OUT / "media-archive-pub-1209-puxi-023.json", "state": OUT / "media-archive-pub-1209-puxi-023.state.json"},
    {"清单": "12-09谱系联勘024", "jobs": OUT / "media-archive-pub-1209-puxi-024.json", "state": OUT / "media-archive-pub-1209-puxi-024.state.json"},
    {"清单": "12-10量子算力版图二", "jobs": OUT / "media-archive-pub-1210-quantum-guoneng2.json", "state": OUT / "media-archive-pub-1210-quantum-guoneng2.state.json"},
]

SUMMARY_HEADERS = [
    "清单",
    "入队URL数",
    "state.done",
    "state.errors",
    "待补条数",
    "进度",
    "备注",
]


def batch_row(spec: dict) -> list:
    jobs_path, state_path = spec["jobs"], spec["state"]
    n_jobs = 0
    if jobs_path.is_file():
        n_jobs = len(json.loads(jobs_path.read_text(encoding="utf-8")))
    done = err = 0
    note = ""
    if state_path.is_file():
        st = json.loads(state_path.read_text(encoding="utf-8"))
        done = len(st.get("done_urls") or {})
        err = len(st.get("errors") or {})
    if spec["清单"] == "1126大总表" and n_jobs and done < n_jobs and err == 0:
        note = f"另有 {n_jobs - done} 条 URL 在其它 campaign 已有 P0（035–038），非待采"
    pending = err
    pct = f"{done}/{n_jobs}" if n_jobs else "—"
    if n_jobs and done >= n_jobs and err == 0:
        pct += " ✅"
    elif err:
        pct += f" · 待补{err}"
    return [spec["清单"], n_jobs, done, err, pending, pct, note]


def main() -> None:
    all_pending: list[list] = []
    for b in BATCHES:
        all_pending.extend(collect_rows(b))

    wb = Workbook()
    ws0 = wb.active
    ws0.title = "批次进度"
    ws0.append(SUMMARY_HEADERS)
    for c in range(1, len(SUMMARY_HEADERS) + 1):
        ws0.cell(1, c).font = Font(bold=True)
    total_jobs = total_done = total_err = 0
    for spec in TRACKED:
        row = batch_row(spec)
        ws0.append(row)
        total_jobs += row[1] or 0
        total_done += row[2] or 0
        total_err += row[4] or 0
    ws0.append([])
    ws0.append(
        [
            "合计（待发四批+链上闭合批）",
            total_jobs,
            total_done,
            "—",
            total_err,
            f"机器待补 errors={total_err}",
            "统计时刻 " + STAMP,
        ]
    )
    autosize(ws0)

    ws1 = wb.create_sheet("待补明细", 1)
    style_header(ws1)
    for i, body in enumerate(all_pending, start=1):
        ws1.append([i, *body])
    autosize(ws1)

    ws2 = wb.create_sheet("说明", 2)
    ws2.append(["字段", "含义"])
    ws2.append(["待补条数", "与 state.errors 一致；待补明细表仅含 errors 中的 URL"])
    ws2.append(["1126大总表", "38 条中 4 条锚点稿跨 campaign 已有 P0，不计入待补"])
    ws2.append(["文件", str(SUMMARY_XLSX.name)])
    autosize(ws2)

    wb.save(SUMMARY_XLSX)
    if LEGION.is_dir():
        LEGION_PENDING.mkdir(parents=True, exist_ok=True)
        legion_summary = LEGION_PENDING / "采集进度总结.xlsx"
        shutil.copy2(SUMMARY_XLSX, legion_summary)
    print(f"{SUMMARY_XLSX} batches={len(TRACKED)} pending_rows={len(all_pending)}")
    print(f"legion -> {LEGION_PENDING / '采集进度总结.xlsx'}")


if __name__ == "__main__":
    main()