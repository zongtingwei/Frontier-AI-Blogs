# Claude Opus 5 pricing, model controls, and API changes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

The changelog describes Claude Opus 5 as approaching Claude Fable 5's frontier intelligence at half the price, costing $5 per million input tokens and $25 per million output tokens, the same as Opus 4.8. It became the default on Claude Max and the strongest model on Claude Pro. Its default and maximum context window is 1M tokens, with up to 128K output tokens. Thinking is enabled by default and can be disabled only through effort high; disabling it at xhigh or max returns a 400 error and breaks code written for Opus 4.8. The five effort levels are low, medium, high, xhigh, and max.

## Practical use

Developers can use these details to assess cost, context and output capacity, check effort and thinking settings, and migrate older code affected by the 400 error.

## Evidence and limitations

The intelligence comparison is an official product description rather than an independent evaluation supplied in the changelog. Pricing, subscription status, and availability through the Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, and Microsoft Foundry reflect the announcement at that time.

[Source](https://claude.com/changelog/claude-opus-5)
