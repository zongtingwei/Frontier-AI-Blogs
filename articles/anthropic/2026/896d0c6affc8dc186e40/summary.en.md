---
article_id: 896d0c6affc8dc186e40
source_content_hash: dd2f595ad8fe0f3f046355f451497c370c162cc8fed775d89871c1db8360d876
source_summary_hash: fe16f13837639bb2d89f7c46ed53fbd3223344c60ddd2ba8c047867b45c94e8e
generated_at: '2026-12-17T05:36:44+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: OpenTelemetry tracing is now generally available on the Claude Platform,
  including Claude Platform
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:44+00:00'
  input_hash: 584aa239df4eb2ffa5ba292db969e3a9b362ebee2d3c665076fe3650899caf67
---

# OpenTelemetry Tracing Becomes Generally Available on Claude Platform

OpenTelemetry tracing became generally available on Claude Platform, including Claude Platform on AWS and Anthropic-managed Claude Models on Google Cloud. Users can trace Message Batches API requests, follow tool use into their MCP servers, and track token usage and errors by end user; it works with any OpenTelemetry-compatible tool, with partner setup guides.

## Practical use

It can help diagnose batch-processing and MCP tool-call paths, observe consumption and errors per end user, and integrate with existing observability systems.

## Evidence and limitations

The announcement specifies coverage and compatibility but does not detail sampling, overhead, retention, or capability differences among partner tools.

[Source](https://claude.com/changelog/opentelemetry-for-claude-platform-is-generally-available)
