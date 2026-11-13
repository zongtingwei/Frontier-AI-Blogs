# Codex as a platform: build on the open agent harness

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-19

The article explains how Codex's open-source harness manages context, tool calls, execution events, sandboxing, and approvals, letting developers embed agents into existing business interfaces. It distinguishes the integration uses of codex exec, the SDK, and the app-server, and uses a fictional logistics app, Relay, to demonstrate fetching business data via MCP, comparing options, and modifying records after human approval. Applications own business rules, data, and UI, while the harness provides a continuously running agent loop.

## Practical use

Helps product and engineering teams choose among script tasks, programmatic workflows, or persistent interactive apps as the integration layer, and offers a reference division of responsibilities for business context, tool permissions, and human approval.

## Evidence and limitations

The open-source scope covers only the harness and integration interfaces; model access and managed services are provided separately. Relay uses fictional data, and cited benchmark gains and enterprise pilot efficiencies cannot be directly extrapolated to other workflows.

[Source](https://developers.openai.com/blog/codex-as-a-platform)
