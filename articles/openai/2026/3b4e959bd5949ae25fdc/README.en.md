# Introducing the Stateful Runtime Environment for Agents in Amazon Bedrock

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-27

OpenAI and Amazon jointly introduce the Stateful Runtime Environment running in Amazon Bedrock, powered by OpenAI models and optimized for AWS infrastructure. It addresses the problem that stateless APIs struggle to support multi-step production workflows, automatically carrying work context including memory and history, tool and workflow state, environment usage, and identity and permission boundaries. Use cases include multi-system customer service, sales operations, internal IT automation, and financial processes with approval and audit trails, and it runs within the customer's AWS environment to fit existing security and governance rules.

## Practical use

Helps AWS customers understand how the runtime reduces the burden of building agent orchestration layers themselves: state storage, tool calls, error handling, and long-running task recovery are handled by the runtime so teams can focus on business logic; useful for evaluating whether multi-step agent workflows requiring approval and audit should migrate to this environment.

## Evidence and limitations

The blog states the runtime is 'coming soon' in Amazon Bedrock and was not yet live at publication; the content is a product introduction with no pricing, performance benchmarks, or customer case data.

[Source](https://openai.com/index/introducing-the-stateful-runtime-environment-for-agents-in-amazon-bedrock)
