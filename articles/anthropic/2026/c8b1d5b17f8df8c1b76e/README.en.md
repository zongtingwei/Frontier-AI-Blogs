# Claude Fable 5.1 and Claude Mythos 5.1 release notes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-01

Claude Fable 5.1 succeeded Fable 5 for long-running agentic coding, knowledge work, and research, while Claude Mythos 5.1 shipped alongside it for Project Glasswing participants. Both models had a default 1M-token context window, 128K maximum output tokens, and always-on adaptive thinking. Pricing was $10/$50 per million tokens, unchanged from Fable 5, with cache reads reduced to $0.25 per million tokens. Fable 5.1 was available on the Claude API, Amazon Bedrock, Google Cloud, and Microsoft Foundry. `tool_choice` values `any` and `tool` returned a 400 error, requiring strict tool use or structured outputs instead; thinking blocks could be returned only to their originating model or a newer one.

## Practical use

The details support migration planning, context and output capacity assessment, API cost estimation, and avoidance of incompatible tool-choice and thinking-block requests.

## Evidence and limitations

No benchmarks or evidence of quality improvements are supplied. Mythos 5.1 was restricted to project participants, and pricing and platform availability reflect the announcement's time.

[Source](https://claude.com/changelog/claude-fable-5-1-and-mythos-5-1)
