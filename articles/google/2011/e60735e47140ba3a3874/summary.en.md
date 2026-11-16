---
article_id: e60735e47140ba3a3874
source_content_hash: 3894d4a81395eca9f656474e2a266c6da7ff6c7452000f5a01c2a7b99b659079
source_summary_hash: 8430522af9f33a54dd996e536265049afec8ef5ab6cde1326aca3f54aefff570
generated_at: '2026-11-16T13:00:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Please note that this change only affects new passwords and password
  resets, not any existing passwords.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:00:14+00:00'
  input_hash: ce96c935190a9895dbccf3c97253b34fbf62c74d8378aca5efcc25fdbc764926
---

# New Eight-Character Minimum Password Requirement for Google Apps

The blog introduces a new minimum password length for Google Apps domains: when administrators manage user passwords in the Control Panel, the minimum increases from 6 to 8 characters. The change affects only new passwords and password resets, not existing passwords; domains using Single Sign-On are unaffected. With password synchronization, users are unaffected if the system sends hashed passwords, while systems sending plain-text passwords are affected and are not recommended by the source.

## Practical use

Useful for checking administrator password policies, reset workflows, and whether a password-synchronization system met the historical minimum-length and transmission requirements.

## Evidence and limitations

The source does not specify stronger password-policy rules or a particular hashing scheme; the impact depends on the domain’s authentication and password-synchronization setup.

[Source](https://workspaceupdates.googleblog.com/2011/03/new-minimum-password-length-requirement.html)
