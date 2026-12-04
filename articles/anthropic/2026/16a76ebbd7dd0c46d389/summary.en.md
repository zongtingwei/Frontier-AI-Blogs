---
article_id: 16a76ebbd7dd0c46d389
source_content_hash: 201a52badb5726dff4ecdf4d986bc5175237b5071f501a048f0bafe4048114b8
source_summary_hash: 785190fb0760e43a84e8dd4ea2f2b9c4d5e319269b71c48e7e4aa69ee2ed4e1a
generated_at: '2026-12-04T12:16:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Skills and plugins you've enabled on your claude.ai account now sync
  to Claude Code sessions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:43+00:00'
  input_hash: be1753bf7424aff488c3fa9b8983bd4eb4a3f8af5b6ce96b5cdd604c877ea787
---

# claude.ai skills and plugins sync to Claude Code

Skills and plugins enabled on a claude.ai account synced to terminal Claude Code sessions signed into the same account, removing the need to install them twice or maintain two copies. If Claude edited a synced skill in the terminal, Claude Code explained that the change was not saved to the account and how to save it. Users could opt out by setting syncClaudeAiSkills or syncClaudeAiPlugins to false.

## Practical use

It reduces duplicate setup between the web account and terminal environment and clarifies how edits and opt-outs are handled.

## Evidence and limitations

Sync applied to terminal sessions using the same account, and terminal edits to synced skills were not automatically saved back to the account.

[Source](https://claude.com/changelog/claude-code-syncs-skills-and-plugins)
