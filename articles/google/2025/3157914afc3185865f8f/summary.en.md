---
article_id: 3157914afc3185865f8f
source_content_hash: 45bb3ccc500ee9fcc9fb2b859b96e7ef9b828266f34d3dad2d6f07f8101711d8
source_summary_hash: 6cb6d9a992745c764cbdcd90ed0b6e0b4acbad83f0b8d63c6ff01ff398216ce5
generated_at: '2026-11-16T11:35:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Limited access will not be applied to items that have the setting turned
  off after October 8, 2025.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:12+00:00'
  input_hash: a64ea16c8863a8e3d592ee48f71a707203e9a0780683658fb9552bc7ffadbd54
---

# Google Drive Changes Shared-Folder Permission Inheritance and Limited Access

The blog announced a gradual change starting September 22, 2025, removing the previous way to restrict individual files or subfolders within a shared folder and directing users to limited-access folder settings. Disabling “Editors can change permissions and share” would still block editors from sharing an item directly, but once its owner placed it in a shared folder, parent-folder access changes would propagate regardless of who made them; starting October 8, pre-existing items with the setting disabled would receive limited access to preserve owner-only sharing, while items with the setting disabled afterward would not automatically receive that protection.

## Practical use

Useful for reviewing shared-folder permission inheritance, editor sharing restrictions, and protections for existing items, and determining which access restrictions require folder-level management.

## Evidence and limitations

This was an announced system-wide logic change covering all Workspace customers, Workspace Individual subscribers, and personal accounts, with no immediate action required according to Google. Both changes beginning September 22 were scheduled to roll out over up to 15 days. The source did not detail alternative steps for restricting a single file, and disabling editor sharing should not be interpreted as preventing parent-folder permission propagation.

[Source](https://workspaceupdates.googleblog.com/2025/09/upcoming-change-to-drive-sharing.html)
