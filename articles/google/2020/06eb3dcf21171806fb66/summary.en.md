---
article_id: 06eb3dcf21171806fb66
source_content_hash: 86cbefb4e8f7ababd0c5df97ac4114613a9d83bb694f73a72d0186e9987be870
source_summary_hash: 8ef5b2a8bd4db28799dbdb9247fbd12b7c6bbd3c7ea1d21289e33635fa5376c7
generated_at: '2026-11-16T12:48:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The new group-based policy system is the same one used in
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:34+00:00'
  input_hash: d24a6efca8cee05e16a31d86ed7cf3a4d78e4bc955161d8c05fab6b03e0dd6c9
---

# Important Changes to Less Secure App and Account Recovery Settings

The blog describes an updated Admin console interface for less secure app (LSA) and account recovery (AR) settings, along with migration to a new group-based policy system. Existing group-based policies would generally be migrated automatically; a small number of organizations using such policies at child-OU levels could be affected and would receive email instructions from Google.

## Practical use

Admins could manage multiple group policies in a more discoverable interface and use groups exclusively for these settings, reducing clicks and OU-based exception handling.

## Evidence and limitations

This is a 2020 official report. The blog says the migration had no functional impact for most customers, while child-OU group-policy cases could differ. Rollout was gradual, and exact migration outcomes depended on administrator notification.

[Source](https://workspaceupdates.googleblog.com/2020/03/lsa-account-recovery-settings-changes.html)
