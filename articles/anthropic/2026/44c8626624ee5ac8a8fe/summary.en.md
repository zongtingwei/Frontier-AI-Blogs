---
article_id: 44c8626624ee5ac8a8fe
source_content_hash: 82ad3bb570f2a6c929d2a9d138dc6f017300328d9a54512ff175dccd52481f70
source_summary_hash: fab5b4ba7e5c61b45c1af5370c935303cc74a15014262969ad9216f1180f431c
generated_at: '2026-12-31T05:26:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: After you open a pull request, hand the follow up to Claude Code using
  /ship. Here's how to dial in your preferences
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:56+00:00'
  input_hash: 3a22cae34b26a1b26fe7d12487e181706b9cff1e6e95c050e18829bd98cd25a6
---

# A practical guide to shipping with Claude Code

This post explains how to manage PR follow-up work with Claude Ship, covering three agents (Code Review, PR Steward, Claude Approvals) and local commands: /code-review reviews branches and uncommitted changes before pushing; /ship auto-commits, opens a PR, reviews it, and can watch the PR for up to seven days to handle failing checks, conflicts, and review comments; /steward only watches an existing PR. It also describes command variants (e.g., /code-review --fix, /ship high, +bot) and how rule files are written and read, including CLAUDE.md, REVIEW.md, SKILL.md under .claude/skills/, and .claude/approvals.yml.

## Practical use

Useful for developers without admin rights who want to configure a repository themselves step by step and delegate PR follow-up chores to agents. Tables clarify which file each type of recurring issue should be written to and which tool reads it, with observe-mode policy examples and pre- and post-launch checklists.

## Evidence and limitations

The guide targets GitHub users without admin privileges, such as developers or tech leads. /ship runs locally under your identity and consumes your personal quota; watch does not start on Windows; people who can merge to the base branch can run commands locally during watch, so use it only in trusted repositories. AI may miss bugs and security issues, so existing tests, scanners, and reviews should be kept; Claude's approvals count as real approvals on GitHub, and policies using override incur Code Review billing.

[Source](https://claude.dev/blog/the-work-after-you-open-a-pr)
