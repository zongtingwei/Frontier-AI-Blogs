# Usage and Cost Analytics API Launches in Beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-29

The blog announced that the Usage and Cost Analytics API was available in beta, reporting token usage and costs for Claude Console and Claude Enterprise organizations through the same endpoints. Results could be filtered and grouped by model, workspace, API key (Console only), or the user or service account behind each request, with daily, hourly, or per-minute buckets. Requests required the analytics-usage-cost-2026-08-24 header; data typically refreshed within 4 hours but could take up to 24.

## Practical use

The API can support cost analysis and internal reporting by model, workspace, or request owner at different time granularities. The documentation also explains how to migrate from the older interfaces.

## Evidence and limitations

This was a beta feature at the time of the announcement. The Usage and Cost API and the usage and cost report endpoints of the Claude Enterprise Analytics API became legacy but remained supported; API key grouping was available only for Console.

[Source](https://claude.com/changelog/usage-cost-analytics-api)
