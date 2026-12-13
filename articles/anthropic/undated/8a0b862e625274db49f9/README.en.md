# How Delivery Hero's agent merges 100+ pull requests a day with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

A case-study blog describes how Delivery Hero built a unified AI platform on Claude via Google Cloud, using a LiteLLM proxy to give thousands of engineers model choice, and an autonomous software delivery agent called Herogen with Claude Opus 4.5 as the primary coding model. The company reports Herogen merges more than 100 PRs per day (about 9% of all PRs) with an 85% ticket success rate, most requiring zero to one developer interaction, and that cross-repository changes across hundreds of codebases now take minutes instead of days. Changes are first reviewed by a panel of Claude and Gemini agent reviewers before final human sign-off.

## Practical use

Shows how a large distributed engineering organization standardizes AI model access across a multi-cloud tooling environment, and details an autonomous coding agent's architecture for Jira ticket intake, coding, testing, and PR submission, including multi-model cross-review—useful as a reference for enterprise agent workflows.

## Evidence and limitations

The metrics are company-reported customer case-study figures, not independently audited, and results are tied to Delivery Hero's specific codebases and workflows, so they may not replicate elsewhere. Targets such as having agents complete one-fifth of PRs by 2026 are plans, not achieved results.

[Source](https://claude.com/customers/delivery-hero)
