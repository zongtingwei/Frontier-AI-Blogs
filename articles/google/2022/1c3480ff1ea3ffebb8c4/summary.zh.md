---
article_id: 1c3480ff1ea3ffebb8c4
source_content_hash: 8a26361669f8af6fc5d07bcabaabe7dc9a4105915feeaef22b49a8ff4c9df5b8
generated_at: '2026-11-16T11:47:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8a26361669f8af6fc5d0
source_anchor: only admins with the DLP privilege can see DLP alerts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:33+00:00'
  source_content_hash: 8a26361669f8af6fc5d07bcabaabe7dc9a4105915feeaef22b49a8ff4c9df5b8
  reading_scope: full_text
---

# 按管理员角色控制告警中心可见性

Google Workspace 超级管理员可以创建自定义规则，确保只有拥有 DLP 权限的管理员能够查看 DLP 告警。与此前所有管理员都能看到 DLP 告警相比，该控制可限制列出、更新或删除告警的人员，并减少无关告警对其他管理员的干扰。

**阅读价值：**适合按职责分离安全告警访问权限，让 DLP 告警只暴露给需要处理的管理员。

**证据与限制：**博客说明该功能当时已对所有 Workspace 和旧版 G Suite Basic、Business 客户提供，但没有给出实际权限配置示例或审计效果数据。

[原文](https://workspaceupdates.googleblog.com/2022/08/admin-role-privileges-for-admin-alerts.html)
