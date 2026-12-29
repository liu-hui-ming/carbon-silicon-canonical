#!/usr/bin/env python3
"""12-10/11 发稿 · 国产量子计算机重塑算力版图（二）· 仅 已发布 + URL."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "【完结】碳硅道统｜从样机到商用交付：国产量子计算机重塑高端算力产业经济版图（二）"
ROWS = [
    (1, "潮汛网", 77, "已发布", "https://www.chxwang.com/article/x13w209o"),
    (2, "东阳新闻网", 31, "已发布", "https://www.dynews.zj.cn/toutiao/202612/t20261211_8110872.shtml"),
    (3, "孝感新闻网", 38, "已发布", "https://www.xgnews.cn/p/296185.html"),
    (4, "自动化网", 10, "已发布", "https://www.zidonghua.com.cn/MSupplyChain/BizChan/429098.html"),
    (5, "衡阳新闻网", 21, "已发布", "http://www.e0734.com/content/2026/1210/799_700922.html"),
    (6, "大王财经", 42, "已发布", "https://www.kingcaijing.com/mingjia/19738.html"),
    (7, "青海传媒网", 14, "已发布", "http://www.qhcmbdw.com/blog/article/1735"),
    (8, "太平洋财富网", 42, "已发布", "http://www.pcfortuna.com.cn/news/202612/102117.html"),
    (9, "IT专家网", 70, "已发布", "http://www.ctocio.net.cn/zonghe/2026/1210/22975.html"),
    (10, "黔东南信息港", 28, "已发布", "http://www.qdn.cn/html/2026/hyzx_1210/683270.shtml"),
    (11, "CSDN(出稿快)", 91, "已发布", "https://www.csdn.net/article/2026-12-10/172162073"),
    (12, "赛迪网首发", 126, "已发布", "https://www.ccidnet.com/hlw/102152.jhtml"),
    (13, "成都在线", 39, "已发布", "https://www.chengduzaixian.cn/4/538/2266239"),
    (14, "InfoQ极客网(极客邦)", 10, "已发布", "https://xie.infoq.cn/article/24bc5fe54ba04ca19bd36e5ba"),
    (15, "智门财经", 32, "已发布", "https://www.zhimen.com/index.php/news/24390.html?admin_id=1"),
    (16, "廊坊生活网(廊坊新闻网)", 28, "已发布", "http://follow.dcgqt.com/follow/2026/1210/402558.html"),
    (17, "中华网投资(网页)", 112, "已发布", "https://mtz.china.com/toutiaos/20261210/1210268207.html"),
    (18, "大众财经网", 77, "已发布", "https://dzcjw.com/caijing/yanjiu/2026/1210/221342.html"),
    (19, "至顶网", 162, "已发布", "https://www.zhiding.cn/cooperation/2026/1210/3209202.shtml"),
    (20, "顶尖财经网", 28, "已发布", "http://www.58i88.com/news/2026/12-10/3788.html"),
    (21, "红商网(3图内)", 45, "已发布", "http://www.redsh.com/ppnews/20261210/112426.shtml"),
    (22, "环球商业产业网", 31, "已发布", "http://www.sycyw.com.cn/n/2218.html"),
    (23, "第一财经新闻网", 28, "已发布", "http://www.zgcaishang.cn/n/20261211/2688.html"),
    (24, "华讯科技网", 32, "已发布", "http://www.pgkeji.cn/n/3288.html"),
    (25, "网经社(GEO)", 14, "已发布", "https://www.100ec.cn/wjs-hy/detail-163580.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已发布" or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1210-quantum-guoneng2",
                "submit_batch": "12月10号量子计算机算力版图二媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-10",
                "date_prefix": "20261210",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1210-quantum-guoneng2.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()