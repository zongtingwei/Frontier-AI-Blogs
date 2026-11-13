# How Block orchestrates Claude Fable across thousands of pull requests

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-08

In an interview, Block describes using Claude Fable 5 to plan large cross-repository code migrations and then directing smaller models to perform file modifications and tests, with progress observed through the Buzz collaboration workspace. The team evaluated efficiency across combinations of models and reasoning effort, while leaving merges to main and production deployments to humans, requiring two-person approval for deploys, and controlling risk with network allowlists, independent security checks, and model guardrails.

## Practical use

Provides a layered orchestration reference for large code migrations: assign high-level design and execution to different models, and incorporate cost choices, visibility, and release permissions into the system design.

## Evidence and limitations

The material is an interview with a company executive, with no controlled comparisons or complete metrics for scale and quality claims; refusing to bypass approvals in tests is not a general safety guarantee, and descriptions of on-demand customer product generation include future aspirations.

[Source](https://claude.com/resources/articles/how-block-orchestrates-claude-fable-across-thousands-of-pull-requests)
