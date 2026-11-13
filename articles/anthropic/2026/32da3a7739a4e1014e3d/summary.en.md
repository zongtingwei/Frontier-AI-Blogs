---
article_id: 32da3a7739a4e1014e3d
source_content_hash: f5c1e7f39a3c0617918d7abf381febc0889b8c47b64259606a01d0307786f99d
source_summary_hash: ae84ac77662454778dc998ea3507afab72b2c61fb0cb29bbde6e44d459e372f3
generated_at: '2026-11-13T10:45:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude traces also work with any other OpenTelemetry tool that accepts
  a standard OTLP endpoint.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 3bd085adc70e1791b1582d140faab54c6bccd38dffc31fc56526eb99c628e2f2
---

# Agent observability on the Claude Platform

The article announces that OpenTelemetry tracing on the Claude Platform entered public beta, covering Managed Agents, the Messages API, and the Anthropic SDK. Traces record latency, token counts, and identifiers for steps like model calls and tool use, and follow GenAI semantic conventions to send data to tools accepting standard OTLP endpoints. Teams can view agent trajectories alongside application logs and metrics for debugging, building production evaluations, and monitoring organizational usage; configuration requirements differ across integration methods.

## Practical use

Suitable for designing cross-service agent observability, helping ground quality evaluation, performance diagnosis, and usage monitoring in traceable execution records.

## Evidence and limitations

The article describes a public beta feature and does not detail data retention or sensitive-information handling. The efficiency improvements cited from Ramp come from its Reflect system's practice on some agents and cannot be attributed to the native tracing feature itself.

[Source](https://claude.com/resources/articles/agent-observability-on-the-claude-platform)
