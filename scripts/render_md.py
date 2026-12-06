#!/usr/bin/env python3
"""Render feed.md from feed.json. Run from the repository root: python3 scripts/render_md.py"""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
feed = json.loads((root / "feed.json").read_text(encoding="utf-8"))

lines = [f"# {feed['title']}", "", f"최종 업데이트: {feed['updated']}", ""]

weekly = [i for i in feed["items"] if i["source"] == "weekly"]
if weekly:
    latest = max(i["added"] for i in weekly)
    lines += [f"## 이번 주 신규 ({latest})", ""]
    for it in [i for i in weekly if i["added"] == latest]:
        tag = f"[{it['tag']}] " if it.get("tag") else ""
        lines.append(f"- {tag}[{it['title']}]({it['url']}) — {it['venue']}")
    lines.append("")

for sec in feed["sections"]:
    items = [i for i in feed["items"] if i["section"] == sec["id"]]
    items.sort(key=lambda i: (i["role"] != "core", i["source"] != "weekly", i["added"]), reverse=False)
    lines += [f"## {sec['name']}", ""]
    for it in items:
        tag = f"[{it['tag']}] " if it.get("tag") else ""
        role = " (보조)" if it["role"] == "supplementary" else ""
        src = "주간" if it["source"] == "weekly" else "baseline"
        year = f", {it['year']}" if it.get("year") else ""
        lines.append(f"### {tag}{it['title']}{role}")
        lines.append("")
        lines.append(f"- {it['authors']} — {it['venue']}{year}")
        lines.append(f"- 링크: {it['url']}")
        lines.append(f"- 추가: {it['added']} ({src})")
        lines.append(f"- 핵심: {it['summary']}")
        lines.append(f"- 시사점: {it['implication']}")
        lines.append("")

(root / "feed.md").write_text("\n".join(lines), encoding="utf-8")
print(f"feed.md written: {len(feed['items'])} items")
