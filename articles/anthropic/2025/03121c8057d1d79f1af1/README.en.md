# Token-saving updates on the Anthropic API

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-13

The article describes API efficiency updates for Claude 3.7 Sonnet: cache-read tokens no longer count against per-minute input limits, cache management automatically reads from the longest previously cached prefix, and output limits remain unchanged. Anthropic reported that the beta-efficient tool use could cut output tokens by up to 70%, with early users averaging 14% savings. A new text editor tool supports partial edits, aiming to reduce token usage and latency in document and code collaboration.

## Practical use

Offers optimization directions for applications that reuse long contexts, make frequent tool calls, or do partial text edits, and helps distinguish input throughput limits from output token costs.

## Evidence and limitations

The savings figures are official ceilings or early-user averages and are not guaranteed for every workload; model support, platform coverage, and beta request methods reflect the state at the time.

[Source](https://claude.com/resources/articles/token-saving-updates)
