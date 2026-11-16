---
article_id: b2109a8285e8f8ccc928
source_content_hash: ca11698254753129683c8d4330949c49bb73d46a831e6f8e636aae52d29924e9
source_summary_hash: 76cd2d01dd5f7acea22bd7e1a733bbc5f4694f6ddff26862927e8b5baaafcf5e
generated_at: '2026-11-16T11:47:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re introducing new API functionality which allows you to automate
  the process of finding conflicting accounts
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:27+00:00'
  input_hash: 22aa40c658427bc97f26affe3af58e80f534064fc468229046696c3e39fb0ffa
---

# Migrate Unmanaged Accounts with the UserInvitation API

The blog introduces new UserInvitation API functionality for automatically finding unmanaged Google accounts that conflict with an organization’s domain and inviting users to convert them into managed Google Workspace accounts. Administrators can still use the Transfer Tool manually; after accepting, users grant administrators access to their data and account management, while declining requires renaming the account.

## Practical use

Useful for administrators and developers who need to identify, invite, and remediate unmanaged accounts programmatically according to organizational rules.

## Evidence and limitations

This is a July 2022 official report. Availability was limited to the listed Google Workspace and Cloud Identity editions; Essentials, certain education editions, Frontline, Nonprofits, and legacy G Suite Basic/Business were excluded.

[Source](https://workspaceupdates.googleblog.com/2022/07/userinvitation-api-unmanaged-accounts.html)
