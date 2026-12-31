# A practical guide to shipping with Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

This post explains how to manage PR follow-up work with Claude Ship, covering three agents (Code Review, PR Steward, Claude Approvals) and local commands: /code-review reviews branches and uncommitted changes before pushing; /ship auto-commits, opens a PR, reviews it, and can watch the PR for up to seven days to handle failing checks, conflicts, and review comments; /steward only watches an existing PR. It also describes command variants (e.g., /code-review --fix, /ship high, +bot) and how rule files are written and read, including CLAUDE.md, REVIEW.md, SKILL.md under .claude/skills/, and .claude/approvals.yml.

## Practical use

Useful for developers without admin rights who want to configure a repository themselves step by step and delegate PR follow-up chores to agents. Tables clarify which file each type of recurring issue should be written to and which tool reads it, with observe-mode policy examples and pre- and post-launch checklists.

## Evidence and limitations

The guide targets GitHub users without admin privileges, such as developers or tech leads. /ship runs locally under your identity and consumes your personal quota; watch does not start on Windows; people who can merge to the base branch can run commands locally during watch, so use it only in trusted repositories. AI may miss bugs and security issues, so existing tests, scanners, and reviews should be kept; Claude's approvals count as real approvals on GitHub, and policies using override incur Code Review billing.

[Source](https://claude.dev/blog/the-work-after-you-open-a-pr)
