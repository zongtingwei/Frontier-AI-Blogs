# How Ultrafast cut incident investigation from hours to minutes at OpenAI

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-26

Drawing on interviews with OpenAI engineers, the article describes Codex's Ultrafast high-speed mode, which emphasizes investigating multiple potential causes in parallel, combining logs with Slack context, and reducing attention switching while waiting. One interviewee said that in a security investigation, work to aggregate and normalize data into decision-ready context went from one to two hours to ten to fifteen minutes. Other examples include code refactoring, daily transaction summaries, and browser form operations.

## Practical use

Gives incident response teams a workflow reference for multi-source investigation and rapid follow-up questions, and notes that response latency affects whether engineers are willing to delegate tasks.

## Evidence and limitations

The evidence consists of internal examples and personal accounts, with no consistent measurement methodology, sample size, or controlled experiments disclosed. The investigation times cited do not equal incident recovery time and cannot be generalized to all teams.

[Source](https://openai.com/index/openai-cut-incident-investigation)
