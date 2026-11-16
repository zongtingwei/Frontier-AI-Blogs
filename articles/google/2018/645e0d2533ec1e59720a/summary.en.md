---
article_id: 645e0d2533ec1e59720a
source_content_hash: 3a13d3bddae7324fdf30cfc636dfbd68c3b334b886904899a83d4b07b1b65e55
source_summary_hash: fc28500e80ffa2cc06c288fca46352e911d55ee6ef4a3f777f671ef9ae81d23b
generated_at: '2026-11-16T12:52:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: End users can now pause Drive File Stream syncing
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:52:34+00:00'
  input_hash: 65c34957a48f2bf12565a4dd0c3ae6de33b2f495f39f8fd9eb014e0cbd750804
---

# New Drive File Stream Deployment Settings

The blog introduces several Drive File Stream controls: end users can pause syncing, while administrators can customize the content cache location, limit upload and download bandwidth, and set the Windows drive letter or macOS mount point. While syncing is paused, local changes are not uploaded and new versions of offline files are not downloaded; the features were being rolled out to all G Suite editions.

## Practical use

Administrators can use these settings to plan cache storage, network bandwidth, mount paths, and temporary control of data transfer.

## Evidence and limitations

This is a 2018 product announcement. Cache customization applies to directories on connected APFS, HFS+, or NTFS file systems, and detailed configuration requires the Help Center instructions.

[Source](https://workspaceupdates.googleblog.com/2018/02/new-drive-file-stream-settings-for-your.html)
