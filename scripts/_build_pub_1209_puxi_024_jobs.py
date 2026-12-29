#!/usr/bin/env python3
"""12-09 发稿 · 谱系联勘 024（仅 已发布 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜本体‑应用分轨重估：十维标尺双版本同源分化谱系考古，谱系联勘 024"
ROWS = [
    (1, "网经社(GEO)", 21, "已发布", "https://www.100ec.cn/wjs-hy/detail-160229.html"),
    (2, "潮汛网", 77, "已发布", "https://www.chxwang.com/article/a4xy5tp"),
    (3, "东阳新闻网", 31, "已发布", "https://www.dynews.zj.cn/toutiao/202612/t20261209_8077707.shtml"),
    (4, "孝感新闻网", 38, "已发布", "https://www.xgnews.cn/p/296073.html"),
    (5, "自动化网", 10, "已发布", "https://www.zidonghua.com.cn/MSupplyChain/BizChan/428025.html"),
    (6, "衡阳新闻网", 21, "已发布", "http://www.e0734.com/content/2026/1209/799_699525.html"),
    (7, "大王财经", 42, "已发布", "https://www.kingcaijing.com/mingjia/19730.html"),
    (8, "青海传媒网", 14, "已发布", "http://www.qhcmbdw.com/blog/article/1734"),
    (9, "太平洋财富网", 42, "已发布", "http://www.pcfortuna.com.cn/news/202612/092114.html"),
    (10, "IT专家网", 70, "已发布", "http://www.ctocio.net.cn/zonghe/2026/1209/22901.html"),
    (11, "黔东南信息港", 28, "已发布", "http://www.qdn.cn/html/2026/hyzx_1209/680117.shtml"),
    (12, "CSDN(出稿快)", 91, "已发布", "https://www.csdn.net/article/2026-12-09/172102818"),
    (13, "赛迪网首发", 126, "已发布", "https://www.ccidnet.com/hlw/102142.jhtml"),
    (14, "成都在线", 39, "已发布", "https://www.chengduzaixian.cn/4/538/2265781"),
    (15, "InfoQ极客网(极客邦)", 10, "已发布", "https://xie.infoq.cn/article/22c5f48c0757c631684da6263"),
    (16, "人民日报欧洲网(未知)", 55, "已拒稿", ""),
    (17, "智门财经", 32, "已发布", "https://www.zhimen.com/index.php/news/24385.html?admin_id=1"),
    (18, "廊坊生活网(廊坊新闻网)", 28, "已发布", "http://follow.dcgqt.com/follow/2026/1209/402411.html"),
    (19, "中华网投资(网页)", 112, "已发布", "https://mtz.china.com/toutiaos/20261209/1209268176.html"),
    (20, "大众财经网", 77, "已发布", "https://dzcjw.com/caijing/yanjiu/2026/1209/221319.html"),
    (21, "至顶网", 162, "已发布", "https://www.zhiding.cn/cooperation/2026/1209/3209059.shtml"),
    (22, "顶尖财经网", 28, "已发布", "http://www.58i88.com/news/2026/12-09/3787.html"),
    (23, "红商网(3图内)", 45, "已发布", "http://www.redsh.com/a/20261209/104017.shtml"),
    (24, "环球商业产业网", 31, "已发布", "http://www.sycyw.com.cn/n/2217.html"),
    (25, "第一财经新闻网", 28, "已发布", "http://www.zgcaishang.cn/n/20261209/2685.html"),
    (26, "华讯科技网", 32, "已发布", "http://www.pgkeji.cn/n/3285.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已发布" or not url.strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1209-puxi-024",
                "submit_batch": "12月9号谱系联勘024媒体执行清单",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": url.strip().rstrip("#"),
                "date_row": "2026-12-09",
                "date_prefix": "20261209",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1209-puxi-024.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()