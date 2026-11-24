# Introducing Claude Ship

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The blog introduces Claude Ship (beta), composed of the generally available Code Review plus two beta components: PR Steward, which handles failed CI checks, merge conflicts, and review feedback but does not approve merges; and Claude Approvals, which decides whether a PR can be approved based on policy files in the repository. Developers can use the /ship command in Claude Code for their own PRs, while admins can configure review levels, timing, and spending caps per repository and trial in observe mode. The blog reports the Claude Code team more than doubled merged PRs from June to September with reverts down over 40%, and eligible Claude Enterprise organizations can claim at least $10,000 in credits before January 15, 2027.

## Practical use

Explains how to automate PR review, fixes, and approval with Claude Ship, including /ship usage, per-repo admin configuration (review level, spend caps, observe-mode approval policy), billing, and availability limits for evaluating adoption on team GitHub repos.

## Evidence and limitations

Information reflects the state at publication: Code Review is GA while PR Steward and Claude Approvals are beta, GitHub-only, and limited to Claude Team and Enterprise plans, excluding Zero Data Retention, HIPAA configurations, and customer-managed encryption key organizations. Merged-PR growth and revert-reduction figures are self-reported by the Claude Code team; Claude Ship uses AI and may miss bugs or security vulnerabilities, and token-based billing adds organizational cost.

[Source](https://claude.com/resources/articles/introducing-claude-ship)
