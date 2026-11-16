---
article_id: 073064dd194d4c43be22
source_content_hash: 3bb629ca51c48060311bcc5953b15b39cf2a67aa24fce78ed4e6abc8794cb8cc
source_summary_hash: 4fedb517c86803add0b200f0dae944e92d8e167c338af83b4fbf65e426984612
generated_at: '2026-11-16T11:38:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google Meet hardware devices can now trust HTTPS certificates signed
  by a private certificate authority
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:24+00:00'
  input_hash: 455720d84cac2fa9ca445f59fa0b8cd2f7b98dbacea1926048d55e71f56c4d6d
---

# Google Meet hardware gains private certificate authority trust configuration

The blog introduced support for Google Meet hardware to trust HTTPS certificates signed by private certificate authorities, allowing touch controllers to load third-party room-control user interfaces, including systems such as Q-SYS. Previously, these interfaces required certificates signed by public CAs; Google stated that the new approach could reduce associated signing costs and management complexity. Gradual rollout was scheduled to begin on January 23, 2025, with up to 15 days for visibility; administrators handled configuration, with no action required from end users.

## Practical use

The feature offered administrators deploying third-party room-control interfaces a private-CA certificate option, helping bring the associated HTTPS trust configuration under organizational management.

## Evidence and limitations

At the time, availability covered all Workspace customers with Google Meet hardware, but Android devices were not yet supported. Reduced costs and complexity are qualitative claims from Google; the source provides no quantitative comparison or security-testing results.

[Source](https://workspaceupdates.googleblog.com/2025/01/private-certificate-authorities-for-google-meet-hardware-devices.html)
