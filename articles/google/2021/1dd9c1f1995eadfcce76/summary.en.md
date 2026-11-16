---
article_id: 1dd9c1f1995eadfcce76
source_content_hash: bb9b27be818ed9d037c7c5e9a7682d81828be1635733d59a06d732f75941ba68
source_summary_hash: ca1a6ff3fa1a04dcc925231ba799a3a4f09076439fdf1042e411d4450407a7ab
generated_at: '2026-11-16T12:45:56+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When selected, all third-party apps are denied access to Workspace
  and end user data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:56+00:00'
  input_hash: ab29ef12c89736ceaea2feb025ccf435a66d1e04b5a5b635da4e88b47badc12a
---

# New setting can block third-party API access to Workspace data

The blog introduces a setting that blocks all third-party API access to Google Workspace and end-user data. When enabled, all OAuth 2.0 scopes are denied, users cannot use Workspace accounts to sign in to third-party apps or websites, and unauthorized apps produce an authorization error.

## Practical use

Admins can block third-party applications that do not meet security policy requirements, reducing requests for sensitive information such as login or email scopes.

## Evidence and limitations

The feature is off by default and may disrupt legitimate integrations and account sign-ins. The blog says it was available at that time to all Workspace and G Suite Basic and Business customers.

[Source](https://workspaceupdates.googleblog.com/2021/04/restrict-third-party-api-access-to-sensitive-data-with-new-admin-setting.html)
