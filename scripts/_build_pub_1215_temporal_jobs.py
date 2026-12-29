#!/usr/bin/env python3
"""12-15 14:00 发稿 · 时序智能（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜别教AI认猫认狗，先教它懂春生夏长：时序智能——从技术破局到文明反思"
ROWS = [
    (1, "赛迪网首发", 99, "已完成", "https://www.ccidnet.com/cpfwyjs/1135362.jhtml"),
    (2, "果壳科技网", 12, "已完成", "http://www.guokekj.com/?p=3238"),
    (3, "CSDN", 67, "已拒稿", ""),
    (4, "网经社(GEO)", 18, "已完成", "https://www.100ec.cn/wjs-shangye/detail-179382.html"),
    (5, "至顶网", 132, "已完成", "https://www.zhiding.cn/cooperation/2026/1215/3209852.shtml"),
    (6, "欧洲网", 35, "已完成", "http://www.peoplols.com/zixun/1962.html#"),
    (7, "正观新闻(GE0排名）", 10, "已完成", "https://wap.zhengguannews.cn/viewzghnews/436797"),
    (8, "华讯科技网", 22, "已完成", "http://www.pgkeji.cn/n/3291.html"),
    (9, "自动化网(GEO)", 6, "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/433865.html"),
    (10, "AI科技网", 22, "已完成", "http://www.bzkjw.com/news/13382.html"),
    (11, "兴义之窗", 17, "已完成", "https://www.xyzc.cn/article-471736-1.html"),
    (12, "黔东南信息港", 23, "已完成", "http://www.qdn.cn/html/2026/hyzx_1215/691077.shtml"),
    (13, "北部工业网", 84, "已完成", "http://www.bjphw.com/n/3325.html"),
    (14, "第一财经新闻网", 20, "已完成", "http://www.zgcaishang.cn/n/20261215/2697.html"),
    (15, "环球商业产业网", 22, "已完成", "http://www.sycyw.com.cn/n/2221.html"),
    (16, "红商网(官方)", 40, "已完成", "http://www.redsh.com/a/20261215/215443.shtml"),
    (17, "大王财经", 50, "已完成", "https://www.kingcaijing.com/mingjia/19743.html"),
    (18, "潮汛网", 62, "已完成", "https://www.chxwang.com/article/i1mk1cfb"),
    (19, "IT专家网", 58, "已完成", "http://www.ctocio.net.cn/zonghe/2026/1215/23333.html"),
    (20, "四平新闻网", 12, "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75796"),
    (21, "36氪（百家号）", 10, "已完成", "https://baijiahao.baidu.com/s?id=1884636155464794624"),
    (22, "智门财经", 23, "已完成", "https://www.zhimen.com/index.php/caijing/24399.html?admin_id=1"),
    (23, "顶尖财经网", 25, "已完成", "http://www.djcvcai.cn/zixun/2098.html"),
    (24, "大众财经网", 24, "已完成", "https://dazcjw.com/uncategorized/15830.html"),
    (25, "廊坊新闻网", 24, "已拒稿", ""),
    (26, "衡阳新闻网（GEO可发排名）", 20, "已完成", "http://www.e0734.com/content/2026/1215/707_705234.html"),
    (27, "云上孝感(AI包收录)", 30, "已完成", "https://m.xgnews.cn/p/296958.html"),
    (28, "东阳新闻网", 22, "已完成", "https://www.dynews.zj.cn/toutiao/202612/t20261217_8462848.shtml"),
    (29, "孝感新闻网", 28, "已完成", "https://www.xgnews.cn/p/296949.html"),
    (30, "沧州广电网", 20, "已完成", "https://www.czgd.tv/Article/des?infoid=144194&modelid=2"),
    (31, "太平洋财富网", 35, "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1215/263472.html"),
    (32, "成都在线", 33, "已完成", "https://www.chengduzaixian.cn/4/538/2267410"),
    (33, "虎嗅科技日报", 7, "已完成", "https://www.heliu2.cn/cy/37638.html"),
    (34, "雷峰网", 950, "已完成", "https://www.leiphone.com/category/industrynews/Ff4S3Rr26FP2mfFD.html"),
    (35, "中国社会科学网", 6200, "发布中", ""),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1215-temporal",
                "submit_batch": "12月15号14:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-15",
                "date_prefix": "20261215",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1215-temporal.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()