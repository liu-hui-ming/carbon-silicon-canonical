#!/usr/bin/env python3
"""12-03 15:30 发稿 · Getty/Stability 案复盘（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜Getty诉Stability AI案复盘：​当“术”的狂奔撞上“道”的滞后"
ROWS = [
    (1, "法治网（首发）", 560, "已退稿", ""),
    (2, "中国社会科学网", 6200, "发布中", ""),
    (3, "人民论坛网", 2900, "已退稿", ""),
    (4, "中国教育新闻网首发", 920, "已退稿", ""),
    (5, "中国工业新闻网(中国工业报)", 70, "已退稿", ""),
    (6, "中国能源新闻网", "无", "已退稿", ""),
    (7, "中国质量新闻网", 295, "已退稿", ""),
    (8, "中国消费网首发（中国消费者报官网）", 770, "已退稿", ""),
    (9, "中国改革网", 110, "已退稿", ""),
    (10, "中宏网首发", 220, "已退稿", ""),
    (11, "中国发展网", 130, "已退稿", ""),
    (12, "中国经济新闻网", 120, "已退稿", ""),
    (13, "中国商报网", 110, "已退稿", ""),
    (14, "企业观察网（企业观察报）", 55, "已退稿", ""),
    (15, "机器之心", 1000, "已退稿", ""),
    (16, "量子位首发", 6380, "已退稿", ""),
    ("16-R", "36氪官方首发", 9800, "已完成", "https://36kr.com/p/4103208253588995?channel=wechat"),
    (17, "雷峰网", 950, "已完成", "https://www.leiphone.com/category/industrynews/46v8mlUJh2xUU6JG.html"),
    (18, "芯智讯", 605, "已退稿", ""),
    (19, "新智元", "无", "已退稿", ""),
    (20, "InfoQ极客邦", 10, "已退稿", ""),
    (21, "CSDN", 77, "已退稿", ""),
    (22, "果壳科技网", 12, "已完成", "http://www.guokekj.com/?p=3206"),
    (23, "甲子光年", "无", "已退稿", ""),
    (24, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1203/3208352.shtml"),
    (25, "AI科技网", 22, "已完成", "http://www.bzkjw.com/news/13369.html"),
    (26, "机器之能", "无", "已退稿", ""),
    (27, "HyperAI", "无", "已退稿", ""),
    (28, "新京报", 220, "已退稿", ""),
    (29, "澎湃新闻", 165, "已退稿", ""),
    (30, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1883547738131372251"),
    (31, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37551.html"),
    (32, "钛媒体快报（官方）", 220, "已退稿", ""),
    (33, "中国经济观察网", 40, "已退稿", ""),
    (34, "亿欧网", 150, "已退稿", ""),
    (35, "创业邦", 330, "已退稿", ""),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        job_seq = 16 if seq == "16-R" else int(seq)
        jobs.append(
            {
                "campaign": "pub-1203-getty-1530",
                "submit_batch": "12月3号15:30发布媒体执行清单",
                "title": TITLE,
                "seq": job_seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-03",
                "date_prefix": "20261203",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1203-getty-1530.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()