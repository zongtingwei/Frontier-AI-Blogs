# Claude Code Mods Customize Tool Behavior and Interfaces

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-01

The post introduced Mods as small TypeScript functions that hook into actions such as tool calls, permission requests, and screen drawing, running before, after, or instead of the original behavior. They can rewrite prompts, block or retry tool calls, redact secrets from tool output, and add buttons or panes to the terminal or desktop app; Claude Code can also write, install, and hot-reload them in a session. Mods ship inside plugins, and on Team and Enterprise plans and machines with managed settings, the built-in `sec-default` loads first to stop user-installed Mods from taking risky actions such as overriding permission deny rules.

## Practical use

Mods provide extension points for adapting tool workflows, output redaction, and user interfaces while retaining existing plugin controls; the built-in `/diff` is itself a Mod that can be disabled or replaced.

## Evidence and limitations

Mods are not sandboxed and should only be installed from trusted sources. The stated purpose of `sec-default` is not a guarantee that every dangerous action will be prevented, and no test evidence was supplied.

[Source](https://claude.com/changelog/claude-code-mods)
