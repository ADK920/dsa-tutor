# Heap / Priority Queue

**Core idea:** O(log n) insert/pop with O(1) access to the min (or max).

## Recognize it
"Top/kth largest/smallest", "k closest", "merge k sorted", schedule by priority, running median, repeatedly take the best item.

## Templates
```python
import heapq
# Keep k largest → min-heap of size k; root = kth largest
h = []
for x in nums:
    heapq.heappush(h, x)
    if len(h) > k: heapq.heappop(h)
return h[0]

# Max-heap: negate values
heapq.heappush(h, -x); -heapq.heappop(h)

# Two heaps for median: small = max-heap (negated), large = min-heap
# invariant: len(small) == len(large) or len(small) == len(large) + 1, and max(small) <= min(large)
```
- **K Closest Points:** max-heap of size k by distance (or `heapq.nsmallest`). Skip `sqrt`.
- **Kth Largest in Array:** heap O(n log k), or Quickselect average O(n).
- **Last Stone Weight:** max-heap; smash top two.
- **Task Scheduler:** max-heap of counts + queue of (count, ready_time). Formula alternative: `max(len(tasks), (maxFreq - 1) * (n + 1) + numMaxFreq)`.
- **Design Twitter:** per-user tweet lists with global timestamps; merge the latest from each followee with a heap (k-way merge), stop at 10.

## Pitfalls
- `heapq` is min-only.
- Tuples compare element-by-element — add a tie-breaker when the second element isn't comparable.
- `heapify` is O(n); pushing n items one by one is O(n log n).

## Problems
703 · 1046 · 973 · 215 · 621 · 355 · 295
