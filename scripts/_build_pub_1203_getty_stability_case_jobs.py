#!/usr/bin/env python3
"""12月3号重发 · Getty 诉 Stability AI 案（skip 已退稿 seq）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_SEQ = {2, 3, 5, 10, 11, 21, 25, 28, 30, 32}
TITLE = "碳硅道统｜Getty诉Stability AI案复盘：当“术”的狂奔撞上“道”的滞后"
ROWS = [
    (1, "赛迪网首发", 99, "已完成", "https://www.ccidnet.com/cpfwyjs/1134452.jhtml"),
    (2, "芯通社", 130, "已退稿", ""),
    (3, "CSDN", 77, "已退稿", ""),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-149060.html"),
    (5, "南通新闻时报", 32, "已退稿", ""),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1952.html#"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/434927"),
    (8, "华讯科技网", 22, "已完成", "http://www.pgkeji.cn/n/3271.html"),
    (9, "自动化网(GEO)", 6, "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/423971.html"),
    (10, "新讯网", 18, "已退稿", ""),
    (11, "兴义之窗", 17, "已退稿", ""),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1204/672733.shtml"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3312.html"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261204/2664.html"),
    (15, "环球商业产业网", 22, "已完成", "http://www.sycyw.com.cn/n/2202.html"),
    (16, "红商网(官方)", 40, "已完成", "http://www.redsh.com/a/20261204/172712.shtml"),
    (17, "大王财经", 50, "已完成", "https://www.kingcaijing.com/mingjia/19706.html"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/vtd50ez"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1204/22626.html"),
    (20, "四平新闻网", 12, "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75590"),
    (21, "二三里客户端", 13, "已退稿", ""),
    (22, "智门财经", 23, "已完成", "https://www.zhimen.com/index.php/caijing/24371.html?admin_id=1"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2076.html"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/uncategorized/14780.html"),
    (25, "廊坊新闻网", 24, "已退稿", ""),
    (26, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1204/707_697119.html"),
    (27, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/295579.html"),
    (28, "东阳新闻网", 22, "已退稿", ""),
    (29, "孝感新闻网", 28, "已完成", "https://www.xgnews.cn/p/295583.html"),
    (30, "沧州广电网", 20, "已退稿", ""),
    (31, "成都在线", 33, "已完成", "https://www.chengduzaixian.cn/4/538/2265258"),
    (32, "中国机器人网", 45, "已退稿", ""),
    (33, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1204/262180.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if seq in SKIP_SEQ or status != "已完成" or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1203-getty-stability-case",
                "submit_batch": "12月3号重发媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-03",
                "date_prefix": "20261203",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1203-getty-stability-case.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()