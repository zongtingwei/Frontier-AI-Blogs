# New tools and features in the Responses API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-21

The article covers new Responses API features at the time: remote MCP support, image generation, Code Interpreter, enhanced file search, plus background execution, reasoning summaries, and encrypted reasoning items. o3 and o4-mini can call tools during reasoning and retain reasoning tokens between requests and tool calls to improve multi-step task handling. It also describes multi-vector-store search, streaming image previews and multi-turn editing, model support differences, and tool billing.

## Practical use

Offers interface design reference for building long-running, multi-tool agents, especially for evaluating asynchronous execution, cross-request reasoning reuse, and enterprise data retention needs.

## Evidence and limitations

Tool support varies by model—at the time only o3 supported image generation among the reasoning models; encrypted reasoning items require zero-data-retention-eligible customers, and performance/cost improvements are not fully quantified in the text.

[Source](https://openai.com/index/new-tools-and-features-in-the-responses-api)
