---
article_id: 9d3abd60c14658c51a97
source_content_hash: 71271b9fa3c3ca10a761223ebc2fd7f3752ce775ca77d959bcea6390cc221d4e
source_summary_hash: f6a65320bbb89947b6588737b35e95b6ed29a314d42dc22c21d00570b65abfd4
generated_at: '2026-12-04T12:16:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: a tool call that would have waited for you is denied while the turn
  continues
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:02+00:00'
  input_hash: 334806d366f30c7bec4b0e337e986cd2e85c9a61d3933892b981d6957bff709d
---

# Claude Code Can Deny Permission Requests and Continue Unattended Sessions

The changelog says setting `permissions.denyInsteadOfPrompting` to `true` denied tool calls that would otherwise wait for user permission while allowing the turn to continue. Paired with auto mode, it denied any call that would still require a prompt, preventing unattended sessions from stopping at permission requests. From Claude Code 2.1.319, this worked in terminal sessions, `-p` runs, the VS Code extension, local desktop sessions, subagents, and agent teams. Users could set it themselves or organizations could use managed settings, but a repository could not set it. It also removed Claude's question and plan tools, so the changelog advised leaving it off when Claude should ask questions.

## Practical use

This supported a deny-and-continue permission policy for unattended automation, avoiding interruptions for manual confirmation while clarifying user and organization configuration boundaries.

## Evidence and limitations

The setting denied calls that would otherwise prompt and removed the question and plan tools, making it unsuitable for workflows dependent on interactive clarification or plan confirmation. It required Claude Code 2.1.319 or later and could not be configured by a repository.

[Source](https://claude.com/changelog/claude-code-deny-instead-of-prompting)
