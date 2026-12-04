# Claude Code Reads AGENTS.md When CLAUDE.md Is Absent

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-18

In a project without `CLAUDE.md`, Claude Code read `AGENTS.md` instead. Teams maintaining one instructions file for several coding tools no longer needed a second copy, and no setup was required when someone opened the project for the first time.

## Practical use

This supports reuse of project instructions across coding tools, and the behavior could be changed under Project instructions in `/config`.

## Evidence and limitations

It required Claude Code 2.1.277 or later, or 2.1.281 or later in some setups, such as on Amazon Bedrock or with telemetry disabled.

[Source](https://claude.com/changelog/claude-code-reads-agents-md)
