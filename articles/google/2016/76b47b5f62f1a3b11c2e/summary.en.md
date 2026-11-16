---
article_id: 76b47b5f62f1a3b11c2e
source_content_hash: dd60b02d99ea9013d9ca5fb7d1cab21e73ef67ea77fa37d3abddd1406cf422e4
source_summary_hash: bbd5002f6e396774a6e0cf35023a4233b8399406cfc37abbd6fe9e431613d320
generated_at: '2026-11-16T12:54:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Fixed an issue where GADS wasn't updating the a user’s primary organization
  value
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:28+00:00'
  input_hash: 2623e5c36ef5da659978b313d4351033e879f069aa6ea418e3672a21f0e61a6d
---

# Google Apps Directory Sync v4.2.1 Update

The official post introduces Google Apps Directory Sync (GADS) version 4.2.1. It fixes an issue where a user’s primary organization was not updated when that organization already existed but did not originate from GADS, and fixes failure to save a custom email address attribute in the license sync configuration. The release was announced for both Rapid release and Scheduled release, with visibility expected within one to three days and an administrator download required.

## Practical use

Useful for Google Apps administrators who need to correct directory synchronization of organization data and custom email attributes by updating GADS.

## Evidence and limitations

This is a historical version announcement covering two fixes only; it gives no other change list, compatibility details, or measured repair outcomes.

[Source](https://workspaceupdates.googleblog.com/2016/03/updated-version-v421-of-google-apps.html)
