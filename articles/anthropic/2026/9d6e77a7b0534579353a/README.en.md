# See How Many Output Tokens Went to Thinking

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

The changelog states that Messages API responses include usage.output_tokens_details.thinking_tokens, showing how many billed output tokens were thinking tokens. This lets developers see thinking costs on real traffic and tune budgets; when streaming, the breakdown arrives only in the final message_delta event.

## Practical use

Teams can account for the thinking portion of billed output on real API traffic and use it to inform budget decisions.

## Evidence and limitations

The post covers only the usage field and streaming timing, with no budget-tuning guidance or demonstrated cost savings.

[Source](https://claude.com/changelog/thinking-tokens-in-usage)
