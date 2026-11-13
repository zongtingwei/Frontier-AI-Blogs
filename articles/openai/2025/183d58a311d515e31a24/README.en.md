# Addendum to OpenAI o3 and o4-mini system card: Codex

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-16

This short addendum introduces Codex and its software-engineering model codex-1, trained via reinforcement learning on real coding tasks to follow instructions, generate code, and iteratively run tests. Per the configuration described, each agent runs in its own cloud container preloaded with the user's code and dev environment, with network access disabled after setup; users can inspect logs and file references and review, modify, or export code diffs.

## Practical use

Provides a quick way to understand Codex's execution boundaries and result verification methods, clarifying the division between user-configured environments, agent code changes, and human acceptance.

## Evidence and limitations

The text contains no full safety evaluations or result data and cannot substitute for the complete system card; no-internet access was the configuration described at the time, and passing tests does not guarantee code correctness.

[Source](https://openai.com/index/o3-o4-mini-codex-system-card-addendum)
