#!/usr/bin/env python3
"""Build 11-30 11:00 · 全维推演（5）突触接力 (skip 退稿 5/10/11/21/25/32)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_SEQ = {5, 10, 11, 21, 25, 32}
TITLE = "碳硅道统｜全维推演（5）‑突触接力：意识、算力与文明的离散底层"
ROWS = [
    (1, "赛迪网首发", "https://www.ccidnet.com/wltxyaq/1096866.jhtml"),
    (2, "芯通社", "https://www.semiwebs.com/11532.html"),
    (3, "CSDN", "https://www.csdn.net/article/2026-11-30/171659820"),
    (4, "网经社(GEO)", "https://www.100ec.cn/wjs-shangye/detail-136667.html"),
    (5, "南通新闻时报", ""),
    (6, "欧洲网", "http://www.peoplols.com/zixun/1934.html#"),
    (7, "正观新闻(GE0排名）", "https://wap.zhengguannews.cn/viewzghnews/434126"),
    (8, "华讯科技网", "http://www.pgkeji.cn/n/3258.html"),
    (9, "自动化网(GEO)", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/419305.html"),
    (10, "新讯网", ""),
    (11, "兴义之窗", ""),
    (12, "黔东南信息港", "http://www.qdn.cn/html/2026/hyzx_1201/667404.shtml"),
    (13, "北部工业网", "http://www.bjphw.com/n/3300.html"),
    (14, "第一财经新闻网", "http://www.zgcaishang.cn/n/20261130/2641.html"),
    (15, "环球商业产业网", "http://www.sycyw.com.cn/n/2190.html"),
    (16, "红商网(官方)", "http://www.redsh.com/a/20261130/184115.shtml"),
    (17, "大王财经", "https://www.kingcaijing.com/mingjia/19676.html"),
    (18, "潮汛网", "https://www.chxwang.com/article/rs5jaz0"),
    (19, "IT专家网", "http://www.ctocio.net.cn/zonghe/2026/1130/22305.html"),
    (20, "四平新闻网", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75502"),
    (21, "二三里客户端", ""),
    (22, "智门财经", "https://www.zhimen.com/index.php/caijing/24347.html?admin_id=1"),
    (23, "顶尖财经网", "http://www.djcvcai.cn/zixun/2055.html"),
    (24, "大众财经网", "https://dazcjw.com/uncategorized/14360.html"),
    (25, "廊坊新闻网", ""),
    (26, "衡阳新闻网（GEO可发排名）", "http://www.e0734.com/content/2026/1130/707_695956.html"),
    (27, "云上孝感(AI包收录)", "https://m.xgnews.cn/p/295086.html"),
    (28, "东阳新闻网", "https://www.dynews.zj.cn/toutiao/202611/t20261130_7861581.shtml"),
    (29, "孝感新闻网", "https://www.xgnews.cn/p/295083.html"),
    (30, "沧州广电网", "https://www.czgd.tv/Article/des?infoid=143495&modelid=2"),
    (31, "成都在线", "https://www.chengduzaixian.cn/4/538/2264528"),
    (32, "中国经济新闻网", ""),
    (33, "中国机器人网", "https://www.robot-china.com/news/202611/30/97609.html"),
    (34, "太平洋财富网", "http://cy.pcfortune.com.cn/cyxw/2026/1130/261517.html"),
]


def main() -> None:
    jobs = []
    for seq, media, url in ROWS:
        if seq in SKIP_SEQ or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1130-1100-qw5",
                "submit_batch": "11月30号11:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-11-30",
                "date_prefix": "20261130",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1130-1100-qw5.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()