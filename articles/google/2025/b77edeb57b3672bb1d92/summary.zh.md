---
article_id: b77edeb57b3672bb1d92
source_content_hash: fb17929c9ddd31032f6f4ba4d407bd253b971b2e82169be260bbd245f7bf28b9
generated_at: '2026-11-16T11:36:54+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fb17929c9ddd31032f6f
source_anchor: email systems using 3DES for SMTP connections will be unable to deliver
  emails to Gmail accounts.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:54+00:00'
  source_content_hash: fb17929c9ddd31032f6f4ba4d407bd253b971b2e82169be260bbd245f7bf28b9
  reading_scope: full_text
---

# Gmail 公告停止支持入站 SMTP 连接使用 3DES

博客宣布 Gmail 自2025年5月30日起停止支持入站 SMTP 连接使用 3DES，并说明此后仍使用该密码套件的邮件系统将无法向 Gmail 账号投递邮件，目的是降低过时加密方式相关风险。官方要求检查所有发信系统并改用受支持的较新 TLS 密码套件；近期曾通过 3DES 向 Gmail 发信的域会收到通知，接收相关邮件的用户也会看到警告。

**阅读价值：**可作为邮件基础设施迁移的核查依据，定位仍使用 3DES 的发信系统，并通过原文帮助中心入口检查流量和支持的密码套件。

**证据与限制：**公告适用于所有 Workspace 客户，变更范围是 Gmail 入站 SMTP 的 3DES 支持；正文未列替代密码套件清单，也未提供实际迁移或投递测试结果。

[原文](https://workspaceupdates.googleblog.com/2025/05/update-for-gmail-support-for-the-3des-encryption-cipher-for-incoming-smtp-connections.html)
