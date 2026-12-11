---
article_id: 1a97b11b46b9bf03d9dc
source_content_hash: ec50c08c0ee167d1fce562c81641ed08e9883d91b99a3736e34f7c2f93790c24
source_summary_hash: 852e160a6eadd257743cbb0d4793b9bff7468a7dbbdc1c5f390aab61db990a2e
generated_at: '2026-12-11T03:01:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Owners on Team and Enterprise plans can now choose which GitHub organizations
  and personal accounts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:05+00:00'
  input_hash: b18d1a84f715452b3b69754a11195f11fe0333d79863cdd48a8957d973bd3ab9
---

# Owners Can Limit Linked GitHub Accounts in Claude Code on the Web

The post introduced controls allowing Owners on Team and Enterprise plans to choose which GitHub organizations and personal accounts can link to their Claude organization. Only permitted accounts can then be linked for Claude Code on the web. The setting is enabled under Organization settings > Git providers, with further details in the Claude Code release notes.

## Practical use

This helps organizations enforce an allowlist for GitHub identities and narrow account linking for Claude Code on the web.

## Evidence and limitations

The setting was off by default and required an Owner to enable it; the post specifically addressed account linking for Claude Code on the web.

[Source](https://claude.com/changelog/github-org-link-limits)
