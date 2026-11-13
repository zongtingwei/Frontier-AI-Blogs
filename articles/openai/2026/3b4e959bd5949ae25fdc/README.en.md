# Introducing the Stateful Runtime Environment for Agents in Amazon Bedrock

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-27

The article introduces a stateful runtime environment jointly designed by OpenAI and Amazon, planned to run within customers' AWS environments and support multi-step, cross-tool agent workflows using OpenAI models. Its design carries memory and history, tool and process state, environment usage, and identity/permission boundaries across steps, reducing the burden of teams building orchestration and state management themselves; the article cites customer support, sales, internal IT, and finance workflows with approval and audit trails. The product was not yet available at the time.

## Practical use

Serves as an architecture reference for planning long-running agents, clarifying needs for state persistence, cross-tool orchestration, and permission boundaries, and the infrastructure role the runtime is intended to play.

## Evidence and limitations

This is a product design and use-case introduction without implementation details, reliability testing, performance metrics, or customer deployment results. Security and governance fit are design goals, not verified compliance guarantees.

[Source](https://openai.com/index/introducing-the-stateful-runtime-environment-for-agents-in-amazon-bedrock)
