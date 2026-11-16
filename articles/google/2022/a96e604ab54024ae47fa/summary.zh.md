---
article_id: a96e604ab54024ae47fa
source_content_hash: 49037c5f6a3b4adcf9eba5fcdda9f64dea57a8fb131a66d951e28946f8f1274f
generated_at: '2026-11-16T11:46:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 49037c5f6a3b4adcf9eb
source_anchor: Today, we’re announcing the ability to personalize multi-send emails
  with mail merge tags like @firstname and @lastname
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:59+00:00'
  source_content_hash: 49037c5f6a3b4adcf9eba5fcdda9f64dea57a8fb131a66d951e28946f8f1274f
  reading_scope: full_text
---

# Gmail 多人发送邮件支持内置合并标签

博客介绍，Gmail 的 multi-send 模式可使用 @firstname、@lastname、@fullname 和 @email 等邮件合并标签，为大量收件人生成个性化邮件。姓名优先取自 Google Contacts；未收录联系人时，系统会根据姓名格式推断，发送前还可向自己发送预览，预览使用第一位收件人的对应值。

**阅读价值：**适合活动通知、客户通讯等批量邮件，在保留独立回复线程的同时加入收件人称呼和地址信息。

**证据与限制：**当时必须先开启 multi-send，且仅支持列出的四种内置标签；自定义标签基于表格的支持属于未来版本。姓名推断可能不准确，博客建议将收件人加入 Google Contacts。个人 Google 账号及列出的不支持版本不可用。

[原文](https://workspaceupdates.googleblog.com/2022/10/gmail-built-in-mail-merge-tags.html)
