---
article_id: a31ec5f8a639d1df5b05
source_content_hash: 8d244dbce5dc05a5ad8c17069a6bcbb3c8d7317cdf6ed9a6245bcae8ab889396
generated_at: '2026-11-16T12:53:52+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8d244dbce5dc05a5ad8c
source_anchor: new endpoints for managing settings. These new endpoints cover the
  following features
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:51+00:00'
  source_content_hash: 8d244dbce5dc05a5ad8c17069a6bcbb3c8d7317cdf6ed9a6245bcae8ab889396
  reading_scope: full_text
---

# Gmail API 新增设置相关端点

博客介绍 Gmail API 新增管理设置的端点，涵盖过滤器、转发地址与自动转发、IMAP 和 POP 设置、Send-as 别名、签名和休假回复等。开发者首次可检索和更新别名的签名、配置外部转发、通过外部服务商发送邮件的别名、在休假消息中使用 HTML，以及操作 gmail.com 账号的设置。该更新实际上取代了 Admin SDK 的 Email Settings API，后者即日弃用，2017 年 7 月 7 日完全关闭。

**阅读价值：**开发者可据此编写脚本自动更新用户签名、按日历忙碌状态设置自动回复等；使用旧 Email Settings API 的集成可参照官方迁移指南移植到 Gmail API。

**证据与限制：**多数设置端点适用于任何 Google Apps 或 Gmail 账号，但修改 send-as 别名或转发等敏感操作仅限拥有全域权限的服务账号；即将支持邮箱受托人管理；信息基于 2016 年公告，当前 API 状态以官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2016/07/gmail-api-new-endpoints-for-settings.html)
