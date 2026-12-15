# Introducing a model router for Claude Enterprise

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-14

The blog introduces Auto, a beta model router for Claude Enterprise. Once admins enable it, Claude reads the first message of each new conversation, selects among Haiku 5.5, Sonnet 5.5, and Opus 5.5, and sets an effort level; the chosen model is generally kept for the conversation to reuse prompt caching. In Anthropic's testing, Auto was roughly cost-neutral overall, though organizations that previously defaulted to smaller models saw slight cost increases. Auto is opt-in, overrides usage limits for the three models once enabled, and is not available to some organizations, such as those with zero data retention or HIPAA configurations.

## Practical use

Helps enterprise admins understand Auto's model-matching rules, cost impact, how effectiveness is measured in Analytics, and access restrictions when deciding whether to enable it.

## Evidence and limitations

Cost figures come from Anthropic's internal testing and vary by organization. The feature is in beta, and model-matching rules may change as new models are released.

[Source](https://claude.com/resources/articles/auto-model-router)
