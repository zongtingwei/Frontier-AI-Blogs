---
article_id: 34b2721cc5c5a18ddc09
source_content_hash: 4206ae58b586297d1fe37e98168a66a9203276a1a394b63af572bc81886184a4
source_summary_hash: 56ae972dcf69c2a2b1619993dfd8260c19e84d1f0e529fece7715203569c70e9
generated_at: '2026-11-16T11:47:19+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In the Alert Center, admins will now be notified of select critical
  and sensitive changes made to their Google Workspace configurations
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:19+00:00'
  input_hash: 624e95c3f16465c9d53b491f08dc71b4bf467505c4ccc184053dfa19f916d558
---

# New Security Alerts for Highly Sensitive Google Workspace Changes

The blog says that the Alert Center will notify administrators about selected audit-log events, including primary administrator changes, additions, updates, or deletions of third-party SSO profiles, and super administrator password resets. Administrators and super administrators receive email notifications with key event information and can use the security investigation tool for follow-up.

## Practical use

Useful for detecting high-risk configuration changes and shortening the path from an alert to an administrative investigation.

## Evidence and limitations

Alerts and associated emails were enabled by default and could not be turned off; at the time, coverage was limited to the listed events, with more high-risk actions planned later.

[Source](https://workspaceupdates.googleblog.com/2022/06/security-alerts-for-sensitive-workspace-configurations.html)
