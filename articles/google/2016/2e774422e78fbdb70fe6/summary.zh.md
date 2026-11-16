---
article_id: 2e774422e78fbdb70fe6
source_content_hash: 93f0cf8b5f443a71ae1a6e87798a3a07493ed965e122940b48fc5b3d82d220a9
generated_at: '2026-11-16T12:54:11+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 93f0cf8b5f443a71ae1a
source_anchor: when Gmail detects abuse of the SMTP relay service by a domain’s user,
  we will now send admins a list of the users affected
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:10+00:00'
  source_content_hash: 93f0cf8b5f443a71ae1a6e87798a3a07493ed965e122940b48fc5b3d82d220a9
  reading_scope: full_text
---

# Gmail SMTP Relay 滥用检测更新

博客介绍 Gmail 检测到域内用户滥用 SMTP Relay 服务时，会向管理员发送受影响用户名单及排查步骤。管理员应扫描这些用户的所有设备并要求更改密码，以阻止继续滥用；文章强调垃圾邮件可能损害域名对其他邮件服务商的信誉并影响邮件流转。

**阅读价值：**可作为管理员处理 SMTP Relay 账号泄露或滥发邮件事件的响应依据，帮助定位账户、执行设备扫描和密码轮换。

**证据与限制：**这是当时首次推出的滥用通知步骤，文章未说明检测准确率、误报率或后续防护机制；建议属于运维响应措施，不代表已证明能避免所有邮件信誉损害。

[原文](https://workspaceupdates.googleblog.com/2016/10/updates-to-gmails-smtp-relay-abuse.html)
