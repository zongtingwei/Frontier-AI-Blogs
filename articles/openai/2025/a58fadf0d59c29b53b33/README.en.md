# PaperBench: Evaluating AI agents' ability to replicate AI research

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-02

PaperBench requires agents to replicate 20 ICML 2024 Spotlight and Oral papers from scratch, including understanding contributions, developing code, and running experiments. Hierarchical rubrics were developed with the papers' authors, yielding 8,316 independently gradable subtasks, plus an automatic grading model and a benchmark for evaluating it. In official tests, Claude 3.5 Sonnet (New) with an open-source execution framework achieved an average replication score of 21.0%, not exceeding the human baseline that was tested on some tasks.

## Practical use

Provides a task framework for evaluating research agents from paper comprehension to experiment execution; the hierarchical rubric helps pinpoint specific capability gaps in the replication pipeline.

## Evidence and limitations

The 21.0% is an average replication score, not the share of papers fully replicated; the human comparison covered only some tasks, and the short write-up omits grader error, resource budgets, and detailed experimental settings.

[Source](https://openai.com/index/paperbench)
