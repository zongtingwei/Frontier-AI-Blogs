# Enabling Claude Code to work more autonomously

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic announced several Claude Code upgrades: a native VS Code extension (beta) that shows inline diffs in real time in the sidebar, and terminal interface 2.0 with improved status visibility and Ctrl+r search of prompt history. A new checkpoints feature automatically saves state before each code change, letting users roll back code or conversation via double-Esc or /rewind, and the default model is now Claude Sonnet 4.5. The Claude Agent SDK (formerly Claude Code SDK) exposes Claude Code's core tools, context management, and permission framework, with support for subagents and hooks.

## Practical use

Developers can learn how to access and apply each update: IDE users can install the VS Code extension, terminal users can update their local install for checkpoints, and teams can use the Agent SDK to build custom agents (e.g., compliance, cybersecurity, code debugging). Checkpoints only cover Claude's edits and should be used alongside version control.

## Evidence and limitations

Based on Anthropic's official product announcement describing the feature state at that time; the VS Code extension is in beta, so actual availability should be confirmed against official documentation.

[Source](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously)
