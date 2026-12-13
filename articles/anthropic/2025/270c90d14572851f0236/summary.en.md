---
article_id: 270c90d14572851f0236
source_content_hash: 7034408e68f56a558bfff0e2a0c4aeda2f070f1fd87955826afbc4da8e3d38a3
source_summary_hash: c28c5ad6cc7bcfb0e296195fcbead3eb72860aa4a8300c9cd6253d3c05d61d58
generated_at: '2026-12-13T12:41:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a native VS Code extension, version 2.0 of our terminal interface,
  and checkpoints
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:09+00:00'
  input_hash: e95764bab34fe7eef2ad315ae2648b87bad65b4105ccf95892d22b26ea9c0a2e
---

# Enabling Claude Code to work more autonomously

Anthropic announced several Claude Code upgrades: a native VS Code extension (beta) that shows inline diffs in real time in the sidebar, and terminal interface 2.0 with improved status visibility and Ctrl+r search of prompt history. A new checkpoints feature automatically saves state before each code change, letting users roll back code or conversation via double-Esc or /rewind, and the default model is now Claude Sonnet 4.5. The Claude Agent SDK (formerly Claude Code SDK) exposes Claude Code's core tools, context management, and permission framework, with support for subagents and hooks.

## Practical use

Developers can learn how to access and apply each update: IDE users can install the VS Code extension, terminal users can update their local install for checkpoints, and teams can use the Agent SDK to build custom agents (e.g., compliance, cybersecurity, code debugging). Checkpoints only cover Claude's edits and should be used alongside version control.

## Evidence and limitations

Based on Anthropic's official product announcement describing the feature state at that time; the VS Code extension is in beta, so actual availability should be confirmed against official documentation.

[Source](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously)
