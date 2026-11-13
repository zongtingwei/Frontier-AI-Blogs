# Running auto mode in production

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

Using cases from Nuro, Gusto, and Garner Health, the article describes auto mode, then the default in Claude Code, which evaluates each agent action, blocks potentially harmful operations, and reduces interruptions from manual approvals. Teams use it for overnight research iterations, cross-repository tasks, and standardized development workflows while keeping dangerous-command blocks, controlled agent permissions, telemetry, and human verification of sensitive operations. Officially, continuous working time between interruptions reached nine times that of the previous default mode.

## Practical use

It is a reference for enterprises deploying coding agents that run autonomously for longer periods, emphasizing clear evaluation metrics, standardized workflows, permission boundaries, and human checks on high-impact operations.

## Evidence and limitations

Results rest on vendor evaluations and customer interviews; nine times the continuous working time is not nine times the productivity. A block occurring does not prove the block was accurate, and safety in these cases also relied on additional controls, so it cannot be attributed to auto mode alone.

[Source](https://claude.com/resources/articles/auto-mode-in-production)
