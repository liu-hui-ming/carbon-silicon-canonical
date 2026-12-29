#!/usr/bin/env python3
"""List 1110 URLs without valid P0, grouped by spreadsheet 媒体 and by host."""
from __future__ import annotations

import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "media_archive"
XLSX = Path(r"e:/hundred-crayfish-legion/1110结算.xlsx")
OUT_MD = ROOT / "compass-pedal-audit/1110-pending-urls-by-category.md"
OUT_JSON = ROOT / "compass-pedal-audit/1110-pending-urls-by-category.json"
OUT_XLSX_CANONICAL = ROOT / "compass-pedal-audit/1110-pending-urls.xlsx"
OUT_XLSX_LEGION = Path(r"e:/hundred-crayfish-legion/1110待补采集网址.xlsx")
STATE_PATH = ROOT / "compass-pedal-audit/media-archive-1110-settlement.state.json"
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
    errors: dict = {}
    if STATE_PATH.is_file():
        errors = json.loads(STATE_PATH.read_text(encoding="utf-8")).get("errors", {})

    wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
    ws = wb["大总表"]
    it = ws.iter_rows(values_only=True)
    next(it)
    next(it)
    pending: list[dict] = []
    for row in it:
        if not row or row[0] is None:
            continue
        s = str(row[0]).strip().rstrip("、")
        if not s.isdigit():
            continue
        seq = int(s)
        title = (row[2] or "").strip()
        media = (row[3] or "").strip()
        url = (row[4] or "").strip()
        if not url:
            continue
        folder = folder_name(seq, media, url)
        if valid(folder):
            continue
        host = urlparse(url).netloc or "(no host)"
        err = errors.get(url, {}).get("error", "")
        if err:
            err = err.split("\n")[0][:140]
        pending.append(
            {
                "seq": seq,
                "media": media or "(空)",
                "host": host,
                "title": title,
                "url": url,
                "last_error": err,
            }
        )
    wb.close()

    by_media: dict[str, list] = defaultdict(list)
    by_host: dict[str, list] = defaultdict(list)
    for p in pending:
        by_media[p["media"]].append(p)
        by_host[p["host"]].append(p)

    OUT_JSON.write_text(
        json.dumps(
            {"total": len(pending), "by_media": by_media, "by_host": by_host},
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    lines: list[str] = [f"# 1110 待补采集清单（共 {len(pending)} 条）", ""]
    lines.append("## 按媒体（大总表「媒体」列）")
    lines.append("")
    for media in sorted(by_media, key=lambda k: (-len(by_media[k]), k)):
        items = sorted(by_media[media], key=lambda x: x["seq"])
        lines.append(f"### {media}（{len(items)}）")
        lines.append("")
        for p in items:
            lines.append(f"- **{p['seq']}** {p['title']}")
            lines.append(f"  - {p['url']}")
            if p["last_error"]:
                lines.append(f"  - 最近错误: `{p['last_error']}`")
        lines.append("")

    lines.append("## 按域名")
    lines.append("")
    for host in sorted(by_host, key=lambda k: (-len(by_host[k]), k)):
        items = sorted(by_host[host], key=lambda x: x["seq"])
        lines.append(f"### {host}（{len(items)}）")
        lines.append("")
        for p in items:
            lines.append(f"- **{p['seq']}** {p['media']} — {p['url']}")
        lines.append("")

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")

    def write_xlsx(path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "待补采集"
        headers = ["序号", "媒体", "域名", "标题", "网址", "最近错误"]
        ws.append(headers)
        for p in sorted(pending, key=lambda x: x["seq"]):
            ws.append(
                [p["seq"], p["media"], p["host"], p["title"], p["url"], p["last_error"]]
            )
        ws.freeze_panes = "A2"
        for col, width in enumerate((8, 22, 28, 48, 56, 48), start=1):
            ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = width

        ws2 = wb.create_sheet("按域名汇总")
        ws2.append(["域名", "条数", "媒体示例"])
        for host in sorted(by_host, key=lambda k: (-len(by_host[k]), k)):
            items = by_host[host]
            media_sample = items[0]["media"] if items else ""
            ws2.append([host, len(items), media_sample])

        ws3 = wb.create_sheet("按媒体汇总")
        ws3.append(["媒体", "条数", "域名"])
        for media in sorted(by_media, key=lambda k: (-len(by_media[k]), k)):
            items = by_media[media]
            host = items[0]["host"] if items else ""
            ws3.append([media, len(items), host])

        wb.save(path)

    write_xlsx(OUT_XLSX_CANONICAL)
    write_xlsx(OUT_XLSX_LEGION)

    print(f"wrote {OUT_MD}")
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_XLSX_CANONICAL}")
    print(f"wrote {OUT_XLSX_LEGION}")
    print(f"total_pending={len(pending)}")
    for host in sorted(by_host, key=lambda k: -len(by_host[k])):
        print(f"  {host}: {len(by_host[host])}")


if __name__ == "__main__":
    main()
