# Claude Enterprise Adds US-Only Inference

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-15

The changelog says US-only inference was then generally available, and Claude Enterprise organizations on usage-based plans could enable it themselves. With the setting on, inference ran on US servers across every Claude app, but the setting did not control data-storage or connector-processing locations and did not apply to the Claude API; usage on Claude Opus 4.6, Claude Sonnet 4.6, and later models was billed at 1.1 times standard API rates. It was off by default and could be enabled under Organization settings, Data and privacy, US-only inference.

## Practical use

This helps enterprises verify inference location, activation steps, and added cost while distinguishing inference routing from other data processing.

## Evidence and limitations

Availability was limited to eligible usage-based Enterprise organizations, and the setting excluded the Claude API, storage, and connector processing. Organizations with US-only contract terms or a previous global-routing opt-out needed to confirm settings and pricing with their account team before changes.

[Source](https://claude.com/changelog/us-only-inference-enterprise)
