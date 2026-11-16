---
article_id: 4b32641c432678496ec0
source_content_hash: 9788dbffff4a462b07ee246f65b6cd3da9d2cc21f2e2f0ac2f79a91561092d68
source_summary_hash: ba60f774ae539ffb85be606ce61adf6584ae638e530a90ff80c80e0a00257498
generated_at: '2026-11-16T12:53:44+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The new authentication flow requires users to authenticate via the
  default browser
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:44+00:00'
  input_hash: e4d64eed2cd9cbe5cf34425e79f49984f8c5b83b41b081d2b73634ce06365fc8
---

# Upgrade the Google Drive Plug-in for Microsoft Office

The blog introduces a new authentication flow for the Google Drive plug-in for Microsoft Office: users must authenticate through the system default browser rather than an embedded web-view. Plug-ins would update automatically; if Google Update was disabled or automatic updates were unavailable, administrators had to deploy version 1.7.17.0 and upgrade before April 20, 2017, after which older versions could no longer sign in.

## Practical use

Administrators could use this notice to check automatic-update policies, deploy version 1.7.17.0, and prevent Office users from losing access to Google Drive file operations because of an obsolete plug-in.

## Evidence and limitations

The versions and deadline are historical information from 2017. The rollout used gradual visibility over one to three days. The change applied to all G Suite editions, but environments that blocked automatic updates required administrator action.

[Source](https://workspaceupdates.googleblog.com/2017/03/upgrade-your-google-drive-plug-in-for.html)
