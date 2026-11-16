---
article_id: ad72975febfb68aa92ea
source_content_hash: ce275ee5b0ce84b48a68f35adfe58787c801ea6e669138d96bd51abc00f18e17
source_summary_hash: d855bdb074c52acf9f449d5656d33660be0e0cf0a05ace2c16f3f9b37edf8f73
generated_at: '2026-11-16T12:56:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we have created a new privilege called ‘User Security Management’ that
  allows delegated admins
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:43+00:00'
  input_hash: 95eecd76dcadb6f779234041f595fd367d0290846781157cda37bf967d0d50d5
---

# New “User Security Management” Privilege for Delegated Admins

The blog introduces a new privilege called “User Security Management.” For a specific user, delegated admins can enforce or disable two-step verification, disable the Login Challenge for 10 minutes, retrieve or revoke application-specific passwords, and retrieve or revoke 3-legged OAuth (3LO) tokens. Delegated admins who already had the Users privilege and could disable two-step verification automatically receive this privilege; new custom roles can select either privilege or both.

## Practical use

It lets organizations delegate selected user-security actions to non-super admins without granting full super-admin access.

## Evidence and limitations

This is an official report about Google Apps administration at the time. It lists Rapid release and Scheduled release, without describing additional edition differences.

[Source](https://workspaceupdates.googleblog.com/2014/07/new-user-security-management-privilege_17.html)
