---
article_id: b5129d6fc89af52dbb22
source_content_hash: c5a58d856cb45eb352f1a85059ae73f701f0999b842c09f666e7ac1cd528cdae
source_summary_hash: 45d9efca6207502247853c7cdfe0109c2f4f2c396c273d2bbd9754cb72bbe4dd
generated_at: '2026-12-31T05:26:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It can review PRs, fix them, and decide what's ready to merge based
  on policies
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:54+00:00'
  input_hash: 6888b4dc5f672e74f3fed194a3b4cb27b20a0cf3e2bcb7bb2abe2e1b8af0c997
---

# Introducing Claude Ship

Anthropic introduces Claude Ship (beta), comprising generally available Code Review, the new PR Steward, and Claude Approvals, covering PR review, fixing, and merge approval decisions. PR Steward handles failed CI checks, merge conflicts, and review feedback but does not approve merges; Claude Approvals decides mergeability based on policy files in the repository, with observe-only mode recommended for initial rollout. Developers can run /ship in Claude Code, and admins can enable it per repository with review levels and spending caps.

## Practical use

Learn how to speed up PR workflows via the /ship command or per-repo configuration, including concrete steps for setting review levels, spending limits, and trialing approval policies in observe mode.

## Evidence and limitations

PR Steward and Claude Approvals are beta and GitHub-only, available on Team and Enterprise plans but not for Zero Data Retention, HIPAA, or customer-managed encryption key configurations; token-based billing adds cost. As an AI tool it may miss bugs or security vulnerabilities, and the claims of doubled merged PRs and over 40% fewer reverts are Claude Code team self-reported figures.

[Source](https://claude.com/resources/articles/introducing-claude-ship)
