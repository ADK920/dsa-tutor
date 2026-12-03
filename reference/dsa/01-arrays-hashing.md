# Arrays & Hashing

**Core idea:** trade space for time. A hash map/set turns "have I seen X?" from O(n) into O(1).

## Recognize it
- Duplicates, anagrams, frequency counts, "pair that sums to target"
- Grouping items by a canonical key
- Prefix/suffix products or sums

## Templates
```python
# Complement lookup (Two Sum)
seen = {}
for i, x in enumerate(nums):
    if target - x in seen: return [seen[target - x], i]
    seen[x] = i

# Group by canonical key (Group Anagrams)
groups = defaultdict(list)
for w in words:
    key = [0] * 26
    for c in w: key[ord(c) - 97] += 1
    groups[tuple(key)].append(w)        # tuple(sorted(w)) also works: O(k log k)

# Bucket sort by frequency (Top K Frequent) — O(n)
count = Counter(nums)
buckets = [[] for _ in range(len(nums) + 1)]
for x, f in count.items(): buckets[f].append(x)

# Prefix / suffix pass (Product Except Self) — O(1) extra space
res = [1] * n
pre = 1
for i in range(n): res[i] = pre; pre *= nums[i]
suf = 1
for i in reversed(range(n)): res[i] *= suf; suf *= nums[i]

# Sequence start detection (Longest Consecutive) — O(n)
s = set(nums)
for x in s:
    if x - 1 not in s:   # x starts a run
        length = 1
        while x + length in s: length += 1
```

## Key tricks
- **Canonical key**: sorted string or 26-count tuple for anagrams.
- **Encode strings** with length prefix: `"5#hello"` — survives any character in the data.
- **Sudoku box index**: `(r // 3, c // 3)`.

## Pitfalls
- Lists aren't hashable — convert to `tuple`.
- Check the complement *before* inserting the current element (avoid using the same index twice).

## Problems
217 Contains Duplicate · 242 Valid Anagram · 1 Two Sum · 49 Group Anagrams · 347 Top K Frequent · 238 Product Except Self · 36 Valid Sudoku · 271 Encode/Decode Strings · 128 Longest Consecutive Sequence
