# Claude Sonnet 5.5 Launch Details and API Changes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-28

The post positioned Claude Sonnet 5.5, the second Claude 5.5-family model, as a faster, lower-cost complement to Claude Opus 5.5. Anthropic reported a clear upgrade over Sonnet 5, output generation more than 30% faster, and up to 30% lower cost for most work at the same listed price of $2/$10 per million tokens, with cache reads at $0.20. It was described as strongest for well-scoped everyday tasks, bug fixing, and polished documents, slides, and spreadsheets, and as the first Sonnet to launch with cyber safeguards and fallbacks like those for Anthropic's most capable models; availability included the Claude API, Amazon Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry.

## Practical use

To disable up-front thinking at high effort or below, API users must send `thinking: {"type": "between_tools"}` rather than `disabled`. `tool_choice` values `any` and `tool` return a 400 error, and thinking blocks can only be sent back by the account that produced them or a linked account.

## Evidence and limitations

The speed and cost figures are Anthropic's own claims, qualified by “most work” and “up to.” No benchmark tasks, measurement methodology, or independent replication were supplied, so they are not guarantees for every workload.

[Source](https://claude.com/changelog/claude-sonnet-5-5)
