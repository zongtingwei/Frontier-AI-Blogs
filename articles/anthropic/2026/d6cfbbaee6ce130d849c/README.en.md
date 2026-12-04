# Type ultrathink to Raise One Turn to xhigh Effort

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-26

The blog explained that typing `ultrathink` in the terminal could raise that turn to `xhigh` effort through the Claude API on Claude Opus 5.5, Claude Sonnet 5.5, Claude Haiku 5.5, and Claude Fable 5.1 without changing the session's effort setting. Typing it while Claude was working raised the rest of that turn, and the feature required Claude Code 2.1.311 or later. The word appeared in rainbow colors only where it could raise effort—not when quoted, part of a file path, or blocked by a lower effort limit; on unsupported providers such as Amazon Bedrock, users had to set the effort level instead.

## Practical use

Users could temporarily increase effort for a specific turn while preserving session settings and use the color indicator to check whether the command would take effect.

## Evidence and limitations

Support was limited to the listed models, the Claude API, and the specified Claude Code version, and some providers did not support it. The original text did not compare output quality, speed, or cost.

[Source](https://claude.com/changelog/claude-code-ultrathink)
