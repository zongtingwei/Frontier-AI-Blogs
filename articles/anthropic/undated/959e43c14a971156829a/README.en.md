# Spotify cuts migration time by 90% with Claude Agent SDK

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Spotify integrated the Claude Agent SDK into Fleet Management to drive cross-repository code migrations from natural language, covering Java type conversions, framework upgrades, and dependency-aware configuration changes. Agents run formatting, static checks, builds, and tests before submitting pull requests, and engineers can launch tasks via versioned prompts or Slack. The company reports over 650 agent-generated pull requests merged into production per month and migration engineering time reduced by up to 90%.

## Practical use

Useful for platform teams with large codebases, especially how component standardization, clear ownership, versioned prompts, and automated verification can slot semantic migrations into existing engineering workflows.

## Evidence and limitations

Efficiency and merge counts are company self-reports without a unified task sample, full statistical methodology, or defect rates; the up-to-90% figure does not apply to all migrations. Deeper CI integration and macOS/iOS expansion remain future plans.

[Source](https://claude.com/customers/spotify)
