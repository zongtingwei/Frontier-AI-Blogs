---
article_id: 46f4e4bea6547b00b11c
source_content_hash: e055a591060d8f109867830a66a01c68cfae92924cab1beaf985d8b927b0f076
generated_at: '2026-11-16T12:44:46+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e055a591060d8f109867
source_anchor: This change gives administrators more granular delegation of group
  admin responsibilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:46+00:00'
  source_content_hash: e055a591060d8f109867830a66a01c68cfae92924cab1beaf985d8b927b0f076
  reading_scope: full_text
---

# 按群组类型细分 Groups Admin 管理权限

博客介绍 Groups Admin 角色现在可分别分配给安全群组或非安全群组。此前该角色可访问组织内所有群组；此次调整支持更细粒度地委派群组管理职责，将敏感群组的访问限制在确有需要的管理员范围内。该功能处于开放测试阶段，无需额外报名。

**阅读价值：**管理员可通过 Admin Console 或 Cloud Identity Groups API 将群组设为安全群组，再通过相关管理界面或 API 管理群组权限。

**证据与限制：**开放测试功能仅适用于 Enterprise Standard、Enterprise Plus、Education Plus 和 Education Standard；终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2024/02/provision-groups-admin-role-for-specific-group-types-open-beta.html)
