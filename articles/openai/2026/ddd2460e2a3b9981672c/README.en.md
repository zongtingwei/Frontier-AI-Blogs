# Warp's big bet on building open source with GPT-5.5

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

The article describes Warp's Open Agentic Development effort following the open-sourcing of its terminal client: humans define objectives and supervise outcomes, while agents plan work, write code, test changes, and open pull requests. Its Oz platform coordinates local and cloud tasks, using persistent memory, context compression, and subagents to support long-running work. The company's internal evaluations claim GPT-5.5 uses 30% fewer tokens per agentic coding task than GPT-5.4, and it reports that roughly 90% of internal pull requests are co-created by agents.

## Practical use

Offers an architectural reference for long-running multi-agent engineering systems, covering shared memory, environment reproduction, centralized monitoring, evaluation, and human review.

## Evidence and limitations

The token savings come from internal evaluations, with no disclosure of task distribution or quality-equivalence conditions. Pull-request participation rates do not equal independent completion rates, and the article explicitly describes the open-source collaboration model as an early experiment.

[Source](https://openai.com/index/warp)
