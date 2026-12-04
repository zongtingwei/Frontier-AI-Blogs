# Claude Fable 5.2 and Claude Mythos 5.2 Release Notes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

The changelog positions Claude Fable 5.2 for ambitious, open-ended technical work such as software migrations lasting hours. It reports output generation up to 30% faster than Fable 5.1 and prices of $8 and $40 per million input and output tokens, down from $10 and $50, while recommending Claude Opus 5.5 as the starting point for most coding and knowledge work. Users could select it in the model selector, run `/model fable` in Claude Code 2.1.321 or later, or call `claude-fable-5-2`; it offered a 1M-token context window and 128K maximum output tokens on the Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, and Microsoft Foundry. Claude Mythos 5.2 was the same model for organizations in the Cyber and Life Sciences Verification Programs, and Claude Security used it for scanning. Computer use with Fable 5.2 required `computer_toolset_20260801`, except on Amazon Bedrock, and an advisor used through the advisor tool had to be Fable 5.2 or Claude Mythos 5.2.

## Practical use

The notes support model selection, cost estimation, and platform integration by specifying versions, pricing, context and output limits, and compatibility requirements for computer use and the advisor tool.

## Evidence and limitations

The 30% figure is an official maximum speedup relative to Fable 5.1, not a result guaranteed for every task or a quality evaluation. Mythos 5.2 was restricted to organizations in the named verification programs, and tool use carried specific toolset and advisor-model constraints.

[Source](https://claude.com/changelog/claude-fable-5-2-and-mythos-5-2)
