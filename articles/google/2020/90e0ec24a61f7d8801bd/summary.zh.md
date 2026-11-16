---
article_id: 90e0ec24a61f7d8801bd
source_content_hash: 7f794db8f2e7a9137fa7ad890a73cdb00fe57be36a59edc558a28c577be4f248
generated_at: '2026-11-16T12:41:24+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7f794db8f2e7a9137fa7
source_anchor: audit logging is a critical component in effectively managing secure
  chat usage
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:24+00:00'
  source_content_hash: 7f794db8f2e7a9137fa7ad890a73cdb00fe57be36a59edc558a28c577be4f248
  reading_scope: full_text
---

# Google Chat 审计日志新增事件类型

博客宣布 Google Chat 审计日志新增若干用户事件记录，包括邀请发送、消息编辑、附件上传、附件下载、房间成员添加和移除。同时扩展了每条日志的字段，如消息 ID、房间 ID 与名称、附件名称与哈希、外部房间、房间历史设置、收件人和附件 URL。这些附加字段仅可通过 Reports API 或安全调查工具获取。

**阅读价值：**管理员可据此在域内审计聊天使用情况，并了解附加字段需通过 API 或安全调查工具访问，管理控制台默认提供该功能。

**证据与限制：**为当时发布说明，2020 年 10 月 27 日起逐步推出；不适用于 Workspace Essentials 和 Enterprise Essentials 版本，附加字段的获取渠道有明确限制。

[原文](https://workspaceupdates.googleblog.com/2020/10/new-events-in-google-chat-audit-logs.html)
