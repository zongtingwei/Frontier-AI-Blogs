# Introducing Advanced Tool Use on the Claude Developer Platform

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-24

Anthropic announced three beta features on the Claude Developer Platform. Tool Search Tool lets Claude search tool definitions on demand, reducing context usage in an official example from about 72K to 8.7K tokens with 50+ tools; Programmatic Tool Calling lets Claude orchestrate multiple tool calls in Python within a sandboxed code-execution environment, with only final results entering context, and Anthropic reports average token usage on complex research tasks dropping from 43,588 to 27,297; Tool Use Examples lets developers attach example calls to tool definitions, with Anthropic reporting accuracy on complex parameter handling rising from 72% to 90%.

## Practical use

Readers can learn how to enable the features and when to use each: Tool Search Tool when tool definitions exceed 10K tokens or the tool library is large; Programmatic Tool Calling for multi-step dependent calls and large data aggregation; Tool Use Examples for complex parameter structures with many optional parameters. The post also offers tiered usage and configuration guidance.

## Evidence and limitations

All figures come from Anthropic's internal tests and self-reported evaluations, with no third-party replication; the features were beta at launch and require adding a beta header, and actual results vary by task and tool library.

[Source](https://www.anthropic.com/research/advanced-tool-use)
