# Trees & Tries

## Binary Trees
**Core idea:** solve for a node using answers from its children. Ask: *what does each recursive call return, and what do I track globally?*

### Templates
```python
# Bottom-up DFS (height, balanced, diameter, max path sum)
best = 0
def dfs(node):
    nonlocal best
    if not node: return 0
    L, R = dfs(node.left), dfs(node.right)
    best = max(best, L + R)            # answer that "bends" through node
    return 1 + max(L, R)               # value passed to parent (one branch only)

# Top-down DFS with state (good nodes, validate BST)
def valid(node, lo, hi):
    if not node: return True
    if not (lo < node.val < hi): return False
    return valid(node.left, lo, node.val) and valid(node.right, node.val, hi)

# BFS level order
q = deque([root]) if root else deque()
while q:
    level = [q.popleft() for _ in range(len(q))]
    for n in level:
        if n.left: q.append(n.left)
        if n.right: q.append(n.right)

# Iterative inorder (Kth Smallest in BST)
st, cur = [], root
while st or cur:
    while cur: st.append(cur); cur = cur.left
    cur = st.pop()  # visit
    cur = cur.right
```
- **LCA in BST:** both values < node → go left; both > → go right; else this node is the answer.
- **Right Side View:** BFS, take the last node of each level.
- **Build from Preorder + Inorder:** preorder[0] is root; its index in inorder splits left/right sizes. Use a value→index map for O(n).
- **Max Path Sum:** like diameter, but clamp negative child contributions with `max(0, …)`.
- **Serialize:** preorder with `"N"` for nulls; deserialize with an iterator.
- **Subtree of Another Tree:** `sameTree` at every node (O(m·n)); or serialize + substring match.

## Tries
**Core idea:** a tree of characters; shared prefixes share nodes.
```python
class TrieNode:
    def __init__(self): self.children = {}; self.end = False
def insert(root, w):
    cur = root
    for c in w: cur = cur.children.setdefault(c, TrieNode())
    cur.end = True
```
- **Wildcard search ('.'):** DFS over all children at a dot.
- **Word Search II:** build a trie of words, DFS the board walking the trie together; prune finished words from the trie to avoid repeat work.

## Pitfalls
- Forgetting the `None` base case.
- Validating a BST by comparing only to direct children (need min/max bounds).
- Python recursion limit for very deep trees (~1000).

## Problems
Trees: 226 · 104 · 543 · 110 · 100 · 572 · 235 · 102 · 199 · 1448 · 98 · 230 · 105 · 124 · 297
Tries: 208 · 211 · 212
