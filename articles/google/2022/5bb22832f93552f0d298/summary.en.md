---
article_id: 5bb22832f93552f0d298
source_content_hash: 45dbd8c59320111031e356fa6b5a96fd7f4bf19e72b32a4467d1fee5ad128f71
source_summary_hash: f4ce5bdbf6d81ee134f1f4b8117b683cce8c8451b8023aafb9b004f4bec9e363
generated_at: '2026-11-16T11:47:12+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Starting this week, admins can configure multiple role accounts in
  the Calendar Interop Admin console
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:12+00:00'
  input_hash: feba3c794b6a266974f8aeb943aef860ec7316b471ed7e99a194413c9d824580
---

# Scaling the Calendar Interop Offering with Multiple Role Accounts

When Calendar Interop checks Microsoft Exchange user availability, a single Exchange role account can reach its limit if too many requests arrive within a period. The update lets administrators configure multiple role accounts in the Admin console to support more requests and improve operation at scale.

## Practical use

Useful for organizations using Google Calendar and Microsoft Exchange interoperability to expand capacity and reduce the impact of a single role account reaching its request limit.

## Evidence and limitations

The feature was available only to Workspace customers using Calendar Interop. Organizations using Basic authentication with Microsoft Office 365 also had to upgrade to OAuth 2.0 before October 1, 2022 to retain access.

[Source](https://workspaceupdates.googleblog.com/2022/09/scaling-our-calendar-interop-offering.html)
