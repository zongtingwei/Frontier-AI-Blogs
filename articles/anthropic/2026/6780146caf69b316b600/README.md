# Claude API 的 Rust SDK 公测发布

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-16

Anthropic 当时发布 Rust SDK 公测版，可通过 `cargo add anthropic` 从 crates.io 安装；请求和响应均有类型定义，并支持流式输出、结构化输出、重试、分页及 OpenTelemetry 追踪。SDK 可用于 Claude API、Amazon Bedrock、AWS 上的 Claude Platform、Google Cloud 上由 Anthropic 或 Google 管理的 Claude Models，以及 Microsoft Foundry。

### 用途

Rust 开发者可用类型化接口构建 Claude 应用，并在多个托管平台上复用流式响应、重试和可观测性能力。

### 证据与限制

SDK 当时仍为 public beta；1.0 之前的次版本可能包含破坏性变更，用于生产前需关注升级兼容性。

[原文](https://claude.com/changelog/rust-sdk-for-claude-api)
