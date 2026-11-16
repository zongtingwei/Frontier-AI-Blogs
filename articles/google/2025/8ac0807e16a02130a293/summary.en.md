---
article_id: 8ac0807e16a02130a293
source_content_hash: 3670afccb3c4e97ee8d04d1c3d9083952edcdef62f7e7764135de66b6eb55d10
source_summary_hash: 3c3e03d3fa514fdea9a9af9002bf4cd23837929725c83ae6db1e311c4afaf626
generated_at: '2026-11-16T11:33:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This change will reduce loading time when opening the app and does
  not change the Chat user interface.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:24+00:00'
  input_hash: 11dc073a97fa96977eb68150a93ae3cd0cb00093f6d1f465ffc2018333527a5a
---

# Google Chat web address migration and administrator preparation

The blog described Google Chat's web address moving from mail.google.com/chat to chat.google.com while preserving existing bookmarks and links and leaving the interface unchanged; Google stated that this would reduce loading time. Administrators and developers needed to check extension compatibility and update URL access controls, site permissions, and desktop PWA force-install lists; an update dated February 11, 2026, reported rollout delays.

## Practical use

Useful for building an address migration checklist and troubleshooting broken extensions, missing permissions, and organizational deployment configurations.

## Evidence and limitations

The announcement covered all Workspace customers and personal accounts. The extended Rapid Release rollout was originally scheduled from December 11, 2025; the updated Scheduled Release timeline was late February 2026, without specific dates, so the post does not confirm migration completion. Blocking chat.google.com also prevents Chat from working within Gmail and Meet. No loading performance tests are provided.

[Source](https://workspaceupdates.googleblog.com/2025/12/a-new-web-address-for-google-chat.html)
