# How Rocket Money built its personal finance agent with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article describes Rowan, Rocket Money's SMS finance assistant: requests are first routed by a classifier to single-responsibility subagents, routine operations are hardened into deterministic code, and the agent repairs flows when website changes break them. The system supports evaluation and debugging through structured outputs, execution result classification, and call tracing. The team reports near-zero hallucinations during testing and roughly an 11x increase in monthly code commits; at publication the product was beginning a phased private rollout.

## Practical use

An architecture reference for agents requiring reliable execution: narrow each task's scope, combine code with models, verify actions completed, and localize errors to specific classifiers or calls.

## Evidence and limitations

Near-zero hallucinations is the team's observation from testing, with no sample size or independent evaluation disclosed, and is not a guarantee of 100% correct financial operations; commit growth does not directly translate into proportional code quality or productivity gains.

[Source](https://claude.com/customers/rocket-money)
