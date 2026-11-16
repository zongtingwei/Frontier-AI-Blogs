---
article_id: f3254a3de88149ed64a6
source_content_hash: 5c892c5f9d530a17ffbd7850524c2c86d2b699686699e24ff91e27b1c913afb8
generated_at: '2026-11-16T11:35:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5c892c5f9d530a17ffbd
source_anchor: Admins or end users can reassign users in custom roles in impacted
  groups to the default role
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:50+00:00'
  source_content_hash: 5c892c5f9d530a17ffbd7850524c2c86d2b699686699e24ff91e27b1c913afb8
  reading_scope: full_text
---

# Google Groups 调整成员管理与查看权限的自定义角色支持

博客预告，自2025年9月15日起，Google Groups 不再允许为“谁可以管理成员”和“谁可以查看成员”新增自定义角色，也不再允许将成员管理权限设为整个组织。自2026年1月5日起，这两项权限的现有自定义角色将失效，整个组织可管理成员的设置将改为所有群组成员；受影响用户需根据实际职责改用所有者、管理员或成员等默认角色。

**阅读价值：**可作为群组权限迁移检查清单，核对自定义角色及组织级管理设置，并评估是否将相关用户改为管理员。

**证据与限制：**变更针对这两项成员权限，不代表所有自定义角色均被取消；查看成员权限仍可设为整个组织，原文建议有隐私需求的群组选择仅群组成员。所述日期是博客当时公布的计划。

[原文](https://workspaceupdates.googleblog.com/2025/06/upcoming-changes-for-who-can-manage-and-who-can-view-custom-roles-in-google-groups.html)
