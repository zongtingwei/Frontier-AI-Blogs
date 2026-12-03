# Claude Managed Agents for Amazon Bedrock is now available in public preview

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-02

This announcement introduces the public preview of Claude Managed Agents for Amazon Bedrock, letting Bedrock customers build autonomous agents run and managed by AWS, which handles infrastructure and data processing. Agent tools run in AgentCore Runtime sandboxes in the customer's own AWS account with one container per session; agents can mount S3 files and call MCP tools via AgentCore Gateway, with data staying in AWS and support for IAM, CloudTrail, and encryption at rest. Use cases include codebase modernization, incident management, experiment iteration, and auditing, with early customers including Above Security, Ripple, Nomura Research Institute, and KnowBe4; the service has no extra fee and is billed under existing Bedrock pricing.

## Practical use

Helps AWS enterprise users understand how to deploy long-running Claude agents within Bedrock's governance framework, distinguish between the two deployment options (this versus Claude Platform on AWS), and get started with the documentation.

## Evidence and limitations

The content is an official product announcement in public preview; customer quotes are company-reported results (e.g., a 41% model cost reduction is one customer's self-reported figure) with no independent evaluations, and early-access customer outcomes may not generalize.

[Source](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock)
