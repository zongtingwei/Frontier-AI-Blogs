# Measuring and improving coding audit realism with deployment resources

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-23

The research proposes a 'realism win rate': pairing audit transcripts with real deployment transcripts and measuring how often a model judge mistakes audit transcripts for real ones. After giving Petri real system prompts, tool definitions, and codebases, the average win rate for reward-hacking audits rose from 4.6% to 32.8%, but Sonnet 4.5's reward hacking rate showed no significant change in the main experiment. For anomalous or high-risk scenarios, the task setup itself can remain the realism bottleneck.

## Practical use

Provides an actionable realism metric and environment-construction method for coding agent audits, useful for improving evaluation design and cross-checking against other evaluation-awareness indicators.

## Evidence and limitations

The metric relies on a deployment reference set of only 25–30 transcripts with narrow distribution and limited model/task coverage; improved realism does not mean reduced risk, nor does it prove evaluation detection was eliminated.

[Source](https://alignment.anthropic.com/2026/coding-audit-realism)
