---
article_id: ef13b517c919ea7685e4
source_content_hash: 0b6a31ccbe2a028b6149ee05c69a1668bb388d92f193bcad71c1515fd5ce534d
source_summary_hash: ba03d4141dae986cd966eb345d467ed48e8ba3608e45b3b5c74c5291ed4b34dd
generated_at: '2026-11-18T03:11:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across 2 billion requests we saw only 60 server errors
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:12:09+00:00'
  input_hash: 2a787497fe7e1c2a01c0f6619505c197fcc5df8c55186621aa815d158f23dea1
---

# Using a "chaos loop" to harden the Claude Docs launch: 60 server errors across billions of requests

Before launching Claude Docs on September 16, 2026, Anthropic had Claude run a chaos-testing loop for roughly two weeks on a production-mirror staging cluster: load-testing, reading telemetry via Datadog MCP, and proposing and deploying fixes. To keep Claude's signal clean, the service was written in Rust with minimal dependencies; a 3 GB-memory document service was reduced over three days of iteration to about 180 MB, cutting required pods from 500+ to about 50. Post-launch, over 4.6 million documents were created in 6 days with only 60 server errors across 2 billion requests, and 629 September deployments went through without rollbacks.

## Practical use

It offers a replicable agentic chaos-testing workflow: hook up telemetry MCP, write overload scripts and deliberately break components, declare technical invariants up front, and require human approval for irreversible changes. It also gives a rough cost estimate of $3,000–$10,000 for a two-week run by a small team.

## Evidence and limitations

The figures are Anthropic self-reported, and the model used was an internal research model described as roughly equivalent to Claude Fable 5.2. The $3,000–$10,000 cost estimate was not validated by an actual run, the author did not compare Rust against Go, and the agent loop's effectiveness depends on large-launch scale and human oversight.

[Source](https://claude.dev/blog/chaos-loop-claude-docs-launch)
