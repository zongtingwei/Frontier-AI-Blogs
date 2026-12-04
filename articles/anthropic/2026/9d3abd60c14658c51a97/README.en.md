# Claude Code Can Deny Permission Requests and Continue Unattended Sessions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

The changelog says setting `permissions.denyInsteadOfPrompting` to `true` denied tool calls that would otherwise wait for user permission while allowing the turn to continue. Paired with auto mode, it denied any call that would still require a prompt, preventing unattended sessions from stopping at permission requests. From Claude Code 2.1.319, this worked in terminal sessions, `-p` runs, the VS Code extension, local desktop sessions, subagents, and agent teams. Users could set it themselves or organizations could use managed settings, but a repository could not set it. It also removed Claude's question and plan tools, so the changelog advised leaving it off when Claude should ask questions.

## Practical use

This supported a deny-and-continue permission policy for unattended automation, avoiding interruptions for manual confirmation while clarifying user and organization configuration boundaries.

## Evidence and limitations

The setting denied calls that would otherwise prompt and removed the question and plan tools, making it unsuitable for workflows dependent on interactive clarification or plan confirmation. It required Claude Code 2.1.319 or later and could not be configured by a repository.

[Source](https://claude.com/changelog/claude-code-deny-instead-of-prompting)
