---
article_id: 3f1f3f45de0a949a6231
source_content_hash: c46864cd22474f74a4230c28c87adcf0cf1aee8d62fb7acf5214c170c9658903
generated_at: '2026-12-17T05:36:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c46864cd22474f74a423
source_anchor: The new Audit Log's Marketplace Login Activity page lists when a user
  successfully logs in to Google Apps
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:34+00:00'
  source_content_hash: c46864cd22474f74a4230c28c87adcf0cf1aee8d62fb7acf5214c170c9658903
  reading_scope: full_text
---

# 审计 Marketplace 应用的成功登录记录

博客当时介绍，新 Audit Log 的 Marketplace Login Activity 页面会列出用户成功登录账户中已安装 Google Apps Marketplace 应用的时间。每条自动日志包含应用名称、登录页 URL、用户主电子邮件地址和活动日期，支持所有语言及所列各 Google Apps 版本。

**阅读价值：**管理员可据此按页面核对具体用户、应用和日期的成功登录活动，用于历史账户访问审计。

**证据与限制：**只明确记录成功登录，未说明失败尝试、日志保留期、查询导出方式或异常检测能力。

[原文](https://workspaceupdates.googleblog.com/2012/03/audit-your-marketplace-app-logins.html)
