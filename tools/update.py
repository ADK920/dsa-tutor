"""Update one problem and re-render.
python3 tools/update.py <leetcode#> <status> [--conf 1-5] [--notes "..."] [--solution path]
Spaced repetition: next_review = today + {1:1, 2:3, 3:7, 4:14, 5:30}[conf] days; conf 5 twice -> mastered.
"""
import json, os, sys, argparse, datetime, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data/neetcode150.json")
ap = argparse.ArgumentParser()
ap.add_argument("lc", type=int); ap.add_argument("status", choices=["todo","attempted","solved","review","mastered"])
ap.add_argument("--conf", type=int, choices=range(1,6)); ap.add_argument("--notes"); ap.add_argument("--solution")
a = ap.parse_args()
rows = json.load(open(P)); r = next(x for x in rows if x["lc"] == a.lc)
today = datetime.date.today()
prev_conf = r["confidence"]
r["status"] = a.status; r["attempts"] += 1; r["last_attempt"] = today.isoformat()
if a.conf:
    r["confidence"] = a.conf
    r["next_review"] = (today + datetime.timedelta(days={1:1,2:3,3:7,4:14,5:30}[a.conf])).isoformat()
    if a.conf <= 2 and a.status == "solved": r["status"] = "review"
    if a.conf == 5 and prev_conf == 5: r["status"] = "mastered"; r["next_review"] = None
if a.notes is not None: r["notes"] = a.notes.replace("|", "/")
if a.solution: r["solution"] = a.solution
json.dump(rows, open(P, "w"), indent=1)
subprocess.run([sys.executable, os.path.join(ROOT, "tools/render_progress.py")])
print(f"{r['lc']}. {r['title']} -> {r['status']} (conf {r['confidence']}, review {r['next_review']})")
