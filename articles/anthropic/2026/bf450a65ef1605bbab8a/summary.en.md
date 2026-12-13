---
article_id: bf450a65ef1605bbab8a
source_content_hash: 63ad51a56525b19438466710f55bc66335242d8ce873021c5f248496cd3775b0
source_summary_hash: 7d040eca9048245d1d835072fe513a76628df8759c225b96b3b6215b198da7a8
generated_at: '2026-12-13T12:40:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Tag can now use your connectors for requests you make in a channel.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:54+00:00'
  input_hash: 4f40a395a5cde1be913610be5427a5e8020bed6b425bab40ab65b8a50cbc728c
---

# Claude Tag now supports personal connectors in channels

Claude Tag now supports personal connectors: when requests are made in Slack channels, Claude can use tools connected to the user's own account (such as personal calendar, Drive, or CRM) instead of only the shared connectors administrators attach to the channel. Users can review each response before posting, or use auto mode to post automatically (sensitive content still requires review), and Enterprise admins can require review for everyone. Activity is still attributed to the user's personal account, while the channel's own work continues through the channel service account.

## Practical use

The post clarifies the use cases and boundaries: it suits supervised collaboration (e.g., checking merged PRs against personal documents), while unattended tasks and channel-level operations still need shared connectors. It helps teams plan connector governance (proxy identity, personal-connector-only, or per-tool configuration).

## Evidence and limitations

It is a product announcement without evaluation data. Personal connectors do not support unattended runs; the feature launches first on the Team plan with Enterprise to follow, and availability should be confirmed in official documentation.

[Source](https://claude.com/resources/articles/claude-tag-now-supports-personal-connectors-in-channels)
