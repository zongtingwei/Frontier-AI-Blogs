# Linked Billing on the Claude Platform

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-17

Claude Platform launched a beta linked billing feature letting third-party platforms (such as coding agents and workflow automation tools) have end customers pay for their Claude API usage without sharing API keys, with usage billed directly to the customer's Claude Platform organization. Customers can approve platforms individually, set monthly spending caps, and unlink at any time, while platforms avoid hosting keys or building their own billing and can view per-customer usage in the Console or via the Usage and Cost Analytics API, choosing per request whether the platform or customer pays. Supported platforms at the time included Asana, Linear, Railway, Warp, and Ramp.

## Practical use

Helps platform operators and Claude Platform customers evaluate whether to adopt linked billing, covering the key-sharing-free security model, onboarding steps (create an app in the Console and integrate per documentation), and feature boundaries like spending caps and usage visibility.

## Evidence and limitations

The feature was in beta; requests run under the platform's organization, so customer-side settings such as IP allowlists, encryption keys, and data retention do not apply. Platform testimonials cited in the post are self-reported, not independent evaluations.

[Source](https://claude.com/resources/articles/linked-billing-on-claude-platform)
