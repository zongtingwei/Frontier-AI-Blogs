# Basis scales accounting by turning OpenAI model progress into trusted agents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-12

Basis, founded in 2023, builds a multi-agent architecture using OpenAI o3, o3-Pro, GPT-4.1, and GPT-5 to automate structured accounting firm work such as reconciliations, journal entries, and financial summaries. A supervisor agent coordinated by GPT-5 routes tasks to sub-agents based on complexity and latency needs: GPT-4.1 for fast interactions and GPT-5 for complex reasoning like unexpected transaction patterns and month-end close workflows. Accountants can inspect the data, mapping rationale, and system confidence behind each entry to review and control outputs.

## Practical use

Shows how to use multi-model routing and internal benchmarks to assign tasks and validate agent outputs in audit-sensitive financial settings, with function calling enabling actual execution of multi-step processes rather than just suggestions.

## Evidence and limitations

The 30% time savings is self-reported by firms using the product, and benchmark results come from Basis's internal test sets. The blog is an official OpenAI customer case study without independent third-party verification, and GPT-5's 100% success rate on its tool-calling benchmark reflects only that benchmark's scope.

[Source](https://openai.com/index/basis)
