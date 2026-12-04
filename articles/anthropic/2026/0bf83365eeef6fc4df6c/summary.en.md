---
article_id: 0bf83365eeef6fc4df6c
source_content_hash: c2cabff4a35e40270c476517beebd2fd6382483961d275d80fb5773f65e17273
source_summary_hash: fa22f59fad7626cb6346a6263e922491ee114f6aa3fbf3a8c67dec1955fe00ca
generated_at: '2026-12-04T12:16:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: A task on a remote server keeps running after you exit
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:04+00:00'
  input_hash: 40cf2fbc5c978dd00aa617a890fd49da8c715f714ad4ec51de1a3963715b0fcc
---

# Claude Code Supports Background MCP Tasks for Long Jobs

The changelog says that when an MCP server ran a tool call as a task, long jobs such as report exports or builds immediately moved to the background, allowing Claude Code to continue the session and return the result when the job ended. Users could view and stop tasks through `/tasks`. A task on a remote server continued after the user exited, and resuming the same session picked it up again. MCP tasks were in public beta in the Claude Code terminal, requiring a supporting server connected on protocol revision 2026-07-28; VS Code and the desktop app did not yet support them. Setting `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` made Claude wait instead.

## Practical use

Teams could delegate lengthy exports and builds to a task-capable MCP server while continuing other work, then view, stop, or resume remote jobs as needed.

## Evidence and limitations

At the time, the public beta was terminal-only, unavailable in VS Code and the desktop app, and dependent on server support and the specified protocol revision. Synchronous waiting required disabling background execution through the environment variable.

[Source](https://claude.com/changelog/claude-code-mcp-tasks)
