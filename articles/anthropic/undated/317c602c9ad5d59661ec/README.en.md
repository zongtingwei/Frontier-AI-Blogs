# Inside Delight.ai's AI/ML team: Building internal tools with Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

An Anthropic customer case study interviewing Clara Park, an AI/ML engineer at Sendbird, about how the team uses Claude Code to build internal tools. They built a conversation debugger and regression-testing tool for large-scale pre-launch testing of customer-service AI agents; the cycle for fixing production issues reportedly shortened from about a week to one to two days, and weekly PRs created/merged roughly doubled from ~700/600 to ~1.6K/1.3K. The agents run on a multi-model architecture with model selection via an internal test set, use Claude Opus to analyze production sessions, cluster issues, and generate fix suggestions, and the infrastructure dual-routes between Amazon Bedrock and Anthropic's direct API, with an internal agent allocating requests by latency and error rate.

## Practical use

Shows how a customer-service AI team builds debugging and regression-testing workflows with Claude Code, selects models by task-specific criteria, and uses dual routing for reliability, offering reference ideas for building internal test sets and multi-step analysis pipelines.

## Evidence and limitations

The figures are company-reported (from an interview) and not independently verified; the efficiency gains correlate with broader team changes and may not be fully attributable to Claude Code. The case targets a specific customer-service scenario, and the tools and architecture may not transfer to other businesses.

[Source](https://claude.com/customers/delightai-qa)
