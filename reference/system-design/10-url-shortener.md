# Worked Example: Design a URL Shortener

Use this as the model answer format for every other question. Try the problem yourself first.

## 1. Requirements
**Functional**
- Create a short URL from a long URL (optional custom alias, optional expiry)
- Redirect short URL → long URL
- *Out of scope:* user accounts UI, detailed analytics dashboards

**Non-functional**
- Very read-heavy (≈ 100:1 reads to writes)
- Redirect latency < ~100 ms p99
- High availability for redirects (favor availability; a brief delay before a new link works is acceptable)
- Short codes must be unique; links shouldn't be guessable in sequence (nice to have)

## 2. Estimates
- 100M new URLs/month → ~40 writes/s avg (~100 peak)
- 100:1 → ~4,000 reads/s avg (~10k peak)
- Storage: 100M × 12 months × 5 yrs × ~500 B ≈ **3 TB** → fits a sharded or even large single DB
- Code length: 62⁷ ≈ 3.5 trillion — 7 base62 chars is plenty

## 3. API & data model
```
POST /urls        {long_url, custom_alias?, expires_at?}  → {short_url}
GET  /{code}      → 302 Location: long_url
```
`urls(code PK, long_url, user_id, created_at, expires_at)`

## 4. High-level design
```
Client → LB → Write service → ID generator → DB
Client → CDN/LB → Redirect service → Redis cache → DB (on miss)
```

## 5. Deep dives
**Generating the code (the core trade-off)**
| Approach | Pros | Cons |
|---|---|---|
| Hash long URL (MD5/SHA) → take 7 chars | stateless, same URL → same code | collisions need check-and-retry |
| Global counter → base62 | no collisions, short | counter is a bottleneck/SPOF; sequential = guessable |
| Counter ranges per server (e.g. Redis INCRBY 1000 / ZooKeeper) | no per-request coordination | lost ranges on crash (fine) |
| Pre-generated key pool (KGS) | fast, unique | extra service, must mark keys used atomically |
Good answer: counter ranges + base62, optionally shuffled/bijective obfuscation to avoid guessability.

**301 vs 302**: 301 is cached by browsers (less load, but you lose click analytics and can't change the target). 302 keeps every hit flowing through you. Pick 302 if analytics matter.

**Scaling reads**: Redis cache-aside keyed by code (LRU; hot links dominate). CDN/edge caching of redirects. Read replicas.

**Scaling writes / storage**: shard by `code` hash. A KV store (DynamoDB/Cassandra) fits the access pattern (point lookups only).

**Custom aliases**: conditional insert (`INSERT … IF NOT EXISTS`) to guarantee uniqueness.

**Expiry**: check `expires_at` on read; background job purges; cache TTL ≤ remaining lifetime.

**Analytics (if asked)**: emit click events to Kafka asynchronously — never block the redirect.

## 6. Wrap-up talking points
Abuse (malware links → scanning, rate limits per user), monitoring (redirect latency, cache hit rate), multi-region read replicas.
