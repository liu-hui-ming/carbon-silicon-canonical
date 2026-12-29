# -*- coding: utf-8 -*-
"""P0 full-screen snapshot for CNR article (URL bar + taskbar)."""
from __future__ import annotations

import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import media_evidence_archive_batch as batch  # noqa: E402

URL = "https://www.cnr.cn/mspd/jrhm/20261023/t20261023_527850927.shtml"
OUT = ROOT / "media-archive" / "cnr" / "从边界论证到治理构想：一套人机智能评估体系的演进_央广网_snapshot.png"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel="chrome",
            headless=False,
            args=["--start-maximized", "--window-position=0,0"],
        )
        context = browser.new_context(no_viewport=True, locale="zh-CN")
        page = context.new_page()
        page.goto(URL, wait_until="networkidle", timeout=90000)
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(1500)
        for _ in range(3):
            batch.maximize_browser_window(page)
            batch.focus_browser(page)
            time.sleep(0.6)
        img = batch.grab_full_screen()
        batch.save_evidence_png(img, OUT)
        browser.close()
    print(OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
