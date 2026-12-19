# Building more with GPT-5.1-Codex-Max

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-19

OpenAI released GPT-5.1-Codex-Max, an agentic coding model designed for long-horizon, complex coding tasks and the first natively trained to work across multiple context windows via compaction, handling millions of tokens in a single task for project-scale refactoring, deep debugging, and multi-hour agent loops. On SWE-bench Verified it scores 77.9% at the xhigh setting versus 73.7% for GPT-5.1-Codex at high, and the medium setting outperforms GPT-5.1-Codex at the same level while using 30% fewer thinking tokens. It is available in Codex's CLI, IDE extension, cloud, and code review, and replaces GPT-5.1-Codex as the default model.

## Practical use

Useful for deciding whether to upgrade Codex workflows: compaction helps long refactors and multi-hour agent tasks avoid context overflow; medium suits daily tasks to cut token cost, while xhigh suits latency-insensitive hard problems. The blog provides benchmark data (SWE-bench Verified, SWE-Lancer IC SWE, Terminal-Bench 2.0) as selection guidance.

## Evidence and limitations

The model is recommended only for agentic coding in Codex or Codex-like environments, not general use; benchmarks ran with compaction and Extra High reasoning, and Terminal-Bench 2.0 used Codex CLI with the Laude Institute Harbor harness. API access was not yet open (ChatGPT Plus, Pro, Business, Edu, Enterprise only); the 95% weekly internal engineer usage and 70% PR growth figures are OpenAI self-reported; OpenAI says its cyber capabilities are below High under the Preparedness Framework.

[Source](https://openai.com/index/gpt-5-1-codex-max)
