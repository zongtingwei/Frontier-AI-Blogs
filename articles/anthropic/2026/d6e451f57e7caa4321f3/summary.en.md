---
article_id: d6e451f57e7caa4321f3
source_content_hash: 1ffbaa493b1bf4833a4f46945b48ccf76abe505fbb881e8673987daa9840f809
source_summary_hash: 52e53969cdc6293ca3890756b71deb35e44bdf4f432995e3d86cc4539ed0a620
generated_at: '2026-12-16T03:44:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Code can now subscribe to events from Model Context Protocol
  (MCP) servers that offer them.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:44:39+00:00'
  input_hash: 4637f362acd08b7e358a004e26bdfc9daea0e1c0754ef45dc3b7715c51950693
---

# MCP Event Subscriptions Enter Beta in Claude Code

The blog states that Claude Code could subscribe to Model Context Protocol (MCP) servers offering events and act when an event, such as a completed build, arrived. This was an opt-in beta for Pro, Max, and Ultra plans, requiring Claude Code v2.1.345 or later in a local terminal with CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1 set.

## Practical use

It enables experiments with local workflows in which external events trigger follow-up actions by Claude, and gives the exact version, plan, and environment-variable requirements for activation.

## Evidence and limitations

It applies only to MCP servers that offer events and, at the time, required an eligible paid plan and a local terminal. The beta could change based on feedback; no stability, compatibility, or effectiveness evaluation is reported.

[Source](https://claude.com/changelog/mcp-event-subscriptions-in-claude-code)
