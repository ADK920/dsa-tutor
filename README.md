# DSA & System Design Study Repo

My interview-prep workspace, run with Claude as a tutor. Progress lives here so every session picks up where the last one ended.

## Tracks
| Track | Tracker | Goal |
|---|---|---|
| NeetCode 75 (Blind 75) | [progress/neetcode-150.md](progress/neetcode-150.md) — rows marked **75** | Do first |
| NeetCode 150 | [progress/neetcode-150.md](progress/neetcode-150.md) · plan: [progress/study-plan.md](progress/study-plan.md) | 12 weeks from Dec 7 |
| System Design | [progress/system-design.md](progress/system-design.md) | Core 12 ★ first |

## Layout
```
progress/        trackers (neetcode-150.md is generated — don't hand-edit)
data/            neetcode150.json — source of truth for problem status
reference/dsa/   pattern cheat sheets (templates, signals, pitfalls)
reference/system-design/  framework, building blocks, numbers, question bank, worked examples
solutions/<category>/<lc#>-<slug>.py   my accepted solutions + complexity notes
notes/system-design/<question>.md      my designs from mock sessions
tools/           render_progress.py, update.py
```

## Updating progress
```bash
python3 tools/update.py 1 solved --conf 4 --notes "hash map complement" --solution solutions/arrays-hashing/0001-two-sum.py
python3 tools/render_progress.py
```
Confidence 1–5 schedules the next review (1→1 day, 2→3, 3→7, 4→14, 5→30). Confidence ≤ 2 marks the problem 🔁 review; two 5s in a row → ⭐ mastered.

## Study loop
1. **Learn** the pattern: read `reference/dsa/<category>.md`.
2. **Attempt** on LeetCode (timebox: Easy 15 min, Medium 25, Hard 40) before asking for hints.
3. **Discuss** with the tutor: approach, complexity, alternatives.
4. **Commit** the solution and update the tracker.
5. **Review** whatever shows up under "Due for review".
