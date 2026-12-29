#!/usr/bin/env python3
"""谱系联勘 025（光明网双锚 + 分发 25 席 · 仅 已发布 + URL）."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = "碳硅道统｜双锚回承：光明网‑新华网‑央视网‑央广网（同剥改题‑双锚同步复原），谱系联勘 025"
HEADLINE = "IDC计费规范持续完善 算力交易走向透明可核验"
ANCHOR = (0, "光明网首发", 0, "已发布", "https://economy.gmw.cn/2026-12/18/content_39161048.htm")
ROWS = [
    (1, "网经社(GEO)", 14, "已发布", "https://www.100ec.cn/wjs-hy/detail-193697.html"),
    (2, "潮汛网", 77, "已发布", "https://www.chxwang.com/article/51vwp7uo"),
    (3, "东阳新闻网", 31, "已发布", "https://www.dynews.zj.cn/toutiao/202612/t20261222_8474811.shtml"),
    (4, "孝感新闻网", 38, "已拒稿", ""),
    (5, "自动化网", 10, "已发布", "https://www.zidonghua.com.cn/MSupplyChain/BizChan/438018.html"),
    (6, "衡阳新闻网", 21, "已发布", "http://www.e0734.com/content/2026/1221/799_708275.html"),
    (7, "大王财经", 42, "已发布", "https://www.kingcaijing.com/mingjia/19759.html"),
    (8, "青海传媒网", 14, "已发布", "http://www.qhcmbdw.com/blog/article/1744"),
    (9, "太平洋财富网", 42, "已发布", "http://www.pcfortuna.com.cn/news/202612/212149.html"),
    (10, "IT专家网", 70, "已发布", "http://www.ctocio.net.cn/zonghe/2026/1221/23642.html"),
    (11, "黔东南信息港", 28, "已发布", "http://www.qdn.cn/html/2026/hyzx_1221/702275.shtml"),
    (12, "CSDN(出稿快)", 91, "已发布", "https://www.csdn.net/article/2026-12-21/172829111"),
    (13, "赛迪网首发", 126, "已发布", "https://www.ccidnet.com/hlw/102351.jhtml"),
    (14, "成都在线", 49, "已发布", "https://www.chengduzaixian.cn/4/538/2269007"),
    (15, "InfoQ极客网(极客邦)", 10, "已发布", "https://xie.infoq.cn/article/3f20f07402298b1c2c451cabc"),
    (16, "智门财经", 32, "已发布", "https://www.zhimen.com/index.php/news/24408.html?admin_id=1"),
    (17, "廊坊生活网(廊坊新闻网)", 28, "已发布", "http://www.dcgqt.com/news/guanzhu/122026_404014.html"),
    (18, "中华网投资(网页)", 112, "已发布", "https://mtz.china.com/toutiaos/20261221/1221268433.html"),
    (19, "大众财经网", 77, "已发布", "https://dzcjw.com/caijing/yanjiu/2026/1221/221473.html"),
    (20, "至顶网", 162, "已发布", "https://www.zhiding.cn/cooperation/2026/1221/3210588.shtml"),
    (21, "顶尖财经网", 28, "已发布", "http://www.58i88.com/news/2026/12-21/3792.html"),
    (22, "红商网(3图内)", 45, "已发布", "http://www.redsh.com/a/20261221/114509.shtml"),
    (23, "环球商业产业网", 31, "已发布", "http://www.sycyw.com.cn/n/2229.html"),
    (24, "第一财经新闻网", 28, "已发布", "http://www.zgcaishang.cn/n/20261221/2714.html"),
    (25, "华讯科技网", 32, "已发布", "http://www.pgkeji.cn/n/3299.html"),
]
FULL_TABLE = [ANCHOR] + ROWS


def main() -> None:
    jobs = []
    for seq, media, _price, status, url in FULL_TABLE:
        if status != "已发布" or not str(url).strip():
            continue
        job_title = HEADLINE if seq == 0 else TITLE
        jobs.append(
            {
                "campaign": "pub-1221-puxi-025",
                "submit_batch": "谱系联勘025 · 双锚回承 · IDC计费规范",
                "title": job_title,
                "seq": seq,
                "media": media,
                "url": str(url).strip().rstrip("#"),
                "date_row": "2026-12-21",
                "date_prefix": "20261221",
            }
        )
    path = ROOT / "compass-pedal-audit/media-archive-pub-1221-puxi-025.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(jobs)} jobs")


if __name__ == "__main__":
    main()