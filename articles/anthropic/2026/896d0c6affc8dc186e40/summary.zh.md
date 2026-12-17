---
article_id: 896d0c6affc8dc186e40
source_content_hash: dd2f595ad8fe0f3f046355f451497c370c162cc8fed775d89871c1db8360d876
generated_at: '2026-12-17T05:36:44+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: dd2f595ad8fe0f3f0463
source_anchor: OpenTelemetry tracing is now generally available on the Claude Platform,
  including Claude Platform
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:43+00:00'
  source_content_hash: dd2f595ad8fe0f3f046355f451497c370c162cc8fed775d89871c1db8360d876
  reading_scope: full_text
---

# Claude Platform 正式支持 OpenTelemetry 追踪

OpenTelemetry tracing 当时在 Claude Platform 正式可用，覆盖 AWS 上的 Claude Platform 和 Google Cloud 上由 Anthropic 管理的 Claude Models。用户可追踪 Message Batches API 请求、跟进工具调用至自己的 MCP 服务器，并按最终用户统计 token 用量和错误；该功能兼容任意 OpenTelemetry 工具，并提供合作伙伴配置指南。

**阅读价值：**可用于定位批处理与 MCP 工具调用链路问题，并按终端用户观察消耗和错误，接入现有可观测性系统。

**证据与限制：**公告只说明追踪覆盖范围和兼容性，未提供采样、开销、保留期限或各合作伙伴工具的具体能力差异。

[原文](https://claude.com/changelog/opentelemetry-for-claude-platform-is-generally-available)
