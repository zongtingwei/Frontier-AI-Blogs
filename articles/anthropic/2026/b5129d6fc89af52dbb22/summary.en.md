---
article_id: b5129d6fc89af52dbb22
source_content_hash: c5a58d856cb45eb352f1a85059ae73f701f0999b842c09f666e7ac1cd528cdae
source_summary_hash: a236204baab1377cca985f49a5556ddb51841e473aa6adfd56e70aacbb5c93a7
generated_at: '2026-11-24T06:04:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It can review PRs, fix them, and decide what's ready to merge based
  on policies
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:41+00:00'
  input_hash: c60749942c876967f080f49b79d8d0b84b014968fb097014379d5eabd7ef9aa0
---

# Introducing Claude Ship

The blog introduces Claude Ship (beta), composed of the generally available Code Review plus two beta components: PR Steward, which handles failed CI checks, merge conflicts, and review feedback but does not approve merges; and Claude Approvals, which decides whether a PR can be approved based on policy files in the repository. Developers can use the /ship command in Claude Code for their own PRs, while admins can configure review levels, timing, and spending caps per repository and trial in observe mode. The blog reports the Claude Code team more than doubled merged PRs from June to September with reverts down over 40%, and eligible Claude Enterprise organizations can claim at least $10,000 in credits before January 15, 2027.

## Practical use

Explains how to automate PR review, fixes, and approval with Claude Ship, including /ship usage, per-repo admin configuration (review level, spend caps, observe-mode approval policy), billing, and availability limits for evaluating adoption on team GitHub repos.

## Evidence and limitations

Information reflects the state at publication: Code Review is GA while PR Steward and Claude Approvals are beta, GitHub-only, and limited to Claude Team and Enterprise plans, excluding Zero Data Retention, HIPAA configurations, and customer-managed encryption key organizations. Merged-PR growth and revert-reduction figures are self-reported by the Claude Code team; Claude Ship uses AI and may miss bugs or security vulnerabilities, and token-based billing adds organizational cost.

[Source](https://claude.com/resources/articles/introducing-claude-ship)
