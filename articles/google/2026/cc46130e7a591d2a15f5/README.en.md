# Gemini API Webhooks replace long-running job polling with completion notifications

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-04

The blog introduced event-driven Webhooks for the Gemini API, sending HTTP POST notifications to servers when long-running tasks finished to reduce continuous polling for Deep Research, long video generation and batch processing. Google stated that the implementation followed Standard Webhooks, using signatures, event IDs and timestamps to support idempotent handling and replay protection, with at-least-once delivery and automatic retries for up to 24 hours. Configuration could use HMAC at the project level or JWKS for dynamic per-request overrides; the article included a batch-task example.

## Practical use

The example provides a reference for adding completion notifications to long-running jobs, selecting callback routes through project-level or per-request configuration, and designing signature verification and duplicate-event handling.

## Evidence and limitations

At-least-once delivery permits duplicate notifications and does not mean exactly-once processing. The source provided no measured notification latency or failure rates, and the 24-hour retry window was not a promise of indefinite retries.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/event-driven-webhooks)
