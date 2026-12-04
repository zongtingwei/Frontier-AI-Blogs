---
article_id: c39ed457b35fe32f338a
source_content_hash: aff03ac8d8a0e4e613397c97187a912ac5bd713a0211e9d67ab0f9569c4ad971
source_summary_hash: 3d87c36239cb947f1dda9b86a1aba8fc1902439bf85ddc8222962d94b30f5d61
generated_at: '2026-12-04T12:17:12+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: 1Password fills the login or one-time code outside Claude's view, and
  access ends when the task does.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:12+00:00'
  input_hash: 4e824beaf21c3ffa89bcbff21b097a15f8115939ab1e154ddccaca7b4eaeb5b8
---

# Approve 1Password Sign-Ins for Claude Browser Tasks

The changelog states that Claude could use a user's 1Password logins during browser tasks so that work did not stall at a login screen. When Claude reached a login, 1Password showed the requested item, and the user could approve, swap, or deny it using biometrics. 1Password filled the login or one-time code outside Claude's view, and access ended when the task ended.

## Practical use

The integration reduces login interruptions while preserving item-by-item user authorization and limiting direct exposure of credentials to Claude. It was connected through Connectors in Settings.

## Evidence and limitations

This was a beta integration in Claude Desktop on macOS with Claude in Chrome, for Pro, Max, Team, and Enterprise plans. Required apps and extensions also had to be installed and configured, and an Owner or Primary Owner had to enable it first on Team and Enterprise plans.

[Source](https://claude.com/changelog/1password-for-claude)
