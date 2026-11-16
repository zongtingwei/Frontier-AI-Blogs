# Choosing Claude models: Combining Fable, Opus, Sonnet, and Haiku

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

The blog recommends starting most coding and knowledge tasks with Opus 5.5 at medium effort, choosing Sonnet 5.5 for clearly scoped tasks and Haiku 5.5 for simple, high-volume tasks, and evaluating Fable 5.2 for difficult technical projects. It emphasizes adding automated verification before adjusting effort or upgrading models, and accounting for caching, context, and division of work among subagents when calculating cost per completed task. According to official results on FrontierCode 2.0, Fable 5.2 at high effort scores similarly to Opus 5.5 at max effort, at roughly half the cost per task.

## Practical use

Use this guidance to design model routing and selection experiments: sample real tasks, define outcome checks, and compare completion costs across effort levels. Before switching models, check cache rebuilding, thinking-block compatibility, and API parameter restrictions.

## Evidence and limitations

Prices, model availability, and interface behavior reflect the blog's descriptions at publication, while cost and score figures come from specific official benchmarks or internal tests and cannot be directly generalized to real-world workloads. Advisor models and multi-agent combinations may not outperform a single model and require validation on your own tasks.

[Source](https://claude.dev/blog/which-claude-model-should-you-build-with)
