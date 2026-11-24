# The enterprise guide to securing coding agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The blog presents an enterprise security framework for deploying Claude Code, aimed at security and technical leaders, organized in six chapters: six questions to assess whether a coding agent is enterprise-ready, four AI-specific risks (credential leaks and permission misuse, unreviewed dependencies and extensions, data exfiltration, prompt injection), a judgment layer (alignment training, prompt-injection probes, an auto mode classifier), and a fixed boundary layer (permission rules, Bash command parsing, hooks, sandboxes and egress allowlists), with centralized policy locking via managed settings. It cites company-reported Salesforce figures (79% more merged PRs per developer and 5% fewer incidents) and references an Anthropic controlled study from August 2026 in which 1,053 paid testers caught 13.6% of dangerous commands, with auto mode intercepting 89% of those.

## Practical use

Serves as a security assessment checklist and layered-control reference before scaling coding agent deployments: it spells out SaaS-style compliance questions to ask AI vendors, criteria for requiring human approval of high-risk operations (irreversible, high cost per single mistake), permission rule precedence (deny over ask and allow), concrete configuration ideas for PreToolUse/ConfigChange hooks and sandboxes/managed settings, and a rollout path starting with a single-repo pilot.

## Evidence and limitations

The Salesforce efficiency and incident figures are company-reported results, not an independent controlled experiment, and the auto mode interception comparison comes from Anthropic's own published study, not third-party verification. Alignment training, probes, and classifiers are probabilistic controls that the blog itself says cannot guarantee risk elimination; some features (such as Enterprise Frontier Safeguards and BAA) are staged rollouts or limited to specific plans and configurations, and the piece is written for Claude Team and Enterprise users.

[Source](https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents)
