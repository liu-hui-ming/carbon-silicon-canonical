#!/usr/bin/env python3
"""EP-anchor-01 · 光明网经济 · 2026-12-02/03 两篇 · P0 Edge."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import media_evidence_snapshot_helpers as snap  # noqa: E402

ARCHIVE_ROOT = ROOT / "media_archive"
INDEX_PATH = ROOT / "media-archive/INDEX.md"
AUDIT = ROOT / "compass-pedal-audit/media-archive-gmw-economy-20261204.log"
ANCHOR = "EP-anchor-01"
TZ_CN = timezone(timedelta(hours=8))
BAD = re.compile(r'[\\/:*?"<>|]')


def safe(s: str) -> str:
    return BAD.sub("_", s).strip() or "untitled"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _acquire_work_page(context):
    for extra in list(context.pages)[1:]:
        try:
            extra.close()
        except Exception:
            pass
    page = context.pages[0] if context.pages else context.new_page()
    try:
        page.bring_to_front()
    except Exception:
        pass
    return page


JOBS = [
    {
        "date_prefix": "20261202",
        "date_row": "2026-12-02",
        "seq": 381,
        "title": "两部门发布2026计量十大重点项目：攻克测量瓶颈",
        "media": "光明网首发",
        "url": "https://economy.gmw.cn/2026-12/02/content_39136097.htm",
    },
    {
        "date_prefix": "20261203",
        "date_row": "2026-12-03",
        "seq": 382,
        "title": "国能煤炭销量破百亿吨 央企压舱石筑牢能源保供",
        "media": "光明网首发（全国可发）",
        "url": "https://economy.gmw.cn/2026-12/03/content_39138092.htm",
    },
]


def enrich(job: dict) -> dict:
    url_hash = hashlib.sha256(job["url"].encode("utf-8")).hexdigest()[:8]
    media_slug = safe(job["media"])[:24]
    folder = f"{job['date_prefix']}_{job['seq']:04d}_{media_slug}_{url_hash}"
    stem = f"{job['title']}_{job['media']}"
    return {
        **job,
        "folder": folder,
        "md_name": safe(stem) + ".md",
        "png_name": safe(stem) + "_snapshot.png",
    }


def extract_body(page) -> tuple[str, str]:
    pub = ""
    for sel in (".time", ".date", "#pubtime", ".article-time", ".source-time", "time[datetime]"):
        try:
            el = page.query_selector(sel)
            if el:
                pub = (el.get_attribute("datetime") or el.inner_text() or "").strip()[:64]
                if pub:
                    break
        except Exception:
            pass
    text = page.evaluate(
        """() => {
        const article = document.querySelector('.u-article')
          || document.querySelector('article')
          || document.querySelector('.article-content')
          || document.querySelector('.content')
          || document.querySelector('#content')
          || document.querySelector('.TRS_Editor')
          || document.querySelector('main');
        const raw = article ? article.innerText : document.body.innerText;
        return (raw || '').replace(/\\s+/g, ' ').trim();
    }"""
    )
    text = re.sub(r"\n{3,}", "\n\n", text or "")
    if len(text) > 120000:
        text = text[:120000] + "\n\n（正文截断：超长页面）\n"
    return text, pub


def write_md(base: Path, job: dict, body: str, pub: str) -> Path:
    lines = [
        f"# {job['title']}",
        "",
        f"- **媒体**：{job['media']}",
        f"- **来源**：{job['media']}",
        f"- **回链**：{job['url']}",
        f"- **页面发布日期**：{pub or '（页内未解析，以截图为准）'}",
        "",
        "---",
        "",
        body.strip() if body.strip() else "（正文自页面抽取为空，以截图与回链为准）",
        "",
    ]
    md_path = base / job["md_name"]
    md_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    if md_path.read_bytes()[:3] == b"\xef\xbb\xbf":
        raise RuntimeError("BOM detected")
    return md_path


def write_folder_manifest(base: Path, job: dict, md_h: str, png_h: str, md_b: int, png_b: int) -> None:
    frag = {
        "anchor": ANCHOR,
        "capture_standard": "P0-four-elements-v2",
        "date": job["date_row"],
        "seq": job["seq"],
        "title": job["title"],
        "media": job["media"],
        "url": job["url"],
        "files": {
            job["md_name"]: {"sha256": md_h, "bytes": md_b},
            f"evidence-snapshots/{job['png_name']}": {"sha256": png_h, "bytes": png_b},
        },
    }
    (base / "manifest.fragment.json").write_text(
        json.dumps(frag, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    sums = f"{md_h}  {job['md_name']}\n{png_h}  evidence-snapshots/{job['png_name']}\n"
    (base / "SHA256SUMS.txt").write_text(sums, encoding="utf-8", newline="\n")


def append_index(job: dict, md_h: str, png_h: str) -> None:
    rel = f"media_archive/{job['folder']}/"
    line = (
        f"| {job['date_row']} | {ANCHOR} | {job['media']} | {job['title']} "
        f"| `{md_h}` | `{png_h}` | `{rel}` |"
    )
    text = INDEX_PATH.read_text(encoding="utf-8") if INDEX_PATH.is_file() else ""
    if md_h not in text:
        INDEX_PATH.write_text(text.rstrip() + "\n" + line + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    jobs = [enrich(j) for j in JOBS]
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M+08:00")
    AUDIT.write_text(f"{stamp} gmw economy two ingest start\n", encoding="utf-8", newline="\n")
    profile = tempfile.mkdtemp(prefix="ep_gmw_eco_")
    try:
        with sync_playwright() as p:
            context = p.chromium.launch_persistent_context(
                profile,
                channel="msedge",
                headless=False,
                no_viewport=True,
                locale="zh-CN",
                args=snap.browser_launch_args(),
            )
            page = _acquire_work_page(context)
            for job in jobs:
                base = ARCHIVE_ROOT / job["folder"]
                ev = base / "evidence-snapshots"
                ev.mkdir(parents=True, exist_ok=True)
                snap.prepare_maximized_page(page, rounds=3)
                page.goto(job["url"], wait_until="domcontentloaded", timeout=180_000)
                page.wait_for_timeout(3000)
                body, pub = extract_body(page)
                snap.prepare_maximized_page(page)
                img = snap.capture_p0_screenshot(page)
                md_path = write_md(base, job, body, pub)
                png_path = ev / job["png_name"]
                snap.save_evidence_png(img, png_path)
                if png_path.stat().st_size < 50_000:
                    raise RuntimeError(f"PNG too small: {png_path.stat().st_size}")
                md_h = sha256_file(md_path)
                png_h = sha256_file(png_path)
                write_folder_manifest(
                    base, job, md_h, png_h, md_path.stat().st_size, png_path.stat().st_size
                )
                append_index(job, md_h, png_h)
                with AUDIT.open("a", encoding="utf-8", newline="\n") as f:
                    f.write(f"ok folder={job['folder']} md={md_h} png={png_h}\n")
                print(job["title"], md_h, png_h)
            context.close()
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())