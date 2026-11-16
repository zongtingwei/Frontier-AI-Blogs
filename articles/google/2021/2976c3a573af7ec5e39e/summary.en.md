---
article_id: 2976c3a573af7ec5e39e
source_content_hash: 65959c75a2b60146f311a6447534feb1e8c76109a415d9951df83d39144d929c
source_summary_hash: 73f51b1658ebde985ca7cab2d87d904bd0b8b4401f3fa1c1547236a54ad94742
generated_at: '2026-11-16T13:13:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re adding the ability for admins to manually block or unblock
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:35+00:00'
  input_hash: 7845f972c8e474a20a6dea97429c1c8d563a334c326fcd3efd09842e4a2bd568
---

# Basic Mobile Management Adds Device Blocking

Administrators can manually block or unblock mobile apps from accessing organizational Google Workspace data on Android and iOS devices using basic mobile management. Supported editions can automate these actions with device-management rules. Previously, basic management could wipe an account or delete a device from inventory but could not block app access as advanced management could. A blocked device signs the user out of Google Workspace mobile apps and shows an administrator-contact message on another sign-in attempt.

## Practical use

Administrators can block a specific device when access must be revoked because of a security concern, loss, or other immediate event.

## Evidence and limitations

Basic management supports per-device action only; unlike advanced management, it cannot proactively block devices through the Require Admin Approval setting. The blog listed support for the specified Workspace Business, Essentials, and Enterprise editions and G Suite Basic, Business, Education, Enterprise for Education, and Nonprofits.

[Source](https://workspaceupdates.googleblog.com/2021/01/block-devices-basic-mobile-management.html)
