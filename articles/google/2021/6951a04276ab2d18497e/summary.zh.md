---
article_id: 6951a04276ab2d18497e
source_content_hash: 4448cae4f942ef3628cd78a7b6af09717fc8227edc2d07475dbbd4008082e367
generated_at: '2026-11-16T13:13:02+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4448cae4f942ef3628cd
source_anchor: Admins can now specify which attributes they’d like to make available
  for the LDAP Client
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:01+00:00'
  source_content_hash: 4448cae4f942ef3628cd78a7b6af09717fc8227edc2d07475dbbd4008082e367
  reading_scope: full_text
---

# Secure LDAP 客户端可按属性控制可用字段

Secure LDAP 服务新增属性选择功能，管理员可以决定 LDAP 客户端可访问系统属性、组织可见的公开自定义属性，以及仅用户和管理员可见的私有自定义属性。系统属性无法关闭；私有属性可能暴露个人信息，属性名称还必须遵守字符、唯一性等规则，名称与系统属性冲突时返回系统属性值。

**阅读价值：**管理员可按最小必要范围配置 LDAP 返回字段，控制传统 LDAP 应用访问 Google Workspace 或 Cloud Identity 用户资料的范围。

**证据与限制：**私有自定义属性会向 LDAP 客户端公开，应谨慎配置；不符合命名规则的相关属性值会从 LDAP 响应中排除。功能仅面向原文列出的 Enterprise、Education 和 Cloud Identity Premium 等客户版本。

[原文](https://workspaceupdates.googleblog.com/2021/05/specify-available-attributes-for-secure-ldap-client.html)
