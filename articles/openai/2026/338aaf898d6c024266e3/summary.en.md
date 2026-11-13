---
article_id: 338aaf898d6c024266e3
source_content_hash: 97b9ddef461e9001360cdb6205a7fc116daa7e248b3ac586bffb748629758b14
source_summary_hash: 7260b840fe2c2f2fff34cd83cf415a144679e018f85b009f6f43e655bdf075ba
generated_at: '2026-11-13T10:45:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Separating what occurred, any associated charges, and what we debited
  lets us independently audit, replay, and reconcile
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: 2021a0e9272e0a77f80833bef3c3d98f01a3a9f513d3929eb013f8218c389451
---

# Beyond rate limits: scaling access to Codex and Sora

The article describes the hybrid access system then built for Codex and Sora: unifying rate limits and paid credits into one decision that determines available quota and links credit consumption in the same request. Access decisions are made synchronously, charges settled asynchronously, and usage events, billing events, and balance updates separated to support auditing and reconciliation. Stable idempotency keys, account-level serial updates, and atomic transactions prevent duplicate charges, with automatic refunds for over-consumption caused by short delays.

## Practical use

An engineering reference for designing products that combine subscription quotas and pay-as-you-go billing, especially for studying trade-offs between idempotent billing, event traceability, asynchronous settlement, and user experience.

## Evidence and limitations

The article is an architecture description without formal proofs, code, throughput, or failure-test data; balance updates have short delays, so correctness claims should not be read as fully synchronous or never overdrafting. The product access arrangement reflects only that period.

[Source](https://openai.com/index/beyond-rate-limits)
