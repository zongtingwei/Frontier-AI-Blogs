# Claude API Cache Diagnostics Leaves Beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-23

Cache diagnostics had left beta on the Claude API. It compared consecutive requests and identified where the prompt prefix diverged, showing why a cache missed instead of leaving users to guess what changed in a long prompt.

## Practical use

Adding the `diagnostics` object to a Messages request opted in, providing a direct way to troubleshoot caching in long prompts.

## Evidence and limitations

The object had to be sent on every turn, with `previous_message_id` set to `null` on the first, because fingerprints were stored only for requests that included it. Responses always included the field, which was `null` when the request omitted the object.

[Source](https://claude.com/changelog/cache-diagnostics-out-of-beta)
