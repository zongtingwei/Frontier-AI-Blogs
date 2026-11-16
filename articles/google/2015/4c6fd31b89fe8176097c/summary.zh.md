---
article_id: 4c6fd31b89fe8176097c
source_content_hash: eb9acc029175718030537a1542f9eddbfadf1ceee8b8de5c5723a7ca4a5a9ffc
generated_at: '2026-11-16T12:55:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: eb9acc02917571803053
source_anchor: Calls to these APIs and any features in your application that depend
  on them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:55:56+00:00'
  source_content_hash: eb9acc029175718030537a1542f9eddbfadf1ceee8b8de5c5723a7ca4a5a9ffc
  reading_scope: full_text
---

# 弃用的 Google Apps Admin API 将停止服务

Google 宣布从 2015 年 4 月 20 日起停止已弃用的 Google Apps Admin API，依赖这些 API 的调用和应用功能届时将无法工作。官方建议迁移时改用 OAuth2，并说明 ClientLogin、AuthSub 和 OpenID 2.0 也计划在同日关闭。Email Migration API v1 和 v2 的替代方案改为 Gmail API，其中 v2 计划于 2015 年 11 月 1 日停止。

**阅读价值：**开发者可据此盘点受影响的域管理、Drive、Calendar 和邮件迁移集成，制定 API 与授权协议迁移计划。

**证据与限制：**原文未列出完整的停用 API 与替代 API 对照表；停用日期和迁移路径属于当时官方安排，具体改造仍需参考迁移指南。

[原文](https://workspaceupdates.googleblog.com/2015/03/final-reminder-deprecated-google-apps.html)
