---
article_id: 2324cad272300665f378
source_content_hash: 5c1ffce3f7ccbb20c39b5622e61c820e0620734004dc04c43e79748713736252
generated_at: '2026-12-19T06:29:40+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5c1ffce3f7ccbb20c39b
source_anchor: It works with directory connectors whose developers have added file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:39+00:00'
  source_content_hash: 5c1ffce3f7ccbb20c39b5622e61c820e0620734004dc04c43e79748713736252
  reading_scope: full_text
---

# Claude 连接器支持文件传输

博客介绍，用户当时可让 Claude 将文件发送到已连接应用，或保存应用提供的文件，例如把生成的演示文稿存入云存储。该能力仅适用于开发者已添加文件支持的目录连接器，Claude 首次向每个应用发送文件前会询问。文件传输在网页、桌面、iOS、Android 和非网页版 Claude Code 正式可用；Pro、Max、Ultra 默认开启，Free 仅限聊天且仍在推出，Team 和 Enterprise 需 Owner 开启。

**阅读价值：**减少在 Claude 与云存储等已连接应用之间手动下载、上传文件的步骤，并明确各方案的启用方式。

**证据与限制：**不支持网页版 Claude Code，且连接器开发者必须实现文件支持；免费版当时仍分阶段开放，团队和企业版默认关闭。

[原文](https://claude.com/changelog/files-now-work-with-connectors)
