# Using a "chaos loop" to harden the Claude Docs launch: 60 server errors across billions of requests

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-17

Before launching Claude Docs on September 16, 2026, Anthropic had Claude run a chaos-testing loop for roughly two weeks on a production-mirror staging cluster: load-testing, reading telemetry via Datadog MCP, and proposing and deploying fixes. To keep Claude's signal clean, the service was written in Rust with minimal dependencies; a 3 GB-memory document service was reduced over three days of iteration to about 180 MB, cutting required pods from 500+ to about 50. Post-launch, over 4.6 million documents were created in 6 days with only 60 server errors across 2 billion requests, and 629 September deployments went through without rollbacks.

## Practical use

It offers a replicable agentic chaos-testing workflow: hook up telemetry MCP, write overload scripts and deliberately break components, declare technical invariants up front, and require human approval for irreversible changes. It also gives a rough cost estimate of $3,000–$10,000 for a two-week run by a small team.

## Evidence and limitations

The figures are Anthropic self-reported, and the model used was an internal research model described as roughly equivalent to Claude Fable 5.2. The $3,000–$10,000 cost estimate was not validated by an actual run, the author did not compare Rust against Go, and the agent loop's effectiveness depends on large-launch scale and human oversight.

[Source](https://claude.dev/blog/chaos-loop-claude-docs-launch)
