---
article_id: 025d4964d2434f5c3508
source_content_hash: ae76a18dbf706aa7774494e4384125b769d592960ada7a18fb01ba9456d4c62e
source_summary_hash: 3e545dcfb94fbaf42f50ab130084c61e392d24e9de5f73e713276db3f672428c
generated_at: '2026-12-04T12:17:18+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Admins on Team and Enterprise plans can now require
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:18+00:00'
  input_hash: db8611397ec2dc8e9167706ccf3c1104075118849f0c45a4d928da4ca1876517
---

# Claude Code Remote Control Can Require Trusted Devices

The post announced that admins on Team and Enterprise plans could require a verified device for Claude Code Remote Control in beta, with an Owner enabling Require trusted devices under Organization settings, Capabilities, and Remote sessions. Once enabled, members had to verify their devices before viewing or steering local Claude Code sessions remotely; members with DISABLE_TELEMETRY or DO_NOT_TRACK set had to unset it to use Remote Control.

## Practical use

This gave organizations a device-verification option for remote session access and documented the activation path and relevant environment-variable prerequisite.

## Evidence and limitations

The feature was in beta, limited to Team and Enterprise plans, and required Owner activation; the specified telemetry or do-not-track variables could not remain set once an organization enforced the requirement.

[Source](https://claude.com/changelog/trusted-devices-remote-control)
