---
article_id: 7a1b146bf971b265c167
source_content_hash: 6ddab37d06e00bc104ac1b4eb6a9b81dd2f59eb7a8f2f6ebaaace7ffb4774ea6
generated_at: '2026-11-16T12:41:35+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6ddab37d06e00bc104ac
source_anchor: Previously, controls were only available at the organizational unit
  (OU) level
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:35+00:00'
  source_content_hash: 6ddab37d06e00bc104ac1b4eb6a9b81dd2f59eb7a8f2f6ebaaace7ffb4774ea6
  reading_scope: full_text
---

# LDAP 客户端访问权限支持按群组控制

博客介绍管理员现在可按群组配置 LDAP 客户端的访问权限，而此前只能在组织部门（OU）层面控制。LDAP 客户端属于 secure LDAP 服务，允许用户用 G Suite 凭据访问传统 LDAP 应用和 IT 基础设施；新功能可允许或阻止特定群组用户登录某应用。

**阅读价值：**管理员可据此在已配置或新建的 LDAP 客户端上添加基于群组的控制，确保只有合适用户能访问特定应用，实现比 OU 级别更细的权限划分。

**证据与限制：**功能仅面向当时列出的高级版本（G Suite Enterprise、Education 系列、Cloud Identity Premium），Basic、Business、Nonprofits 和 Cloud Identity Free 不可用；自 2020 年 6 月 9 日起逐步推出。

[原文](https://workspaceupdates.googleblog.com/2020/06/use-group-controls-for-ldap-clients.html)
