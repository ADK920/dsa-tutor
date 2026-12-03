# Graphs & Advanced Graphs

**Core idea:** model entities as nodes and relations as edges, then pick a traversal: DFS (explore/flood fill), BFS (shortest unweighted), topological sort (ordering), Union-Find (connectivity), Dijkstra/Prim (weighted).

## Building the graph
```python
adj = defaultdict(list)
for a, b in edges: adj[a].append(b); adj[b].append(a)   # undirected
DIRS = [(1,0), (-1,0), (0,1), (0,-1)]                    # grid neighbors
```

## Templates
```python
# Grid DFS flood fill (Number of Islands, Max Area)
def dfs(r, c):
    if r < 0 or c < 0 or r >= R or c >= C or grid[r][c] != '1': return 0
    grid[r][c] = '0'
    return 1 + sum(dfs(r + dr, c + dc) for dr, dc in DIRS)

# Multi-source BFS (Rotting Oranges, Walls and Gates)
q = deque(all_sources); steps = 0
while q:
    for _ in range(len(q)):
        r, c = q.popleft()
        for dr, dc in DIRS: ...   # push unvisited neighbors, mark immediately
    steps += 1

# Topological sort — Kahn's BFS (Course Schedule I/II)
indeg = [0] * n
for a, b in prereqs: adj[b].append(a); indeg[a] += 1
q = deque(i for i in range(n) if indeg[i] == 0); order = []
while q:
    u = q.popleft(); order.append(u)
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
has_cycle = len(order) < n

# Union-Find
parent = list(range(n)); rank = [0] * n
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb: return False          # already connected → cycle / redundant edge
    if rank[ra] < rank[rb]: ra, rb = rb, ra
    parent[rb] = ra; rank[ra] += rank[ra] == rank[rb]
    return True

# Dijkstra (Network Delay Time, Swim in Rising Water)
dist = {}; h = [(0, src)]
while h:
    d, u = heapq.heappop(h)
    if u in dist: continue
    dist[u] = d
    for v, w in adj[u]:
        if v not in dist: heapq.heappush(h, (d + w, v))
```

## Which tool?
| Problem | Approach |
|---|---|
| Pacific Atlantic (417) | reverse thinking: BFS/DFS *from* each ocean's border, intersect |
| Surrounded Regions (130) | mark border-connected 'O's first; flip the rest |
| Clone Graph (133) | DFS + old→new map |
| Graph Valid Tree (261) | n−1 edges AND connected (Union-Find) |
| Redundant Connection (684) | first edge where `union` returns False |
| Word Ladder (127) | BFS; neighbors via wildcard patterns `h*t` |
| Reconstruct Itinerary (332) | Hierholzer's Eulerian path; lexical order, post-order append, reverse |
| Min Cost Connect Points (1584) | MST: Prim's with heap (dense graph) or Kruskal + Union-Find |
| Swim in Rising Water (778) | Dijkstra where path cost = max elevation so far |
| Alien Dictionary (269) | edges from first differing char of adjacent words → topo sort; prefix edge case → "" |
| Cheapest Flights K Stops (787) | Bellman-Ford k+1 rounds (copy array each round) or BFS by levels |

## Pitfalls
- Marking visited when *popping* instead of *pushing* in BFS (causes duplicates).
- Dijkstra with negative weights (invalid).
- Cycle detection in a directed graph needs 3 states (unvisited/visiting/done) for DFS.

## Problems
Graphs: 200 · 695 · 133 · 286 · 994 · 417 · 130 · 207 · 210 · 261 · 323 · 684 · 127
Advanced: 332 · 1584 · 743 · 778 · 269 · 787
