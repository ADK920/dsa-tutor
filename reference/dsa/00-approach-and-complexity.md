# How to Approach a Problem + Complexity Cheat Sheet

## The interview loop (UMPIRE-style)
1. **Understand** — restate the problem; ask about input size, sorted?, duplicates?, negatives?, empty input, return format.
2. **Match** — which pattern? Use the signal table below. Say it out loud.
3. **Plan** — brute force first (state its complexity), then the optimization and *why* it works.
4. **Implement** — clean code, meaningful names, helper functions.
5. **Review** — dry-run a small example by hand; check edge cases.
6. **Evaluate** — final time & space complexity; mention trade-offs.

## Constraint → target complexity
| n up to | Target | Typical approach |
|---|---|---|
| ≤ 12 | O(n!) | permutations / backtracking |
| ≤ 25 | O(2ⁿ) | subsets / bitmask |
| ≤ 500 | O(n³) | 3 nested loops, interval DP |
| ≤ 5,000 | O(n²) | 2D DP, pairwise |
| ≤ 10⁶ | O(n log n) / O(n) | sort, heap, binary search, two pointers, hashing |
| > 10⁸ | O(log n) / O(1) | binary search on answer, math |

## Pattern signals
| If the problem says… | Think… |
|---|---|
| "find pair / complement / seen before / count frequency" | Hash map / set |
| sorted array, pair/triplet sum, palindrome | Two pointers |
| contiguous subarray/substring + "longest/shortest/at most k" | Sliding window |
| "next greater/smaller", matching brackets, undo | (Monotonic) stack |
| sorted / rotated / "minimum value that satisfies…" | Binary search (on index or on answer) |
| "top k", "kth largest", "merge k sorted", running median | Heap |
| tree path / depth / subtree property | DFS recursion (return info upward) |
| level-by-level, shortest path unweighted | BFS |
| prefix matching, word dictionary | Trie |
| "all combinations / permutations / subsets", constraint placement | Backtracking |
| grid islands, connectivity, dependencies/order | Graph DFS/BFS, Union-Find, Topological sort |
| weighted shortest path | Dijkstra (non-neg), Bellman-Ford (k edges / negatives) |
| "number of ways", "min/max cost", overlapping choices | Dynamic programming |
| locally optimal choice works, intervals, scheduling | Greedy (sort first) |
| overlapping ranges | Sort by start, merge / sweep |
| "without extra space", XOR tricks, powers of 2 | Bit manipulation |

## Data structure operations (average)
| Structure | Access | Search | Insert | Delete | Notes |
|---|---|---|---|---|---|
| Array / list | O(1) | O(n) | O(n) (O(1) append) | O(n) | cache-friendly |
| Hash map/set | – | O(1) | O(1) | O(1) | O(n) worst case |
| Stack / queue (deque) | – | O(n) | O(1) | O(1) | `collections.deque` |
| Binary heap | min O(1) | O(n) | O(log n) | pop O(log n) | `heapq` is a min-heap |
| Balanced BST | O(log n) | O(log n) | O(log n) | O(log n) | `sortedcontainers` |
| Trie | – | O(L) | O(L) | O(L) | L = word length |
| Union-Find | – | ~O(α(n)) | – | – | path compression + rank |

## Sorting
Python `sort()` is Timsort: O(n log n) time, O(n) space, stable. Sorting is often the hidden first step (intervals, two pointers, greedy).

## Recursion complexity quick rules
- Recursion tree: time = (number of nodes) × (work per node). Branching b, depth d → O(bᵈ).
- Space includes the call stack: O(depth).
- Memoized recursion: time = (number of states) × (work per state).

## Python interview toolkit
```python
from collections import defaultdict, Counter, deque
import heapq, bisect
from functools import cache
heapq.heappush(h, (priority, item)); heapq.heappop(h)   # min-heap; negate for max
bisect.bisect_left(a, x)   # first index with a[i] >= x
@cache                     # memoize a recursive function
float('inf'), -float('inf')
```
