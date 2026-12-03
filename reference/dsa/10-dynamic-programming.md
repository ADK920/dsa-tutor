# Dynamic Programming (1-D and 2-D)

**Core idea:** the answer is built from answers to smaller overlapping subproblems. Define the state, write the recurrence, pick base cases, choose an evaluation order.

## The 4 questions
1. **State:** what does `dp[i]` (or `dp[i][j]`) mean, in words?
2. **Recurrence:** how does it combine smaller states? (The choices at step i.)
3. **Base cases:** smallest inputs.
4. **Order / answer:** which direction to fill; where's the answer?

Start with recursion + `@cache` (top-down); convert to a table (bottom-up); then compress space if each row only needs the previous one.

## 1-D patterns
| Problem | State → recurrence |
|---|---|
| Climbing Stairs (70) | `dp[i] = dp[i-1] + dp[i-2]` |
| Min Cost Climbing (746) | `dp[i] = cost[i] + min(dp[i-1], dp[i-2])` |
| House Robber (198) | `dp[i] = max(dp[i-1], dp[i-2] + nums[i])` |
| House Robber II (213) | circle → run Robber on `nums[1:]` and `nums[:-1]` |
| Longest Palindromic Substring (5) / Palindromic Substrings (647) | expand around each of 2n−1 centers, O(n²) O(1) |
| Decode Ways (91) | `dp[i] = dp[i-1]·(s[i]≠'0') + dp[i-2]·(10 ≤ s[i-1:i+1] ≤ 26)` |
| Coin Change (322) | `dp[a] = min(dp[a-c] + 1)` over coins (unbounded) |
| Max Product Subarray (152) | track both cur max and cur min (negatives flip) |
| Word Break (139) | `dp[i] = any(dp[j] and s[j:i] in words)` |
| LIS (300) | O(n²) `dp[i] = 1 + max(dp[j] for j<i if a[j]<a[i])`; O(n log n) patience sorting with `bisect` |
| Partition Equal Subset (416) | 0/1 knapsack on target `sum/2`; set of reachable sums or bool array iterated backwards |

## 2-D patterns
| Problem | State → recurrence |
|---|---|
| Unique Paths (62) | `dp[r][c] = dp[r-1][c] + dp[r][c-1]` |
| LCS (1143) | match → `1 + dp[i-1][j-1]`, else `max(dp[i-1][j], dp[i][j-1])` |
| Edit Distance (72) | match → diag; else `1 + min(insert, delete, replace)` |
| Distinct Subsequences (115) | `dp[i][j] = dp[i+1][j] + (s[i]==t[j]) · dp[i+1][j+1]` |
| Interleaving String (97) | `dp[i][j]` = can s1[i:] and s2[j:] form s3[i+j:] |
| Coin Change II (518) | unbounded knapsack *counting*; loop coins outer to avoid counting permutations |
| Target Sum (494) | memo on (index, running sum), or subset-sum transform `(sum+target)/2` |
| Stock with Cooldown (309) | state machine: hold / sold / rest |
| Longest Increasing Path in Matrix (329) | DFS + memo per cell (DAG, no visited set needed) |
| Burst Balloons (312) | interval DP: choose the *last* balloon k in (l, r) |
| Regex Matching (10) | memo (i, j); `*` → skip pattern pair OR consume one char if match |

## Knapsack cheat
- **0/1** (each item once): iterate capacity **backwards** in a 1-D array.
- **Unbounded** (reuse allowed): iterate capacity **forwards**.
- **Count combinations:** items outer loop. **Count permutations:** amount outer loop.

## Pitfalls
- Not defining the state in plain words first — most DP bugs start here.
- Off-by-one with `dp` size `n + 1` vs string indices.
- `@cache` on functions with list args (unhashable) — pass indices instead.

## Problems
1-D: 70 · 746 · 198 · 213 · 5 · 647 · 91 · 322 · 152 · 139 · 300 · 416
2-D: 62 · 1143 · 309 · 518 · 494 · 97 · 329 · 115 · 72 · 312 · 10
