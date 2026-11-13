# Measuring AI agent autonomy in practice

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-18

The study analyzes millions of interactions across Claude Code and the public API, observing real autonomous run lengths, human oversight, and tool-call risks. The authors report that Claude Code's 99.9th-percentile single-turn duration grew from under 25 minutes to over 45 minutes in three months, while the median stayed around 45 seconds; experienced users more often auto-approve and more often intervene proactively. Most API calls were judged low-risk and reversible, with software engineering about half; the authors recommend stronger post-deployment monitoring and user intervention mechanisms.

## Practical use

Provides metric references for agent monitoring design, including single-turn duration, auto-approval, proactive clarification, and human interruption, and suggests oversight should focus on whether intervention is effective rather than counting approvals.

## Evidence and limitations

Data come only from Anthropic, and classification was inferred by Claude; the API analysis unit is a single tool call, so full workflows cannot be reconstructed and production versus evaluation cannot be reliably distinguished. Run length is only a proxy for autonomy, and observed correlations do not prove causal effects of model upgrades or user experience.

[Source](https://www.anthropic.com/research/measuring-agent-autonomy)
