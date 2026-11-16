---
article_id: c2b097aba503108a47e4
source_content_hash: 9f817af5e5139f68097d131b53f2abe765eee08e515a0b5fdeca9ba09236d2a4
source_summary_hash: fea8f7a3ad45f0856627b2a4cf64cf2f8b478f31a9ecac40604f169506eff8ba
generated_at: '2026-11-16T11:46:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When enabled, users can preview or download client-side encrypted files
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:50+00:00'
  input_hash: d10cf1fbd759da3f63c855931100b1b87ad9aa9afa0e49d20fd1898c42feed5d
---

# Preview or download client-side encrypted files in Google Drive on Android and iOS

The blog introduces mobile support for previewing or downloading client-side encrypted files in Drive on Android and iOS after administrators update the client-side encryption configuration. Supported types include files handled by Google Drive, such as Microsoft Office and PDF files, but Google Docs, Sheets, and Slides were not supported at that time. Administrators must add a new Drive Android & iOS Client ID to identity-provider settings.

## Practical use

Useful for accessing client-side encrypted Office and PDF files on mobile devices while retaining an organization’s encryption configuration.

## Evidence and limitations

Administrator configuration is available to Enterprise Plus, Education Standard, and Education Plus customers. The end-user capability is listed for all Workspace and legacy G Suite customers but requires CSE configuration first. Google Docs, Sheets, and Slides were unsupported, and Google identity support was planned for a future release.

[Source](https://workspaceupdates.googleblog.com/2022/10/preview-download-client-side-encrypted-files-drive-android-ios.html)
