# Running Codex safely at OpenAI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-08

OpenAI describes how it safely deploys the Codex coding agent internally: sandboxes define write and network boundaries, approval policies require human confirmation for out-of-bounds or high-risk actions, and an Auto-review mode auto-approves low-risk requests. Network access is restricted by managed policies to expected destinations, credentials are stored in the system keychain and bound to enterprise workspaces, and OpenTelemetry logs export prompts, approval decisions, tool executions, and network proxy events for analysis by compliance platforms and an internal AI security triage agent.

## Practical use

Provides concrete controls for managing coding agents in enterprise environments — sandboxes, approval policies, network allowlists, credential management, and agent-native telemetry — and shows how logs can distinguish expected behavior, mistakes, and security incidents needing escalation.

## Evidence and limitations

The content is OpenAI's own account of its internal deployment practices, an official report rather than an independent audit; specific configuration details are in the official configuration docs, and the setup is not a general-purpose security solution.

[Source](https://openai.com/index/running-codex-safely)
