# How Delivery Hero's agent merges 100+ pull requests a day with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

A case study of Delivery Hero's Herogen agent, which unifies model access via Google Cloud and LiteLLM and uses Claude Opus 4.5 as its primary coding model. The agent takes Jira tasks, writes code, and iteratively tests, with code reviewed by multiple models and a final human check before delivery. The company reports the agent merges over 100 pull requests daily—about 9% of total volume—with an 85% task-assignment success rate; the article also covers its use for cross-repository maintenance and Claude Code's role in exploratory development.

## Practical use

Offers practical reference for large engineering organizations designing a unified model gateway, task agents, multi-model review, and human acceptance workflows, especially for cross-repository configuration updates and refactoring.

## Evidence and limitations

Efficiency and success rates are company-reported with no independent evaluation or full task-difficulty distribution provided; merge counts do not equate to code quality, and scaled deployment and follow-up integration features were plans at the time.

[Source](https://claude.com/customers/delivery-hero)
