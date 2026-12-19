---
article_id: 2324cad272300665f378
source_content_hash: 5c1ffce3f7ccbb20c39b5622e61c820e0620734004dc04c43e79748713736252
source_summary_hash: 3ea5d3731eed04b08e17deabe686b8879c5fb88e82f47e48efa25f82a026e1af
generated_at: '2026-12-19T06:29:40+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It works with directory connectors whose developers have added file
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:40+00:00'
  input_hash: 83f177462fcc62b88876b50e0c83cbb739a10fc5ddb47913d05f24dda8d5a051
---

# Claude connectors support file transfers

The blog announced that users can ask Claude to send a file to a connected app or save a file offered by the app, such as placing a generated deck in cloud storage. It works only with directory connectors whose developers have added file support, and Claude asks before sending the first file to each app. Transfers were generally available on web, desktop, iOS, Android, and Claude Code except Claude Code on the web. They were on for Pro, Max, and Ultra; Free supported chats only and was still rolling out, while Team and Enterprise required an owner to enable them.

## Practical use

It can reduce manual downloading and uploading between Claude and connected apps such as cloud storage, while clarifying plan-specific activation.

## Evidence and limitations

Claude Code on the web is excluded, and connector developers must implement file support. Free access was still rolling out, and Team and Enterprise transfers were off by default.

[Source](https://claude.com/changelog/files-now-work-with-connectors)
