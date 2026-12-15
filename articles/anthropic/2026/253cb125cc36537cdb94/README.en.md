# Don't let infrastructure slow down your agent build

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-14

Anthropic's forward deployed engineers say enterprise agent project delays mostly stem from data, access permissions, and infrastructure rather than the agents themselves: 14 of 15 engineers surveyed said the infrastructure they needed wasn't ready at kickoff, with one project spending roughly five months just on data access. Using a manufacturing accounts payable invoice exception-handling agent as an example, the article lists the components required for production readiness: backend access and capacity, test case schemas and data ingestion, an MCP gateway, agent runtime, observability platform, evaluation harness, and release CI/CD pipeline. It details the consequences of missing each component, a first-week request checklist, responsibility assignments, and cases such as prototyping where the full infrastructure stack can be skipped.

## Practical use

Useful for planning first-week infrastructure requests, cross-team responsibility division, and evaluation setup for enterprise agent projects, so gaps don't surface only at first evaluation. The tables and self-check questions can serve directly as a project kickoff checklist.

## Evidence and limitations

Based on Anthropic's deployment team experience and self-reported survey data from 15 engineers; it is practical advice rather than systematic empirical research. It does not cover security and compliance details, and implementation varies by organization.

[Source](https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build)
