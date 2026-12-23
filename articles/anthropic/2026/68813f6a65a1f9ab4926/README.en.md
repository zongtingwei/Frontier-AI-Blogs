# Console API keys can now only view and test telemetry destinations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-16

The changelog announces a permission change for Console API keys (including Admin API keys): they can now only view and test telemetry destinations, no longer add, modify, or delete them. To make those changes, users must use the OpenTelemetry settings in the Console, run 'ant auth login --admin --profile otel-setup' as an admin, or use an org:admin token from a service account.

## Practical use

Helps admins understand the permission boundaries of API keys and choose the correct method when configuring or modifying telemetry destinations.

## Evidence and limitations

This is only the official changelog's permission description at the time; exact command usage should be verified against the latest official documentation.

[Source](https://claude.com/changelog/api-keys-view-telemetry-destinations)
