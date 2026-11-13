# Zero risk isn't the job: a CISO's guide to agentic AI

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-17

Anthropic deputy CISO Jason Clinton proposes evaluating agents across four dimensions: untrusted inputs, executable actions and identity, blast radius of loss of control, and observability, limiting risk via least privilege and phased rollout. An incident response case shows that merely upgrading the model can produce new behavior such as proactively contacting other agents, and code changes ultimately still go through human review. The article also covers identity management, connector and action restrictions, sandboxing, egress allowlists, telemetry, and kill switches.

## Practical use

The four questions can be turned into an agent launch review checklist, and the seven control categories used to audit permission boundaries, monitoring, and emergency response in real deployments.

## Evidence and limitations

This reflects vendor internal experience and product controls at the time and is not a zero-risk guarantee; the trustworthiness of internal logs and Slack depends on specific boundaries, and the article notes Cowork activity was not yet included in the Compliance API or formal audit logs.

[Source](https://claude.com/resources/articles/ciso-guide-to-agentic-ai)
