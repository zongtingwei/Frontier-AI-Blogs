---
article_id: 44c8626624ee5ac8a8fe
source_content_hash: 01824c4e8b58215ec2d987503e1f8f6be656441ae0b042406649674ad8bc6152
source_summary_hash: 1480cf3fb75b21812f18683e17babe540e38a91f187f1a82e89953b3f90fb2a8
generated_at: '2026-11-25T00:47:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an agent commonly does this follow-up work
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:48:17+00:00'
  input_hash: bf6d4e1f970c5b9dd44017864c3ade660b5ca95e102ac992d3dc3b477cceffdb
---

# A practical guide to shipping with Claude Code

The blog describes how the Claude Code team uses agents to handle follow-up work after a PR is opened—CI failures, review comments, and merge conflicts—to reduce context switching. It covers personal-level commands: /code-review checks a branch for correctness bugs, /ship automatically commits, pushes, opens a PR, reviews it, and monitors it for up to seven days (fixing checks, resolving conflicts, replying to comments), and /steward only monitors existing PRs. It also explains how to codify team rules using CLAUDE.md, REVIEW.md, and the .claude/skills/ directory, and the steps for teams to request that admins enable Code Review, PR Steward, and observe-mode approval policies.

## Practical use

Developers can try these commands on their own PRs without admin permission using the templates provided, and capture recurring issues as rule files for team review; the post includes an observe-mode decision retrospective table and a phased rollout checklist.

## Evidence and limitations

PR Steward and Claude Approvals are marked beta, while Code Review is generally available; watch uses the user's own quota, runs locally, does not start on Windows, and only monitors PRs the user opened. The blog acknowledges agents miss bugs, requires keeping existing tests, scanners, and human review, holds the invoking person responsible for changes, and notes billing-related features (ultra review, classifier, override policies) may incur costs even in observe mode.

[Source](https://claude.dev/blog/the-work-after-you-open-a-pr)
