# Rapidly scaling online storage to serve over 1 billion ChatGPT users (Part II)

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-23

The article reviews Habitat's scaling work on Azure Cosmos DB: moving from shared containers to dedicated containers, then returning to default sharing using hotspot rate limiting, request prioritization, and an improved serverless mode to balance isolation against capacity management. The team worked jointly with Azure on failover and operations, combining regional replication, change-data-capture-based cache invalidation, and a Rust rewrite to optimize reads. OpenAI reports that global median read latency fell from roughly 120 ms to roughly 10 ms, and also discloses an EB-scale storage solution still under development.

## Practical use

Provides reusable failure modes and design trade-offs for large multi-tenant storage, particularly physical partition throughput, hotspot isolation, cross-region cache consistency, and joint operations with a cloud provider.

## Evidence and limitations

The results come from OpenAI's specific scale and workload, and some capabilities were co-developed with Azure for this case. Median latency improvement does not imply equal tail-latency gains, and the EB-scale solution was still in development at the time.

[Source](https://openai.com/index/scaling-storage-one-billion-users-part-two)
