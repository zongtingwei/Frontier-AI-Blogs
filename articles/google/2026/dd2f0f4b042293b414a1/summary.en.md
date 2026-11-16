---
article_id: dd2f0f4b042293b414a1
source_content_hash: cd51a7703763b4f45f87aa40e304564e8cb3f3b3e74ae55b0438ae63b5985dd9
source_summary_hash: caa89c440440add412e7a58afaae29dbf5104fa29833dcde53f008a566a57d4e
generated_at: '2026-11-16T11:33:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: During the rollout, you may see different IDs for the same device in
  different locations
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:55+00:00'
  input_hash: c43423309734fef0689d7bc0df334b12a6aebef4681b268d0c03a3241506e227
---

# Google Meet hardware Device ID replacement and transition arrangements

The blog announced that a new Device ID would replace the Legacy ID for Google Meet hardware across Admin console device pages, device URLs, audit logs and BigQuery exports, bulk operations, and quality-tool filtering. New logs would use the new ID while historical logs remained unchanged; different IDs could appear for the same device during rollout, followed by a six-month compatibility period accepting both IDs in URLs, bulk uploads, the device list, and the quality tool before Legacy ID support ended.

## Practical use

Helps administrators review device inventories, bulk-update files, management links, and log-correlation workflows when planning migration to the new ID.

## Evidence and limitations

The change covered Workspace customers with Meet hardware and required no end-user action. Rollout was scheduled to start on March 23, 2026, with expected completion by April 6; the six-month compatibility period depended on actual rollout completion, which the source did not confirm.

[Source](https://workspaceupdates.googleblog.com/2026/03/new-device-id-for-google-meet-hardware.html)
