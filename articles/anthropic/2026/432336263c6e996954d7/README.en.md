# Redesigning Claude Code on desktop for parallel agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-14

The article describes a Claude Code desktop redesign for running multiple tasks in parallel, with a sidebar centrally managing sessions across repositories, including filtering, grouping, and automatic archiving when linked PRs are merged or closed. The new version integrates the terminal, file editor, diff viewer, and HTML/PDF previews with drag-and-drop layouts; branch chats read main-thread context without writing back, and there is consistent CLI plugin support, SSH support on Mac and Linux, and multiple display modes.

## Practical use

Useful for developers juggling refactors, fixes, and tests in parallel to learn how to centrally check session states, review diffs, and reduce switching between editing tools.

## Evidence and limitations

The article describes product features and design goals at the time, with no data on parallel throughput, performance gains, or reliability testing; managing multiple sessions does not by itself guarantee the correctness of any changes.

[Source](https://claude.com/resources/articles/claude-code-desktop-redesign)
