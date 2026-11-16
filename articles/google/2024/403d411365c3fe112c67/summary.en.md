---
article_id: 403d411365c3fe112c67
source_content_hash: 899d7757c4784936f9f9f8dd8087d2c3a0db825bb3ee2ef71359ce7979ab05e2
source_summary_hash: 32bbd0d7c9d3d6801ab663724c8449ea2eb73910383e6ab8f9bb1fd57b655a3e
generated_at: '2026-11-16T11:52:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: admins can now focus their analysis on activity occurring on their
  most important files by filtering on label conditions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:37+00:00'
  input_hash: f2df72c525c0b66812b249865c2196a52c9e8a36ec8b094e88211458ec5e3ca0
---

# Workspace Audit Log Exports in BigQuery Now Enriched with Drive Label Metadata

The blog announces that for admins analyzing Workspace audit logs in BigQuery, exported Google Drive audit events are now enriched with Drive labels metadata. Admins use Drive labels to apply descriptive metadata, such as file sensitivity, to Drive items (including Docs, Sheets, Slides content and uploaded files like PDFs and Word files), and can filter on label conditions to focus analysis on activity involving their most important files. The feature was available at the time, limited to Enterprise Essentials Plus, Enterprise Standard/Plus, and Education Standard/Plus editions.

## Practical use

Admins can learn how to use Drive label metadata in BigQuery to filter audit logs, focusing analysis of shares, downloads, and other activity on high-value files by sensitivity, with Help Center resources for setting up log exports.

## Evidence and limitations

Admin-facing only, with no end-user setting; limited to specific enterprise and education editions; the blog does not list the complete set of event types covered by the metadata, requiring Help Center reference.

[Source](https://workspaceupdates.googleblog.com/2024/03/workspace-audit-log-exports-in-bigquery-drive-label-metadata.html)
