---
article_id: 846ef930b6b45e11dde1
source_content_hash: 7c67fad934a0c4d4da6c9a46db95627d57f613529b3c8eabc4114f1b71c3aaa5
source_summary_hash: 5abd357fc4dbf6aec47abb369d83af95b7719f1a7e0082ce7859c36ef8b199ee
generated_at: '2026-11-16T12:41:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Shortcuts simplify file and folder structures in Drive by creating
  pointers to items
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:29+00:00'
  input_hash: 0ac8296e3353bbb7ccd4b13da85e217c0c2791fdc915933c49e113ddd2ac9f7a
---

# Migrating Multi-Location Google Drive Files to Shortcuts

The blog updates the migration plan for Google Drive files stored in multiple locations: the migration originally planned for 2021 would take place in 2022. One location of each multi-location file or folder is preserved and the other instances are replaced with shortcuts; ownership and sharing permissions are preserved, and administrators can review the changes in the Admin audit log. Administrators can also control shortcut creation rules in shared folders. Drive displays banners on web and mobile, and the migration happens automatically. The blog also describes new shortcut details such as access, file size, original location, creator, and last modification, plus upcoming permission prompts.

## Practical use

Administrators can use the new setting to prepare shared-folder shortcut behavior, while users can understand changes to file organization, permissions, and the Shift+Z behavior after migration to Drive for Desktop. The details window helps identify the original file and its access conditions.

## Evidence and limitations

These are the migration plans and product changes described by the blog at that time. Migration requires no end-user action, but the start date is communicated separately for each domain. Shortcuts do not automatically change the original file’s permissions, and the mobile details improvements were to be announced separately. Users who previously lacked access to the original file still cannot open it merely because they can see the shortcut.

[Source](https://workspaceupdates.googleblog.com/2021/12/timeline-update-for-migration-of-multi-location-drive-files.html)
