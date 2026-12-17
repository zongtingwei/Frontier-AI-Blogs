---
article_id: 6780146caf69b316b600
source_content_hash: 256bc9975380f13079875df99be72d68f85787873e3ac42d4f2b3f79c2fb6410
source_summary_hash: 1ca4bda113ef47ee19655ab7bfa0933e5c21d7b66805787a31f7c8f6a6d7e3b9
generated_at: '2026-12-17T05:36:46+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Requests and responses are typed, and the SDK also supports streaming,
  structured outputs, retries, pagination, and tracing
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:46+00:00'
  input_hash: d0d1deeaa2b2b03f5c66bdeac38111ba82dc15d2de3d11f99e1ce933b169d447
---

# Rust SDK for the Claude API Enters Public Beta

Anthropic released a public-beta Rust SDK installable from crates.io with `cargo add anthropic`. It provides typed requests and responses and supports streaming, structured outputs, retries, pagination, and OpenTelemetry tracing across the Claude API, Amazon Bedrock, Claude Platform on AWS, Anthropic- or Google-managed Claude Models on Google Cloud, and Microsoft Foundry.

## Practical use

Rust developers can build Claude applications through typed interfaces and reuse streaming, retry, and observability capabilities across multiple hosted platforms.

## Evidence and limitations

The SDK was still in public beta, and minor releases before version 1.0 may contain breaking changes, so production users need to account for upgrade compatibility.

[Source](https://claude.com/changelog/rust-sdk-for-claude-api)
