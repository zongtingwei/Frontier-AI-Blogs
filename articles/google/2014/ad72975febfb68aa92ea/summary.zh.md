---
article_id: ad72975febfb68aa92ea
source_content_hash: ce275ee5b0ce84b48a68f35adfe58787c801ea6e669138d96bd51abc00f18e17
generated_at: '2026-11-16T12:56:43+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ce275ee5b0ce84b48a68
source_anchor: we have created a new privilege called ‘User Security Management’ that
  allows delegated admins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:42+00:00'
  source_content_hash: ce275ee5b0ce84b48a68f35adfe58787c801ea6e669138d96bd51abc00f18e17
  reading_scope: full_text
---

# 新增“用户安全管理”委派管理员权限

博客介绍了名为“User Security Management”的新权限，委派管理员可针对特定用户强制或停用两步验证、暂时停用登录挑战、检索或撤销应用专用密码，以及检索或撤销三-legged OAuth（3LO）令牌。已有“Users”权限并能停用两步验证的委派管理员会自动获得该权限；新建自定义角色时可分别选择两项权限。

**阅读价值：**便于组织把特定用户的安全操作交给非超级管理员，减少授予完整超级管理员权限的需要。

**证据与限制：**这是当时关于 Google Apps 管理功能的官方报告；适用于 Rapid release 和 Scheduled release，未说明各版本的额外差异。

[原文](https://workspaceupdates.googleblog.com/2014/07/new-user-security-management-privilege_17.html)
