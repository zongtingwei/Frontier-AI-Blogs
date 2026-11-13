# Scaling Managed Agents: Decoupling the brain from the hands

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-08

The article explains how Managed Agents split the model and its runtime framework, execution sandbox, and persistent session logs into independent components, allowing the sandbox and framework to recover separately and keeping credentials isolated from environments that generated code can access. Session logs are stored outside the context window and can be re-read in event fragments, and on-demand sandbox startup reduces waiting: Anthropic reports median first-token latency dropped about 60% and p95 dropped over 90%, while supporting multiple frameworks and execution environments.

## Practical use

Offers an architectural reference for fault recovery, credential isolation, resumable context, and on-demand resource scheduling in long-running agents.

## Evidence and limitations

The latency improvements are the vendor's internal architectural results without full workload, sample, or measurement conditions. Persistent logs guarantee re-readability but do not mean the model will automatically pick the right context or that tasks will succeed.

[Source](https://www.anthropic.com/research/managed-agents)
