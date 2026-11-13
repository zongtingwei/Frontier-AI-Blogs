# How an Anthropic BDR in Japan runs his day with Claude Managed Agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-16

The article follows a Japan-based business development representative whose Nakama agent fleet handles lead routing and qualification, bilingual email drafting, CRM updates, and post-meeting follow-ups, coordinated by an orchestrator maintaining instructions and shared memory. He migrated the prototype into Claude Managed Agents (then in beta), used Claude Tag to handle exceptions, and controlled the workflow with version management, limited permissions, and human review; converting task-level human time, his weekly logs correspond to roughly 60 hours of work.

## Practical use

Provides a reference for decomposing and deploying sales workflows: single-responsibility agents, shared lessons from modifications, centralized version management, and choosing models by task difficulty so complex judgments escalate to stronger models or humans.

## Evidence and limitations

This is an internal employee's individual case. The 60 hours is an estimate of human-equivalent time for tasks already handled, not a measured actual weekly time reduction from controlled comparison; error rates, total costs, and customer outcomes are not disclosed.

[Source](https://claude.com/resources/articles/how-an-anthropic-japan-business-development-representative-runs-his-day)
