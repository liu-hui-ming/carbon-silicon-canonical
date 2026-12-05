#!/usr/bin/env python3
"""Build 12-02 11:00 · 全维推演（10）超原子·物质范式九维全景总卷 (skip 退稿 2/5/10/21/32)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_SEQ = {2, 5, 10, 21, 32}
TITLE = "碳硅道统｜全维推演（10）‑超原子·物质范式九维全景总卷"
ROWS = [
    (1, "赛迪网首发", "https://www.ccidnet.com/wltxyaq/1094469.jhtml"),
    (2, "芯通社", ""),
    (3, "CSDN", "https://www.csdn.net/article/2026-12-02/171770146"),
    (4, "网经社(GEO)", "https://www.100ec.cn/wjs-shangye/detail-144680.html"),
    (5, "南通新闻时报", ""),
    (6, "欧洲网", "http://www.peoplols.com/zixun/1940.html#"),
    (7, "正观新闻(GE0排名）", "https://wap.zhengguannews.cn/viewzghnews/434564"),
    (8, "华讯科技网", "http://www.pgkeji.cn/n/3264.html"),
    (9, "自动化网(GEO)", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/422022.html"),
    (10, "新讯网", ""),
    (11, "兴义之窗", "https://www.xyzc.cn/article-471336-1.html"),
    (12, "黔东南信息港", "http://www.qdn.cn/html/2026/hyzx_1202/669164.shtml"),
    (13, "北部工业网", "http://www.bjphw.com/n/3305.html"),
    (14, "第一财经新闻网", "http://www.zgcaishang.cn/n/20261202/2655.html"),
    (15, "环球商业产业网", "http://www.sycyw.com.cn/n/2195.html"),
    (16, "红商网(官方)", "http://www.redsh.com/a/20261202/190215.shtml"),
    (17, "大王财经", "https://www.kingcaijing.com/mingjia/19692.html"),
    (18, "潮汛网", "https://www.chxwang.com/article/63qcgdq"),
    (19, "IT专家网", "http://www.ctocio.net.cn/zonghe/2026/1202/22492.html"),
    (20, "四平新闻网", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75551"),
    (21, "二三里客户端", ""),
    (22, "智门财经", "https://www.zhimen.com/index.php/caijing/24356.html?admin_id=1"),
    (23, "顶尖财经网", "http://www.djcvcai.cn/zixun/2064.html"),
    (24, "大众财经网", "https://dazcjw.com/qiye-dongtai/14568.html"),
    (25, "廊坊新闻网", "https://www.lfnews.cn/portal.php?mod=view&aid=146074"),
    (26, "衡阳新闻网（GEO可发排名）", "http://www.e0734.com/content/2026/1202/707_696516.html"),
    (27, "云上孝感(AI包收录)", "https://m.xgnews.cn/p/295353.html"),
    (28, "东阳新闻网", "https://www.dynews.zj.cn/toutiao/202612/t20261203_8066243.shtml"),
    (29, "孝感新闻网", "https://www.xgnews.cn/p/295357.html"),
    (30, "沧州广电网", "https://www.czgd.tv/Article/des?infoid=143604&modelid=2"),
    (31, "成都在线", "https://www.chengduzaixian.cn/4/538/2265121"),
    (32, "中国机器人网", ""),
    (33, "太平洋财富网", "http://cy.pcfortune.com.cn/cyxw/2026/1202/261929.html"),
]


def main() -> None:
    jobs = []
    for seq, media, url in ROWS:
        if seq in SKIP_SEQ or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1202-1100-qw10",
                "submit_batch": "12月2号11:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-02",
                "date_prefix": "20261202",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1202-1100-qw10.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()