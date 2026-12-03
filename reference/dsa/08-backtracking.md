# Backtracking

**Core idea:** build a candidate step by step; undo the last choice and try the next. It's DFS over a decision tree.

## Recognize it
"All subsets / combinations / permutations", place items under constraints (N-Queens), path search in a grid (Word Search). Small n.

## Template
```python
res = []
def backtrack(start, path):
    if is_solution(path): res.append(path[:]); return   # copy!
    for i in range(start, len(nums)):
        if i > start and nums[i] == nums[i-1]: continue  # skip dupes (input sorted)
        path.append(nums[i])
        backtrack(i + 1, path)       # i (not i+1) if an element can be reused
        path.pop()
backtrack(0, [])
```

## Variants
| Problem | Key difference |
|---|---|
| Subsets (78) | record every path; include/skip each element |
| Subsets II (90) | sort + skip duplicates at the same depth |
| Combination Sum (39) | reuse allowed → recurse with `i`; stop when sum > target |
| Combination Sum II (40) | no reuse → `i + 1`; sort + skip duplicates |
| Permutations (46) | track `used[]` or swap in place; no `start` index |
| Word Search (79) | grid DFS; mark cell visited (`'#'`), restore after |
| Palindrome Partitioning (131) | choose end index of next palindromic piece |
| Letter Combinations (17) | one digit per depth; map digit → letters |
| N-Queens (51) | sets for cols, `r+c` diagonals, `r−c` anti-diagonals |

## Complexity
Subsets O(n·2ⁿ), permutations O(n·n!). Prune early to make it practical.

## Pitfalls
- Appending `path` instead of `path[:]` (all results end up identical).
- Forgetting to undo state (pop / unmark).

## Problems
78 · 39 · 46 · 90 · 40 · 79 · 131 · 17 · 51
