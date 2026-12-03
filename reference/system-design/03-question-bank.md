# System Design Question Bank

Ordered roughly from foundational to advanced. **Core 12** (★) are the ones to do first — each one teaches a reusable pattern. Track status in `progress/system-design.md`.

## Tier 1 — Foundations
| # | Question | Teaches |
|---|---|---|
| ★1 | **Design a URL Shortener** (TinyURL / Bitly) | ID generation, base62, read-heavy caching, redirects (301 vs 302), analytics |
| ★2 | **Design a Rate Limiter** | token bucket / sliding window, Redis atomic ops (Lua), distributed counters |
| 3 | Design a Unique ID Generator | Snowflake, clock skew, coordination-free IDs |
| ★4 | **Design a Distributed Key-Value Store / Cache** | consistent hashing, replication, quorum, eviction, gossip |
| 5 | Design Pastebin | blob storage vs DB, expiry, similar to URL shortener |

## Tier 2 — Classic product designs
| # | Question | Teaches |
|---|---|---|
| ★6 | **Design a News Feed** (Facebook / Twitter timeline) | fan-out on write vs read, celebrity problem, feed cache, ranking |
| ★7 | **Design a Chat App** (WhatsApp / Messenger) | WebSockets, presence, message ordering, delivery receipts, offline sync |
| ★8 | **Design a Notification System** | multi-channel (push/SMS/email), queues, retries, dedup, user preferences |
| ★9 | **Design Search Autocomplete / Typeahead** | trie, top-K per prefix, offline aggregation, caching |
| ★10 | **Design YouTube / Netflix** | chunked upload, transcoding pipeline, adaptive bitrate, CDN |
| ★11 | **Design Dropbox / Google Drive** | chunking, dedup, sync conflicts, metadata vs blob, pre-signed URLs |
| 12 | Design Instagram | photo upload, feed, CDN, follower graph |
| 13 | Design a Web Crawler | BFS frontier, politeness, dedup (bloom filter), robots.txt |
| ★14 | **Design Uber / Lyft** (ride matching) | geospatial index, frequent location updates, matching, consistency of assignment |
| 15 | Design Yelp / Proximity Service | geohash/quadtree, read-heavy search |

## Tier 3 — Correctness & money
| # | Question | Teaches |
|---|---|---|
| ★16 | **Design Ticketmaster** (event booking) | inventory holds with TTL, contention, virtual waiting queue |
| 17 | Design a Hotel Reservation System | double-booking prevention, transactions, idempotency |
| 18 | Design a Payment System | idempotency keys, ledger (double entry), reconciliation, sagas |
| 19 | Design a Digital Wallet | strong consistency, event sourcing |
| 20 | Design a Stock Exchange | order book, matching engine, low latency, sequencing |

## Tier 4 — Data & infra
| # | Question | Teaches |
|---|---|---|
| 21 | Design a Distributed Message Queue (Kafka) | partitions, offsets, replication, consumer groups |
| ★22 | **Design Top-K / Leaderboard** (trending, heavy hitters) | sorted sets, count-min sketch, stream aggregation |
| 23 | Design Ad Click Aggregation | stream processing, windowing, exactly-once-ish, reconciliation |
| 24 | Design a Metrics & Monitoring System | time-series storage, downsampling, alerting |
| 25 | Design a Distributed Job Scheduler | delayed queues, leases, at-least-once execution |
| 26 | Design Google Docs (collaborative editing) | OT vs CRDTs, presence, versioning |
| 27 | Design an S3-like Object Store | metadata service, erasure coding, durability |
| 28 | Design Google Maps | graph partitioning, routing, tile serving, ETA |
| 29 | Design an Email Service (Gmail) | storage at scale, search, spam filtering |

## Tier 5 — 2026 additions (AI/LLM infra now shows up in general SWE loops)
| # | Question | Teaches |
|---|---|---|
| 30 | Design a ChatGPT-style LLM chat service | GPU inference scheduling, batching, token streaming (SSE), conversation storage, rate limits/quotas |
| 31 | Design a RAG / semantic search system | chunking, embeddings, vector index (ANN), hybrid search, re-ranking |
| 32 | Design an LLM API gateway | per-tenant quotas, routing across models, caching, cost tracking |

## Suggested order
URL Shortener → Rate Limiter → KV Store → Notification → News Feed → Chat → Typeahead → Dropbox → YouTube → Uber → Ticketmaster → Top-K, then Tier 3+ as interests/target companies dictate.

## How a session runs
1. Tutor gives the prompt only. You drive requirements → estimates → API → high-level → deep dives.
2. Tutor plays interviewer: pushes on bottlenecks and "what if 10×?".
3. Debrief: score each phase 1–4, list gaps, link to building blocks to review.
4. Save your design to `notes/system-design/<question>.md` and update progress.
