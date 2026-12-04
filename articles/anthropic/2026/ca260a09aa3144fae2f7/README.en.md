# Claude Opus 4.5 Deprecation Schedule and Migration Requirements

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The blog announced that Claude Opus 4.5 was deprecated and would retire on January 22, 2027 on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud managed by Anthropic, and Microsoft Foundry. AWS listed May 23, 2027 for Amazon Bedrock. Once retirement occurred on a platform, requests to Opus 4.5 there would fail. Users needed to replace Opus 4.5 wherever they had configured it and ask administrators to change administrator-set models. On the Claude API, the request model was to change from claude-opus-4-5-20251101 to claude-opus-5-5. Other platforms used their own model IDs, and the migration guide listed additional changes to test before retirement.

## Practical use

This supports an inventory of model configurations, platform-specific retirement planning, API model-ID replacement, and pre-retirement compatibility testing.

## Evidence and limitations

Claude Models on Google Cloud managed by Google and Amazon Bedrock set their own schedules, so their dates could differ. Changing the model ID alone did not eliminate the need to test the other changes identified in the migration guide.

[Source](https://claude.com/changelog/claude-opus-4-5-is-deprecated)
