# How CircleCI built a code validation agent with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This case study describes how CircleCI used the Claude Agent SDK to build Chunk, an autonomous AI agent that identifies and fixes CI/CD maintenance issues. Chunk operates in a closed loop: it takes a natural-language task, generates a fix, validates it via CircleCI pipelines, retries on failure, and outputs a pull request that has passed CI verification. The blog reports Smarter Testing cuts average test time by 75% (up to 97%), 90% of engineering teams use Claude Code with daily usage growing 9x, over 80% of tasks are auto-triggered, and one large enterprise customer's analysis time dropped from 14 hours to 18 minutes.

## Practical use

Shows how to build a sandbox using build environment information already present in CI config, treat pipeline validation as trust for automated fixes, and quickly integrate dev tools with the Claude Agent SDK and MCP; the metrics serve as a reference baseline for evaluating autonomous maintenance agents.

## Evidence and limitations

The data comes from a single customer case self-reported by CircleCI, with no independent evaluation or third-party verification; company-reported efficiency gains reflect their specific context and adoption pattern and may not generalize to other teams.

[Source](https://claude.com/customers/circleci)
