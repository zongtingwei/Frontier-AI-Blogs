---
article_id: 248238303d944d502bc4
source_content_hash: c25189e4cc19c794e5d67f640286aad3281ba36d07a5cc411e942149165004e0
source_summary_hash: 3f4ee4b7f93d9bf1d344b65a5f5957fdf49f000f654ea5750f44d809483af9ac
generated_at: '2026-11-16T11:34:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: While the default setting allows invitations from anyone, users can
  now choose to restrict incoming requests
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:05+00:00'
  input_hash: dbb54a8cbb70f854e29ec8fdc8f1b0dfd4a961fdff2d0e2010aa04bda646ab3d
---

# Google Chat adds restrictions on invitations from unknown senders

The blog introduced a Google Chat setting that let users restrict invitations to one-to-one conversations, spaces, or both, while the default continued to allow invitations from anyone. With restrictions enabled, external senders needed prior interaction with the recipient or inclusion in their contacts; other invitations went to spam, while same-domain invitations were unaffected even without prior conversations. Full rollout began on December 16, 2025, with visibility expected within one to three days for all Workspace customers and personal Google accounts.

## Practical use

The setting could reduce conversation and space invitations from unfamiliar external contacts while preserving communication with existing external contacts and users in the same domain.

## Evidence and limitations

The rule restricted invitations from unknown external senders and did not affect same-domain messages. Invitations were unrestricted by default, there was no administrator control, and the post provided no measurements of spam interception effectiveness or false positives.

[Source](https://workspaceupdates.googleblog.com/2025/12/block-messages-unknown-senders-google-chat.html)
