#!/usr/bin/env python3
from pathlib import Path
import glob
import openpyxl

ROOT = Path(r"E:/hundred-crayfish-legion")
files = list(ROOT.glob("*美联社*反馈*.xlsx"))
if not files:
    files = list(ROOT.glob("*反馈报告*.xlsx"))
if not files:
    raise SystemExit("no xlsx")
p = files[0]
wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
out = Path(__file__).resolve().parents[1] / "compass-pedal-audit/_tmp_euv_ap_xlsx_peek.txt"
lines = [f"path={p}", f"sheets={wb.sheetnames}"]
for sn in wb.sheetnames:
    ws = wb[sn]
    lines.append(f"\n## {sn} max_row={ws.max_row} max_col={ws.max_column}")
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        if i >= 8:
            break
        lines.append(repr(row))
    if ws.max_row:
        last = list(ws.iter_rows(min_row=ws.max_row, max_row=ws.max_row, values_only=True))[0]
        lines.append(f"LAST: {repr(last)}")
wb.close()
out.write_text("\n".join(lines), encoding="utf-8")