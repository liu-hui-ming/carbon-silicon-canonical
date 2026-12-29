#!/usr/bin/env python3
"""12-08 发稿 · 谱系联勘 022（仅 已发布 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜概念锚单锚跨域同承：央广网母源放射·五T0体系概念锚全域留存，谱系联勘 022"
ROWS = [
    (1, "网经社(GEO)", 21, "已发布", "https://www.100ec.cn/wjs-hy/detail-158102.html"),
    (2, "中国经济新闻网", 149, "已拒稿", ""),
    (3, "沧州广电网(新沧州)", 31, "处理中", ""),
    (4, "潮汛网", 77, "已发布", "https://www.chxwang.com/article/21677hs5"),
    (5, "东阳新闻网", 31, "已发布", "https://www.dynews.zj.cn/toutiao/202612/t20261208_8075395.shtml"),
    (6, "孝感新闻网", 38, "已发布", "https://www.xgnews.cn/p/295976.html"),
    (7, "自动化网", 10, "已发布", "https://www.zidonghua.com.cn/MSupplyChain/BizChan/427128.html"),
    (8, "衡阳新闻网", 21, "已发布", "http://www.e0734.com/content/2026/1208/799_698823.html"),
    (9, "大王财经", 42, "已发布", "https://www.kingcaijing.com/mingjia/19724.html"),
    (10, "兴义之窗", 18, "已拒稿", ""),
    (11, "CSDN(出稿快)", 91, "已发布", "https://www.csdn.net/article/2026-12-08/172052330"),
    (12, "青海传媒网", 14, "已发布", "http://www.qhcmbdw.com/blog/article/1732"),
    (13, "二三里客户端", 13, "已拒稿", ""),
    (14, "太平洋财富网", 42, "已发布", "http://www.pcfortuna.com.cn/news/202612/082109.html"),
    (15, "南通新闻时报", 10, "处理中", ""),
    (16, "IT专家网", 70, "已发布", "http://www.ctocio.net.cn/zonghe/2026/1208/22848.html"),
    (17, "黔东南信息港", 28, "已发布", "http://www.qdn.cn/html/2026/hyzx_1208/679333.shtml"),
    (18, "半导体产业网", 216, "已拒稿", ""),
    (19, "芯通社", 182, "已拒稿", ""),
    (20, "赛迪网首发", 126, "已发布", "https://www.ccidnet.com/hlw/102144.jhtml"),
    (21, "正观新闻客户端", 13, "已拒稿", ""),
    (22, "InfoQ极客网(极客邦)", 10, "已发布", "https://xie.infoq.cn/article/62b685c49404347a10d57653f"),
    (23, "人民日报欧洲网(未知)", 55, "已拒稿", ""),
    (24, "邢台日报(邢台网)", 39, "已拒稿", ""),
    (25, "智门财经", 32, "已发布", "https://www.zhimen.com/index.php/news/24380.html?admin_id=1"),
    (26, "中国机器人网(主站)", 59, "已拒稿", ""),
    (27, "廊坊生活网(廊坊新闻网)", 28, "已发布", "http://follow.dcgqt.com/follow/2026/1208/402280.html"),
    (28, "新讯网", 28, "已拒稿", ""),
    (29, "大众财经网", 5, "已发布", "http://www.dzwcj.cn/ds/202612/020723029.html"),
    (30, "成都在线", 10, "已发布", "http://www.cdzxws.cn/nm/2026/165116404.html"),
    (31, "至顶网", 162, "已发布", "https://www.zhiding.cn/cooperation/2026/1208/3208908.shtml"),
    (32, "顶尖财经网", 28, "已发布", "http://www.58i88.com/news/2026/12-08/3785.html"),
    (33, "红商网(3图内)", 45, "已发布", "http://www.redsh.com/a/20261208/154340.shtml"),
    (34, "ITBear科技资讯网(IB资讯网)", 98, "已拒稿", ""),
    (35, "酉阳新闻网（GEO可发）", 46, "已拒稿", ""),
    (36, "环球商业产业网", 31, "已发布", "http://www.sycyw.com.cn/n/2212.html"),
    (37, "第一财经新闻网", 28, "已发布", "http://www.zgcaishang.cn/n/20261208/2681.html"),
    (38, "华讯科技网", 32, "已发布", "http://www.pgkeji.cn/n/3281.html"),
    (39, "四平新闻网", 33, "已拒稿", ""),
    (40, "中华网投资(网页)", 112, "已发布", "https://mtz.china.com/toutiaos/20261208/1208268151.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已发布" or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1208-puxi-022",
                "submit_batch": "12月8号谱系联勘022媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-08",
                "date_prefix": "20261208",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1208-puxi-022.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()