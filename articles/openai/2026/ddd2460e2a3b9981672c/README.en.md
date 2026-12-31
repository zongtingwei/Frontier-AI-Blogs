# Warp's big bet on building open source with GPT-5.5

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

Warp has open-sourced its terminal client and launched an Open Agentic Development model in which humans define goals and oversee outcomes while agents plan, write code, test, and submit pull requests. Warp uses GPT-5.5 to power its open-source contribution-management agent, reporting in internal benchmarks 30% fewer tokens per task than GPT-5.4, and says roughly 90% of the company's internal pull requests are created collaboratively by agents. Its Oz cloud orchestration platform deploys and coordinates agents across local and cloud environments, supporting shared memory, context compression, and scheduled loop workflows.

## Practical use

Offers a concrete look at multi-agent orchestration architecture for the terminal (Oz control plane, evaluation pipelines, LLM-as-a-judge), plus scale figures for enterprise adoption of agent-driven development workflows—useful as a reference for designing long-horizon agent systems.

## Evidence and limitations

The 30% token reduction and 90% pull-request share are Warp's self-reported internal benchmarks or statistics, not independently verified. The blog itself acknowledges the agentic development workflows are early-stage and highly experimental, with scale and growth figures coming from the company.

[Source](https://openai.com/index/warp)
