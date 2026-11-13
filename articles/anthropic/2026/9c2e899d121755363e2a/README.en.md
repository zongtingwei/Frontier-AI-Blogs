# Claude Security now scans continuously and tracks fixes

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-21

The article describes a Claude Security update, then in public beta for Claude Enterprise, that first establishes a deep-scan baseline and then scans periodically according to the risk and complexity of code changes, closing findings once fixes land and reopening them when issues recur. Multi-repo projects, a team knowledge base, and editable threat models are used to judge risk in the context of the deployment environment, and each finding includes a severity rating and an explanation of attack reachability. APIs, webhooks, MCP, and role-based permission controls support integrating findings handling into existing engineering workflows.

## Practical use

It gives security teams concrete checkpoints for evaluating continuous vulnerability management, including cross-service analysis, environment context, fix-status verification, and integration with development tools and permission systems.

## Evidence and limitations

Finding counts and customer feedback are officially disclosed, with no false-positive or false-negative rates or independent verification provided. Automatically marking fixes is not a complete security guarantee, and the beta scope and offers applied only to the period and conditions described.

[Source](https://claude.com/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes)
