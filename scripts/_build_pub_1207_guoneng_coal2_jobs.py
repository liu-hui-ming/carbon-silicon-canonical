#!/usr/bin/env python3
"""12-07 发稿 · 碳硅道统 国能煤炭（二）（仅 已发布 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜国能煤炭销量破百亿吨 央企压舱石筑牢能源保供（二）"
ROWS = [
    (1, "中华网投资(网页)", 112, "已发布", "https://mtz.china.com/toutiaos/20261207/1207268119.html"),
    (2, "网经社(GEO)", 21, "已发布", "https://www.100ec.cn/wjs-hy/detail-154750.html"),
    (3, "中国经济新闻网", 149, "已拒稿", ""),
    (4, "沧州广电网(新沧州)", 31, "已拒稿", ""),
    (5, "潮汛网", 77, "已发布", "https://www.chxwang.com/article/n150yjod"),
    (6, "东阳新闻网", 31, "已拒稿", ""),
    (7, "孝感新闻网", 38, "已拒稿", ""),
    (8, "自动化网", 10, "已发布", "https://www.zidonghua.com.cn/MSupplyChain/BizChan/426022.html"),
    (9, "衡阳新闻网", 21, "已发布", "http://www.e0734.com/content/2026/1207/799_698695.html"),
    (10, "大王财经", 42, "已发布", "https://www.kingcaijing.com/mingjia/19720.html"),
    (11, "兴义之窗", 18, "已拒稿", ""),
    (12, "青海传媒网", 14, "已发布", "http://www.qhcmbdw.com/blog/article/1728"),
    (13, "二三里客户端", 13, "已拒稿", ""),
    (14, "太平洋财富网", 42, "已发布", "http://www.pcfortuna.com.cn/news/202612/072102.html"),
    (15, "南通新闻时报", 10, "已拒稿", ""),
    (16, "IT专家网", 70, "已发布", "http://www.ctocio.net.cn/zonghe/2026/1207/22769.html"),
    (17, "黔东南信息港", 28, "已发布", "http://www.qdn.cn/html/2026/hyzx_1207/677149.shtml"),
    (18, "半导体产业网", 216, "已拒稿", ""),
    (19, "芯通社", 182, "已拒稿", ""),
    (20, "CSDN(出稿快)", 77, "已发布", "https://www.csdn.net/article/2026-12-07/171983934"),
    (21, "赛迪网首发", 126, "已发布", "https://www.ccidnet.com/hlw/102101.jhtml"),
    (22, "正观新闻客户端", 13, "已拒稿", ""),
    (23, "InfoQ极客网(极客邦)", 10, "已发布", "https://xie.infoq.cn/article/4c33e0b3f1a809f35f0b0796d"),
    (24, "人民日报欧洲网(未知)", 55, "已发布", "http://www.peopledailyeu.com/jsxw/20261207_125400.html"),
    (25, "邢台日报(邢台网)", 39, "已拒稿", ""),
    (26, "智门财经", 32, "已发布", "https://www.zhimen.com/index.php/news/24379.html?admin_id=1"),
    (27, "中国机器人网(主站)", 59, "已拒稿", ""),
    (28, "廊坊生活网(廊坊新闻网)", 28, "已发布", "http://www.dcgqt.com/news/guanzhu/122026_402122.html"),
    (29, "新讯网", 28, "已拒稿", ""),
    (30, "大众财经网", 5, "已发布", "http://www.dzwcj.cn/ds/202612/495423022.html"),
    (31, "成都在线", 10, "已发布", "http://www.cdzxws.cn/nm/2026/495916402.html"),
    (32, "至顶网", 162, "已发布", "https://www.zhiding.cn/cooperation/2026/1207/3208729.shtml"),
    (33, "顶尖财经网", 28, "已发布", "http://www.58i88.com/news/2026/12-07/3782.html"),
    (34, "红商网(3图内)", 45, "已发布", "http://www.redsh.com/ppnews/20261207/185646.shtml"),
    (35, "ITBear科技资讯网(IB资讯网)", 98, "已拒稿", ""),
    (36, "酉阳新闻网（GEO可发）", 46, "已拒稿", ""),
    (37, "环球商业产业网", 31, "已发布", "http://www.sycyw.com.cn/n/2210.html"),
    (38, "第一财经新闻网", 28, "已发布", "http://www.zgcaishang.cn/n/20261207/2678.html"),
    (39, "华讯科技网", 32, "已发布", "http://www.pgkeji.cn/n/3279.html"),
    (40, "四平新闻网", 33, "已拒稿", ""),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已发布" or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1207-guoneng-coal2",
                "submit_batch": "12月7号国能煤炭（二）媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-07",
                "date_prefix": "20261207",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1207-guoneng-coal2.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()