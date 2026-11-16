---
article_id: 9a02d00a5cf37a69eb0d
source_content_hash: 21f3b5c90bffa9ad6304e2f876e0ffc0ed6977a575181f65f3ce06f75b085024
source_summary_hash: 09c883c3841c4a4216cafc1680154782253c86946c7e0e60b0b53b82ab83a6b1
generated_at: '2026-11-16T11:35:23+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: A room does not need to be specifically invited to the meeting
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:27+00:00'
  input_hash: 6b86c77137338ce4a3d4a3fa72a04a4caca5977bc1a0c06f042bdb5f41867a84
---

# Google Meet hardware gains access to client-side encrypted meetings

The blog introduces joining client-side encrypted meetings from Google Meet room hardware: users select a meeting from the room agenda and authenticate on a phone or laptop, granting the room access only to that meeting. Rooms may belong to the host's organization or an invited participant's organization and need no separate invitation because access depends on the individual's identity; Google states that client-side encryption uses keys accessible only to participants, preventing Google servers and other service providers from decrypting call content.

## Practical use

Useful for planning room authentication workflows for client-side encrypted meetings and checking identity-service, key-management, and hardware-access requirements.

## Evidence and limitations

At the time, Meet client-side encryption was limited to Enterprise Plus, Education Standard, and Education Plus, while joining was supported on all Meet hardware. Administrators had to configure external identity and key services, and KACLS had to support delegate calls; no extra hardware configuration was required if client-side encryption was already configured.

[Source](https://workspaceupdates.googleblog.com/2025/07/join-client-side-encrypted-meetings-from-google-meet-hardware.html)
