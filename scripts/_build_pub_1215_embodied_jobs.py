#!/usr/bin/env python3
"""12-15 14:00 发稿 · 具身智能现实考题（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜2026具身智能的现实考题：为什么堆再多算力，机器人仍难以适应开放世界？"
ROWS = [
    (1, "赛迪网首发", 99, "已完成", "https://www.ccidnet.com/cpfwyjs/1135360.jhtml"),
    (2, "果壳科技网", 12, "已完成", "http://www.guokekj.com/?p=3236"),
    (3, "CSDN", 67, "已拒稿", ""),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-179389.html"),
    (5, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1215/3209850.shtml"),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1960.html#"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/436800"),
    (8, "华讯科技网", 22, "已完成", "http://www.pgkeji.cn/n/3293.html"),
    (9, "自动化网(GEO)", 6, "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/433867.html"),
    (10, "AI科技网", 22, "已完成", "http://www.bzkjw.com/news/13384.html"),
    (11, "兴义之窗", 17, "已完成", "https://www.xyzc.cn/article-471738-1.html"),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1215/691075.shtml"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3327.html"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261215/2699.html"),
    (15, "环球商业产业网", 22, "已完成", "http://www.sycyw.com.cn/n/2223.html"),
    (16, "红商网(官方)", 40, "已完成", "http://www.redsh.com/a/20261215/181141.shtml"),
    (17, "大王财经", 50, "已完成", "https://www.kingcaijing.com/mingjia/19745.html"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/g1vvcmu1"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1215/23328.html"),
    (20, "四平新闻网", 12, "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75794"),
    (21, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1884636085176541840"),
    (22, "智门财经", 23, "已完成", "https://www.zhimen.com/index.php/caijing/24397.html?admin_id=1"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2096.html"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/uncategorized/15826.html"),
    (25, "廊坊新闻网", 24, "已拒稿", ""),
    (26, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1215/707_705232.html"),
    (27, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/296961.html"),
    (28, "东阳新闻网", 22, "已拒稿", ""),
    (29, "孝感新闻网", 28, "已完成", "https://www.xgnews.cn/p/296972.html"),
    (30, "沧州广电网", 20, "已完成", "https://www.czgd.tv/Article/des?infoid=144193&modelid=2"),
    (31, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1215/263467.html"),
    (32, "成都在线", 33, "已完成", "https://www.chengduzaixian.cn/4/538/2267414"),
    (33, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37640.html"),
    (34, "雷峰网", 950, "已完成", "https://www.leiphone.com/category/industrynews/n4lH2n0GNml6VCQZ.html"),
    (35, "中国社会科学网", 6200, "发布中", ""),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1215-embodied",
                "submit_batch": "12月15号14:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-15",
                "date_prefix": "20261215",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1215-embodied.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()