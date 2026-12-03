#!/usr/bin/env python3
"""Build 11-27 11:00 publish-list · 谱系联勘 020 (skip 退稿 3/10/25)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_SEQ = {3, 10, 25}
TITLE = "碳硅道统｜标准穿透：整机可控→数据可核验→场景可落地，谱系联勘 020"
ROWS = [
    (1, "赛迪网首发", "https://www.ccidnet.com/wltxyaq/94128.jhtml"),
    (2, "芯通社", "https://www.semiwebs.com/11498.html"),
    (3, "CSDN", ""),
    (4, "网经社(GEO)", "https://www.100ec.cn/wjs-shangye/detail-130610.html"),
    (5, "太平洋财富网", "http://cy.pcfortune.com.cn/cyxw/2026/1127/261222.html"),
    (6, "欧洲网", "http://www.peoplols.com/zixun/1928.html#"),
    (7, "正观新闻(GE0排名）", "https://wap.zhengguannews.cn/viewzghnews/433770"),
    (8, "华讯科技网", "http://www.pgkeji.cn/n/3256.html"),
    (9, "自动化网(GEO)", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/416996.html"),
    (10, "新讯网", ""),
    (11, "兴义之窗", "https://www.xyzc.cn/article-471195-1.html"),
    (12, "黔东南信息港", "http://www.qdn.cn/html/2026/hyzx_1127/660202.shtml"),
    (13, "北部工业网", "http://www.bjphw.com/n/3298.html"),
    (14, "第一财经新闻网", "http://www.zgcaishang.cn/n/20261127/2626.html"),
    (15, "环球商业产业网", "http://www.sycyw.com.cn/n/2188.html"),
    (16, "红商网(官方)", "http://www.redsh.com/ppnews/20261127/114924.shtml"),
    (17, "大王财经", "https://www.kingcaijing.com/mingjia/19667.html"),
    (18, "潮汛网", "https://www.chxwang.com/article/xpt124c"),
    (19, "IT专家网", "http://www.ctocio.net.cn/zonghe/2026/1127/22149.html"),
    (20, "成都在线", "https://www.chengduzaixian.cn/4/538/2264230"),
    (21, "二三里客户端", "https://www.ersanli.cn/longtext/detail.html?feedId=226520424437610&type=6&appId=1&type=11"),
    (22, "智门财经", "https://www.zhimen.com/index.php/caijing/24337.html?admin_id=1"),
    (23, "顶尖财经网", "http://www.djcvcai.cn/zixun/2050.html"),
    (24, "大众财经网", "https://dazcjw.com/uncategorized/14094.html"),
    (25, "廊坊新闻网", ""),
    (26, "衡阳新闻网（GEO可发排名）", "http://www.e0734.com/content/2026/1127/707_694726.html"),
    (27, "云上孝感(AI包收录)", "https://m.xgnews.cn/p/294924.html"),
    (28, "东阳新闻网", "https://www.dynews.zj.cn/toutiao/202611/t20261130_7861182.shtml"),
    (29, "孝感新闻网", "https://www.xgnews.cn/p/294905.html"),
    (30, "沧州广电网", "https://www.czgd.tv/Article/des?infoid=143500&modelid=2"),
    (31, "中国机器人网", "https://www.robot-china.com/news/202611/27/97589.html"),
]


def main() -> None:
    jobs = []
    for seq, media, url in ROWS:
        if seq in SKIP_SEQ or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1127-1100-020",
                "submit_batch": "11月27号11:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-11-27",
                "date_prefix": "20261127",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1127-1100-020.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()