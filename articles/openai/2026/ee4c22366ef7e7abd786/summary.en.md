---
article_id: ee4c22366ef7e7abd786
source_content_hash: 69755064572758ff57833d60c8a6e87275d8b1a2caa8ea64a0cf9e68d7eaf65a
source_summary_hash: b47aef3390e48330cb0b657ea5bbfd6e3130ad330590de9e8a02aad95e5af40c
generated_at: '2026-11-13T10:43:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reduced our overall global read p50 from roughly 120 ms to roughly
  10 ms
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: e8c037d7269cebc5a811f242c69b9bf7972ac1b3d4a0653375e4bda912e73806
---

# Rapidly scaling online storage to serve over 1 billion ChatGPT users (Part II)

The article reviews Habitat's scaling work on Azure Cosmos DB: moving from shared containers to dedicated containers, then returning to default sharing using hotspot rate limiting, request prioritization, and an improved serverless mode to balance isolation against capacity management. The team worked jointly with Azure on failover and operations, combining regional replication, change-data-capture-based cache invalidation, and a Rust rewrite to optimize reads. OpenAI reports that global median read latency fell from roughly 120 ms to roughly 10 ms, and also discloses an EB-scale storage solution still under development.

## Practical use

Provides reusable failure modes and design trade-offs for large multi-tenant storage, particularly physical partition throughput, hotspot isolation, cross-region cache consistency, and joint operations with a cloud provider.

## Evidence and limitations

The results come from OpenAI's specific scale and workload, and some capabilities were co-developed with Azure for this case. Median latency improvement does not imply equal tail-latency gains, and the EB-scale solution was still in development at the time.

[Source](https://openai.com/index/scaling-storage-one-billion-users-part-two)
