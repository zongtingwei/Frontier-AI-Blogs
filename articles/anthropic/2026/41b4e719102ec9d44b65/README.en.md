# Claude Sonnet 4.5 Has Been Retired on the Claude API

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-30

The blog states that Claude Sonnet 4.5 has been retired on the Claude API. Calls to `claude-sonnet-4-5-20250929` or `claude-sonnet-4-5` return an error, so any app still using either ID stops working until the model is changed. The recommendation at the time was Claude Sonnet 5.5: change requests to `claude-sonnet-5-5` and follow the migration guide for the other required changes.

## Practical use

It helps API users identify the retired model IDs and gives a replacement model and migration path to prevent continued application errors.

## Evidence and limitations

Amazon Bedrock and Claude Models on Google Cloud managed by Google set their own schedules, so dates on those platforms can differ.

[Source](https://claude.com/changelog/claude-sonnet-4-5-retired)
