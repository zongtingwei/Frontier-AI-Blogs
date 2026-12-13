# Bringing Code Review to Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-09

Claude Code introduces Code Review, which dispatches a team of parallel agents on every opened PR to find, verify, and rank bugs by severity, reporting results as a summary comment plus inline comments. According to Anthropic's internal data, the share of PRs receiving substantive review rose from 16% to 54%; PRs over 1000 lines had findings in 84% of cases (7.5 issues on average) versus 31% for PRs under 50 lines (0.5 on average), and fewer than 1% of findings were flagged as wrong by engineers. Reviews take about 20 minutes on average and are billed by token, averaging $15–25, with availability now for Team and Enterprise plans.

## Practical use

Readers get the multi-agent review workflow, real-world effectiveness data, and cost levels to decide whether to enable it for a team and how to weigh it against the open-source Claude Code GitHub Action; admins can learn cost controls such as monthly spend caps, per-repo enablement, and analytics dashboards.

## Evidence and limitations

The data comes from Anthropic-reported internal usage and early customer cases, and effectiveness varies widely with PR size; the product was at an early stage, so pricing and available plans may change over time. Code Review does not approve PRs—merge decisions remain with humans.

[Source](https://claude.com/resources/articles/code-review)
