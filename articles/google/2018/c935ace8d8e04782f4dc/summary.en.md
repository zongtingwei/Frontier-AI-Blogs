---
article_id: c935ace8d8e04782f4dc
source_content_hash: d4f8af5fd9660d6bd43f8d35b4456af965b4b3afb48a4a5baa3d4eb1e53551d4
source_summary_hash: 45bd41b387c53ddb6d0b5380673006702d3665d31667e6ebed36712e55ff7291
generated_at: '2026-11-16T13:13:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Today, we’re introducing data export, a new feature to make it even
  easier to export and download a copy of your data securely
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:30+00:00'
  input_hash: 1d5fd52cfd4bcd55b20e49b076e8c7a075d85c600cd6c2cd38caddcb6f665582
---

# Export All G Suite Data in One Step

G Suite introduced Data Export, allowing super administrators to export data for all users from core services such as Gmail, Google Contacts, and Google Docs. After completion, administrators receive an email linking to an archive in Google Cloud Storage, where the data can be downloaded in several formats and remains available for 30 days. Requests require a super administrator account created more than 30 days earlier and 2-step verification; other domain administrators are notified and the event is recorded in audit logs. Domains with more than 1,000 users have the feature disabled by default and must contact Google Cloud Support to enable it temporarily.

## Practical use

Useful for organization-wide migration, compliance archiving, disaster recovery, or centralized backup of G Suite data.

## Evidence and limitations

Only super administrators can initiate and access the organization archive. Domains with more than 1,000 users must contact Google Cloud Support to enable the feature temporarily, and archives are permanently deleted after 30 days. The post describes the G Suite feature and rollout conditions at that time.

[Source](https://workspaceupdates.googleblog.com/2018/05/export-all-your-g-suite-data-in-one-step.html)
