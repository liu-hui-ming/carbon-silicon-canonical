#!/usr/bin/env python3
"""12-17 14:00 发稿 · AI事故案例库1（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统 AI事故案例库1｜证据标尺的实勘之地"
ROWS = [
    (1, "赛迪网首发", 99, "已完成", "https://www.ccidnet.com/cpfwyjs/1135501.jhtml"),
    (2, "果壳科技网", 12, "已拒稿", ""),
    (3, "CSDN科技（包收录）", 17, "已完成", "https://blog.csdn.net/2601_95667107/article/details/172633462?spm=1011.2415.3001.5331"),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-184908.html"),
    (5, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1217/3210202.shtml"),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1967.html#"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/437185"),
    (8, "华讯科技网", 22, "已完成", "http://www.pgkeji.cn/n/3297.html"),
    (9, "自动化网(GEO)", 6, "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/436088.html"),
    (10, "AI科技网", 22, "已完成", "https://cms.chaojimeijie.com/vip/order/media"),
    (11, "兴义之窗", 17, "已完成", "https://www.xyzc.cn/article-471802-1.html"),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1217/693394.shtml"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3332.html"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261217/2707.html"),
    (15, "环球商业产业网", 22, "已完成", "http://www.sycyw.com.cn/n/2227.html"),
    (16, "红商网(官方)", 40, "已完成", "http://www.redsh.com/a/20261217/155531.shtml"),
    (17, "大王财经", 88, "已完成", "https://www.kingcaijing.com/mingjia/19754.html"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/iwyljq9"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1217/23446.html"),
    (20, "四平新闻网", 12, "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75832"),
    (21, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1884807616822452440"),
    (22, "智门财经", 23, "已完成", "https://www.zhimen.com/index.php/caijing/24404.html?admin_id=1"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2106.html"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/uncategorized/16023.html"),
    (25, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1217/707_706615.html"),
    (26, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/297212.html"),
    (27, "东阳新闻网", 22, "已拒稿", ""),
    (28, "孝感新闻网", 28, "已拒稿", ""),
    (29, "沧州广电网", 20, "已拒稿", ""),
    (30, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1217/263655.html"),
    (31, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37656.html"),
    (32, "雷峰网", 950, "已完成", "https://www.leiphone.com/category/industrynews/QS2mhAvT8ha2qZmU.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1217-ai-case01",
                "submit_batch": "12月17号14:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-17",
                "date_prefix": "20261217",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1217-ai-case01.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()