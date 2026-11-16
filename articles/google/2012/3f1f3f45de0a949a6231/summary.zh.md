---
article_id: 3f1f3f45de0a949a6231
source_content_hash: c46864cd22474f74a4230c28c87adcf0cf1aee8d62fb7acf5214c170c9658903
generated_at: '2026-11-16T12:45:29+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c46864cd22474f74a423
source_anchor: lists when a user successfully logs in to Google Apps Marketplace applications
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:28+00:00'
  source_content_hash: c46864cd22474f74a4230c28c87adcf0cf1aee8d62fb7acf5214c170c9658903
  reading_scope: full_text
---

# 审计 Marketplace 应用登录记录

博客介绍新的审计日志中新增 Marketplace Login Activity 页面，列出用户何时成功登录账号中安装的 Google Apps Marketplace 应用。每条记录包含应用名称、登录页 URL、用户主邮箱地址和活动日期。

**阅读价值：**管理员可据此审计和追踪组织内 Marketplace 应用的用户登录活动，用于安全合规检查。

**证据与限制：**仅记录成功登录事件；适用于 Google Apps、Business、Government 和 Education 版本。

[原文](https://workspaceupdates.googleblog.com/2012/03/audit-your-marketplace-app-logins.html)
