#!/usr/bin/env python3
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "compass-pedal-audit"
batches = []
for p in sorted(OUT.glob("media-archive*.json")):
    if any(x in p.name for x in ("ep-36kr", "xinhua", "ep-xinhua")):
        continue
    raw = json.loads(p.read_text(encoding="utf-8"))
    jobs = raw if isinstance(raw, list) else raw.get("jobs", raw.get("queue", []))
    if not jobs or not isinstance(jobs[0], dict):
        continue
    st_path = p.with_suffix(".state.json")
    done: set[str] = set()
    errs: dict = {}
    if st_path.is_file():
        st = json.loads(st_path.read_text(encoding="utf-8"))
        done = set(st.get("done_urls", {}).keys())
        errs = st.get("errors", {})
    by_url = {j["url"].strip(): j for j in jobs}
    pending = [j for u, j in by_url.items() if u not in done]
    if pending:
        label = p.stem.replace("media-archive-", "")
        camp = jobs[0].get("campaign", "?")
        batches.append((label, camp, len(by_url), len(done), pending, errs))

total_p = 0
for label, camp, n, d, pending, errs in batches:
    total_p += len(pending)
    print(f"=== {label} | {camp} | jobs={n} done={d} pending={len(pending)} err={len(errs)} ===")
    for j in sorted(pending, key=lambda x: x.get("seq", 0)):
        u = j["url"].strip()
        e = errs.get(u, {})
        msg = (e.get("error") or "未完成").split("\n", 1)[0][:80]
        print(f"  seq{j.get('seq', 0):02d} {j.get('media')} | {msg}")
print(f"\nTOTAL pending: {total_p} across {len(batches)} batches")