#!/usr/bin/env python3
"""Batch commit/push all local media_archive/20261110_* + full INDEX → origin main."""
from __future__ import annotations

import hashlib
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "media_archive"
INDEX = ROOT / "media-archive/INDEX.md"
BATCH_SIZE = 45
AUTHOR = ("黄清佳 | 碳硅道统", "73703285+liu-hui-ming@users.noreply.github.com")
MIN_PNG = 50_000

sys.path.insert(0, str(ROOT / "scripts"))
from ingest_1110_manual_shots_zip import load_entries  # noqa: E402


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def valid_p0(base: Path) -> bool:
    if not base.is_dir():
        return False
    if not list(base.glob("*.md")) or not (base / "manifest.fragment.json").is_file():
        return False
    ev = base / "evidence-snapshots"
    if not ev.is_dir():
        return False
    pngs = list(ev.glob("*.png"))
    return bool(pngs) and max(p.stat().st_size for p in pngs) >= MIN_PNG


def rebuild_index() -> int:
    head = subprocess.check_output(
        ["git", "-C", str(ROOT), "show", "HEAD:media-archive/INDEX.md"],
        text=True,
        encoding="utf-8",
    )
    kept = [
        ln
        for ln in head.splitlines()
        if "media_archive/20261110_" not in ln and "media_archive\\20261110_" not in ln
    ]
    rows: list[str] = []
    for job in load_entries():
        base = ARCH / job["folder"]
        if not valid_p0(base):
            print("WARN skip INDEX (no P0):", job["folder"], file=sys.stderr)
            continue
        md = next(base.glob("*.md"))
        png = next((base / "evidence-snapshots").glob("*.png"))
        md_h = sha256_file(md)
        png_h = sha256_file(png)
        rel = f"media_archive/{job['folder']}/"
        rows.append(
            f"| 2026-11-10 | EP-anchor-01 | {job['media']} | {job['title']} | `{md_h}` | `{png_h}` | `{rel}` |"
        )
    text = "\n".join(kept).rstrip() + "\n" + "\n".join(rows) + "\n"
    INDEX.write_text(text, encoding="utf-8", newline="\n")
    return len(rows)


def untracked_1110_dirs() -> list[Path]:
    raw = subprocess.check_output(
        ["git", "status", "--porcelain", "-z", "media_archive"],
        cwd=ROOT,
    )
    names: set[str] = set()
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        line = entry.decode("utf-8", errors="replace")
        if len(line) < 4 or not line.startswith("??"):
            continue
        path = line[3:].strip().strip('"').replace("\\", "/")
        if not path.startswith("media_archive/20261110_"):
            continue
        name = path.split("/")[1]
        names.add(name)
    return sorted((ARCH / n for n in names), key=lambda p: p.name)


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, check=check, text=True, encoding="utf-8", errors="replace")


def commit_push(msg: str) -> None:
    run(
        [
            "git",
            "-c",
            f"user.name={AUTHOR[0]}",
            "-c",
            f"user.email={AUTHOR[1]}",
            "commit",
            "-m",
            msg,
        ]
    )
    run(["git", "-c", "http.postBuffer=524288000", "push", "origin", "main"])


def main() -> int:
    n_idx = rebuild_index()
    run(["git", "add", "media-archive/INDEX.md"])
    dirs = untracked_1110_dirs()
    print(f"INDEX 1110 rows={n_idx} untracked_dirs={len(dirs)}", flush=True)
    if not dirs:
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode != 0:
            commit_push(f"1110 settlement: INDEX full ({n_idx} rows), media_archive already on origin")
        print("ALL DONE (folders already tracked).")
        return 0

    batches = math.ceil(len(dirs) / BATCH_SIZE)
    for bi, i in enumerate(range(0, len(dirs), BATCH_SIZE), start=1):
        chunk = dirs[i : i + BATCH_SIZE]
        for d in chunk:
            run(["git", "add", "--", str(d)])
        idx_part = " + INDEX" if bi == 1 else ""
        msg = (
            f"1110 settlement batch {bi}/{batches}: media_archive {chunk[0].name} .. {chunk[-1].name}"
            f" ({len(chunk)} dirs){idx_part}"
        )
        commit_push(msg)
        print(f"OK batch {bi}/{batches}", flush=True)

    print("ALL BATCHES DONE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
