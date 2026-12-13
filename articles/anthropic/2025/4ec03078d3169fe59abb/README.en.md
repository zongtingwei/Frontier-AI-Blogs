# Introducing Claude 4

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-22

Anthropic released two hybrid reasoning models, Claude Opus 4 and Claude Sonnet 4. The company reports Opus 4 scoring 72.5% on SWE-bench Verified and 43.2% on Terminal-bench, able to work for hours on long tasks, while Sonnet 4 scores 72.7% on SWE-bench with gains over Sonnet 3.7 in coding and instruction following. The release also adds tool use within extended thinking (beta), parallel tool calls, memory files, a general-availability Claude Code (with VS Code/JetBrains extensions, GitHub Actions background tasks, and an SDK), plus four API capabilities: a code execution tool, MCP connector, Files API, and one-hour prompt caching. Pricing is unchanged: Opus 4 at $15/$75 per million input/output tokens, Sonnet 4 at $3/$15.

## Practical use

Provides the official benchmark scores, pricing, and availability channels (Claude, API, Amazon Bedrock, Vertex AI), plus concrete use cases for extended thinking, memory files, and the Claude Code SDK; the appendix's TAU-bench and SWE-bench methodology notes help interpret the benchmark numbers.

## Evidence and limitations

Benchmark scores are company-reported: TAU-bench used policy-attached prompts, and the high-compute SWE-bench scores (79.4%/80.2%) used parallel sampling with an internal scoring model for selection. Customer testimonials (Cursor, Replit, Block, etc.) are self-reported; features and pricing at publication time may not reflect current status.

[Source](https://www.anthropic.com/news/claude-4)
