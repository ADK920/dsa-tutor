# Math & Geometry, Bit Manipulation

## Math & Geometry
| Problem | Key idea |
|---|---|
| Rotate Image (48) | transpose, then reverse each row (in place) |
| Spiral Matrix (54) | shrink four boundaries top/bottom/left/right after each side |
| Set Matrix Zeroes (73) | use first row/col as markers + one flag for the first row → O(1) space |
| Happy Number (202) | cycle detection: set of seen sums, or fast/slow |
| Plus One (66) | walk from the end with carry; all 9s → prepend 1 |
| Pow(x, n) (50) | fast exponentiation: square x, halve n; handle negative n via `1/x` |
| Multiply Strings (43) | grade-school: `res[i+j+1] += d1*d2`, then carry |
| Detect Squares (2013) | count points; for a query, each diagonal point defines a square — multiply counts of the other two corners |

## Bit Manipulation
```python
x & 1            # lowest bit / odd?
x >> 1           # divide by 2
x & (x - 1)      # clear the lowest set bit (count bits, power of 2 check)
x & -x           # isolate the lowest set bit
a ^ a == 0, a ^ 0 == a    # XOR cancels pairs
```
| Problem | Key idea |
|---|---|
| Single Number (136) | XOR all |
| Number of 1 Bits (191) | `n &= n - 1` until 0 |
| Counting Bits (338) | `dp[i] = dp[i >> 1] + (i & 1)` |
| Reverse Bits (190) | 32 iterations: `res = (res << 1) | (n & 1); n >>= 1` |
| Missing Number (268) | XOR indices and values, or `n(n+1)/2 − sum` |
| Sum of Two Integers (371) | XOR = sum without carry, AND<<1 = carry; Python needs a 32-bit mask |
| Reverse Integer (7) | pop/push digits; check 32-bit overflow before it happens |

## Pitfalls
- Python ints are unbounded: emulate 32-bit with `mask = 0xFFFFFFFF` and convert back for negatives.
- Python `%` and `//` floor toward −∞ for negatives — use `int(a / b)` or `math.fmod` when you need truncation.

## Problems
Math: 48 · 54 · 73 · 202 · 66 · 50 · 43 · 2013
Bits: 136 · 191 · 338 · 190 · 268 · 371 · 7
