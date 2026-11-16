---
article_id: 04754b43f0f413278728
source_content_hash: 168b41358621a47a847f34833f41191a437b99fd06aef6b637e5e9ac0d871b2a
source_summary_hash: 7a1047da2eaa333eca3b4fe4940a72991f969ad23818af096257435269b9ea8f
generated_at: '2026-11-16T11:35:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google Drive Inventory reporting now supports scheduling a daily export
  of your Drive data assets to BigQuery
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:28+00:00'
  input_hash: 0912256c48dac3bc669530a05c380d317bdeea37c32e77b803cbd885696e5da8
---

# Daily Google Drive Inventory Exports to BigQuery Enter Open Beta

The blog introduces daily exports to BigQuery for Drive Inventory reporting, alongside the existing weekly schedule, as an open beta. Administrators could analyze data classification, access, and usage to support security risk identification and compliance checks; the feature was off by default, could be enabled at the domain level, and allowed existing weekly-export customers to select Daily under “Export Schedule,” with no end-user impact.

## Practical use

The post explains how administrators could increase inventory update frequency to inspect changes in data access and classification more often.

## Evidence and limitations

A Google Cloud project required billing setup, and BigQuery storage and queries incurred costs. Eligibility at the time was limited to Enterprise Standard/Plus, Frontline Plus, Education Standard/Plus, Enterprise Essentials Plus, and Cloud Identity Premium. The post does not validate risk detection effectiveness or guarantee compliance outcomes; the open-beta status is historical information.

[Source](https://workspaceupdates.googleblog.com/2025/08/daily-exports-for-google-drive.html)
