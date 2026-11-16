---
article_id: a2f211346e24eda9c6b6
source_content_hash: f3acc097692a7aa71351ab1f6b87ed5ecf8ea8ba4a16e148246b844815f414e2
source_summary_hash: 3c554a82b723016903ce75c5da651ec948ea3d8f277f98aa4a3eb1800b6ff9c0
generated_at: '2026-11-16T13:13:00+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When auto-provisioning is enabled for a supported third-party application
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:01+00:00'
  input_hash: b2fbfe2c7188d2d01013e664459d8bcc4ce4f7e0b7c19ff147741bf903464241
---

# Auto-provision users for Hootsuite, Huddle, and OfficeSpace

The blog announced auto-provisioning support for Hootsuite, Huddle, and OfficeSpace. When enabled for a supported third-party application, users created, modified, or deleted in G Suite were automatically added, edited, or deleted there as well, reducing the administrative overhead of managing accounts across SaaS applications. The feature was off by default and could be enabled at the organizational-unit level.

## Practical use

Useful for administrators who want to synchronize third-party SaaS account lifecycles and reduce duplicate user-management work.

## Evidence and limitations

The feature was for administrators, with no end-user action required. The source gives no synchronization delay, error-handling, or permission details, and edition-specific limits applied to the number of supported applications.

[Source](https://workspaceupdates.googleblog.com/2019/05/automatically-provision-users-hootsuite-huddle-officespace.html)
