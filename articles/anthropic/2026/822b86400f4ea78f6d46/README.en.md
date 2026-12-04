# Ramp Limits Added to the Claude API

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

The changelog announced that the Claude API enforced ramp limits, which capped how quickly usage of a model could grow. They were separate from rate limits and were rolling out to organizations. Cache reads did not count, and the Message Batches API was not subject to ramp limits. After a sharp traffic increase, a request could return a 429 rate_limit_error even while remaining under the rate limits, with ramp_limit_exceeded in error.details.error_code on the Messages API.

## Practical use

Developers can distinguish ramp limiting from ordinary rate limiting and follow the prescribed recovery sequence: wait for the number of seconds in retry-after, keep traffic steady at a level where requests succeed, and then increase traffic gradually.

## Evidence and limitations

The limits were still rolling out to organizations. The post provided no model-specific growth thresholds, formula, or quotas, so it cannot be used to predict exactly when limiting will occur.

[Source](https://claude.com/changelog/claude-api-adds-ramp-limits)
