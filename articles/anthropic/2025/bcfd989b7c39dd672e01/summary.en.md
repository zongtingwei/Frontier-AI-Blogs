---
article_id: bcfd989b7c39dd672e01
source_content_hash: 406a0a38d827b0eeeb5dbc855cbde331c5df976408b5827d85126e95b6d068fe
source_summary_hash: 4355350ac1bebe54bc5f757d19ae5b749622c25a24fd28254db701e37f1da855
generated_at: '2026-11-13T10:49:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude gathers context from recent channel and thread messages in Slack
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 5bd8a453caf3ae77b4cd4dca238152057c0741f1bae6add824160f76edd4a8f9
---

# Claude Code and Slack

The article describes a Slack integration then in research-preview testing: after users mention @Claude, the system detects coding requests and starts a web-based Claude Code session, with explicit designation as a coding task also supported. Claude gathers recent channel and thread messages, selects task targets from authorized repositories, and reports progress back to the original thread. On completion it provides the full session and a pull-request entry point; use requires installing the Slack app, signing in, and having web access.

## Practical use

Shows how to pass bugs, change suggestions, and debugging context from team discussions into coding sessions, reducing manual task-preparation steps.

## Evidence and limitations

This is a beta feature description at the time, dependent on app installation, account authentication, and web permissions. The article provides no data on repository-selection accuracy, task success rates, or efficiency.

[Source](https://claude.com/resources/articles/claude-code-and-slack)
