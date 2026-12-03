# System Design Interview Framework (45–60 min)

| Phase | Time | What you produce |
|---|---|---|
| 1. Requirements | 5 min | Functional (3–5 core features, explicitly out-of-scope items) + non-functional (scale, latency, availability vs consistency, durability) |
| 2. Estimation | 3–5 min | DAU, QPS (read/write), storage/yr, bandwidth — only what drives decisions |
| 3. Core entities & API | 5 min | Data model sketch + REST/RPC endpoints |
| 4. High-level design | 10–15 min | Boxes & arrows that satisfy every functional requirement |
| 5. Deep dives | 15–20 min | Hit non-functional requirements: bottlenecks, scaling, failure modes, trade-offs |
| 6. Wrap-up | 2–3 min | Recap, what you'd monitor, what you'd do with more time |

## Requirement questions to always ask
- Who are the users and how many (DAU)? Read-heavy or write-heavy?
- Latency target (p99)? Global or single region?
- Consistency: is stale data OK? For how long?
- Durability: can we ever lose data?
- Any hard limits (message size, file size, retention)?

## Back-of-envelope shortcuts
- 1 day ≈ 86,400 s ≈ **10⁵ s**. So 1M requests/day ≈ 12 QPS; 100M/day ≈ 1,200 QPS.
- Peak ≈ 2–3× average.
- 1 KB × 1B = 1 TB.
- See `02-numbers-to-know.md`.

## Deep-dive menu (pick what the problem stresses)
- **Scale reads:** cache (cache-aside, TTL, invalidation), read replicas, CDN
- **Scale writes:** sharding (key choice!), batching, async via queue, LSM-based stores
- **Hot keys:** key splitting, local caches, request coalescing
- **Reliability:** replication, idempotency keys, retries with backoff, DLQ, circuit breakers
- **Consistency:** strong vs eventual; quorum (R + W > N); distributed locks; transactions vs sagas
- **Latency:** precomputation (fan-out on write), denormalization, geo-distribution
- **Real-time:** WebSockets / SSE / long polling; pub/sub fan-out

## Communication habits that score
- State assumptions out loud and write them down.
- For every choice, give one benefit and one cost.
- Drive the conversation; check in with "does this match what you want to explore?"
- Don't over-engineer early — make it work, then make it scale.
