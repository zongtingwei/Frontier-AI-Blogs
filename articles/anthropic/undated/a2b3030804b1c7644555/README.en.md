# Rakuten accelerates development with Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Rakuten uses Claude Code for testing, development, review, refactoring, and documentation, and scales engineering throughput through parallel sessions. One vLLM case completed a specific activation-vector extraction method over a seven-hour run with occasional human guidance, achieving 99.9% numerical accuracy relative to a reference method; the team also self-reported average time-to-market for new features falling from 24 working days to five days. The company also uses Claude Managed Agents to deploy dedicated agents for product, sales, marketing, and finance.

## Practical use

Provides a reference for restructuring enterprise development workflows, especially parallel task allocation, test-assisted development, codebase-context guidance, and delegating multi-hour tasks to a coding assistant.

## Evidence and limitations

The 99.9% figure refers to numerical accuracy of one implementation versus a reference method, not correctness of all code changes, and the seven-hour task still required occasional human guidance. Efficiency metrics are company self-reported, and the multi-session agent project was still under construction at the time.

[Source](https://claude.com/customers/rakuten)
