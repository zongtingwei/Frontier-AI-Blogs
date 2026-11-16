---
article_id: ef04a8cd905c76502506
source_content_hash: 33ba3724b59bd0fa3dadd12bd6dc7b9af059010900a32b77b07288cf4644a16f
generated_at: '2026-11-16T12:49:26+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 33ba3724b59bd0fa3dad
source_anchor: To ensure that copies of all sent or received messages in your domain
  are stored in the associated users' Gmail mailboxes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:25+00:00'
  source_content_hash: 33ba3724b59bd0fa3dadd12bd6dc7b9af059010900a32b77b07288cf4644a16f
  reading_scope: full_text
---

# 确保 Google Vault 捕获域内全部邮件

博客提醒管理员启用“全面邮件存储”，因为该设置默认关闭。启用后，域内发送或接收的邮件副本会存入相关用户的 Gmail 邮箱，使 Vault 的保留策略、保全、搜索和导出涵盖这些邮件，包括 Calendar、Drive 等 G Suite 服务发送的邮件；终端用户无需操作。

**阅读价值：**适用于需要完整电子邮件留存、合规检索或导出的 G Suite 管理员，可在 Admin console 按组织单位启用并检查设置。

**证据与限制：**这是 2019 年博客介绍的 G Suite 设置；全面邮件存储默认关闭，Vault 仅适用于列出的 G Suite 版本或附加许可证。Calendar 的“Email Guests”邮件在未勾选发送副本且该设置关闭时不会存入 Gmail 邮箱。

[原文](https://workspaceupdates.googleblog.com/2019/10/gmail-vault-comprehensive-mail-storage.html)
