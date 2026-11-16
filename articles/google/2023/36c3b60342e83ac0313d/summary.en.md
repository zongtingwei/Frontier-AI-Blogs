---
article_id: 36c3b60342e83ac0313d
source_content_hash: b3575786958b18b61a38a8ab24c350e589fd56bae66346fba0ff5bd85c7cd52a
source_summary_hash: a653245dfb6d48f13f8c47672d9221df42fa804e5b99a5e4077b65e2f4312f47
generated_at: '2026-11-16T11:45:11+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins can now define a duration after which their users' messages
  in Google Chat will be deleted automatically
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:45:11+00:00'
  input_hash: 1b463f2609645af7a8fa6f7cdcf2211fce0bb384b53401d7c7d6901b2e5a6a4e
---

# Custom automatic deletion periods for Google Chat messages

The blog introduces automatic deletion settings for Google Chat messages in select Google Workspace editions. Administrators can set separate periods for one-to-one conversations, group conversations, and spaces; the periods apply to messages sent while history is enabled, range from 30 days to several years, and are off by default with organizational-unit or domain configuration.

## Practical use

This can control how long messages remain visible according to organizational retention requirements and reduce conversation clutter. When combined with a Vault Retention Policy, the Vault policy takes precedence.

## Evidence and limitations

The feature is limited to the listed Google Workspace editions and does not apply to messages sent with history disabled. The blog describes the April 2023 rollout and configuration scope.

[Source](https://workspaceupdates.googleblog.com/2023/04/set-custom-time-period-for-automatically-deleting-messages-in-google-chat.html)
