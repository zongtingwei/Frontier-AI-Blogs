---
article_id: e64766ad71e6c1b4464b
source_content_hash: fc80c7dc7690ce0bf1c3cbf3045bc8a21d8e6859132c95b68d31e5b259e67e2f
source_summary_hash: f8579c3d5e939d1da9f351bb58c338630c28227f6ebbb297c3a7931610737ed4
generated_at: '2026-11-16T11:51:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google Meet now supports SRTP in TLS on mobile, which increases overall
  compatibility
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:34+00:00'
  input_hash: 61a75ae5d008d90a28f2255aaf6318393344d02b84f1e052c146dc84c165ea20
---

# New Port for Google Meet Media and TLS Support for Meet on Mobile

Google Meet on mobile added SRTP in TLS to improve compatibility and help provide higher-quality video meetings. Meet also introduced UDP port 3478 for media delivery, while existing ports 19302–19309 remained available. Admins may need to configure ports and fixed IP ranges; if port 3478 is blocked, Meet falls back to the older ports.

## Practical use

Useful for network administrators configuring firewalls, DPI, and allowlists to improve media connectivity for mobile Meet.

## Evidence and limitations

TLS media support was available at the time, while port 3478 used an extended rollout beginning April 26, 2022 and potentially lasting more than 15 days. The post describes network support and does not guarantee meeting quality in every environment.

[Source](https://workspaceupdates.googleblog.com/2022/04/new-port-for-google-meet-media-tls-support-mobile.html)
