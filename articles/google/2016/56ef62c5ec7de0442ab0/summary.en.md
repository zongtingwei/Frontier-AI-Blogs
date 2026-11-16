---
article_id: 56ef62c5ec7de0442ab0
source_content_hash: aef2d24dbcdd9d667835ff72b34541b63b354b524306e0d97d28c4de59a78152
source_summary_hash: 92071eefbe5ee94ccd7c3e5f580a8e021341509ac97c6b54c1a1d9d81e494120
generated_at: '2026-11-16T12:54:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Those metrics did not paint a complete picture, because they did not
  include sharing with consumer accounts
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:36+00:00'
  input_hash: fc72532ab3caee41b37a04d513dc367bbbd2810ae83cfb6f0e0425e6ef3a4c38
---

# Google Admin Console Changes Drive External Sharing Reports

Google removed the “Shared outside domain” metric from the Highlights report and the “Externally shared files” column from the Security report because the previous metrics did not include consumer accounts or Google Groups with external members. It also renamed several sharing categories and audit events to distinguish external link sharing, internal link sharing, and link-sharing access changes. The Drive audit report was available only to Google Apps Unlimited customers.

## Practical use

Administrators should update report interpretations and monitoring mappings so the removed metrics are not treated as complete external-sharing counts, and should use the revised names to distinguish public, domain-wide, and recipient-specific sharing.

## Evidence and limitations

The announcement describes the removal, renaming, and planned improvements at that time; it does not provide a replacement comprehensive metric or a historical-data migration method.

[Source](https://workspaceupdates.googleblog.com/2016/02/more-accurate-reporting-on-google-drive.html)
