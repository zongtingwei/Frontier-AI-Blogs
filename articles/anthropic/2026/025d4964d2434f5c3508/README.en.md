# Claude Code Remote Control Can Require Trusted Devices

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-25

The post announced that admins on Team and Enterprise plans could require a verified device for Claude Code Remote Control in beta, with an Owner enabling Require trusted devices under Organization settings, Capabilities, and Remote sessions. Once enabled, members had to verify their devices before viewing or steering local Claude Code sessions remotely; members with DISABLE_TELEMETRY or DO_NOT_TRACK set had to unset it to use Remote Control.

## Practical use

This gave organizations a device-verification option for remote session access and documented the activation path and relevant environment-variable prerequisite.

## Evidence and limitations

The feature was in beta, limited to Team and Enterprise plans, and required Owner activation; the specified telemetry or do-not-track variables could not remain set once an organization enforced the requirement.

[Source](https://claude.com/changelog/trusted-devices-remote-control)
