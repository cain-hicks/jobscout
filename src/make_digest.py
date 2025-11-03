from datetime import date
from pathlib import Path


TEMPLATE = """# {today} — JobScout Digest (LinkedIn)


{items}
"""


ITEM = """
### {title} — {company}
*{location}* • [{url}]({url})
**Match**: {score:.0%}
- Must‑haves hit: {hits}
- Gaps: {misses}
- Notes: {notes}
"""

def render_digest(jobs, out_dir="data/digests"):
    items_md = []
    for j in jobs:
        e = j["score_explanation"]
        items_md.append(ITEM.format(
            title=j["title"], company=j["company"], location=j.get("location",""), url=j["url"],
            score=j["score_overall"], hits=", ".join(e["hits"]) or "—",
            misses=", ".join(e["misses"]) or "—", notes=", ".join(e["notes"]) or "—"
        ))
    md = TEMPLATE.format(today=date.today().isoformat(), items="\n".join(items_md))
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    out = Path(out_dir)/f"digest_{date.today().isoformat()}.md"
    out.write_text(md)
    return out