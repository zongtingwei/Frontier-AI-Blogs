---
article_id: 52a88f01b75ad60d1a2d
source_content_hash: 55e6f56df1d419fab00f415a81a4966ec79d5ad450c7e2a33640d911c49f6d34
generated_at: '2026-11-16T12:44:19+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 55e6f56df1d419fab00f
source_anchor: provide admins with access to their users’ Google Groups activity via
  the Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:17+00:00'
  source_content_hash: 55e6f56df1d419fab00f415a81a4966ec79d5ad450c7e2a33640d911c49f6d34
  reading_scope: full_text
---

# 管理控制台审计日志新增 Google Groups 支持

博客介绍 Google Apps 管理控制台审计日志新增对 Google Groups for Business 的支持，管理员可通过管理控制台和 Reports API 查看用户的 Groups 活动。审计记录涵盖群组设置与权限变更、审核操作，以及成员增删、封禁/解封、邀请和加入等操作，还可为 Groups 审计事件设置自定义提醒。

**阅读价值：**管理员可据此监控和排查域内用户的 Groups 操作，并配置针对重要群组事件的告警。

**证据与限制：**功能仅面向管理员，为2015年的 Google Apps 发布信息，具体日志事件名称需查阅当时帮助中心和开发者文档。

[原文](https://workspaceupdates.googleblog.com/2015/09/google-groups-support-in-admin-console.html)
