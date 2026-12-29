#!/usr/bin/env python3
"""12-23 10:00 发稿 · AI事故案例库4（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统AI事故案例库4｜跨案例试运行：AI事故审计框架的可复核检验"
ROWS = [
    (1, "赛迪网首发", 99, "已完成", "https://www.ccidnet.com/cpfwyjs/1135934.jhtml"),
    (2, "果壳科技网", 15, "已完成", "http://www.guokekj.com/?p=3260"),
    (
        3,
        "CSDN科技（包收录）",
        17,
        "已完成",
        "https://blog.csdn.net/2601_96193428/article/details/172939517?sharetype=blogdetail&sharerId=172939517&sharerefer=PC&sharesource=2601_96193428&spm=1011.2480.3001.8118",
    ),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-197513.html"),
    (5, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1223/3210949.shtml"),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1971.html#"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/438287"),
    (8, "华讯科技网", 28, "已完成", "http://www.pgkeji.cn/n/3304.html"),
    (9, "自动化网(GEO)", 6, "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/440253.html"),
    (10, "AI科技网", 25, "已完成", "http://www.bzkjw.com/news/13392.html"),
    (11, "兴义之窗", 17, "已完成", "https://www.xyzc.cn/article-471901-1.html"),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1223/706337.shtml"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3335.html"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261223/2723.html"),
    (15, "环球商业产业网", 28, "已完成", "http://www.sycyw.com.cn/n/2234.html"),
    (16, "红商网(官方)", 40, "已完成", "http://www.redsh.com/a/20261223/105441.shtml"),
    (17, "大王财经", 88, "已完成", "https://www.kingcaijing.com/mingjia/19766.html"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/z1y97gpc"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1223/23812.html"),
    (20, "四平新闻网", 12, "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75909"),
    (21, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1885330304948793395"),
    (22, "智门财经", 23, "已完成", "https://www.zhimen.com/index.php/caijing/24413.html?admin_id=1"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2113.html"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/uncategorized/16537.html"),
    (25, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37681.html"),
    (26, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1223/707_709649.html"),
    (27, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/297819.html"),
    (28, "东阳新闻网", 22, "已拒稿", ""),
    (29, "孝感新闻网", 28, "已完成", "https://www.xgnews.cn/p/297805.html"),
    (30, "沧州广电网", 23, "已拒稿", ""),
    (31, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1223/264295.html"),
    (32, "成都在线", 40, "已完成", "https://www.chengduzaixian.cn/4/538/2269475"),
    (33, "雷锋网", 1250, "已拒稿", ""),
    (34, "鹰潭新闻网（GEO）", 10, "已拒稿", ""),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1223-ai-case04",
                "submit_batch": "12月23号10:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-23",
                "date_prefix": "20261223",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1223-ai-case04.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()