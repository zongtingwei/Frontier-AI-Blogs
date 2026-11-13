# How ABC Legal turned every employee into a builder with Claude Managed Agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-17

The article describes how ABC Legal migrated employee-built automations to Claude Managed Agents, using Git, PR approvals, and unified configuration management for deployment, versioning, and auditing. The company reports that as of July 2026 it has over 50 production agents spanning legal document processing, finance, and operations, with labor cost reductions of up to about 50% for some tasks. For tasks with human scoring feedback, the company separates execution, feedback collection, and tuning, with a tuning agent proposing prompt or configuration changes that are applied after human approval.

## Practical use

Provides a concrete governance example for business staff building agents, including templated deployment, clear ownership, human approval, feedback loops, and per-task cost accounting.

## Evidence and limitations

Efficiency, cost, and accuracy figures are company-reported, lacking independent verification and full measurement methodology; the feedback tuning modifies prompts and configurations, not model weights, and some tasks still require human approval.

[Source](https://claude.com/resources/articles/how-abc-legal-turned-every-employee-into-a-builder-with-claude-managed-agents)
