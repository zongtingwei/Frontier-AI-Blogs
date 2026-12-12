# Claude Status Page Now Calculates Uptime from Successful Requests

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-11

Claude began displaying status-page uptime as the share of successful requests in each five-minute window rather than deriving it solely from posted incidents, with separate reporting for each Claude API model class, claude.ai, and Claude Code. Server errors, including 529, count as failures, while 4xx client errors, including 429, are excluded. Incident-based uptime remains available, daily ranges and monthly figures can be downloaded, and customer SLAs are unchanged.

## Practical use

Request outcomes can be used to track availability by service and model class and cross-checked against the retained incident-based measure and downloadable data.

## Evidence and limitations

The metric is aggregated over five minutes and excludes 4xx errors, so it does not directly represent an individual user's or request's experience. The measurement change does not alter SLAs.

[Source](https://claude.com/changelog/status-page-uptime-from-requests)
