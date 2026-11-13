---
article_id: 270c90d14572851f0236
source_content_hash: fc10199a6a4585fb887348d006d53d3ff822c8a21da68d14d7be2f45c039a493
source_summary_hash: fac042c17432b5831c8f0b85d96a520e364b7193b9e8e6a12c6912037e1556d8
generated_at: '2026-11-13T10:49:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Checkpoints apply to Claude’s edits and not user edits or bash commands
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:15+00:00'
  input_hash: abd744e3415c979364ca0111fa81c5e1d2184687f25d466403aee166ecbcae71
---

# Enabling Claude Code to work more autonomously

The article covers upgrades to Claude Code at the time: a native VS Code extension beta, terminal interface 2.0, and checkpoints, with Sonnet 4.5 enabling longer and more complex development tasks. Checkpoints save code state before Claude makes changes, allowing restoration of code, conversation, or both; sub-agents, hooks, and background tasks support parallel work, automated checks, and long-running processes. It also introduces the Claude Agent SDK exposing core tools, context management, and permission frameworks.

## Practical use

A reference for developers choosing between IDE and terminal workflows and for arranging automated checks, background services, and restorable exploratory changes.

## Evidence and limitations

Checkpoints only cover Claude's edits, not user edits or bash commands, so the original recommends using them alongside version control. The article offers no quantified success rates for long tasks or restore completeness.

[Source](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously)
