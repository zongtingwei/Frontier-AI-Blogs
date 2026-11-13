# CodeRabbit improves code review accuracy with OpenAI o3, o4-mini, and GPT-4.1

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-22

The article describes CodeRabbit's multi-stage code review pipeline: cloning the repo in a sandbox, enriching diffs with history, static checks, code graphs, and tickets, then running recursive reviews with multiple models. o3 and o4-mini handle complex defects and cross-file issues, while GPT-4.1 handles summaries, docstrings, and routine checks. The company reports a 50% increase in accurate suggestions after adopting o3, with customers reporting 25-50% shorter PR cycles and 50% fewer production defects.

## Practical use

Provides a concrete implementation reference for code review products: first enrich repo and team context, then allocate models by task complexity, and use multiple passes to reduce noisy comments.

## Evidence and limitations

The accuracy, defect, and efficiency improvements are company- and customer-reported, with no samples, controls, or statistical methodology given; the opening claim of 4x delivery speed is not reconciled with the later PR-cycle figures.

[Source](https://openai.com/index/coderabbit)
