# Auto Mode to Require Server-Side Safety Checks on February 16, 2027

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

The announcement states that starting February 16, 2027, auto mode will require server-side safety checks and client-side checks will stop working. Continued use requires Claude Code 2.1.345 or later and Claude Desktop 19.9903.1 or later; gateways must pass requests and responses unchanged and route them to a Claude model. Scripts, CI, and self-hosted runners also require updates to Claude Code, TypeScript Agent SDK 0.3.345 or later, Python Agent SDK 0.2.192 or later, and GitHub Actions @v1 or v1.0.298 or later. Self-hosted runners must remove CLAUDE_CODE_AUTO_MODE_SERVER=0.

## Practical use

It provides a migration checklist organized by Claude products, gateways, scripts, CI, and self-hosted runners, covering versions, request forwarding, and environment settings.

## Evidence and limitations

This was an announcement of a future change. Settings that disable server-side checks will no longer apply in Claude Code 2.1.345 or later, and self-hosted runners still require their removal. Otherwise, auto mode access may be lost and jobs may fail, sometimes without a clear error.

[Source](https://claude.com/changelog/auto-mode-changes-february-16)
