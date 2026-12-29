"""Apply HTTP-level dead-link taxonomy to CON 112 (2026-10-21)."""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

CSV_IN = Path(
    r"e:\carbon-silicon-canonical\media-evidence-ledger\stats\URL-UNREACHABLE-20261020.csv"
)
CSV_OUT = Path(
    r"e:\carbon-silicon-canonical\media-evidence-ledger\stats\URL-UNREACHABLE-20261021.csv"
)
STATS_MD = Path(
    r"e:\carbon-silicon-canonical\media-evidence-ledger\stats\DEAD-LINK-112-HTTP-20261021.md"
)
LIST_MD = Path(
    r"e:\carbon-silicon-canonical\media-evidence-ledger\stats\CON-112-LIST-20261021.md"
)
LEGION_CSV = Path(
    r"e:\hundred-crayfish-legion\docs\issue-exports\CON-112-URL-UNREACHABLE-20261021.csv"
)
LEGION_MD = Path(
    r"e:\hundred-crayfish-legion\docs\issue-exports\CON-112-LIST-20261021.md"
)

# Authoritative manual reprobe (2026-10-21): 106 + 3 + 3 = 112
HTTP200_404_PAGE_SUFFIXES = frozenset({"df317ab7", "be6eea1b", "1df2768d"})
HTTP200_EMPTY_SUFFIXES = frozenset({"ac992bb6", "4d8b5ad6", "d145a260"})

NOTES = {
    "HTTP404": "服务端明确返回 HTTP 404（或等价错误码）",
    "HTTP200_404页": "HTTP 200，页面标题/内容为 404（桂林生活网「404页面丢失」）",
    "HTTP200_正文过短": "HTTP 200，正文为空壳或过短（头条空壳 / 四平「提示信息」）",
}


def folder_hash(folder: str) -> str:
    return folder.rsplit("_", 1)[-1]


def classify(folder: str) -> str:
    h = folder_hash(folder)
    if h in HTTP200_404_PAGE_SUFFIXES:
        return "HTTP200_404页"
    if h in HTTP200_EMPTY_SUFFIXES:
        return "HTTP200_正文过短"
    return "HTTP404"


def main() -> None:
    rows = list(csv.DictReader(CSV_IN.open(encoding="utf-8-sig")))
    if len(rows) != 112:
        raise SystemExit(f"expected 112 rows in {CSV_IN}, got {len(rows)}")

    out_rows = []
    for r in rows:
        folder = r["folder"]
        cat = classify(folder)
        out_rows.append(
            {
                "folder": folder,
                "url": r["url"],
                "media": r["media"],
                "死链分类": cat,
                "http说明": NOTES[cat],
                "con_note": r.get("con_note") or "以归档本地存证材料为依据",
                "has_png": r.get("has_png", ""),
            }
        )

    counts = Counter(x["死链分类"] for x in out_rows)
    expected = {"HTTP404": 106, "HTTP200_404页": 3, "HTTP200_正文过短": 3}
    if dict(counts) != expected:
        raise SystemExit(f"count mismatch: got {dict(counts)}, want {expected}")

    fieldnames = [
        "folder",
        "url",
        "media",
        "死链分类",
        "http说明",
        "con_note",
        "has_png",
    ]
    for path in (CSV_OUT, LEGION_CSV):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(out_rows)

    stats_lines = [
        "# CON 112 · HTTP 死链三分法（2026-10-21）",
        "",
        "采信：人工复探 HTTP 状态 + 页面语义（非仅截图 OCR）。",
        "",
        "| 死链分类 | 条数 | 说明 |",
        "|----------|------|------|",
        f"| **HTTP404** | **106** | 服务端明确返回 404 |",
        f"| **HTTP200_404页** | **3** | 桂林生活网，标题「404页面丢失」 |",
        f"| **HTTP200_正文过短** | **3** | 头条 2 条空壳；四平新闻网「提示信息」 |",
        f"| **合计** | **112** | 与 `access_con=112` 一致 |",
        "",
        "## HTTP200_404页（3）",
        "",
    ]
    for r in out_rows:
        if r["死链分类"] == "HTTP200_404页":
            stats_lines.append(f"- `{r['folder']}` · {r['url']}")
    stats_lines.extend(["", "## HTTP200_正文过短（3）", ""])
    for r in out_rows:
        if r["死链分类"] == "HTTP200_正文过短":
            stats_lines.append(f"- `{r['folder']}` · {r['url']}")
    stats_lines.extend(
        [
            "",
            "## 文件",
            "",
            f"- `{CSV_OUT.relative_to(CSV_OUT.parents[1])}`",
            f"- `{LIST_MD.name}`",
            "",
            "上一版（截图口径）：`URL-UNREACHABLE-20261020.csv`",
        ]
    )
    STATS_MD.write_text("\n".join(stats_lines), encoding="utf-8")

    list_lines = [
        "# CON 112 条清单 · HTTP 死链分类（2026-10-21）",
        "",
        "**CSV**: `URL-UNREACHABLE-20261021.csv`",
        "",
        "| 死链分类 | 条数 |",
        "|----------|------|",
    ]
    for k in ("HTTP404", "HTTP200_404页", "HTTP200_正文过短"):
        list_lines.append(f"| {k} | {counts[k]} |")
    list_lines.extend(["", "## 全表", ""])
    for i, r in enumerate(out_rows, 1):
        list_lines.append(f"### {i}. `{r['folder']}`")
        list_lines.append("")
        list_lines.append(f"- **媒体**: {r['media']}")
        list_lines.append(f"- **死链分类**: {r['死链分类']}")
        list_lines.append(f"- **说明**: {r['http说明']}")
        list_lines.append(f"- **有 PNG**: {r['has_png']}")
        list_lines.append(f"- **URL**: {r['url']}")
        list_lines.append("")

    LIST_MD.write_text("\n".join(list_lines), encoding="utf-8")
    LEGION_MD.write_text(LIST_MD.read_text(encoding="utf-8"), encoding="utf-8")

    print("OK", dict(counts))
    print("wrote", CSV_OUT, STATS_MD, LIST_MD)


if __name__ == "__main__":
    main()
