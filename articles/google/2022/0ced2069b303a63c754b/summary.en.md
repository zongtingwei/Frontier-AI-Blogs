---
article_id: 0ced2069b303a63c754b
source_content_hash: 5653316f6461ef55740eb83d931e76ef82fa5c9dccfdbf3841feb710949c92eb
source_summary_hash: d06030e85dd5c2933f65fd2407f67d9f4710cb267ee7939263365d270eeaf49e
generated_at: '2026-11-16T11:47:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: client-side encryption gives users direct control of their encryption
  keys and the identity service
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:32+00:00'
  input_hash: 8611f1cd1bd03e87117420a4b2b92dd5124d3d45f92911d9bc47393d73138a34
---

# Client-Side Encryption for Google Meet

The blog introduces Workspace client-side encryption for Google Meet, allowing customers to control encryption keys and the identity service used to authenticate them, while making audio and video content inaccessible to Google. The first phase supports the web, with meeting-room and mobile support planned later; at that time, only participants within the organization could be invited to encrypted calls.

## Practical use

Administrators can configure a key service and identity provider for meetings involving sensitive intellectual property or regulated situations, adding a confidentiality layer for audio and video.

## Evidence and limitations

The organizer must join before the call starts; server-processed features such as cloud-based noise cancellation and closed captions do not work, and dialing in or out is unsupported. Hosting is limited to Enterprise Plus, Education Standard, and Education Plus customers, and guests were not supported at that time.

[Source](https://workspaceupdates.googleblog.com/2022/08/client-side-encryption-for-google-meet.html)
