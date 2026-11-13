# An update on recent Claude Code quality reports

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

Anthropic attributed some users' reports of quality degradation to three product-level changes: lower default reasoning effort, a bug that kept deleting historical reasoning after idle-session resume, and a system prompt compressing response length. The company said these issues affected Claude Code, the Agent SDK, and Cowork, the API itself was unaffected, and all were fixed by April 20; follow-up measures include expanded internal dogfooding of public releases, stronger per-model evaluation and prompt audits, and phased rollouts.

## Practical use

Offers concrete leads for diagnosing agent quality regressions: check reasoning configuration, context retention, and system prompts together, and cover long-session scenarios like resume from idle.

## Evidence and limitations

This is an official postmortem without full independent reproduction experiments. The 3% drop from a prompt change comes from one evaluation and should not be read as an equal drop across all tasks.

[Source](https://www.anthropic.com/research/april-23-postmortem)
