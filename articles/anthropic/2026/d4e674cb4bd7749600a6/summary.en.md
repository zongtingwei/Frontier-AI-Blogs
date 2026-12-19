---
article_id: d4e674cb4bd7749600a6
source_content_hash: 55d5d86df7b74b975aa4e8d4561525088e93a8878b13aafdfaa5ddbbbdc881d3
source_summary_hash: e5136dbf841f75ec1e787e30ec8340d2d8115e418f0ae3847554b7f1fb8afd08
generated_at: '2026-12-19T06:29:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Starting February 16, 2027, auto mode will require server-side safety
  checks, and client-side checks will stop working.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:39+00:00'
  input_hash: 2c064bc41aa8d23ea21a43682f875c7aa93b2b429eba2d561648155eaacfb57c
---

# Auto Mode to Require Server-Side Safety Checks on February 16, 2027

The announcement states that starting February 16, 2027, auto mode will require server-side safety checks and client-side checks will stop working. Continued use requires Claude Code 2.1.345 or later and Claude Desktop 19.9903.1 or later; gateways must pass requests and responses unchanged and route them to a Claude model. Scripts, CI, and self-hosted runners also require updates to Claude Code, TypeScript Agent SDK 0.3.345 or later, Python Agent SDK 0.2.192 or later, and GitHub Actions @v1 or v1.0.298 or later. Self-hosted runners must remove CLAUDE_CODE_AUTO_MODE_SERVER=0.

## Practical use

It provides a migration checklist organized by Claude products, gateways, scripts, CI, and self-hosted runners, covering versions, request forwarding, and environment settings.

## Evidence and limitations

This was an announcement of a future change. Settings that disable server-side checks will no longer apply in Claude Code 2.1.345 or later, and self-hosted runners still require their removal. Otherwise, auto mode access may be lost and jobs may fail, sometimes without a clear error.

[Source](https://claude.com/changelog/auto-mode-changes-february-16)
