# Audit Claude Platform activity with the Compliance API

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-30

The article describes the then-new Compliance API for Claude Platform, letting administrators retrieve organizational audit logs filtered by time, user or API key and feed them into existing compliance systems. Logs cover access-permission and configuration changes, logins/logouts, and resource operations on files and skills, but do not record user-model interactions or model activity. Enablement requires contacting the customer team, logs accumulate only from the enablement date, and platform and Enterprise activity can be aggregated under one parent organization.

## Practical use

Suitable for security and compliance teams planning log ingestion, event filtering and organization-level auditing, and for clarifying observability scope and enablement timing upfront.

## Evidence and limitations

No pre-enablement history is available, and inference activity is excluded; obtaining audit logs does not by itself satisfy all industry-specific compliance requirements.

[Source](https://claude.com/resources/articles/claude-platform-compliance-api)
