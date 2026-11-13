# How we built Claude Code auto mode: a safer way to skip permissions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

The article describes Claude Code auto mode's two-layer defense: input-side checks for prompt injection in tool results, and an execution-side Sonnet 4.6 classifier reviewing operations needing further judgment. The classifier sees only user messages and tool calls, using fast screening plus reasoning review to decide whether an operation exceeds authorized boundaries. Anthropic's internal evaluations report the full pipeline reduced false blocking of benign actions from 8.5% to 0.4%, but 17% of genuinely overeager behaviors were still missed.

## Practical use

Useful as a reference for permission layering, authorization-scope judgment, isolating untrusted tool output, and continuing execution after refusals, for assessing the cost and risk of auto-approval.

## Evidence and limitations

The real dangerous-behavior test set has only 52 cases, mostly from internal scenarios; auto mode can still misread authorization and cannot replace careful human review for high-risk infrastructure.

[Source](https://www.anthropic.com/research/claude-code-auto-mode)
