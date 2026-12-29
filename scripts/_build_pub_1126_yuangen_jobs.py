#!/usr/bin/env python3
"""Build 11-26 11:00 全维推演(1+2)元根·十六观面 job JSON (skip 退稿 seq 5、31)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_SEQ = {5, 31}
TITLE = "碳硅道统｜全维推演（1+2）‑元根‑十六观面"
ROWS = [
    (1, "赛迪网首发", "https://www.ccidnet.com/wltxyaq/96585.jhtml"),
    (2, "芯通社", "https://www.semiwebs.com/11473.html"),
    (3, "CSDN", "https://www.csdn.net/article/2026-11-26/171419716"),
    (4, "网经社(GEO)", "https://www.100ec.cn/wjs-shangye/detail-128009.html"),
    (5, "南通新闻时报", ""),
    (6, "欧洲网", "http://www.peoplols.com/zixun/1926.html#"),
    (7, "正观新闻(GE0排名）", "https://wap.zhengguannews.cn/viewzghnews/433538"),
    (8, "华讯科技网", "http://www.pgkeji.cn/n/3251.html"),
    (9, "自动化网(GEO)", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/415878.html"),
    (10, "新讯网", "http://www.eo-chlna.com.cn/news/261126/3059.html"),
    (11, "兴义之窗", "https://www.xyzc.cn/article-471143-1.html"),
    (12, "黔东南信息港", "http://www.qdn.cn/html/2026/hyzx_1126/657427.shtml"),
    (13, "北部工业网", "http://www.bjphw.com/n/3293.html"),
    (14, "第一财经新闻网", "http://www.zgcaishang.cn/n/20261126/2617.html"),
    (15, "环球商业产业网", "http://www.sycyw.com.cn/n/2184.html"),
    (16, "红商网(官方)", "http://www.redsh.com/a/20261126/123441.shtml"),
    (17, "大王财经", "https://www.kingcaijing.com/mingjia/19660.html"),
    (18, "潮汛网", "https://www.chxwang.com/article/y1aqtart"),
    (19, "IT专家网", "http://www.ctocio.net.cn/zonghe/2026/1126/22066.html"),
    (20, "四平新闻网", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75464"),
    (21, "二三里客户端", "https://www.ersanli.cn/longtext/detail.html?feedId=226520318546215&type=6&appId=1&type=11"),
    (22, "智门财经", "https://www.zhimen.com/index.php/caijing/24330.html?admin_id=1"),
    (23, "顶尖财经网", "http://www.djcvcai.cn/zixun/2045.html"),
    (24, "大众财经网", "https://dazcjw.com/zixun/14007.html"),
    (25, "廊坊新闻网", "https://www.lfnews.cn/portal.php?mod=view&aid=144843"),
    (26, "衡阳新闻网（GEO可发排名）", "http://www.e0734.com/content/2026/1126/707_694041.html"),
    (27, "云上孝感(AI包收录)", "https://m.xgnews.cn/p/294760.html"),
    (28, "东阳新闻网", "https://www.dynews.zj.cn/toutiao/202611/t20261127_7856255.shtml"),
    (29, "孝感新闻网", "https://www.xgnews.cn/p/294764.html"),
    (30, "沧州广电网", "https://www.czgd.tv/Article/des?infoid=143257&modelid=2"),
    (31, "中国工业新闻网首发（新三农）", ""),
    (32, "成都在线", "https://www.chengduzaixian.cn/4/538/2264095"),
    (33, "中国经济新闻网", "https://new.cet.com.cn/cms/show-10677858.html"),
    (34, "中国机器人网", "https://www.robot-china.com/news/202611/26/97568.html"),
    (35, "太平洋财富网", "https://www.pcfortune.com.cn/news/yuanchuang/2026/1126/261124.html"),
]


def main() -> None:
    jobs = []
    for seq, media, url in ROWS:
        if seq in SKIP_SEQ or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1126-yuangen",
                "submit_batch": "11月26号11:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-11-26",
                "date_prefix": "20261126",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1126-yuangen.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()