# Beyond rate limits: scaling access to Codex and Sora

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-13

The article describes the hybrid access system then built for Codex and Sora: unifying rate limits and paid credits into one decision that determines available quota and links credit consumption in the same request. Access decisions are made synchronously, charges settled asynchronously, and usage events, billing events, and balance updates separated to support auditing and reconciliation. Stable idempotency keys, account-level serial updates, and atomic transactions prevent duplicate charges, with automatic refunds for over-consumption caused by short delays.

## Practical use

An engineering reference for designing products that combine subscription quotas and pay-as-you-go billing, especially for studying trade-offs between idempotent billing, event traceability, asynchronous settlement, and user experience.

## Evidence and limitations

The article is an architecture description without formal proofs, code, throughput, or failure-test data; balance updates have short delays, so correctness claims should not be read as fully synchronous or never overdrafting. The product access arrangement reflects only that period.

[Source](https://openai.com/index/beyond-rate-limits)
