# How Sentry built end-to-end bug fixing with Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This blog describes how Sentry extended its debugging agent Seer using Claude Managed Agents: Seer uses Claude to analyze telemetry for root cause analysis (RCA), then hands off to a Claude agent running on Managed Agents to plan a fix, modify code, and submit a PR. Anthropic reports it processes over 1 million RCAs per year and provides near-instant review for over 600,000 PRs monthly; one engineer completed the initial integration within weeks, avoiding the operational burden of building their own agent runtime and sandbox. For security, Sentry calls Claude through Vertex AI to meet data residency requirements.

## Practical use

Shows how an enterprise used a managed agent runtime to extend automated bug diagnosis all the way to mergeable pull requests, and how Vertex AI was used for data residency, as a reference for building similar debugging-to-fix workflows.

## Evidence and limitations

This is an Anthropic-published customer case; the figures (1M RCAs/year, 600K PRs/month, weeks to launch) come from Sentry's own reporting or official statements without independent verification. The post does not provide quality metrics such as PR merge rates or code correctness.

[Source](https://claude.com/customers/sentry)
