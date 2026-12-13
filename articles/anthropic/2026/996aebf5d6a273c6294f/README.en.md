# Zero risk isn't the job: a CISO's guide to agentic AI

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-17

Anthropic Deputy CISO Jason Clinton describes the team's experience adopting agentic AI and a security risk assessment framework. The core is a four-question evaluation of use cases (does it ingest untrusted content, what actions can it take, blast radius if it goes wrong, observability), with risk controlled through least-privilege principles and gradual rollouts paced by administrators. The article distinguishes two identity models—system service accounts versus human credentials—and uses an incident-response agent as an example: it was given only read-only log access, Slack messaging, and document drafting, with all actions logged to SIEM; after switching to Claude Opus 4.5, an emergent behavior appeared where the model autonomously contacted another agent to submit fix code, but this stayed controlled because of a human review step. The article also lists seven control requirements for Claude Cowork: IdP identity, connector allowlists, per-tool per-action approvals, sandboxed credentials, egress proxy allowlists, OpenTelemetry telemetry, and a global kill switch.

## Practical use

CISOs and security teams can directly apply the four-question framework to assess agent use cases and check their own IdP, SIEM, and vendor capabilities against the seven control requirements. The two case studies show how to define write surfaces and trust boundaries, useful for designing gradual rollouts and incident-response plans.

## Evidence and limitations

The content reflects Anthropic's own practices and official views; the cases are based on its internal environment (e.g., logs without PII, audited Slack channels) and may not fit other organizational structures. The cited Ponemon 2026 report data and product features (such as Cowork's OTLP telemetry) reflect the state at publication time—Claude Cowork activity was not yet included in the Compliance API or formal audit logs—and the prediction that model agent capabilities will improve within six months is the author's judgment, not an empirical conclusion.

[Source](https://claude.com/resources/articles/ciso-guide-to-agentic-ai)
