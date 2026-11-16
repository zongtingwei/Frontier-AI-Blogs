---
article_id: ab1229b65bfa26e17375
source_content_hash: d256859ec36ce52acce0599f98693cad38ec35a474f7fe9d977ec2042ac64aeb
generated_at: '2026-11-16T12:44:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d256859ec36ce52acce0
source_anchor: You can also obtain the notification’s Message-ID which can be cross-referenced
  with the Email Audit logs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:12+00:00'
  source_content_hash: d256859ec36ce52acce0599f98693cad38ec35a474f7fe9d977ec2042ac64aeb
  reading_scope: full_text
---

# Admin Console 新增 Calendar 邮件通知日志

博客介绍 Admin Console 的 Calendar audit 部分新增日历邮件通知日志。日历的邀请、更新、RSVP 和共享等操作会生成邮件通知，这些通知可能被第三方日历客户端误触发或因 Gmail 过滤器配置、误删等原因丢失。每条日志记录通知类型、发件人、收件人及触发通知的日历客户端信息，并提供 Message-ID，可与 Email Audit logs 交叉核对以确认通知是否送达。

**阅读价值：**帮助台管理员可用这些日志排查用户日历邮件通知丢失或误触发的问题，并通过 Message-ID 与邮件审计日志比对确认投递状态。

**证据与限制：**为2017年面向管理员的日志功能公告，字段细节以当时帮助中心为准。

[原文](https://workspaceupdates.googleblog.com/2017/05/calendar-email-notification-logs-in.html)
