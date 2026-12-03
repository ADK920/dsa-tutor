# Binary Search

**Core idea:** a monotonic yes/no condition over a range lets you discard half each step → O(log n).

## Recognize it
- Sorted (or rotated sorted) input
- "Minimum speed/capacity/time such that…" → **binary search on the answer**
- O(log n) required

## Templates
```python
# Exact match
l, r = 0, len(a) - 1
while l <= r:
    m = (l + r) // 2
    if a[m] == t: return m
    if a[m] < t: l = m + 1
    else: r = m - 1
return -1

# First index where condition is True (lower bound) — the most reusable form
l, r = lo, hi
while l < r:
    m = (l + r) // 2
    if ok(m): r = m
    else: l = m + 1
return l

# Binary search on answer (Koko): ok(k) = sum(ceil(p / k)) <= h, search k in [1, max(piles)]
```
- **Rotated array:** one half is always sorted. Check `a[l] <= a[m]` to know which, then see if the target is inside that sorted half.
- **Find Min in Rotated:** compare `a[m]` with `a[r]`; if `a[m] > a[r]`, min is right of m.
- **2D matrix:** treat as a flat array: `row, col = divmod(m, cols)`.
- **Time-Based KV:** per key, list of (timestamp, value) appended in increasing order → `bisect_right` for ≤ timestamp.
- **Median of Two Sorted Arrays:** binary search the partition of the smaller array so that left halves ≤ right halves. O(log min(m, n)).

## Pitfalls
- Infinite loops: with `l < r` and `r = m`, use `m = (l + r) // 2` (floor). If you set `l = m`, use the ceiling.
- Decide up front: is the answer inclusive in `[l, r]`?

## Problems
704 · 74 · 875 · 153 · 33 · 981 · 4
