#!/usr/bin/env python3
"""12-07 11:00 发稿 · 全维推演（13）3D-MIND（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜全维推演（13）‑生物‑电子混合介质勘伪：3D‑MIND实验、碳硅异构构想与证据隔离标尺"
ROWS = [
    (1, "赛迪网首发", 99, "已完成", "https://www.ccidnet.com/cpfwyjs/1134720.jhtml"),
    (2, "果壳科技网", 12, "已完成", "http://www.guokekj.com/?p=3218"),
    (3, "CSDN", 77, "已完成", "https://www.csdn.net/article/2026-12-07/171969505"),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-154180.html"),
    (5, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1207/3208662.shtml"),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1955.html#"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/435223"),
    (8, "华讯科技网", 22, "已完成", "http://www.pgkeji.cn/n/3278.html"),
    (9, "自动化网(GEO)", 6, "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/425709.html"),
    (10, "AI科技网", 22, "已完成", "http://www.bzkjw.com/news/13375.html"),
    (11, "兴义之窗", 17, "已退稿", ""),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1207/676944.shtml"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3318.html"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261207/2676.html"),
    (15, "环球商业产业网", 22, "已完成", "http://www.sycyw.com.cn/n/2208.html"),
    (16, "红商网(官方)", 40, "已完成", "http://www.redsh.com/a/20261207/112513.shtml"),
    (17, "大王财经", 50, "已完成", "https://www.kingcaijing.com/mingjia/19719.html"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/g2lg3al"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1207/22748.html"),
    (20, "四平新闻网", 12, "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75625"),
    (21, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1883894548640078044"),
    (22, "智门财经", 23, "已完成", "https://www.zhimen.com/index.php/caijing/24375.html?admin_id=1"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2078.html"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/uncategorized/15038.html"),
    (25, "廊坊新闻网", 24, "已退稿", ""),
    (26, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1207/799_698652.html"),
    (27, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/295794.html"),
    (28, "东阳新闻网", 22, "已退稿", ""),
    (29, "孝感新闻网", 28, "已完成", "https://www.xgnews.cn/p/295811.html"),
    (30, "沧州广电网", 20, "已退稿", ""),
    (31, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1207/262448.html"),
    (32, "成都在线", 33, "已完成", "https://www.chengduzaixian.cn/4/538/2265398"),
    (33, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37574.html"),
    (34, "36氪官方首发", 9800, "已完成", "https://36kr.com/p/4105950447748869?channel=wechat"),
    (35, "雷峰网", 950, "已完成", "https://www.leiphone.com/category/industrynews/PQ27vBfd0GqpN4Pg.html"),
    (36, "中国社会科学网", 6200, "发布中", ""),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1207-mind13",
                "submit_batch": "12月7号11:00发布媒体执行清单·全维推演（13）",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-07",
                "date_prefix": "20261207",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1207-mind13.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()