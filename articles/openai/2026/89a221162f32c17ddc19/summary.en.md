---
article_id: 89a221162f32c17ddc19
source_content_hash: 5de40115f13644c520248de0975f7bf972976dfbdf9643962f5f68e480f8d45f
source_summary_hash: 8294dfe3ac7003822a4b9a7160f535101a573b4e0c3965763b375886416f51a7
generated_at: '2026-11-13T10:52:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We deployed PgBouncer as a proxy layer to pool database connections.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:57+00:00'
  input_hash: a255f70bcc0de6554998a071610d23d9da10c4ce111f1475da7efdbc99852b40
---

# Scaling PostgreSQL to power 800 million ChatGPT users

OpenAI describes supporting read-heavy workloads with a single PostgreSQL primary and nearly 50 read replicas across regions, reporting millions of queries per second serving 800 million users. Engineering measures include migrating write-heavy loads elsewhere, query optimization, connection pooling, cache lock mitigation, multi-layer rate limiting, workload isolation, and strict constraints on schema changes. The company reports 99.999% production availability, with cascading replication still in testing at the time.

## Practical use

A concrete engineering reference for large read-heavy systems, useful for diagnosing cache invalidation storms, connection exhaustion, expensive queries, and single-primary write bottlenecks.

## Evidence and limitations

Results are company-reported from a specific production environment and do not directly generalize to write-heavy workloads; some writes have moved to other systems, and plans to scale beyond one hundred replicas remain unverified in production.

[Source](https://openai.com/index/scaling-postgresql)
