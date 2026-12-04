---
article_id: c01ab1ab932c1aac122c
source_content_hash: db4a2d5b191320ac59b8ecb2c029d3ae8ce49f2b71d71c41c664906291ba906b
source_summary_hash: 16a50913182ff330e8ad15d359d8e7dfc6bd8b58274bf273cfcc527b673be0ba
generated_at: '2026-12-04T12:16:58+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The auto mode classifier uses a small number of extra tokens per tool
  call.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:58+00:00'
  input_hash: 7e07efd8ae20277b227a47d86f0b84609212ece769ed8e346b84eef5ef532d22
---

# Auto Mode Becomes the Default in Claude Code

Starting August 14, new Claude Code sessions on Pro, Max, and Team run in auto mode. Users who pinned a default see no change, while those who selected another default themselves may receive a one-time prompt offering to switch. The auto mode classifier uses a small number of additional tokens per tool call, but as of August 7, users on those three plans were no longer charged for that overhead. Auto mode remains opt-in on Claude Enterprise, the Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, and Microsoft Foundry. Enterprise administrators can make it the default through managed settings.

## Practical use

This clarifies the default mode for new sessions, whether existing preferences remain intact, how classifier overhead is billed, and how enablement differs across deployment channels.

## Evidence and limitations

The announcement gives no year, exact token overhead, or classifier performance results. The default change does not cover the listed Enterprise and cloud channels, and users with a pinned default are unaffected.

[Source](https://claude.com/changelog/claude-code-auto-mode-default)
