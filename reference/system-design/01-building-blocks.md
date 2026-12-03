# System Design Building Blocks

## Networking & entry
- **DNS** → **CDN** (static/edge-cacheable content) → **Load balancer** (L4 = TCP, L7 = HTTP routing; round robin, least connections, consistent hashing) → **API gateway** (auth, rate limiting, routing).
- **Reverse proxy** fronts servers; **forward proxy** fronts clients.

## Communication
| Option | Use when |
|---|---|
| REST | default CRUD APIs |
| gRPC | internal service-to-service, low latency, streaming |
| GraphQL | many clients needing different shapes of data |
| WebSocket | bidirectional real-time (chat, games) |
| SSE | server → client stream (notifications, LLM token streaming) |
| Long polling | fallback real-time |

## Storage
| Store | Strengths | Examples |
|---|---|---|
| Relational (SQL) | transactions, joins, constraints | PostgreSQL, MySQL |
| Key-value | O(1) lookup, massive scale | DynamoDB, Redis |
| Wide-column | huge write throughput, time-series | Cassandra, Bigtable |
| Document | flexible schema | MongoDB |
| Search index | full-text, fuzzy, ranking | Elasticsearch / OpenSearch |
| Object/blob | large files, cheap | S3, GCS |
| Graph | relationship traversal | Neo4j |
| Time-series | metrics | Prometheus, InfluxDB |
| Vector | similarity search (embeddings) | pgvector, Pinecone |

**Default:** start with Postgres unless a requirement clearly pushes elsewhere — then name the requirement.

## Scaling data
- **Replication:** leader-follower (read scaling; replication lag), multi-leader, leaderless (quorum).
- **Sharding / partitioning:** by hash (even distribution, no range queries) or range (range queries, hot spots). **Consistent hashing** minimizes reshuffling when nodes change.
- **Indexes:** B-tree (reads, ranges), LSM tree (writes), geospatial (geohash, quadtree, H3), inverted index (text).
- **Denormalization:** duplicate data to avoid joins at read time.

## Caching
- **Where:** client, CDN, in-process, distributed (Redis/Memcached), DB buffer.
- **Strategies:** cache-aside (most common), write-through, write-back, write-around.
- **Eviction:** LRU, LFU, TTL.
- **Problems:** stampede (use locks/request coalescing, jittered TTL), hot keys, stale data, invalidation.

## Async processing
- **Message queue** (SQS, RabbitMQ): work distribution, one consumer per message.
- **Log / stream** (Kafka, Kinesis): ordered within partition, replayable, many consumer groups.
- **Delivery semantics:** at-most-once, at-least-once (+ idempotent consumers ≈ effectively-once).
- **Patterns:** fan-out, outbox pattern (DB write + event atomically), DLQ, backpressure.

## Reliability & consistency
- **CAP:** during a partition choose C or A. **PACELC:** else choose latency vs consistency.
- **Idempotency keys** for retries (payments!).
- **Rate limiting:** token bucket, leaky bucket, fixed/sliding window.
- **Circuit breaker, bulkhead, timeouts, retries with exponential backoff + jitter.**
- **Distributed transactions:** 2PC (blocking) vs **saga** (compensating actions).
- **Consensus/coordination:** Raft/Paxos, ZooKeeper/etcd; leader election; distributed locks with fencing tokens.

## IDs
UUIDv4 (random, 128-bit), UUIDv7/ULID (time-sortable), Snowflake (64-bit: timestamp + machine + sequence), DB auto-increment (single point), base62 encoding of counters.

## Observability
Metrics (RED/USE), logs, traces; SLIs/SLOs; alert on symptoms.

## Patterns that recur across questions
| Pattern | Seen in |
|---|---|
| Fan-out on write vs read | news feed, Twitter, Instagram |
| Pre-signed URLs + chunked upload | Dropbox, YouTube, Instagram |
| Geospatial index | Uber, Yelp, food delivery |
| Distributed counter / aggregation | likes, ad clicks, top-K |
| Inventory reservation with TTL hold | Ticketmaster, hotel booking |
| Presence + persistent connections | chat, collaborative editing |
| Scheduler / delayed queue | job scheduler, reminders, notifications |
| Idempotent payment flow + ledger | payment system, wallet |
