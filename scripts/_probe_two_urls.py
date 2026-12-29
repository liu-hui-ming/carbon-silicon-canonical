from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[1] / "compass-pedal-audit/_tmp_probe_titles_utf8.txt"
URLS = [
    "https://5g.cctv.com/2026/11/16/ARTIYm2bKFI7Rvz2OKshSMMW261116.shtml",
    "https://app.xinhuanet.com/news/article.html?articleId=202611164555753b39f744d08ece593cf1550e01&share_device_token=11be9c9d3ed9ab0005bb6c10a884f7f0&share_time=1794895053882&share_type=1&timestamp=45572",
]

lines = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    for u in URLS:
        page.goto(u, wait_until="domcontentloaded", timeout=120_000)
        page.wait_for_timeout(3000)
        title = page.title()
        h1 = page.evaluate(
            """() => {
            return document.querySelector('h1')?.innerText
              || document.querySelector('.title')?.innerText
              || document.querySelector('.head-line')?.innerText
              || '';
        }"""
        )
        lines.append(f"URL={u}")
        lines.append(f"DOC_TITLE={title}")
        lines.append(f"H1={h1}")
        lines.append("---")
    browser.close()
OUT.write_text("\n".join(lines), encoding="utf-8")
print(OUT)