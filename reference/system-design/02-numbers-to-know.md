# Numbers to Know (order of magnitude)

## Latency
| Operation | Approx |
|---|---|
| L1 cache | 1 ns |
| Main memory | 100 ns |
| Read 1 MB sequentially from memory | ~10 µs |
| SSD random read | ~100 µs |
| Round trip within a datacenter | ~0.5 ms |
| Redis GET (network incl.) | ~1 ms |
| Read 1 MB sequentially from SSD | ~1 ms |
| Disk seek (HDD) | ~10 ms |
| Cross-continent round trip | ~100–150 ms |

## Throughput (single, well-tuned node — rough)
| Component | Ballpark |
|---|---|
| Web/app server | 1k–10k+ RPS |
| Postgres/MySQL | ~1k–10k writes/s, more reads (with indexes/cache) |
| Redis | ~100k ops/s |
| Kafka broker | hundreds of MB/s; ~1M msgs/s per cluster is common |
| Cassandra node | ~10k+ writes/s |

## Storage sizes
- char ≈ 1 B · int/long 4/8 B · UUID 16 B · timestamp 8 B
- Tweet-like row ≈ 300 B–1 KB · image ≈ 200 KB–2 MB · 1 min of 1080p video ≈ 50–100 MB
- A single modern DB node handles a few TB comfortably; beyond that, start talking sharding.

## Powers & time
- 2¹⁰ ≈ 10³ (K), 2²⁰ ≈ 10⁶ (M), 2³⁰ ≈ 10⁹ (G), 2⁴⁰ ≈ 10¹² (T)
- 1 day ≈ 10⁵ s · 1 month ≈ 2.5 × 10⁶ s · 1 year ≈ 3 × 10⁷ s
- 62⁷ ≈ 3.5 × 10¹² (base62 short codes of length 7)

## Availability
| SLA | Downtime / year |
|---|---|
| 99% | 3.65 days |
| 99.9% | 8.8 hours |
| 99.99% | 53 minutes |
| 99.999% | 5.3 minutes |

Treat all of these as ballparks for estimation — interviewers care about the reasoning, not the third significant digit.
