"""Assign NeetCode 150 problems to a 12-week plan (plus a break week) and render progress/study-plan.md.
Edit WEEKS / BREAK below and re-run to reshape the plan."""
import json, os, datetime
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data/neetcode150.json")
START = datetime.date(2026, 12, 7)                          # Monday of week 1
BREAK = (datetime.date(2026, 12, 28), "Vacation: no new problems. Optional: 2-3 reviews, 1 short system design read")
# problems per week, consumed in roadmap order (sums to 150)
WEEKS = [14, 13, 13, 13, 13, 13, 13, 12, 12, 13, 14, 7]
rows = json.load(open(P))
assert sum(WEEKS) == len(rows) == 150
i = 0
for w, n in enumerate(WEEKS, 1):
    for r in rows[i:i+n]: r["week"] = w
    i += n
json.dump(rows, open(P, "w"), indent=1)

def week_start(w):
    d = START + datetime.timedelta(weeks=w-1)
    return d + datetime.timedelta(weeks=1) if d >= BREAK[0] else d

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
out = ["# NeetCode 150: 12-Week Plan", "",
       f"Start Mon {START:%b %d, %Y} · ~1 hour most days · finish week of {week_start(12):%b %d, %Y}", "",
       "**Daily hour:** about 45 min on new problems (timebox: Easy 15 / Medium 25 / Hard 40 min, then ask for a hint) + about 15 min on anything due for review.",
       "**Sunday:** review only (redo 🔁 problems from memory). Every other Sunday, do a system design mock instead.",
       "**Rule:** fall behind? Push the extra problems to Sunday. Never skip reviews to catch up.", "",
       "| Week | Starts | Topics | New | NeetCode 75 |", "|---|---|---|---|---|"]
by_week = defaultdict(list)
for r in rows: by_week[r["week"]].append(r)
for w in range(1, 13):
    ps = by_week[w]
    if week_start(w) > BREAK[0] and week_start(w-1 if w > 1 else 1) < BREAK[0] + datetime.timedelta(days=7) and w > 1 and week_start(w) - week_start(w-1) > datetime.timedelta(days=7):
        out.append(f"| 🌴 | {BREAK[0]:%b %d} | {BREAK[1]} | 0 | |")
    cats = list(dict.fromkeys(p["category"] for p in ps))
    out.append(f"| {w} | {week_start(w):%b %d} | {', '.join(cats)} | {len(ps)} | {sum(p['neetcode75'] for p in ps)} |")
out.append("")
for w in range(1, 13):
    ps = by_week[w]
    out += [f"## Week {w}: {week_start(w):%b %d}", ""]
    per = [len(ps) // 6 + (1 if k < len(ps) % 6 else 0) for k in range(6)]
    j = 0
    for k, day in enumerate(DAYS):
        chunk = ps[j:j+per[k]]; j += per[k]
        date = week_start(w) + datetime.timedelta(days=k)
        items = " · ".join(f"[{p['lc']}. {p['title']}]({p['url']}) {p['difficulty'][0]}{' ★' if p['neetcode75'] else ''}" for p in chunk)
        out.append(f"- **{day} {date:%b %d}:** {items or 'Catch-up / review'}")
    out.append(f"- **Sun {week_start(w)+datetime.timedelta(days=6):%b %d}:** " + ("Review + system design mock" if w % 2 == 0 else "Review week's 🔁 problems"))
    out.append("")
out.append("★ = in the NeetCode 75 · E/M/H = difficulty · Week 12 is half-load: finish Bit Manipulation, then do a full-list review sprint.")
open(os.path.join(ROOT, "progress/study-plan.md"), "w").write("\n".join(out))
print("ok")
