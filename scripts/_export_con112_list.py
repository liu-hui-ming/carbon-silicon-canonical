"""Export 112 CON entries to markdown + optional copy CSV."""
import csv
from collections import Counter
from pathlib import Path

CSV_PATH = Path(
    r"e:\carbon-silicon-canonical\media-evidence-ledger\stats\URL-UNREACHABLE-20261020.csv"
)
OUT_MD = Path(
    r"e:\carbon-silicon-canonical\media-evidence-ledger\stats\CON-112-LIST-20261020.md"
)
OUT_CSV_COPY = Path(
    r"e:\hundred-crayfish-legion\docs\issue-exports\CON-112-URL-UNREACHABLE-20261020.csv"
)


def main() -> None:
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8-sig")))
    if len(rows) != 112:
        raise SystemExit(f"expected 112 rows, got {len(rows)}")

    cats = Counter(r.get("打不开分类", "") for r in rows)
    lines = [
        "# CON 112 条清单（打不开 / 404 等）",
        "",
        "**日期**: 2026-10-20  ",
        "**口径**: ACCESS-RECLASS-20261020 / AUDIT-LATEST.json access_con=112  ",
        "**CSV**: `media-evidence-ledger/stats/URL-UNREACHABLE-20261020.csv`",
        "",
        "## 分类汇总",
        "",
        "| 打不开分类 | 条数 |",
        "|------------|------|",
    ]
    for k, v in sorted(cats.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| {k} | {v} |")
    lines.extend(["", "## 全表（112）", ""])

    for i, r in enumerate(rows, 1):
        folder = r["folder"]
        lines.append(f"### {i}. `{folder}`")
        lines.append("")
        lines.append(f"- **媒体**: {r['media']}")
        lines.append(f"- **分类**: {r.get('打不开分类', '')}")
        lines.append(f"- **有 PNG**: {r.get('has_png', '')}")
        lines.append(f"- **URL**: {r['url']}")
        note = r.get("con_note", "")
        if note:
            lines.append(f"- **说明**: {note}")
        lines.append("")

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    OUT_CSV_COPY.parent.mkdir(parents=True, exist_ok=True)
    OUT_CSV_COPY.write_bytes(CSV_PATH.read_bytes())
    print(f"wrote {OUT_MD}")
    print(f"wrote {OUT_CSV_COPY}")
    print("categories", dict(cats))


if __name__ == "__main__":
    main()
