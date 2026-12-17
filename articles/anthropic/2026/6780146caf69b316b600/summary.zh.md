---
article_id: 6780146caf69b316b600
source_content_hash: 256bc9975380f13079875df99be72d68f85787873e3ac42d4f2b3f79c2fb6410
generated_at: '2026-12-17T05:36:45+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 256bc9975380f1307987
source_anchor: Requests and responses are typed, and the SDK also supports streaming,
  structured outputs, retries, pagination, and tracing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:45+00:00'
  source_content_hash: 256bc9975380f13079875df99be72d68f85787873e3ac42d4f2b3f79c2fb6410
  reading_scope: full_text
---

# Claude API 的 Rust SDK 公测发布

Anthropic 当时发布 Rust SDK 公测版，可通过 `cargo add anthropic` 从 crates.io 安装；请求和响应均有类型定义，并支持流式输出、结构化输出、重试、分页及 OpenTelemetry 追踪。SDK 可用于 Claude API、Amazon Bedrock、AWS 上的 Claude Platform、Google Cloud 上由 Anthropic 或 Google 管理的 Claude Models，以及 Microsoft Foundry。

**阅读价值：**Rust 开发者可用类型化接口构建 Claude 应用，并在多个托管平台上复用流式响应、重试和可观测性能力。

**证据与限制：**SDK 当时仍为 public beta；1.0 之前的次版本可能包含破坏性变更，用于生产前需关注升级兼容性。

[原文](https://claude.com/changelog/rust-sdk-for-claude-api)
