---
article_id: 0acf9ffe743407721d45
source_content_hash: 507a424ceeb2a483c2b22479059036e13992dc1b98804153987285b7d3a95be5
generated_at: '2026-11-16T11:09:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 507a424ceeb2a483c2b2
source_anchor: assign administrator roles to users, groups, or service accounts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:06+00:00'
  source_content_hash: 507a424ceeb2a483c2b22479059036e13992dc1b98804153987285b7d3a95be5
  reading_scope: full_text
---

# Google Admin 控制台新增临时管理员角色分配功能

博客介绍管理员现在可为用户、群组或服务账号分配有时限的管理员角色，到期后系统自动撤销该角色授予的访问权限。超级管理员分配角色时可选择预定义时长（如30天）或自定义到期日期和时间。临时角色不能分配给组织的主管理员，因其需要永久超级管理员权限。

**阅读价值：**帮助组织减少长期持有权限带来的安全风险，免去为短期项目、员工请假代岗或外部审计手动跟踪和撤销临时权限的管理负担。

**证据与限制：**该功能面向管理员，最终用户无相关设置；适用所有 Google Workspace 客户，Rapid 与 Scheduled Release 域已可用。

[原文](https://workspaceupdates.googleblog.com/2026/09/assign-temporary-administrator-roles-in-the-Google-Admin-console.html)
