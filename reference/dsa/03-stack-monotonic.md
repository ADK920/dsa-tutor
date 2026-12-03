# Stack & Monotonic Stack

**Core idea:** LIFO — the most recent unresolved item is the one you need next.

## Recognize it
- Matching pairs (brackets), nested structure, expression evaluation
- "Next greater / next smaller / days until warmer" → **monotonic stack**
- Need O(1) min alongside push/pop → auxiliary stack

## Templates
```python
# Matching brackets
pairs = {')': '(', ']': '[', '}': '{'}
st = []
for c in s:
    if c in pairs:
        if not st or st.pop() != pairs[c]: return False
    else: st.append(c)
return not st

# Monotonic decreasing stack: next greater element (Daily Temperatures)
res = [0] * n; st = []                 # stack of indices
for i, t in enumerate(temps):
    while st and temps[st[-1]] < t:
        j = st.pop(); res[j] = i - j
    st.append(i)

# Largest Rectangle in Histogram: increasing stack of (start_index, height)
st = []; best = 0
for i, h in enumerate(heights + [0]):      # sentinel flushes the stack
    start = i
    while st and st[-1][1] > h:
        idx, ht = st.pop()
        best = max(best, ht * (i - idx)); start = idx
    st.append((start, h))

# Generate Parentheses: backtracking with open/close counts (open < n, close < open)
```
- **Min Stack:** second stack storing current min at each level.
- **RPN:** push numbers; on operator pop b, then a; push `a op b`. Division truncates toward zero → `int(a / b)`.
- **Car Fleet:** sort by position desc; compute time to target; a car joins the fleet ahead if its time ≤ fleet's time. Stack of times.

## Pitfalls
- Popping an empty stack.
- Storing values when you need indices (distances/widths need indices).

## Problems
20 · 155 · 150 · 22 · 739 · 853 · 84
