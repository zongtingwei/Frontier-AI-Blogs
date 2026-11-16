---
article_id: da8bdef081e8a42fa54e
source_content_hash: fd3e2fe38e11db3ec8262c9b2af456c0bd36d48eff129cfb3262a835d889a5a1
source_summary_hash: 543f384aae519bcfe1e567ceedb6b56abd5bfdcdc95fc7d0af3b63c917c62d9e
generated_at: '2026-11-16T12:49:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: after this date we’ll block new installs for unverified third-party
  apps that access Gmail data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:41+00:00'
  input_hash: be7a80a642a13cd61cd9e45da6bed55c5abc33c801dfb139a0eeeab8ca397f3a
---

# Take Action by July 8, 2019, for Third-Party Apps Accessing Gmail Data

The blog described new requirements for third-party apps that access Gmail data through G Suite APIs and OAuth2. After July 8, 2019, new users would be blocked from installing unverified apps unless administrators explicitly trusted them; users who installed them before that date could continue using them unless API access was further restricted.

## Practical use

Administrators can review unverified apps, decide which should remain available, and whitelist trusted apps through API Permissions in the Admin console to control Gmail-data access.

## Evidence and limitations

Trusting an app can allow access to restricted G Suite data within scopes consented to by users. Apps Script and App Maker apps created within the domain were excluded from this enforcement.

[Source](https://workspaceupdates.googleblog.com/2019/06/third-party-apps-gmail-data.html)
