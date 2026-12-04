# Cache Diagnostics Explains Why a Prompt Cache Missed

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-13

The post announced that passing diagnostics.previous_message_id in a Messages request made the API return a cache_miss_reason, indicating whether the model, system prompt, tools, or messages had changed since the previous turn. It also reported how many tokens missed the cache. The feature was in public beta and required the cache-diagnosis-2026-04-07 header.

## Practical use

This can help developers identify the source of cache invalidation in long prompts and use the missed-token count to inspect request changes instead of guessing.

## Evidence and limitations

It was a public beta at the time, and the post did not provide measured improvements in cache hit rates or cost savings.

[Source](https://claude.com/changelog/cache-diagnostics-beta)
