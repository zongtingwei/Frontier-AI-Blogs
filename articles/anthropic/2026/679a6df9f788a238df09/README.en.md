# Claude Opus 5.6 requires data retention by default

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

This changelog announces that Claude Opus 5.6 requires data retention by default, whether used directly through Anthropic or via a cloud provider. If a user has enabled Zero Data Retention (ZDR) on the Claude API but is not eligible to use it with Opus 5.6, requests will return errors until data retention is enabled.

## Practical use

Helps API users with ZDR understand they need to adjust their data retention settings before calling Claude Opus 5.6, avoiding failed requests.

## Evidence and limitations

It is only a brief changelog entry, with no details on retention periods, eligibility conditions, or effects on other models.

[Source](https://claude.com/changelog/claude-opus-5-6-data-retention)
