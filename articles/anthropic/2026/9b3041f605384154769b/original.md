# Claude Sonnet 5.5

Source: https://claude.com/changelog/claude-sonnet-5-5

Claude Sonnet 5.5, the second model in the Claude 5.5 family, is a faster, lower-cost complement to Claude Opus 5.5.

It's a clear upgrade over Sonnet 5, generates output more than 30% faster, and costs up to 30% less for most work at the same price: $2 / $10 per million tokens, with $0.20 cache reads.

It's strongest at well-scoped everyday tasks, fixing bugs, and polished documents, slides, and spreadsheets, and it's the first Sonnet model to launch with cyber safeguards and fallbacks like those we've developed for our most capable models. It's on the Claude API, Amazon Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry.

- To turn off up-front thinking, send `thinking: {"type": "between_tools"}` instead of `disabled`, at high effort or below
- `tool_choice` types `any` and `tool` return a 400 error
- Thinking blocks can be sent back only from the account that produced them, or a linked account
