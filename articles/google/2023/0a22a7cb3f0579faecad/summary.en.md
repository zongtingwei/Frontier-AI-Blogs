---
article_id: 0a22a7cb3f0579faecad
source_content_hash: 028bffddde7312521f0273168825c973cf544b5939ec4ba954ccfc44d3e8e4ac
source_summary_hash: bc8106737055852c08787df1e94e23ed7d58be4fbf56c00f9bb0d3dbe95c3986
generated_at: '2026-11-16T11:43:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Locking a file makes sure reviewers can’t change a file
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:52+00:00'
  input_hash: 9a3afbe880a609d6fd2bfbee690c6ae3d0f567606bd99243a008fa9f06d8bf08
---

# Lock files more easily in Google Drive

Google Drive added a direct way to lock a file by right-clicking it, choosing “File information,” and selecting “Lock.” Once locked, reviewers cannot edit the document or add comments and suggestions; users with edit access can unlock it from the context menu. Previously, this restriction was mainly available through the Drive API or file approvals.

## Practical use

Useful for quickly preventing changes during review or finalization directly from the Drive interface.

## Evidence and limitations

Edit access is required to lock a file. No one can edit it until it is unlocked. The blog describes a feature released to all Google Workspace customers in 2023.

[Source](https://workspaceupdates.googleblog.com/2023/09/lock-files-more-easily-in-google-drive.html)
