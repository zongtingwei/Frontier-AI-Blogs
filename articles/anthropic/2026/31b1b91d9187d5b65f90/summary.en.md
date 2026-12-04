---
article_id: 31b1b91d9187d5b65f90
source_content_hash: d9c4a5f10f05a50083556a87b4d0d17f78d68f573d4d3a2a6d3e5549ecc64c6c
source_summary_hash: 057206867f1dca987bf2ea2d48168688068f0c9eec1366c1a5312957a20fe0e4
generated_at: '2026-12-04T12:17:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: They're small TypeScript functions that hook into what Claude Code
  does
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:00+00:00'
  input_hash: 3cec090611b94e7b98cb5ce65dbc049fef67a3ecf30844abb9f2166a8622386e
---

# Claude Code Mods Customize Tool Behavior and Interfaces

The post introduced Mods as small TypeScript functions that hook into actions such as tool calls, permission requests, and screen drawing, running before, after, or instead of the original behavior. They can rewrite prompts, block or retry tool calls, redact secrets from tool output, and add buttons or panes to the terminal or desktop app; Claude Code can also write, install, and hot-reload them in a session. Mods ship inside plugins, and on Team and Enterprise plans and machines with managed settings, the built-in `sec-default` loads first to stop user-installed Mods from taking risky actions such as overriding permission deny rules.

## Practical use

Mods provide extension points for adapting tool workflows, output redaction, and user interfaces while retaining existing plugin controls; the built-in `/diff` is itself a Mod that can be disabled or replaced.

## Evidence and limitations

Mods are not sandboxed and should only be installed from trusted sources. The stated purpose of `sec-default` is not a guarantee that every dangerous action will be prevented, and no test evidence was supplied.

[Source](https://claude.com/changelog/claude-code-mods)
