# Our framework for developing safe and trustworthy agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-04

The article presents an early framework for responsible agent development built on five principles: human control, behavioral transparency, value alignment, cross-task privacy, and interaction safety. It illustrates the principles with examples from Claude Code at the time (read-only default permissions, interruptible operations, real-time task lists) and MCP access controls. It also notes that agents may misunderstand goals, leak cross-context information, or fall to prompt injection, and that controls need continuous improvement per application context.

## Practical use

Useful as a reference for agent design reviews, focusing checks on authorization of high-risk actions, progress visibility, data isolation, connector permissions, and defenses against external input.

## Evidence and limitations

The framework remains early-stage principle guidance and does not demonstrate these mechanisms suffice for value alignment or prompt injection. The examples and historical product behaviors cannot be taken as guarantees of current functionality.

[Source](https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents)
