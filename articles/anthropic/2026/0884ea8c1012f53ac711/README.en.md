# Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-13

Anthropic's data team, building on a foundation of a semantic layer, skill files, and an evaluation suite that achieved roughly 95% accuracy, deployed Claude Tag in Slack to offer company-wide self-service data analytics. Core practices include treating skill files as continuously refreshed service content re-read in each conversation; adding analytical skills beyond data knowledge covering forecasting, retention, funnels, charting, and writing; integrating an internal knowledge index to explain why metrics moved; restricting the service account to governed data with column-level PII masking; and logging structured telemetry for every question to track adoption and correctness. The post reports that Claude Tag answered more than 75% of questions posted in one data channel within a month, typically responding within one to two minutes.

## Practical use

Provides a reusable deployment sequence and checklist for analytics agents in enterprise Slack: set permissions first, then distribution, add telemetry on day one, connect the knowledge index, and finally add analytical skills. It also offers concrete risk controls such as skill refreshing, column-level PII controls, and treating channel membership as access authorization.

## Evidence and limitations

The data comes from Anthropic's internal environment, which already has a governed semantic layer, an internal knowledge index, and established permission systems. The self-reported 95% accuracy and 75% answer rate are not independently verified, and transferability to other organizations is not demonstrated in the post.

[Source](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)
