#!/usr/bin/env python3
"""12-08 11:00 发稿 · 全维推演（16）（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜全维推演（16）：基础研究——文明的认知根系"
ROWS = [
    (1, "赛迪网首发", 99, "已完成", "", "无法修改，得需要重投"),
    (2, "果壳科技网", 12, "已完成", "http://www.guokekj.com/?p=3226", "已修改"),
    (3, "CSDN", 77, "已完成", "https://www.csdn.net/article/2026-12-08/172053844", "已修改"),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-157484.html", "已修改"),
    (5, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1208/3208910.shtml", "已修改"),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1957.html#", "已修改"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/435444", "已修改"),
    (8, "华讯科技网", 22, "已完成", "http://www.pgkeji.cn/n/3282.html", "已修改"),
    (9, "自动化网(GEO)", 6, "已完成", "", "无法修改，得需要重投"),
    (10, "AI科技网", 22, "已完成", "http://www.bzkjw.com/news/13378.html", "已修改"),
    (11, "兴义之窗", 17, "已拒稿", "", ""),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1208/679537.shtml", "已修改"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3322.html", "已修改"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261208/2683.html", "已修改"),
    (15, "环球商业产业网", 22, "已完成", "http://www.sycyw.com.cn/n/2214.html", "已修改"),
    (16, "红商网(官方)", 40, "已完成", "", "无法修改，得需要重投"),
    (17, "大王财经", 50, "已完成", "", "无法修改，得需要重投"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/5s88h0a", "已修改"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1208/22847.html", "已修改"),
    (20, "四平新闻网", 12, "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75677", "已修改"),
    (21, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1884082628374209708", "已修改"),
    (22, "智门财经", 23, "已完成", "", "无法修改，得需要重投"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2085.html", "已修改"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/qiye-dongtai/15165.html", "已修改"),
    (25, "廊坊新闻网", 24, "已拒稿", "", ""),
    (26, "衡阳新闻网（GEO可发排名）", 20, "已完成", "", "无法修改，得需要重投"),
    (27, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/295966.html", "已修改"),
    (28, "东阳新闻网", 22, "已完成", "", "无法修改，得需要重投"),
    (29, "孝感新闻网", 28, "已完成", "", "无法修改，得需要重投"),
    (30, "沧州广电网", 20, "已完成", "https://www.czgd.tv/Article/des?infoid=143823&modelid=2", "已修改"),
    (31, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1208/262632.html", "已修改"),
    (32, "成都在线", 33, "已完成", "https://www.chengduzaixian.cn/4/538/2265715", "已修改"),
    (33, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37580.html", "已修改"),
    (34, "雷峰网", 950, "已完成", "https://www.leiphone.com/category/industrynews/xgRKQ42rqPeHDxXB.html", "已修改"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url, _note in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1208-qw16",
                "submit_batch": "12月8号11:00发布媒体执行清单·全维推演（16）",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-08",
                "date_prefix": "20261208",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1208-qw16.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()