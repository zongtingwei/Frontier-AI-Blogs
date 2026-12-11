# Auto Permission Mode for Custom Tools in Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

The post introduced auto permission mode for custom tools, enabled by setting permission_policy to {"type": "auto"}. The server evaluates each call, allowing those judged safe, denying those judged high-risk, and asking the user when uncertain. The application still executes the tool and must check evaluated_permission on each agent.custom_tool_use event, proceeding on allow, requesting approval on ask, and skipping on deny; the latest SDK tool runners and environment workers perform this check.

## Practical use

This helps developers apply call-by-call risk-based permissions while retaining application-side execution and approval logic.

## Evidence and limitations

Auto mode was in beta for Claude Managed Agents on the Claude API, Claude Platform on AWS, and Anthropic-managed Claude Models on Google Cloud. Older SDKs could run denied calls and needed updating, while custom tools defaulted to always_allow.

[Source](https://claude.com/changelog/auto-mode-for-custom-tools)
