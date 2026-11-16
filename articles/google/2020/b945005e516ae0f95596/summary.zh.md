---
article_id: b945005e516ae0f95596
source_content_hash: 217d67bc837e6b4ed3f40f4b6f62c030bb635441e0517cad01d69403a5105124
generated_at: '2026-11-16T12:48:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 217d67bc837e6b4ed3f4
source_anchor: Security groups help you easily regulate, audit, and monitor groups
  used for permission and access control
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:27+00:00'
  source_content_hash: 217d67bc837e6b4ed3f40f4b6f62c030bb635441e0517cad01d69403a5105124
  reading_scope: full_text
---

# 安全群组测试版用于权限与访问控制管理

Google 开放安全群组 Beta，可为现有 Google Group 添加安全标签，以区分邮件列表群组，并用于权限和访问控制管理。被标记后，外部群组和非安全群组不能加入安全群组，安全标签也不能移除；官方当时还计划提供更细粒度的管理员角色。

**阅读价值：**管理员可用安全标签识别需要审计和监控的访问控制群组，减少依赖命名约定的管理方式。群组可通过 Cloud Identity Groups API、Admin SDK Groups API 或 Admin console 管理。

**证据与限制：**原文说明功能当时处于 Beta，未来的细粒度管理员角色尚未推出。没有终端用户设置，且限制和保证仅针对文中描述的群组类型。

[原文](https://workspaceupdates.googleblog.com/2020/09/security-groups-beta.html)
