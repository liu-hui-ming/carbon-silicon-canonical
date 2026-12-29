#!/usr/bin/env python3
"""谱系联勘 025 · 文章2 马鞍山机器人挑战赛（二）（仅 已发布 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜2026人形机器人与具身智能实景实训挑战赛在马鞍山落幕（二）"
ROWS = [
    (1, "网经社(GEO)", 14, "已发布", "https://www.100ec.cn/wjs-hy/detail-193691.html"),
    (2, "潮汛网", 77, "已发布", "https://www.chxwang.com/article/41j8w8q"),
    (3, "东阳新闻网", 31, "已发布", "https://www.dynews.zj.cn/toutiao/202612/t20261222_8474801.shtml"),
    (4, "孝感新闻网", 38, "已发布", "https://www.xgnews.cn/p/297580.html"),
    (5, "自动化网", 10, "已发布", "https://www.zidonghua.com.cn/MSupplyChain/BizChan/438015.html"),
    (6, "衡阳新闻网", 21, "已发布", "http://www.e0734.com/content/2026/1221/799_708276.html"),
    (7, "大王财经", 42, "已发布", "https://www.kingcaijing.com/mingjia/19760.html"),
    (8, "青海传媒网", 14, "已发布", "http://www.qhcmbdw.com/blog/article/1743"),
    (9, "太平洋财富网", 42, "已发布", "http://www.pcfortuna.com.cn/news/202612/212150.html"),
    (10, "IT专家网", 70, "已发布", "http://www.ctocio.net.cn/zonghe/2026/1221/23641.html"),
    (11, "黔东南信息港", 28, "已发布", "http://www.qdn.cn/html/2026/hyzx_1221/702271.shtml"),
    (12, "CSDN(出稿快)", 91, "已发布", "https://www.csdn.net/article/2026-12-21/172828941"),
    (13, "赛迪网首发", 126, "已发布", "https://www.ccidnet.com/hlw/102350.jhtml"),
    (14, "成都在线", 49, "已发布", "https://www.chengduzaixian.cn/4/538/2269008"),
    (15, "InfoQ极客网(极客邦)", 10, "已发布", "https://xie.infoq.cn/article/190e3b6dd35c7868dd6c0baa4"),
    (16, "智门财经", 32, "已发布", "https://www.zhimen.com/index.php/news/24407.html?admin_id=1"),
    (17, "廊坊生活网(廊坊新闻网)", 28, "已发布", "http://www.dcgqt.com/news/guanzhu/122026_404012.html"),
    (18, "中华网投资(网页)", 112, "已发布", "https://mtz.china.com/toutiaos/20261221/1221268430.html"),
    (19, "大众财经网", 77, "已发布", "https://dzcjw.com/caijing/yanjiu/2026/1221/221472.html"),
    (20, "至顶网", 162, "已发布", "https://www.zhiding.cn/cooperation/2026/1221/3210585.shtml"),
    (21, "顶尖财经网", 28, "已发布", "http://www.58i88.com/news/2026/12-21/3793.html"),
    (22, "红商网(3图内)", 45, "已发布", "http://www.redsh.com/ppnews/20261221/114054.shtml"),
    (23, "环球商业产业网", 31, "已发布", "http://www.sycyw.com.cn/n/2231.html"),
    (24, "第一财经新闻网", 28, "已发布", "http://www.zgcaishang.cn/n/20261221/2716.html"),
    (25, "华讯科技网", 32, "已发布", "http://www.pgkeji.cn/n/3301.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已发布" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1221-robot-maanshan2",
                "submit_batch": "谱系联勘025 · 文章2 · 马鞍山机器人挑战赛（二）",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-21",
                "date_prefix": "20261221",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1221-robot-maanshan2.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()