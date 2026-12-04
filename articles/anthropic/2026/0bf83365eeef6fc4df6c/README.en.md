# Claude Code Supports Background MCP Tasks for Long Jobs

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

The changelog says that when an MCP server ran a tool call as a task, long jobs such as report exports or builds immediately moved to the background, allowing Claude Code to continue the session and return the result when the job ended. Users could view and stop tasks through `/tasks`. A task on a remote server continued after the user exited, and resuming the same session picked it up again. MCP tasks were in public beta in the Claude Code terminal, requiring a supporting server connected on protocol revision 2026-07-28; VS Code and the desktop app did not yet support them. Setting `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` made Claude wait instead.

## Practical use

Teams could delegate lengthy exports and builds to a task-capable MCP server while continuing other work, then view, stop, or resume remote jobs as needed.

## Evidence and limitations

At the time, the public beta was terminal-only, unavailable in VS Code and the desktop app, and dependent on server support and the specified protocol revision. Synchronous waiting required disabling background execution through the environment variable.

[Source](https://claude.com/changelog/claude-code-mcp-tasks)
