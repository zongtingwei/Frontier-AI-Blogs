---
article_id: c252a4ee6f0b1a5505a6
source_content_hash: 1a5a4fa0aabedcdd01f4321917a4f960f09d94ae4b0f021c1ad76c4bfa2e3e28
generated_at: '2026-11-16T11:42:43+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1a5a4fa0aabedcdd01f4
source_anchor: Google Workspace Admins can now configure a number of App Access Control
  (AAC) policies at the Organizational Unit (OU) level
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:43+00:00'
  source_content_hash: 1a5a4fa0aabedcdd01f4321917a4f960f09d94ae4b0f021c1ad76c4bfa2e3e28
  reading_scope: full_text
---

# 应用访问控制可按组织单位配置

Google Workspace管理员现在可以在组织单位（OU）级别配置部分App Access Control策略，此前只能按域配置。可配置内容包括用户访问未配置第三方应用时的处理方式、内部应用访问受限Workspace API的权限，以及被阻止应用的自定义提示消息；教育版还支持按OU配置未配置应用访问请求。

**阅读价值：**管理员可以针对不同组织单位制定更细的第三方和内部应用访问策略，减少整域统一设置带来的过度放行或限制，并为教育场景按OU管理未配置应用请求。

**证据与限制：**更新只涵盖博客列出的AAC策略，不代表所有应用访问控制都可按OU配置。功能按原文为所有Workspace客户提供，且发布采用渐进式 rollout；博客没有提供安全效果或误拦截率评测。

[原文](https://workspaceupdates.googleblog.com/2024/03/organizational-unit-level-app-access-controls.html)
