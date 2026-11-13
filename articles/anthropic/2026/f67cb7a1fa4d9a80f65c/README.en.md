# Inference hooks: inline data loss prevention for Claude Enterprise

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-05

This article describes inference hooks, then in testing for Claude Enterprise customers, which let an enterprise security server allow or block prompts and tool-returned content before it reaches the model. Requests are submitted for inspection over signed WebSocket connections, with organization-level configuration covering chat, Claude Code, Cowork, and tool content returned via MCP, skills, and plugins. Deployment options include an observe-only shadow mode, role exclusions, percentage-based rollout, and timeout and failure policy settings.

## Practical use

Provides an architectural reference for enterprises integrating existing DLP checks into model call flows, and shows how phased rollouts and failure policies can control deployment.

## Evidence and limitations

The article describes a beta feature of the time and provides no data on interception accuracy, miss rates, or latency. Actual policy judgments rest with the enterprise security server, so complete elimination of sensitive data leakage cannot be assumed.

[Source](https://claude.com/resources/articles/claude-enterprise-inference-hooks)
