---
article_id: 411f91a38fa8cd6b6f19
source_content_hash: 78c6e0479c708c5f1f45a8a6a4986d1343ae1f9d4f71e6bd3d5e6bb61f8ff265
generated_at: '2026-11-16T12:44:36+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 78c6e0479c708c5f1f45
source_anchor: As of April 20, 2015, we will discontinue these deprecated APIs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:35+00:00'
  source_content_hash: 78c6e0479c708c5f1f45a8a6a4986d1343ae1f9d4f71e6bd3d5e6bb61f8ff265
  reading_scope: full_text
---

# Google Data API 迁移提醒：2015年4月停用旧版API

博客提醒开发者，Drive、Calendar及Google Apps for Work域名管理相关旧版API已陆续弃用，弃用期即将结束，自2015年4月20日起停用，之后相关调用和依赖功能将失效。官方建议迁移时一并切换到OAuth2授权，因ClientLogin、AuthSub和OpenID 2.0也已弃用并计划关闭；后续将邮件提醒仍使用弃用API的域名管理员。

**阅读价值：**开发者和管理员可据此在4月20日截止前规划API与授权协议迁移，避免应用功能中断。

**证据与限制：**停用时间以当时官方公告为准，具体替换API需查阅文中表格与链接；文中还注明Documents List API的弃用早在2012年9月已公告。

[原文](https://workspaceupdates.googleblog.com/2014/12/reminder-to-migrate-to-updated-google.html)
