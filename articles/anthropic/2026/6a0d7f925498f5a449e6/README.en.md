# Our PRs doubled every 45 days. Here's how code review kept up.

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

Anthropic reports that from June to October 2026 its PR volume roughly doubled every 45 days, supported by two systems: Claude Approvals, a deterministic approval-policy system, and Code Review, optimized using an evaluation set built from 12 months of historical incidents, reverts, and public issues. Per official figures, the revert rate fell by about two-thirds, landed changes grew more than sevenfold, and by early November 96% of changes merged with one or fewer human approvals, with roughly a third receiving no human review at all. The system also includes a PR Steward tool for handling merge conflicts and test failures, plus a daily feedback loop monitoring metrics to tune the risk classifier.

## Practical use

Shows an engineering workflow that builds evaluation sets from outcome data (incidents, reverts, canary failures) and uses risk-based tiering to decide human approval levels, including nested per-folder/per-project policies, conditions for zero-human approval, and lessons on building team trust—useful for designing AI-assisted code review pipelines.

## Evidence and limitations

The data are Anthropic's self-reported internal metrics and blog figures, not independently verified; the claim that Code Review 'catches nearly 80% of real incidents' refers to its own evaluation set. Results apply to its specific codebase and product shape, and the authors note a unified cross-product risk classifier is not feasible—policies must be customized per project.

[Source](https://claude.dev/blog/our-prs-doubled-every-45-days)
