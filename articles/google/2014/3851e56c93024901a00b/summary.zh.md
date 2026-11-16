---
article_id: 3851e56c93024901a00b
source_content_hash: cb3b6fb857ef212588c031f5873632cf1d19674c2ff5c903a581f47d654645f8
generated_at: '2026-11-16T12:44:57+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: cb3b6fb857ef212588c0
source_anchor: granted to a user for an entire organization, or only for specific
  organizational units
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:56+00:00'
  source_content_hash: cb3b6fb857ef212588c031f5873632cf1d19674c2ff5c903a581f47d654645f8
  reading_scope: full_text
---

# Google Vault 权限支持按组织单位分配

博客介绍当时 Google Vault 的 Manage Exports 和 Manage Searches 权限可授予整个组织或仅特定组织单位（OU）。例如可为 Vault 管理员授予全组织的 Manage Searches 权限，同时只授予一个 OU 的 Manage Exports 权限。权限仍由 Google Apps 管理员在管理控制台中分配，适用于两个发布轨道。

**阅读价值：**用于了解当时 Vault 权限粒度变化，管理员可据此细化导出与搜索权限的分配范围，实现最小权限管理。

**证据与限制：**原文未说明权限生效细节或限制条件；内容反映2014年5月的功能状态。

[原文](https://workspaceupdates.googleblog.com/2014/05/assign-vault-privileges-based-on.html)
