# How Capitec uses Claude to safely serve 26 million bank clients

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

South Africa's Capitec Bank rebuilt its systems on AWS and deployed Claude via Amazon Bedrock to access 600 Amazon Aurora PostgreSQL production databases, protected by guardrails such as read/write separation, read-only replicas, and a self-built cost-checking agent; the bank reports no AI-caused incidents to date. Its Capitec Pulse service, built on Claude Haiku and Sonnet, predicts call reasons before connection, with officially reported call-center handling time down about 30% and customer satisfaction up about 35%. On the engineering side, one engineer rebuilt online banking to employee-trial stage in four months with Claude Code, with commit volume up roughly tenfold and Claude screening each submission—about half of failing code was rejected.

## Practical use

Shows how a large bank deploys AI in production: asset-protection-first architecture (read/write separation, read-only queries, cost agent), a code review workflow, and prototype-driven collaboration replacing requirements documents—a concrete reference for AI adoption in finance.

## Evidence and limitations

The figures are self-reported results from Capitec and Anthropic case studies; efficiency and satisfaction gains are not independently verified. Dates (such as a November 2026 launch) are as stated in the case report, and implementation details depend on its AWS architecture and cannot be assumed transferable to other organizations.

[Source](https://claude.com/customers/capitec)
