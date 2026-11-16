---
article_id: c09d241d030de2c4f011
source_content_hash: dfb80c4b41e8341d0280cc44224d4c3781ca4e310f3f0684b1e16089a9190e98
generated_at: '2026-11-16T12:44:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: dfb80c4b41e8341d0280
source_anchor: grant access to the respective sections of the Admin Console App, and
  through the Directory API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:07+00:00'
  source_content_hash: dfb80c4b41e8341d0280cc44224d4c3781ca4e310f3f0684b1e16089a9190e98
  reading_scope: full_text
---

# Admin console 新增 Calendar 相关管理员权限

博客宣布 G Suite 超级管理员现在可向受委托管理员分配新增的 Calendar 和 Calendar Resources 权限，从而委派 Admin console 中 Calendar Settings 部分或 Calendar Resources 部分（适合设施管理者）的管理。分配这些权限将授予相应 Admin console 部分及 Directory API 的访问权，但不允许通过 Google Calendar 应用或 Calendar API 管理资源日历或用户日历。更新面向所有 G Suite 版本，1-3天完成全面推出，仅影响管理员。

**阅读价值：**帮助超级管理员按职责细分管理权限，例如将 Calendar Resources 管理委派给设施管理者，而无需授予更高权限。

**证据与限制：**为2017年发布说明，权限边界描述以当时官方权限定义文档为准。

[原文](https://workspaceupdates.googleblog.com/2017/03/new-calendar-administrator-privileges-in-admin-console.html)
