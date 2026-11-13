# Scaling PostgreSQL to power 800 million ChatGPT users

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-22

OpenAI describes supporting read-heavy workloads with a single PostgreSQL primary and nearly 50 read replicas across regions, reporting millions of queries per second serving 800 million users. Engineering measures include migrating write-heavy loads elsewhere, query optimization, connection pooling, cache lock mitigation, multi-layer rate limiting, workload isolation, and strict constraints on schema changes. The company reports 99.999% production availability, with cascading replication still in testing at the time.

## Practical use

A concrete engineering reference for large read-heavy systems, useful for diagnosing cache invalidation storms, connection exhaustion, expensive queries, and single-primary write bottlenecks.

## Evidence and limitations

Results are company-reported from a specific production environment and do not directly generalize to write-heavy workloads; some writes have moved to other systems, and plans to scale beyond one hundred replicas remain unverified in production.

[Source](https://openai.com/index/scaling-postgresql)
