# Claude on call: How Claude Tag serves as Anthropic's first responder for CI/CD failures

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-18

The article describes how Anthropic's CI team uses Claude Tag to connect Slack, monitoring tools, and code repositories, combining versioned skills, incident records, and scheduled tasks to triage alerts, investigate in parallel, verify fixes, and produce handoff reports. The team self-reports a median of 14 minutes to first evidence-grounded analysis; a general setup kit provides read-only diagnostics with escalation, actual fixes can become PRs for human review, and a separate agent with engineer permissions manages feature-flag rollouts.

## Practical use

Gives operations teams a reference for distilling troubleshooting playbooks from past incidents, continuously recording experience, and organizing handoffs, while showing different arrangements for diagnostic agents versus execution permissions.

## Evidence and limitations

Data comes from a single internal team, with no sample size or controlled comparison, so general incident-recovery benefits cannot be inferred; the authors acknowledge initial judgments may be wrong and merged fixes still require human approval.

[Source](https://claude.com/resources/articles/ai-ci-cd-on-call)
