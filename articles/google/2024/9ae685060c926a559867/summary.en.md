---
article_id: 9ae685060c926a559867
source_content_hash: 3d1ed0f14dd71b5c7891cfdfcd2de3c39916c07944dcf2ae849391df736f623a
source_summary_hash: 1ebc78bf184a0c91e9796674c07a89134a3955fbbbb156f5dfc1aa2e586add87
generated_at: '2026-11-16T11:39:05+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This method lets application developers present users with a picker
  that is pre-navigated to the specified file IDs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:05+00:00'
  input_hash: 39e7c13a82914ee009d4cbf3bd74285b44c78d366a9ddb682469eaabb46f9c1a
---

# Google Picker Will Add a Method to Preselect Drive Files

The blog introduces setFileIds(fileIds) for the Google Picker API’s Class DocsView. Developers can pass in a FileId that a user has already provided, present a picker already navigated to the specified files, and prompt directly for OAuth access to those files, shortening consent and preserving application flow.

## Practical use

Useful for chat interfaces and other applications that already have file IDs and want to avoid repeated Drive browsing and selection.

## Evidence and limitations

This is a developer API update with no admin control or end-user setting. The stated full rollout began January 20, 2025, for Google Workspace customers and Workspace Individual subscribers.

[Source](https://workspaceupdates.googleblog.com/2024/11/new-file-picker-method-for-pre-selecting-google-drive-files.html)
