# Beyond permission prompts: making Claude Code more secure and autonomous

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-08

The article describes reducing per-action authorization in Claude Code through predefined sandbox boundaries, centered on restricting both filesystem access and network connections. Its local bash sandbox uses operating system mechanisms to constrain commands and subprocesses and a proxy to limit domains; cloud sessions use isolated environments and a git proxy that keeps sensitive credentials outside the sandbox, with the proxy verifying scopes and branches before completing authentication.

## Practical use

A reference for designing permission boundaries for coding agents, particularly explaining the distinct protective roles of file isolation, network restriction, and credential proxying.

## Evidence and limitations

The original contains placeholder links and editing remnants, so implementation completeness cannot be confirmed; no independent security testing is provided, and statements about full prompt-injection isolation should not be read as unconditional security guarantees.

[Source](https://claude.com/resources/articles/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous)
