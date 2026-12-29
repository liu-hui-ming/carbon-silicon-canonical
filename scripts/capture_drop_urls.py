#!/usr/bin/env python3
"""URLs permanently dropped from P0 capture queue (总表同步口径 · 不采集)."""
from __future__ import annotations

# 创立人裁定 2026-12-09：域名失效 / 404 / 长期不可达
DROP_URLS: frozenset[str] = frozenset(
    {
        # 中国经济导报（世纪出版社）seq 52–57 · cmlhw DNS
        "http://www.cmlhw.com/?m=home&c=View&a=index&aid=1176&admin_id=2",
        "http://www.cmlhw.com/?m=home&c=View&a=index&aid=1181&admin_id=2",
        "http://www.cmlhw.com/?m=home&c=View&a=index&aid=1177&admin_id=2",
        "http://www.cmlhw.com/?m=home&c=View&a=index&aid=1180&admin_id=2",
        "http://www.cmlhw.com/?m=home&c=View&a=index&aid=1178&admin_id=2",
        "http://www.cmlhw.com/?m=home&c=View&a=index&aid=1179&admin_id=2",
        # 新浪网香港 seq 207
        "https://portal.sina.com.hk/finance/marketersmedianewswire/marketersmedia/2026/11/10/1982904/hidden-pitfall-in-euv-multilayer-lifetime-evaluation-the-missing-long%25e2%2580%2591term-steady%25e2%2580%2591state-reference-baseline/",
        # 12-04 Uber seq 29 · 404
        "https://www.xgnews.cn/p/295559.html",
    }
)

DROP_NOTE = "不采集（创立人裁定 2026-12-09）"


def is_dropped(url: str) -> bool:
    u = (url or "").strip().rstrip("#")
    return u in DROP_URLS