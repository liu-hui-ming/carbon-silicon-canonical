#!/usr/bin/env python3
"""Ingest shots_1201_四批加沧州广电网_16条_20261201.zip · pub-1127 四批手动补档 16 条。"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import shutil
import zipfile
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(ROOT / "scripts"))
from media_archive_1118_settlement_batch import INDEX_PATH  # noqa: E402

ARCHIVE_ROOT = ROOT / "media_archive"
ANCHOR = "EP-anchor-01"
MIN_PNG = 30_000
TZ_CN = timezone(timedelta(hours=8))
BAD = re.compile(r'[\\/:*?"<>|]')
ZIP_NAME = "shots_1201_四批加沧州广电网_16条_20261201.zip"
AUDIT = ROOT / "compass-pedal-audit/media-archive-manual-shots-1127-20261201.log"
EXTRACT = ROOT / "compass-pedal-audit/shots_manual_pub_1127_20261201"
LEGION_EXTRACT = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/shots_manual_pub_1127_20261201")
CAPTURE_TAG = "manual_zip_shots_1127_20261201"

CAMPAIGN_SHORT = {
    "pub-1127-1100": "p112711",
    "pub-1127-1100-020": "p1127020",
    "pub-1127-1100-021": "p1127021",
    "pub-1127-1100-qw3": "p1127qw3",
}

JOBS_SPECS = [
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1127-1100.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1127-1100.state.json",
        "shots_subdir": "shots_1201_p019",
        "tsv_suffix": "shots_1201_p019/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-020.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-020.state.json",
        "shots_subdir": "shots_1201_p020",
        "tsv_suffix": "shots_1201_p020/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-021.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-021.state.json",
        "shots_subdir": "shots_1201_p021",
        "tsv_suffix": "shots_1201_p021/result.tsv",
    },
    {
        "jobs_paths": [ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-qw3.json"],
        "state_path": ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-qw3.state.json",
        "shots_subdir": "shots_1201_qw3",
        "tsv_suffix": "shots_1201_qw3/result.tsv",
    },
]


def resolve_zip() -> Path:
    legion_pending = Path(r"e:/hundred-crayfish-legion/carbon-silicon-daotong/归档日报/未采集")
    for base in (legion_pending, legion_pending.parent, ROOT / "compass-pedal-audit", ROOT):
        hits = list(base.rglob(ZIP_NAME))
        if hits:
            return hits[0]
    raise SystemExit(f"missing {ZIP_NAME}")


def safe_name(name: str) -> str:
    return BAD.sub("_", name).strip() or "untitled"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._chunks: list[str] = []
        self._skip = False

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in {"script", "style", "noscript"}:
            self._skip = True

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style", "noscript"}:
            self._skip = False
        if tag in {"p", "br", "div", "li", "h1", "h2", "h3", "tr"}:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if not self._skip and data.strip():
            self._chunks.append(data.strip())


def html_to_text(path: Path) -> str:
    if not path.is_file():
        return ""
    raw = path.read_text(encoding="utf-8", errors="replace")
    p = _TextExtractor()
    p.feed(raw)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(p._chunks))
    text = re.sub(r"[ \t]+\n", "\n", text).strip()
    if len(text) > 120000:
        text = text[:120000] + "\n\n（正文截断：超长页面）\n"
    return text


def pick_png(shot_dir: Path, verdict: str, shot_label: str) -> Path | None:
    v = verdict or ""
    s = shot_label or ""
    if "本地" in s or "localrender" in v.lower() or "渲染" in v:
        order = ["page_screenshot_localrender.png", "page_screenshot.png"]
    elif "手动" in s:
        order = [
            "page_screenshot_manual_2.png",
            "page_screenshot_manual_1.png",
            "page_screenshot.png",
        ]
    else:
        order = ["page_screenshot.png", "page_screenshot_localrender.png", "page_screenshot_manual_1.png"]
    for name in order:
        p = shot_dir / name
        if p.is_file() and p.stat().st_size >= MIN_PNG:
            return p
    pngs = [p for p in shot_dir.glob("*.png") if p.stat().st_size >= MIN_PNG]
    return max(pngs, key=lambda x: x.stat().st_size) if pngs else None


def pick_dom(shot_dir: Path) -> Path | None:
    for name in ("dom.html", "dom_urllib.html", "render.html", "dom_chrome404.html", "body.txt", "body.html"):
        p = shot_dir / name
        if p.is_file() and p.stat().st_size > 100:
            return p
    return None


def write_md(base: Path, job: dict, body: str, note: str) -> Path:
    lines = [
        f"# {job['title']}",
        "",
        f"- **媒体**：{job['media']}",
        f"- **来源**：{job['media']}",
        f"- **回链**：{job['url']}",
        f"- **提交批次**：{job.get('submit_batch', '')}",
        f"- **采集**：{note}",
        f"- **页面发布日期**：（以截图为准）",
        "",
        "---",
        "",
        body.strip() if body.strip() else "（正文自页面抽取为空，以截图与回链为准）",
        "",
    ]
    md_path = base / job["md_name"]
    md_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return md_path


def write_manifest(base: Path, job: dict, md_hash: str, png_hash: str, md_b: int, png_b: int) -> None:
    frag = {
        "anchor": ANCHOR,
        "capture_standard": "P0-four-elements-v2",
        "date": job.get("date_row", ""),
        "campaign": job.get("campaign"),
        "seq": job.get("seq"),
        "title": job["title"],
        "media": job["media"],
        "url": job["url"],
        "submit_batch": job.get("submit_batch"),
        "capture_mode": CAPTURE_TAG,
        "files": {
            job["md_name"]: {"sha256": md_hash, "bytes": md_b},
            f"evidence-snapshots/{job['png_name']}": {"sha256": png_hash, "bytes": png_b},
        },
    }
    (base / "manifest.fragment.json").write_text(
        json.dumps(frag, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    (base / "SHA256SUMS.txt").write_text(
        f"{md_hash}  {job['md_name']}\n{png_hash}  evidence-snapshots/{job['png_name']}\n",
        encoding="utf-8",
        newline="\n",
    )


def append_index(job: dict, md_hash: str, png_hash: str) -> None:
    date_row = job.get("date_row", "")
    rel = f"media_archive/{job['folder']}/"
    line = f"| {date_row} | {ANCHOR} | {job['media']} | {job['title']} | `{md_hash}` | `{png_hash}` | `{rel}` |"
    text = INDEX_PATH.read_text(encoding="utf-8") if INDEX_PATH.is_file() else (
        "# media-archive INDEX\n\n| 日期 | 锚点 | 媒体 | 标题 | MD SHA256 | PNG SHA256 | 路径 |\n"
        "| --- | --- | --- | --- | --- | --- | --- |\n"
    )
    if md_hash not in text:
        INDEX_PATH.write_text(text.rstrip() + "\n" + line + "\n", encoding="utf-8", newline="\n")


def enrich_job(raw: dict) -> dict:
    url = raw["url"].strip()
    url_hash = hashlib.sha256(url.encode("utf-8")).hexdigest()[:8]
    media_slug = safe_name(raw["media"])[:24]
    camp = CAMPAIGN_SHORT[raw["campaign"]]
    folder = f"{raw['date_prefix']}_{camp}_{raw['seq']:04d}_{media_slug}_{url_hash}"
    stem = f"{raw['title']}_{raw['media']}"
    return {
        **raw,
        "url": url,
        "folder": folder,
        "md_name": safe_name(stem) + ".md",
        "png_name": safe_name(stem) + "_snapshot.png",
    }


def job_for_row_folder(row_folder: str, enriched_jobs: list[dict]) -> dict | None:
    parts = row_folder.split("_")
    if len(parts) < 4:
        suf = row_folder.rsplit("_", 1)[-1]
        for j in enriched_jobs:
            if j["folder"].endswith(suf):
                return j
        return None
    camp_token = parts[1]
    try:
        seq = int(parts[2])
    except ValueError:
        return None
    for j in enriched_jobs:
        if j["seq"] == seq and camp_token in j["folder"]:
            return j
    suf = row_folder.rsplit("_", 1)[-1]
    for j in enriched_jobs:
        if j["folder"].endswith(suf):
            return j
    return None


def find_shot_dir(root: Path, row_folder: str) -> Path | None:
    direct = root / row_folder
    if direct.is_dir():
        return direct
    suffix = row_folder.rsplit("_", 1)[-1]
    for d in root.iterdir():
        if d.is_dir() and (d.name.endswith(suffix) or d.name == row_folder):
            return d
    for d in root.iterdir():
        if d.is_dir() and row_folder in d.name:
            return d
    return None


def load_tsv_from_zip(zf: zipfile.ZipFile, suffix: str) -> list[dict]:
    for name in zf.namelist():
        if name.replace("\\", "/").endswith(suffix.replace("\\", "/")):
            raw = zf.read(name).decode("utf-8")
            return list(csv.DictReader(io.StringIO(raw), delimiter="\t"))
    return []


def ingest_block(zf: zipfile.ZipFile, extract_root: Path, spec: dict, stamp: str) -> dict:
    shots_root = extract_root / spec["shots_subdir"]
    rows = load_tsv_from_zip(zf, spec["tsv_suffix"])
    raw_jobs = json.loads(spec["jobs_paths"][0].read_text(encoding="utf-8"))
    enriched = [enrich_job(j) for j in raw_jobs]
    state_path = spec["state_path"]
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.is_file() else {"done_urls": {}, "errors": {}}
    ok = 0
    fail: list[str] = []

    with AUDIT.open("a", encoding="utf-8", newline="\n") as audit:
        audit.write(f"\n{stamp} block {spec['shots_subdir']} rows={len(rows)}\n")
        for row in rows:
            folder = (row.get("folder") or "").strip()
            job = job_for_row_folder(folder, enriched)
            if not job:
                fail.append(f"no job folder={folder}")
                continue
            shot_dir = find_shot_dir(shots_root, folder)
            if not shot_dir:
                fail.append(f"no shot dir folder={folder}")
                continue
            png_src = pick_png(shot_dir, row.get("verdict", ""), row.get("shot", ""))
            if not png_src:
                fail.append(f"no png folder={folder}")
                continue
            dom = pick_dom(shot_dir)
            if dom and dom.suffix in {".txt", ".html"}:
                body = dom.read_text(encoding="utf-8", errors="replace") if dom.suffix == ".txt" else html_to_text(dom)
            else:
                body = html_to_text(dom) if dom else ""
            note = f"手动四要素补档 {CAPTURE_TAG}（{row.get('verdict', 'OK')} · {row.get('shot', '')}）"
            base = ARCHIVE_ROOT / job["folder"]
            ev = base / "evidence-snapshots"
            ev.mkdir(parents=True, exist_ok=True)
            png_dst = ev / job["png_name"]
            shutil.copy2(png_src, png_dst)
            md_path = write_md(base, job, body, note)
            md_h = sha256_file(md_path)
            png_h = sha256_file(png_dst)
            write_manifest(base, job, md_h, png_h, md_path.stat().st_size, png_dst.stat().st_size)
            append_index(job, md_h, png_h)
            done = state.setdefault("done_urls", {})
            errors = state.setdefault("errors", {})
            done[job["url"]] = {
                "folder": job["folder"],
                "md_sha256": md_h,
                "png_sha256": png_h,
                "manual_zip": CAPTURE_TAG,
            }
            errors.pop(job["url"], None)
            parts = job["folder"].split("_")
            camp_seq = f"{parts[1]}_{parts[2]}" if len(parts) >= 3 else ""
            for old_url in list(errors):
                if camp_seq and camp_seq in (errors[old_url].get("folder") or ""):
                    errors.pop(old_url, None)
            ok += 1
            audit.write(f"ok folder={job['folder']} url={job['url']}\n")

    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return {"ingested": ok, "rows": len(rows), "failed": fail, "state": str(state_path)}


def main() -> int:
    zip_path = resolve_zip()
    EXTRACT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(f"{stamp} pub-1127 manual zip start zip={zip_path}\n", encoding="utf-8", newline="\n")

    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(EXTRACT)
        summaries = [ingest_block(zf, EXTRACT, spec, stamp) for spec in JOBS_SPECS]

    if LEGION_EXTRACT.is_dir():
        shutil.rmtree(LEGION_EXTRACT)
    shutil.copytree(EXTRACT, LEGION_EXTRACT)

    out = {"zip": str(zip_path), "summaries": summaries, "misc_note": "shots_1201_misc skipped (沧州已在 p020/p021/qw3)"}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    any_fail = any(s["failed"] for s in summaries)
    return 0 if not any_fail else 1


if __name__ == "__main__":
    raise SystemExit(main())