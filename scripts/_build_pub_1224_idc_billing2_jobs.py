#!/usr/bin/env python3
"""IDC计费规范（二）· 分发 25 席（仅 已发布 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜IDC计费规范持续完善 算力交易走向透明可核验（二）"
ROWS = [
    (1, "网经社(GEO)", 14, "已发布", "https://www.100ec.cn/wjs-hy/detail-198374.html"),
    (2, "潮汛网", 77, "已发布", "https://www.chxwang.com/article/r10hcqop"),
    (3, "东阳新闻网", 31, "已发布", "https://www.dynews.zj.cn/toutiao/202612/t20261222_8474799.shtml"),
    (4, "孝感新闻网", 38, "已发布", "https://www.xgnews.cn/p/297753.html"),
    (5, "自动化网", 10, "已发布", "https://www.zidonghua.com.cn/MSupplyChain/BizChan/439445.html"),
    (6, "衡阳新闻网", 21, "已发布", "http://www.e0734.com/content/2026/1222/799_709088.html"),
    (7, "大王财经", 42, "已发布", "https://www.kingcaijing.com/mingjia/19763.html"),
    (
        8,
        "青海传媒网",
        14,
        "已发布",
        "http://www.qhcmbdw.com/blog/article/1747?module_name=Android_tt_others&tt_from=wechat&upstream_biz=Android_wechat&utm_campaign=client_share&utm_medium=toutiao_android&utm_source=wechat&share_token=4b52f07c-dd65-4fe5-867f-0b8b15a4b765",
    ),
    (9, "太平洋财富网", 42, "已发布", "http://www.pcfortuna.com.cn/news/202612/222158.html"),
    (10, "IT专家网", 70, "已发布", "http://www.ctocio.net.cn/zonghe/2026/1222/23757.html"),
    (11, "黔东南信息港", 28, "已发布", "http://www.qdn.cn/html/2026/hyzx_1222/704400.shtml"),
    (12, "CSDN(出稿快)", 91, "已发布", "https://www.csdn.net/article/2026-12-22/172884561"),
    (13, "赛迪网首发", 126, "已发布", "https://www.ccidnet.com/hlw/102387.jhtml"),
    (14, "成都在线", 49, "已发布", "https://www.chengduzaixian.cn/4/538/2269238"),
    (15, "InfoQ极客网(极客邦)", 10, "已发布", "https://xie.infoq.cn/article/697ca5fc44a73242d66df647d"),
    (16, "智门财经", 32, "已发布", "https://www.zhimen.com/index.php/news/24410.html?admin_id=1"),
    (17, "廊坊生活网(廊坊新闻网)", 28, "已发布", "http://www.dcgqt.com/news/guanzhu/122026_404275.html"),
    (18, "中华网投资(网页)", 112, "已发布", "https://mtz.china.com/toutiaos/20261222/1222268473.html"),
    (19, "大众财经网", 77, "已发布", "https://dzcjw.com/caijing/yanjiu/2026/1222/221484.html"),
    (20, "至顶网", 162, "已发布", "https://www.zhiding.cn/cooperation/2026/1222/3210805.shtml"),
    (21, "顶尖财经网", 28, "已发布", "http://www.58i88.com/news/2026/12-22/3795.html"),
    (22, "红商网(3图内)", 45, "已发布", "http://www.redsh.com/ppnews/20261222/120348.shtml"),
    (23, "环球商业产业网", 31, "已发布", "http://www.sycyw.com.cn/n/2232.html"),
    (24, "第一财经新闻网", 28, "已发布", "http://www.zgcaishang.cn/n/20261222/2719.html"),
    (25, "华讯科技网", 32, "已发布", "http://www.pgkeji.cn/n/3302.html"),
]


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in ROWS:
        if status != "已发布" or not str(url).strip():
            continue
        jobs.append(
            {
                "campaign": "pub-1224-idc-billing2",
                "submit_batch": "谱系联勘025 · IDC计费规范（二）",
                "title": TITLE,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-22",
                "date_prefix": "20261222",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1224-idc-billing2.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()