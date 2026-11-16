---
article_id: f52a2c2208372254c931
source_content_hash: 07c56d0a525e8a2cacab1f201505fb03d1cb78d6b41532906952a84b6d247f6a
generated_at: '2026-11-16T12:45:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 07c56d0a525e8a2cacab
source_anchor: View all web browser based logins with IP information for all users
  in your domain
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:11+00:00'
  source_content_hash: 07c56d0a525e8a2cacab1f201505fb03d1cb78d6b41532906952a84b6d247f6a
  reading_scope: full_text
---

# Admin SDK Reports API 新增登录、存储与应用使用监控功能

博客介绍 Admin SDK Reports API 当时新增的功能：安全报告包括登录审计（查看全域用户基于浏览器的登录记录及 IP 信息，可监控成功、失败和可疑登录）和授权应用列表（查看用户授权的第三方应用并可撤销访问）。使用报告包括用户级存储配额（按 Gmail、Drive、Google+ 照片拆分）和 Google+ 活跃使用（1天、7天、30天）及 Hangouts 参与次数。

**阅读价值：**帮助当时 Google Apps for Business、Education、Government 域的管理员通过 API 监控域内安全与用量数据。

**证据与限制：**仅适用于2013年公告中的 Google Apps for Business、Education 和 Government 版本；功能细节以当时的 API 文档为准，不代表现有功能。

[原文](https://workspaceupdates.googleblog.com/2013/10/monitor-user-logins-storage-consumption.html)
