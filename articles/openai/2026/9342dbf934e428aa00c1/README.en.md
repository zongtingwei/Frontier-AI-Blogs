# How OpenAI's Performance Factory keeps ChatGPT fast

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-19

OpenAI describes its Performance Factory, a cloud-based system using Codex agents to automatically triage and fix ChatGPT performance regressions. Its first Regression Workflow opens a task when a performance alert fires, has an agent locate the root cause, propose a fix PR, and verify after deployment that baseline is restored; OpenAI reports that in its first three months it tracked over 1,700 investigations and root-caused over 600 cases. The system consists of four parts—a task tracker, a dispatch loop, a cloud Codex API, and event subscriptions—and uses adversarial review sessions to double-check diagnoses and fixes.

## Practical use

Shows a staged evolution path for automating performance engineering with agent workflows (from manual tools to skill wrapping to end-to-end automation), plus workflow orchestration design and backtest evaluation based on historical incidents—directly useful for building similar agent-based ops pipelines.

## Evidence and limitations

The figures (1,700 investigations, 600 root causes, 70% root-cause accuracy) are self-reported by OpenAI and not independently verified. Fixes still require engineer review and merge, and metrics like fix quality and root-cause accuracy are early-stage results that may not generalize to other scenarios.

[Source](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast)
