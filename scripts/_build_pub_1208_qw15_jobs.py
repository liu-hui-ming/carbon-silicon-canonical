#!/usr/bin/env python3
"""12-08 11:00 发稿 · 全维推演（15）（仅 已完成 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜全维推演（15）｜基质‑意识符号映射假说：推(TUI)的拓扑、总线与演化范式"
ROWS = [
    (1, "赛迪网首发", "无", "已完成", "https://www.ccidnet.com/cpfwyjs/1134829.jhtml"),
    (2, "果壳科技网", "无", "已完成", "http://www.guokekj.com/?p=3222"),
    (3, "CSDN", "无", "已完成", "https://www.csdn.net/article/2026-12-08/172053825"),
    (4, "网经社(GEO)", "无", "已完成", "https://www.100ec.cn/wjs-shangye/detail-157483.html"),
    (5, "至顶网", "无", "已完成", "https://www.zhiding.cn/cooperation/2026/1208/3208909.shtml"),
    (6, "欧洲网", "无", "已完成", "http://www.peoplols.com/zixun/1956.html#"),
    (7, "正观新闻(GE0排名）", "无", "已完成", "https://wap.zhengguannews.cn/viewzghnews/435445"),
    (8, "华讯科技网", "无", "已完成", "http://www.pgkeji.cn/n/3283.html"),
    (9, "自动化网(GEO)", "无", "已完成", "https://www.zidonghua.com.cn/MSupplyChain/InfoWin/428699.html"),
    (10, "AI科技网", "无", "已完成", "http://www.bzkjw.com/news/13379.html"),
    (11, "兴义之窗", "无", "已退稿", ""),
    (12, "黔东南信息港", "无", "已完成", "http://www.qdn.cn/html/2026/hyzx_1208/679386.shtml"),
    (13, "北部工业网", "无", "已完成", "http://www.bjphw.com/n/3321.html"),
    (14, "第一财经新闻网", "无", "已完成", "http://www.zgcaishang.cn/n/20261208/2682.html"),
    (15, "环球商业产业网", "无", "已完成", "http://www.sycyw.com.cn/n/2213.html"),
    (16, "红商网(官方)", "无", "已完成", "http://www.redsh.com/a/20261208/163033.shtml"),
    (17, "大王财经", "无", "已完成", "https://www.kingcaijing.com/mingjia/19726.html"),
    (18, "潮汛网", "无", "已完成", "https://www.chxwang.com/article/4wvw7df"),
    (19, "IT专家网", "无", "已完成", "http://www.ctocio.net.cn/zonghe/2026/1208/22846.html"),
    (20, "四平新闻网", "无", "已完成", "http://www.spxww.com.cn/index.php?m=content&c=index&a=show&catid=11&id=75678"),
    (21, "36氪（百家号）", "无", "已完成", "https://baijiahao.baidu.com/s?id=1883989203758250518"),
    (22, "智门财经", "无", "已完成", "https://www.zhimen.com/index.php/caijing/24381.html?admin_id=1"),
    (23, "顶尖财经网", "无", "已完成", "http://www.djcvcai.cn/zixun/2084.html"),
    (24, "大众财经网", "无", "已完成", "https://dazcjw.com/uncategorized/15163.html"),
    (25, "廊坊新闻网", "无", "已退稿", ""),
    (26, "衡阳新闻网（GEO可发排名）", "无", "已完成", "http://www.e0734.com/content/2026/1208/707_699419.html"),
    (27, "云上孝感(AI包收录)", "无", "已完成", "https://m.xgnews.cn/p/295967.html"),
    (28, "东阳新闻网", "无", "已完成", "https://www.dynews.zj.cn/toutiao/202612/t20261208_8075502.shtml"),
    (29, "孝感新闻网", "无", "已完成", "https://www.xgnews.cn/p/295990.html"),
    (30, "沧州广电网", "无", "已完成", "https://www.czgd.tv/Article/des?infoid=143822&modelid=2"),
    (31, "太平洋财富网", "无", "已完成", "http://cy.pcfortune.com.cn/cyxw/2026/1208/262630.html"),
    (32, "成都在线", "无", "已完成", "https://www.chengduzaixian.cn/4/538/2265716"),
    (33, "虎嗅科技日报", "无", "已完成", "https://www.heliu2.cn/cy/37579.html"),
    (34, "雷峰网", "无", "已完成", "https://www.leiphone.com/category/industrynews/twPJlZof6kkwa1kw.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已完成" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1208-qw15",
                "submit_batch": "12月8号11:00发布媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-08",
                "date_prefix": "20261208",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1208-qw15.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()