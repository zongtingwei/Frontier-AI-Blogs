# Set Expiration Dates on API Keys

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-08

The blog introduced end dates for API keys and Admin API keys to limit damage if a key leaked. When creating an API key in the Claude Console, users could choose 3 hours, 1 day, 7 days, 30 days, a custom duration, or Never. An organizational maximum-expiration policy capped presets and custom durations and removed Never. Anthropic emailed creators as expiration approached, except for keys lasting less than 7 days; existing keys were unchanged, and expires_at could be read through the Admin API.

## Practical use

It supports shorter exposure windows for task-specific keys and lifecycle management through organizational policies, notifications, and API-based expiration checks.

## Evidence and limitations

Expiration did not prevent leakage itself. Existing keys were not changed automatically, keys lasting less than 7 days received no warning email, and organizational policies could restrict available durations.

[Source](https://claude.com/changelog/api-key-expiration)
