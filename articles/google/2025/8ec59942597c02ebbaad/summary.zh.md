---
article_id: 8ec59942597c02ebbaad
source_content_hash: db233c67905c05516d9ce15c38e2488de726fc63c03b3ee72a14bde24bbb7e27
generated_at: '2026-11-16T11:35:26+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: db233c67905c05516d9c
source_anchor: This is helpful when admins need to sync their groups from an external
  source
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:25+00:00'
  source_content_hash: db233c67905c05516d9ce15c38e2488de726fc63c03b3ee72a14bde24bbb7e27
  reading_scope: full_text
---

# Google Groups 锁定功能正式推出，限制群组敏感变更

博客宣布 Google Groups 的“Locked”标签正式推出，用于限制群组名称、邮箱、成员及角色等变更，帮助通过 Entra ID 等外部系统同步群组的管理员减少数据不一致。锁定默认限制群组所有者和管理者等终端用户，指定管理员仍可修改；管理员还可通过附带条件的 Group Editor 角色进一步限制权限，并通过管理控制台或 Cloud Identity Groups API 执行锁定。

**阅读价值：**可用于规划外部身份系统同步群组和敏感群组的变更权限，区分普通群组管理权限与锁定群组管理权限。

**证据与限制：**锁定不影响访问与内容审核设置，也不阻止已有成员到期规则移除成员；当时适用于 Enterprise Standard、Plus、Enterprise Essentials Plus、Education Standard、Plus 及 Cloud Identity Premium。

[原文](https://workspaceupdates.googleblog.com/2025/06/locked-google-groups-generally-available.html)
