# How Third Moment Research runs 10,000 agents for 36+ hours

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The article describes how Third Moment Research uses the GPT-6 family and Codex to run 10,000 concurrent agents on research lasting 36 to 48 hours, mining behavioral traces for weaknesses and generating synthetic scenarios to improve agents. Its quantitative research environment uses an outer harness to handle unfinished tasks and a Daybreak test environment to probe escape risks. The company reports that one caching and memory layout optimization cut strategy backtesting from about three hours to three to five minutes, reducing agent polling and context waste.

## Practical use

A useful case for designing long-running research agents, covering task environment encapsulation, trajectory diagnostics, handling of unfinished tasks, and prioritizing tool-latency optimization to save context.

## Evidence and limitations

Concurrency scale, efficiency, and research improvements are mainly company-reported without independent replication. Historical backtests and baseline system improvements do not equal live trading profits, and scaling to hundreds of thousands of collaborating sub-agents remains planned.

[Source](https://openai.com/index/third-moment-research)
