---
article_id: c0cf0645afb6fdee2efd
source_content_hash: 6f16a131195efe7d649fc2cf631bdb640602a38742d126f538edeba4250524e4
source_summary_hash: 372a45ad536d36a0c4e47913df34e0b05416bb9c6cc7bec66ea81431b597cdae
generated_at: '2026-11-16T12:53:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: changes made inside this folder will no longer sync to Drive
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:32+00:00'
  input_hash: 1440a8d98779aa0aa0ef965d6f52fcc51f35802fc3962f33c569954695dfbedc
---

# Additional details on the legacy Google Drive desktop sync client shutdown on May 12

The blog details the shutdown of the legacy Drive desktop sync client (Google Drive for Mac/PC) starting May 12, 2018. G Suite organizations should transition to Drive File Stream, and non-G Suite users to Backup and Sync. The shutdown is gradual and may take weeks to reach all organizations, but file updates may stop syncing after May 12, so upgrading before then is recommended. After shutdown, the local Google Drive folder is not deleted but stops syncing; Drive File Stream will rename the old folder with an appended (Not Syncing) label (localized per language) and show a dialog. Official guidance warns that deleting the old folder requires caution since it may contain unsynced content, and admins should educate users to use Drive File Stream.

## Practical use

Gives admins the shutdown timeline, migration options, default old-folder paths (Windows and macOS), and considerations for automated folder cleanup.

## Evidence and limitations

This is a May 2018 shutdown announcement describing client names and behaviors at the time; current products have different versions and naming.

[Source](https://workspaceupdates.googleblog.com/2018/05/important-additional-information-about.html)
