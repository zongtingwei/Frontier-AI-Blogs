# Running Codex safely at OpenAI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-08

The post describes how OpenAI deploys the Codex coding agent internally with safety controls: sandboxes define execution boundaries with approval policies deciding when human confirmation is needed; network policies allow only expected destinations and block unknown domains; and credentials are stored in the OS keyring and bound to the ChatGPT enterprise workspace. Cloud-hosted configuration, macOS managed preferences, and local requirements files enforce a unified baseline, and OpenTelemetry exports agent logs for analysis by a compliance platform and an AI security triage agent.

## Practical use

Offers security teams and enterprises a reference model for governing agent-based tool deployments, covering sandbox-plus-approval combinations, network access restrictions, credential identity management, and audit use of agent-native logs.

## Evidence and limitations

The content is OpenAI describing its own deployment practices; availability of some capabilities (such as Auto-review mode and compliance-platform logs) varies by product and subscription tier. The post provides no quantitative assessment of security outcomes.

[Source](https://openai.com/index/running-codex-safely)
