---
article_id: b0a8b0031543091ad29b
source_content_hash: 2bc7af66a0dee351bfe072df8ef86f8f57762d8d568172da1e0b0a0518169a9c
generated_at: '2026-11-16T12:42:35+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2bc7af66a0dee351bfe0
source_anchor: Content manager will replace “Full access” as the default role for
  new Team Drive members
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:34+00:00'
  source_content_hash: 2bc7af66a0dee351bfe072df8ef86f8f57762d8d568172da1e0b0a0518169a9c
  reading_scope: full_text
---

# Team Drives 新增 Content manager 角色

博客介绍2018年10月对 Team Drives 成员角色的调整，新增 Content manager 角色，可编辑、重组和删除 Team Drive 内容但不能修改成员资格或设置，并将取代 Full access 成为新成员的默认角色。使用 Drive File Stream 时，Content manager 拥有文件读写权限，而 Edit access 用户没有。管理员可在9月26日前通过表单一次性迁移现有 Edit access 用户（Rapid Release 域10月15日起、Scheduled Release 域10月29日起逐步执行，最长15天），不采取行动则角色不变；该表单注明已过期不可用。

**阅读价值：**帮助管理员理解新角色的权限差异、迁移范围（外部用户一般不迁移，除非属于含内部用户的组）以及对 Drive File Stream 使用的影响，以决定是否参与迁移。

**证据与限制：**适用于 G Suite Business、Enterprise、Education、Nonprofit、Enterprise for Education 版本；迁移报名期为当时限时活动，文中注明表单已不可用。

[原文](https://workspaceupdates.googleblog.com/2018/09/new-content-manager-role-in-team-drives.html)
