# Claude on call: How Claude Tag serves as Anthropic's first responder for CI/CD failures

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-18

Anthropic's CI team engineers built an on-call agent using Claude Tag, combining a Slack channel, MCP connectors (Grafana, PagerDuty, GitHub, Kubernetes, etc.), and markdown skill files to detect, triage, fix, and hand off CI/CD failures. The company reports Claude typically publishes a first situation report within 15 minutes, gives its first evidence-based analysis a median of 14 minutes after an incident opens, and has identified root causes as fast as 4 minutes. The system logs lessons in a lessons.md file to form a self-improvement loop, and an oncall-kit is available for teams to reuse.

## Practical use

Shows how to build a CI/CD on-call agent with Claude Tag, MCP connectors, and skill files, covering detection, triage, repair, verification, and handoff. The GitHub oncall-kit can turn a team's incident history into triage playbooks, useful for engineering teams implementing their own AI on-call process.

## Evidence and limitations

Metrics (such as first analysis within 15 minutes and 8x code volume) are Anthropic's internal self-reported figures and are not independently verified; results depend on its internal toolchain and permission setup, so other teams must adapt accordingly. The blog itself notes the report format needed multiple iterations to reach readable standards.

[Source](https://claude.com/resources/articles/ai-ci-cd-on-call)
