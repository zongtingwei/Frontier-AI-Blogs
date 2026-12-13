# How ABC Legal turned every employee into a builder with Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-17

ABC Legal, a US legal document service company, rolled out Claude Enterprise to its roughly 1,100 employees under CTO Brandon Fuller and then adopted Claude Managed Agents, defining agents as configuration and prompt code in git repos deployed, reviewed, and rolled back via pull requests. The company trained 15 non-developer steering committee members with Claude Code, and all built working agents within a week, with about 50+ agents live within a month. As of July 2026, the company reports 50+ agents in production covering service of process, eFiling rejection diagnostics, attorney scheduling, and financial AR reconciliation, with related manual task costs cut by roughly 50% and about 310 employees using Claude daily.

## Practical use

Demonstrates an enterprise approach to managing an agent fleet: everything as code, PRs as the control plane, human review before automation, harvester-tuner feedback loops, and measuring each agent by value-to-cost ratio—directly applicable to non-developer teams building production automation.

## Evidence and limitations

The efficiency and cost figures are company-reported by ABC Legal and not independently audited; results depend on its business structure and early deployment experience. Claude Managed Agents was still in an early stage at the time, and features and pricing may change as the platform evolves.

[Source](https://claude.com/resources/articles/how-abc-legal-turned-every-employee-into-a-builder-with-claude-managed-agents)
