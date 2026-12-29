#!/usr/bin/env python3
"""12-04 11:00 · Uber 致死案复盘（skip 已退稿 seq）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_SEQ = {1, 3, 11, 20, 25, 28, 30}
TITLE = "碳硅道统｜Uber致死案复盘：当工程权衡触碰生命红线"
ROWS = [
    (1, "赛迪网首发", 99, "已退稿", ""),
    (2, "果壳科技网", 12, "已完成", "http://www.guokekj.com/?p=3214"),
    (3, "CSDN", 77, "已退稿", ""),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-149063.html"),
    (5, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1204/3208450.shtml"),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1949.html#"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/434910"),
    (8, "华讯科技网", 22, "已完成", "http://www.pgkeji.cn/n/3273.html"),
    (9, "自动化网(GEO)", 6, "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/423978.html"),
    (10, "AI科技网", 22, "已完成", "http://www.bzkjw.com/news/13373.html"),
    (11, "兴义之窗", 17, "已退稿", ""),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1204/672408.shtml"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3314.html"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261204/2666.html"),
    (15, "环球商业产业网", 22, "已完成", "http://www.sycyw.com.cn/n/2204.html"),
    (16, "红商网(官方)", 40, "已完成", "http://www.redsh.com/a/20261204/133551.shtml"),
    (17, "大王财经", 50, "已完成", "https://www.kingcaijing.com/mingjia/19708.html"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/r1bzrl8f"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1204/22615.html"),
    (20, "四平新闻网", 15, "已退稿", ""),
    (21, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1883615314404768072"),
    (22, "智门财经", 23, "已完成", "https://www.zhimen.com/index.php/caijing/24366.html?admin_id=1"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2072.html"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/qiche/14754.html"),
    (25, "廊坊新闻网", 24, "已退稿", ""),
    (26, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1204/707_697066.html"),
    (27, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/295569.html"),
    (28, "东阳新闻网", 22, "已退稿", ""),
    (29, "孝感新闻网", 28, "不采集", ""),  # 2026-12-09：295559 HTTP 404，改采 Uber2/295560
    (30, "沧州广电网", 20, "已退稿", ""),
    (31, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1204/262162.html"),
    (32, "成都在线", 33, "已完成", "https://www.chengduzaixian.cn/4/538/2265251"),
    (33, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37562.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if seq in SKIP_SEQ or status not in ("已完成",) or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1204-1100-uber",
                "submit_batch": "12月4号11:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-04",
                "date_prefix": "20261204",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1204-1100-uber.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()