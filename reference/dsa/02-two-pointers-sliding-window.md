# Two Pointers & Sliding Window

## Two Pointers
**Core idea:** two indices moving through the data so each step eliminates options. Usually needs a **sorted** input or a symmetric property (palindromes).

### Recognize it
Sorted array + pair/triplet target · palindromes · "container"/area problems · in-place partitioning.

```python
# Opposite ends (Two Sum II, Container With Most Water)
l, r = 0, len(a) - 1
while l < r:
    s = a[l] + a[r]
    if s == target: return [l, r]
    if s < target: l += 1
    else: r -= 1

# 3Sum = sort + fix one + two-pointer the rest; skip duplicates
nums.sort()
for i in range(len(nums)):
    if i and nums[i] == nums[i-1]: continue
    l, r = i + 1, len(nums) - 1
    ...  # after a hit: l += 1; while l < r and nums[l] == nums[l-1]: l += 1
```
**Trapping Rain Water:** water at i = `min(maxLeft, maxRight) - h[i]`. Two pointers: move the side with the smaller max — that side's bound is already known.
**Container With Most Water:** always move the shorter wall (moving the taller one can't help).

## Sliding Window
**Core idea:** maintain a window `[l, r]` over a contiguous range; expand `r`, shrink `l` while the window is invalid. Each index enters and leaves once → O(n).

### Recognize it
Contiguous subarray/substring + longest/shortest/contains/at most k distinct.

```python
# Variable window (longest valid)
count = defaultdict(int); l = best = 0
for r, c in enumerate(s):
    count[c] += 1
    while window_invalid():          # e.g. (r - l + 1) - max(count.values()) > k
        count[s[l]] -= 1; l += 1
    best = max(best, r - l + 1)

# Minimum window: expand until valid, then shrink while still valid, recording the min
# Track `have` vs `need` counters instead of comparing whole maps each step.

# Fixed window (Permutation in String): compare 26-count arrays, slide by one
```
**Sliding Window Maximum:** monotonic *decreasing* deque of indices; pop the front when it falls out of the window. O(n).
**Best Time to Buy/Sell:** track min price so far; profit = price − min.
**Longest Repeating Char Replacement:** valid iff `window_len - maxFreq <= k`; maxFreq never needs to decrease (it's only used to grow the best answer).

## Pitfalls
- Off-by-one in window length: `r - l + 1`.
- Forgetting to skip duplicates in 3Sum.
- Using a window on problems with negative numbers where "shrink" isn't monotonic (use prefix sums + hash map instead, e.g. subarray sum = k).

## Problems
Two Pointers: 125 · 167 · 15 · 11 · 42
Sliding Window: 121 · 3 · 424 · 567 · 76 · 239
