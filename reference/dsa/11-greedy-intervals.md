# Greedy & Intervals

## Greedy
**Core idea:** make the locally best choice and never revisit it. Works only when you can argue (exchange argument) that the local choice can't hurt the global answer. If you can't argue it, suspect DP.

| Problem | Greedy rule |
|---|---|
| Maximum Subarray (53) | Kadane: `cur = max(x, cur + x)`; drop a negative prefix |
| Jump Game (55) | walk backwards keeping the leftmost index that can reach the end (`goal`) |
| Jump Game II (45) | BFS by ranges: `[l, r]` window, next `r` = farthest reachable |
| Gas Station (134) | if total gas < total cost → −1; else reset start when the running tank < 0 |
| Hand of Straights (846) | count map + min-heap; always start a group at the smallest card |
| Merge Triplets (1899) | ignore any triplet exceeding target in any position; check the union of matches covers all 3 |
| Partition Labels (763) | last index of each char; extend the current end, cut when `i == end` |
| Valid Parenthesis String (678) | track range `[minOpen, maxOpen]`; `*` widens; clamp min at 0; fail if max < 0 |

## Intervals
**Core idea:** sort by start (or by end), then sweep once.

```python
# Merge
intervals.sort()
res = [intervals[0]]
for s, e in intervals[1:]:
    if s <= res[-1][1]: res[-1][1] = max(res[-1][1], e)
    else: res.append([s, e])

# Min removals to make non-overlapping (435): sort by END, keep the earliest-ending
# Meeting Rooms II (253): sort starts and ends separately, two pointers;
#   or min-heap of end times — heap size = rooms in use
```
- **Insert Interval (57):** add all ending before new; merge all overlapping; add the rest.
- **Meeting Rooms (252):** sort; any `start < prev_end` → False.
- **Min Interval for Each Query (1851):** sort intervals and queries; push intervals with start ≤ q into a heap keyed by size; pop those with end < q.

## Pitfalls
- Touching intervals `[1,2],[2,3]`: overlap or not? Ask — it differs by problem.
- Sorting by start when the problem needs sort by end (activity selection).

## Problems
Greedy: 53 · 55 · 45 · 134 · 846 · 1899 · 763 · 678
Intervals: 57 · 56 · 435 · 252 · 253 · 1851
