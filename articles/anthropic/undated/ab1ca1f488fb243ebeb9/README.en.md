# n8n turns natural language into workflow automations with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This blog covers n8n's official case study on building an AI Workflow Builder with Claude: users describe needs in natural language, and Claude adds, connects, and configures nodes one at a time via discrete tool calls, replacing a two-tab workflow of switching between n8n's UI and an external LLM. The product went from concept to launch in about two months and later evolved into a multi-agent architecture. The company reports it reduces workflow-building effort by about 80%, with a first workflow generated in roughly three minutes versus 10-30 minutes manually; the team found Claude best at instruction following and tool calling among multiple models evaluated.

## Practical use

For developers using LLMs to generate structured workflows or orchestrate function calls, the case offers concrete architectural choices: instead of generating full JSON directly, use tool calls to assemble nodes step by step to sidestep limits in models' understanding of complete schemas. It also offers engineering practices like prompt caching, rate limiting, and multi-agent decomposition.

## Evidence and limitations

The figures are self-reported by n8n in a single-vendor customer case, with no third-party evaluation or methodology provided, so the 80% reduction and three-minute generation time cannot be independently verified. A new code-generation-based approach remains at an early experimental stage with no officially released results.

[Source](https://claude.com/customers/n8n)
