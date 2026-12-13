# More visibility and control over Claude Enterprise for security teams

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-05

The blog describes new Claude Enterprise visibility and control features for security teams: a Security Center that compares chat, Cowork, and Claude Code settings against Anthropic-recommended configurations and exports reports; generally available inference hooks (prompt hooks and pre-tool-call hooks) that send prompts and tool calls to enterprise data security tools for inspection; and centralized management via a unified admin.claude.com console supporting multiple identity providers and parent-organization roles. Additional features include an Admin API for forcing member logouts, self-serve IP allowlisting, blocking personal Claude accounts on managed devices, and running EDR sensors in detection mode (non-blocking) within Cowork's local VMs.

## Practical use

Enterprise security and IT admins can learn each feature's purpose, configuration entry point, and availability (beta or generally available) to evaluate deployment security audits, DLP policy integration, and device control.

## Evidence and limitations

Most features are in beta (Security Center, member logout, IP allowlisting, Claude Desktop admin settings, EDR integration); the Security Center only offers guidance based on Anthropic recommendations, not compliance certification or guarantees. EDR coverage applies only to users' local VMs, not cloud Cowork sessions, and sensors detect without blocking; centralized management settings cannot be undone once set.

[Source](https://claude.com/resources/articles/claude-enterprise-security-updates)
