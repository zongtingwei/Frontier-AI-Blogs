---
article_id: 7055b66dde30ecc4b7aa
source_content_hash: b6b024588524c72c80ca542122b6fb3df3d75444beb5fcbb4b03d38b3704bbdd
generated_at: '2026-11-16T11:33:24+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b6b024588524c72c80ca
source_anchor: Requests expire after three days if not approved.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:24+00:00'
  source_content_hash: b6b024588524c72c80ca542122b6fb3df3d75444beb5fcbb4b03d38b3704bbdd
  reading_scope: full_text
---

# Google Vault 导出操作新增多方审批

博客介绍将多方审批扩展至 Google Vault 的创建导出操作：启用后，管理员在 Vault 界面发起导出，须由另一名获授权管理员在管理控制台审批后才能执行。审批人可为超级管理员或获委派角色的管理员，会收到邮件通知；请求三天未获批准即过期，Vault 审批可与其他设置分开启用。

**阅读价值：**可为敏感数据导出建立双人审核流程，并通过角色委派分配审批职责。

**证据与限制：**默认关闭，要求符合许可条件且至少有两个超级管理员账号。适用 Enterprise Standard/Plus、Enterprise Essentials Plus、Education Standard/Plus；API 发起的导出不要求多方审批。本文明确新增的是创建导出审批，不能据安全描述推断所有搜索或删除操作均受保护。

[原文](https://workspaceupdates.googleblog.com/2025/12/protect-vault-actions-multi-party-approvals.html)
