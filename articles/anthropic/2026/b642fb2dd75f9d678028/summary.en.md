---
article_id: b642fb2dd75f9d678028
source_content_hash: 428f4e9c3f4446d4391875332728be93a1271463286c2c39bf32d70ce68a292c
source_summary_hash: de8fa1cf2d660e391f2fff1f6b60bba5282936f9d2db42eb982f6c482117c5fc
generated_at: '2026-12-04T12:16:36+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: OpenTelemetry export is in beta and sends traces to any platform
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:36+00:00'
  input_hash: a940a669ae139854b66c9ec22afd86a0421db938fe341a5d1ce7502dc9c53860
---

# Trace API Requests and Agent Sessions with OpenTelemetry

The changelog describes a beta OpenTelemetry export feature that sends traces for Messages API requests and Claude Managed Agents sessions to any platform accepting OTLP, alongside the rest of a user's systems. Spans come from two sources: the Claude SDK emits them in Python, TypeScript, C#, Go, Java, PHP, and Ruby, while spans from the API itself require adding an OpenTelemetry destination in the Claude Console.

## Practical use

Developers and operators can route model-request and agent-execution traces into an existing observability platform to inspect call paths across systems and diagnose problems.

## Evidence and limitations

The export was in beta and required an OTLP-compatible receiver. SDK and API-originated spans required separate setup, and the post did not promise coverage for logs, metrics, or other telemetry types.

[Source](https://claude.com/changelog/opentelemetry-export-beta)
