# The enterprise guide to securing coding agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

This guide for Team and Enterprise plan administrators covers how to assess and constrain coding agent risks. It provides six questions for evaluating vendors, four agent-specific risks (credential leakage, unreviewed dependencies, data exfiltration, prompt injection), plus defenses in a judgment layer (alignment training, prompt-injection probes, auto mode classifier) and a fixed-boundary layer (permission rules, Bash command parsing, hooks, sandboxes and egress allowlists). It also explains centrally locking down policies via managed settings and rolling out starting from a single-repository pilot.

## Practical use

Helps security and technical leaders evaluate coding agent vendors against a checklist, configure permission rules, sandboxes, hooks and centralized managed settings by risk type, and set human approval flows for high-risk operations listed in the guide (such as production database migrations and IAM changes).

## Evidence and limitations

Some features described (such as Enterprise Frontier Safeguards and skill/plugin scanning) are in staged rollout per the blog; Salesforce's efficiency and incident figures are company-reported, and Salesforce Ventures is an Anthropic investor. Model refusal rates and auto mode interception rates come from official tests and controlled research rather than production measurements, and cloud sessions are unavailable to organizations with zero data retention, HIPAA configurations or customer-managed keys.

[Source](https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents)
