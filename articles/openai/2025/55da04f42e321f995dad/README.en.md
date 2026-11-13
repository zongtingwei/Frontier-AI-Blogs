# Building more with GPT-5.1-Codex-Max

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-19

OpenAI introduced GPT-5.1-Codex-Max, which works across multiple windows via natively trained context compaction, supporting large refactors, debugging, and long-running agentic tasks; it was available in Codex at the time with API access pending. OpenAI reported that on SWE-bench Verified at medium reasoning effort it outperformed the previous model at the same effort while using 30% fewer thinking tokens, with internal evaluations observing tasks running over 24 hours. The article also emphasizes sandboxing, safety monitoring, and human review.

## Practical use

A reference for model selection on long-horizon coding tasks, comparing inference costs, and designing review workflows, explaining how context compaction mitigates window-length limits.

## Evidence and limitations

Benchmark and long-run results are official evaluations and don't guarantee success on any given project; the employee PR-growth statistic reflects internal adoption and cannot be attributed to a single model. The article also explicitly states it cannot replace human code review.

[Source](https://openai.com/index/gpt-5-1-codex-max)
