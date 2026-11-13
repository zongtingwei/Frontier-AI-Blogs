# Securing the Frontier: How JetBrains Evaluates and Deploys Claude Fable 5

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-13

In an interview, JetBrains describes evaluating models on private codebases and separately comparing quality, cost per task, and speed, to test whether public benchmarks translate into real development capability. Its internal tests report Claude Fable 5 achieving a 44.3% Python pass rate versus 28.2% for Opus 4.8, with roughly 22% fewer solution steps; the team uses it for complex reasoning, long-running coding experiments, and security testing of its own products. The deployment approach emphasizes surrounding infrastructure and guardrails, and discusses the tradeoff between severe-risk review and a preference for zero data retention.

## Practical use

Offers R&D teams a model selection reference: use private task sets measuring correctness of runnable code, cost per task, and step counts, while designing deployment guardrails in parallel.

## Evidence and limitations

The data comes from JetBrains' internal evaluations, with no full task scale or reproducible protocol given; individual developer success cases, security judgments, and data retention attitudes cannot be generalized as universal guarantees.

[Source](https://claude.com/resources/articles/how-jetbrains-evaluates-and-deploys-claude-fable-5)
