---
article_id: 96f0b3ac750a4a406194
source_content_hash: 8c73735a8459ceead1a72575a10996e1084310fe2ab9652a1003aa03d9ea0586
source_summary_hash: 905570fcab87208c0aa37eb03e03c6f6e025fbde6953b75ea50318c900361f22
generated_at: '2026-11-16T12:50:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Users with the Content manager role will be able to edit, reorganize,
  and delete content in a Team Drive
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:54+00:00'
  input_hash: abecfdc27934ac172fa61caa9e6bd8805e00a16023069f743b9b7ef858ae5ee3
---

# New Team Drives Role Names and Content Manager Migration Update

Team Drives renamed “Full access,” “Edit access,” “Comment access,” and “View access” to Manager, Contributor, Commenter, and Viewer, and added a Content manager role. Content managers can edit, reorganize, and delete content but cannot change membership or settings. For organizations that had opted in, internal users and groups with Edit access were scheduled to migrate, while external users generally were not.

## Practical use

Administrators can use the revised role model to separate content operations from membership and settings management, then review member roles after migration.

## Evidence and limitations

The opt-in window for migration had closed. Whether an external member migrated depended on group membership, and role management was limited to specified G Suite editions and required the listed minimum software versions.

[Source](https://workspaceupdates.googleblog.com/2018/10/new-team-drives-role-and-names-migration.html)
