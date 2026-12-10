# Keep agents working while they wait for tools

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

Anthropic has released async tools in the Messages API (GA) and in Claude Managed Agents (public beta). When enabled, an application can tell Claude that a tool result will arrive later, so Claude can continue other work instead of waiting—for example, writing release notes while a 20-minute test suite runs, then analyzing failures once tests finish. Existing tool definitions can be kept, and whether a result is deferred is decided per call.

## Practical use

Developers can learn the use cases for async tools (running tests, analyzing large datasets, searching across many documents) and the enabling conditions: Claude Opus 4.8 and newer models, supported via Messages API and Claude Managed Agents on Claude Platform, Claude Platform on AWS, and Anthropic-hosted Claude Models on Google Cloud; Bedrock, Google-hosted, and Microsoft Foundry support only the Messages API.

## Evidence and limitations

This is a product announcement with only official descriptions—no performance data or real-world run results. Async tools only provide a benefit when Claude has other parallelizable work, and availability depends on model version and platform support.

[Source](https://claude.com/resources/articles/async-tools)
