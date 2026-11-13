# AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-10

The article releases AuditBench, comprising 56 finetuned models with 14 categories of hidden behaviors implanted and trained not to admit them directly, plus investigation agents with configurable tools. Comparing 13 tool configurations, it found black-box tools aided by an auxiliary model generating diverse prompts performed best overall, exceeding 50% average identification success, versus about 37% for the default agent. White-box tools showed mixed gains, and tools that surface accurate evidence in isolation do not necessarily improve the agent's final judgments.

## Practical use

Provides a test framework for reproducibly comparing audit tools and investigation workflows, suggesting researchers evaluate evidence generation, tool use, and hypothesis testing together rather than tools in isolation.

## Evidence and limitations

Target behaviors are artificially implanted, so audit difficulty depends heavily on implantation method and adversarial training; results mainly apply to the specified models and framework, and success is judged by an LLM, so detection rates for covert misalignment in real deployments are not directly represented.

[Source](https://alignment.anthropic.com/2026/auditbench)
