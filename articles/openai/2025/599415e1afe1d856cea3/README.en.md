# Factory builds the Command Center for software development with OpenAI's reasoning models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-06

Factory embeds OpenAI o1, o3-mini, and GPT-4o into its software development workflow, assigning models by task: o3-mini for faster codebase exploration and bug triage, o1 for architecture planning, and a mix of models for code generation and review, using predicted outputs to cut latency by about 50%. The company reports 2–4x faster feature development cycles, 60% less context-switching time, and over 10 hours saved per developer per week. It is also experimenting with reinforcement fine-tuning of o3-mini for code re-ranking.

## Practical use

Offers a reference for matching models to development stages (exploration, triage, planning, execution) and balancing speed versus reasoning ability, plus a concrete example of per-task model routing in engineering practice.

## Evidence and limitations

The efficiency gains are Factory's own self-reported figures, not independently verified; the post is a vendor case study without disclosed evaluation methods.

[Source](https://openai.com/index/factory)
