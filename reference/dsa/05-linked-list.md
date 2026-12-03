# Linked List

**Core idea:** pointer manipulation. Draw the boxes and arrows before coding.

## Recognize it
Reversal, merging, cycle detection, kth-from-end, reordering, O(1) LRU operations.

## Templates
```python
# Dummy head — removes head-edge cases
dummy = ListNode(0, head); cur = dummy

# Reverse
prev, cur = None, head
while cur:
    cur.next, prev, cur = prev, cur, cur.next
return prev

# Fast/slow pointers
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
    if slow is fast: return True          # cycle (Floyd)
# when loop ends without a cycle, slow is at the middle

# Nth from end: advance `fast` n steps, then move both until fast.next is None
```
- **Reorder List:** find middle → reverse second half → merge alternately.
- **Copy List w/ Random Pointer:** hash map old→new in two passes (or interleave nodes for O(1) space).
- **Add Two Numbers:** walk both with carry; continue while `l1 or l2 or carry`.
- **Find the Duplicate Number:** array as linked list (`i → nums[i]`) + Floyd's cycle start: after meeting, reset one pointer to start, move both one step until they meet.
- **LRU Cache:** hash map key→node + doubly linked list with sentinel head/tail; move to front on get/put, evict from tail. (`OrderedDict` works but know the manual version.)
- **Merge k Sorted:** min-heap of (val, i, node) → O(N log k); or pairwise divide & conquer.
- **Reverse Nodes in k-Group:** check k nodes exist, reverse that block, reconnect with the previous group's tail.

## Pitfalls
- Losing the `next` reference before rewiring.
- Heap ties on ListNode objects — include an index tie-breaker.

## Problems
206 · 21 · 143 · 19 · 138 · 2 · 141 · 287 · 146 · 23 · 25
