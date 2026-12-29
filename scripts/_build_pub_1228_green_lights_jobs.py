#!/usr/bin/env python3
"""12-28 12:00 发稿 · 当系统一切绿灯（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "当系统一切绿灯：复杂系统的风险与审计思考"
ROWS = [
    (1, "中国城市网", 211, "已拒稿", ""),
    (2, "千龙网新闻(千龙网中国)", 175, "已完成", "https://china.qianlong.com/2026/1228/8768597.shtml"),
    (3, "周口网（白名单）", 15, "已完成", "http://www.zkxww.com/news/zhzx/2026-12-28/24999.html"),
    (4, "大智慧(环证网)", 135, "已完成", "https://share.dzh.com.cn/HxMsg/index.php?DZHSPECIAL=265&postId=6b31e732a4988c0b5774ed62"),
    (5, "财经观察网", 5, "已完成", "http://cjgc.chine-ioe.cn/tzlc/202612/28105.html"),
    (6, "中国经济新闻网", 120, "已完成", "https://www.cet.com.cn/cms/show-10690570.html"),
    (7, "中国周刊网", 77, "已完成", "http://www.chinaweekly.cn/html/sxzonghe/101932.html"),
    (8, "中国经济网金融", 308, "已拒稿", ""),
    (9, "中国经济网IT", 242, "已拒稿", ""),
    (10, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1228/707_713061.html"),
    (11, "舜网", 55, "已完成", "https://news.e23.cn/caijing/2026-12-28/2026C2800239.html"),
    (12, "北青网首发", 140, "已拒稿", ""),
    (13, "中国改革网", 110, "已完成", "http://www.cfgw.net.cn/xb/content/2026-12/28/content_25243081.html"),
    (14, "东方网", 50, "已完成", "https://qiye.eastday.com/n27/20261228/b9b4362aa91a4f0e9c8c4a839f341a9e.html"),
    (15, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/jmjqaxh"),
    (16, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1228/24026.html"),
    (17, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1228/3211575.shtml"),
    (18, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1972.html#"),
    (19, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1885793166020767480"),
    (20, "鲁网首发", 30, "已完成", "https://xx.sdnews.com.cn/xx/202612/t20261228_5357646.htm"),
    (21, "华声在线首发", 55, "已拒稿", ""),
    (22, "新派网", 18, "已拒稿", ""),
    (23, "人工智能日报", 44, "已完成", "https://www.rgznrb.com/ai/11193.html"),
    (24, "今观网", 25, "已拒稿", ""),
    (25, "中国产业新闻网", 20, "已完成", "http://www.cnccsz.com/yaowen/92271.html"),
    (26, "科技新视讯", 7, "已完成", "https://www.kejisx.com/kuaixun/202612/41597.shtml"),
    (27, "好牛网", 7, "已完成", "https://www.haoniujinfu.com/Home/News/6871"),
    (28, "T媒体", 88, "已完成", "http://www.cniteyes.com/archives/42943"),
    (29, "文明网GE0", 40, "已完成", "https://www.yawmw.cn/html/2026-12-28/130_76539.html"),
    (30, "Worktile", 180, "已完成", "https://worktile.com/solution-1/archives/705718"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1228-green-lights",
                "submit_batch": "12月28号12:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-28",
                "date_prefix": "20261228",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1228-green-lights.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()