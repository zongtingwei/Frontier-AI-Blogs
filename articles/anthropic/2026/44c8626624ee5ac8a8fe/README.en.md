# A practical guide to shipping with Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

The blog describes how the Claude Code team uses agents to handle follow-up work after a PR is opened—CI failures, review comments, and merge conflicts—to reduce context switching. It covers personal-level commands: /code-review checks a branch for correctness bugs, /ship automatically commits, pushes, opens a PR, reviews it, and monitors it for up to seven days (fixing checks, resolving conflicts, replying to comments), and /steward only monitors existing PRs. It also explains how to codify team rules using CLAUDE.md, REVIEW.md, and the .claude/skills/ directory, and the steps for teams to request that admins enable Code Review, PR Steward, and observe-mode approval policies.

## Practical use

Developers can try these commands on their own PRs without admin permission using the templates provided, and capture recurring issues as rule files for team review; the post includes an observe-mode decision retrospective table and a phased rollout checklist.

## Evidence and limitations

PR Steward and Claude Approvals are marked beta, while Code Review is generally available; watch uses the user's own quota, runs locally, does not start on Windows, and only monitors PRs the user opened. The blog acknowledges agents miss bugs, requires keeping existing tests, scanners, and human review, holds the invoking person responsible for changes, and notes billing-related features (ultra review, classifier, override policies) may incur costs even in observe mode.

[Source](https://claude.dev/blog/the-work-after-you-open-a-pr)
