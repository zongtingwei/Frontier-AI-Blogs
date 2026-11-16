---
article_id: 94945fb3c65d8f590762
source_content_hash: f908f62fb9e3b032c0fc36d253f88020e39d971fb43eca6cd64bfaeed674bf10
source_summary_hash: a47f063da08c38a7e600ea8424eff9144f21f7a413d67bee980a0278f91f2dfa
generated_at: '2026-11-16T12:52:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: G Suite admins can manage permissions that Android apps request at
  runtime
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:52:35+00:00'
  input_hash: 3d83fde859a7429a4178fd0aeffe8feee657510514f62541b555bf4090ca8869
---

# Manage Android Runtime Permissions with Google Mobile Management

The blog introduces G Suite controls for Android app runtime permissions. Administrators can automatically allow, automatically deny, or prompt users for permissions across apps, and can set app-specific restrictions in whitelisted app configuration, with the app-specific setting taking priority. The feature applies only to work profiles or company-owned devices; runtime permission requests require Android 6.0 or later and apps targeting API level 23 or later.

## Practical use

Administrators can apply organizational policies to sensitive access such as location, contacts, calendar, microphone, and storage.

## Evidence and limitations

The article describes a historical G Suite feature. Apps that do not meet the Android version or target API requirements will not request runtime permissions, and the app-specific control may be unavailable.

[Source](https://workspaceupdates.googleblog.com/2018/02/manage-app-runtime-permissions.html)
