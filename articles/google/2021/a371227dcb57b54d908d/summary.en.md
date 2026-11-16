---
article_id: a371227dcb57b54d908d
source_content_hash: e95300d0de6797fa73e0521bbdbc026014e4fc8af6d336d9d953cb42b294f0f5
source_summary_hash: 4a19b586851727c73a2c274029b8caf36cfa119626e49022846ca4dcf0a6ba59
generated_at: '2026-11-16T11:52:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: automatically add SIP join information to new Calendar events
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:52+00:00'
  input_hash: ac57dba84a5beeba8390ce60de12667a0b7f0d9d753d873d1c26d7070deb7c60
---

# Join Google Meet calls from third-party video conferencing systems more easily

The blog announced two improvements: with third-party conferencing hardware and a third-party calendar service, users can join Meet calls with one click from the device; with Google Calendar, SIP meeting codes can be automatically added to new Calendar events. This leverages Meet's SIP URI support so third-party hardware can more easily find and join Meet calls; the feature was available for all domains at launch.

## Practical use

Admins can configure interoperability between room hardware and Meet, reducing manual SIP entry and improving the third-party device join experience.

## Evidence and limitations

Off by default; requires downloading and installing the Pexip Infinity gateway, enabling Meet interoperability in the Admin console, and choosing long meeting IDs; a gateway license from Pexip or a partner is required; works only for users with interop enabled; no end-user setting.

[Source](https://workspaceupdates.googleblog.com/2021/03/join-google-meet-calls-from-third-party.html)
