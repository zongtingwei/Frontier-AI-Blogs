# Introducing Claude Ship

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The post introduces Claude Ship (beta), composed of the generally available Code Review plus two beta components, PR Steward and Claude Approvals, covering review, fixes, and policy-based approval decisions per repository policy files. PR Steward handles failing CI, merge conflicts, and review feedback but does not approve or merge PRs. Developers can try it via the /ship command in Claude Code, and teams can configure review level, spend limits, and observe mode per repository; Anthropic reports its Claude Code team more than doubled merged PRs from June to September with regressions down over 40%.

## Practical use

Readers learn the division of labor among the three components, configuration options (repo-level review level, spend limits, observe mode), and billing, useful for evaluating automated PR workflows on GitHub repos. Eligible Claude Enterprise organizations can claim at least $10,000 in credits to be used within 30 days of claiming (claim deadline January 15, 2027).

## Evidence and limitations

PR Steward and Claude Approvals were beta at publication; the product supports only GitHub repos and is unavailable to organizations with Zero Data Retention, HIPAA configurations, or customer-managed encryption keys. The efficiency figures are Anthropic self-reported and limited to its own Claude Code team; Anthropic notes AI review may miss bugs or security vulnerabilities, and customer feedback is self-reported without independent verification.

[Source](https://claude.com/resources/articles/introducing-claude-ship)
