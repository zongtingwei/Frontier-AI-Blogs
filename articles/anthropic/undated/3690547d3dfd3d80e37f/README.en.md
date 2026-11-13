# How Sentry built end-to-end bug fixing with Claude Managed Agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Sentry integrated Seer's root-cause analysis with Claude Managed Agents: diagnosis first combines source code, errors, logs, and metrics, then a coding agent plans changes, implements code, and creates a pull request for developer review and testing. The company says the managed runtime handled sandboxing and lifecycle management, letting one engineer complete the initial integration in weeks and reducing the burden of maintaining custom agent infrastructure.

## Practical use

Provides an architecture reference for extending monitoring platforms toward automated fixes: explicitly handing diagnostic context to a coding agent while keeping developers in charge of review, testing, and merging.

## Evidence and limitations

Integration speed and operational benefits are company-reported, with no fix accuracy, actual merge rates, or controlled experiments given. Creating a reviewable PR does not mean the bug is solved; the earlier Vertex AI data-residency statement does not directly cover the new managed flow.

[Source](https://claude.com/customers/sentry)
