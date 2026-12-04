# Claude Opus 4.8 Release and Developer Parameter Changes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-28

The post describes Claude Opus 4.8 (claude-opus-4-8) as improving on Opus 4.7 in coding, reasoning, agentic skills, and practical knowledge work, with pricing unchanged at $5 per million input tokens and $25 per million output tokens. Default context is 1M tokens on the Claude API, Amazon Bedrock, and Google Cloud, and 200K on Microsoft Foundry, with up to 128K output tokens; effort defaults to high, and the minimum cacheable prompt length falls to 1,024 tokens. Claude.ai and Cowork add an effort control for all plans, while non-default temperature, top_p, or top_k values still return a 400 error.

## Practical use

Developers can use these specifications to estimate costs and context or output capacity and adjust caching, effort, and sampling settings.

## Evidence and limitations

The capability improvements are qualitative release claims with no evaluation results in the post. Context limits vary by platform, and non-default sampling parameters produce an error.

[Source](https://claude.com/changelog/claude-opus-4-8)
