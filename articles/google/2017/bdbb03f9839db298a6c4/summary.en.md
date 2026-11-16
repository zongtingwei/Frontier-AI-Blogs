---
article_id: bdbb03f9839db298a6c4
source_content_hash: 4836805fadba845c5c269a3ade5a81870cb446346acd525f0dddbdc58a4d5008
source_summary_hash: 7979a56e69a4b6bf91ce0428b91d713af9a575de4488205cfdf8d068b5fce5a8
generated_at: '2026-11-16T12:53:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: DLP analyzes the files in your organization’s Team Drives for sensitive
  content
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:15+00:00'
  input_hash: fe469447891170b4620fa849cdf48035a306ad96d0172eebbe7ee21539f6a418
---

# Data Loss Prevention Becomes Available in Team Drives

The blog extended Data Loss Prevention (DLP) to content stored in Team Drives for G Suite Enterprise. DLP analyzes files in Team Drives, and administrators can configure rules that restrict members from sharing sensitive content outside the organization. When a file is flagged, users outside the organization lose access. Because Team Drives are domain-owned, domain-level DLP rules apply, while rules assigned to organizational units or groups do not.

## Practical use

Administrators can scan sensitive content in shared drives and enforce organization-level data protection policies for external sharing.

## Evidence and limitations

At the time, the feature was limited to G Suite Enterprise. Organizational-unit and group-level DLP rules did not apply to Team Drives, and flagged files lost external access. The blog provided no detection accuracy or false-positive data.

[Source](https://workspaceupdates.googleblog.com/2017/08/data-loss-prevention-now-available-in.html)
