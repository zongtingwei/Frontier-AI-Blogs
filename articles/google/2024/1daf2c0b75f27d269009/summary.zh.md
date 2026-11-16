---
article_id: 1daf2c0b75f27d269009
source_content_hash: d1c028a9257646f36585037067b6dc17ee378063dae9c376afa6eb583bc770e0
generated_at: '2026-11-16T11:39:11+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d1c028a9257646f36585
source_anchor: The new roles of Groups Editor and Groups Reader offer delegated admin
  permissions for groups
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:10+00:00'
  source_content_hash: d1c028a9257646f36585037067b6dc17ee378063dae9c376afa6eb583bc770e0
  reading_scope: full_text
---

# Groups Editor 与 Groups Reader 角色正式可按群组类型配置

博客宣布 Groups Editor 和 Groups Reader 角色正式开放，可分别用于安全群组或非安全群组。相较拥有所有群组权限的 Groups Admin，这些角色支持委派管理，并可通过条件限制对敏感群组的访问。

**阅读价值：**适合按职责拆分群组管理权限，降低管理员直接接触全部群组和敏感群组的范围。

**证据与限制：**该功能面向符合条件的 Google Workspace Enterprise 和 Education 版本。管理员仍需通过 Cloud Identity Groups API、Admin Console 或 Admin SDK Groups API 配置群组和角色；终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2024/12/provision-groups-admin-role-for-specific-group-types-general-availability.html)
