---
article_id: 19b5e0867e8aa9cb93ae
source_content_hash: a46e5e03cff86243838ead7f2c10d6d16dbb3f29330b06c514f19906a9364477
generated_at: '2026-11-16T12:53:42+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a46e5e03cff86243838e
source_anchor: Starting today, we’re using SCIM 2.0 to make those processes simpler
  and quicker for admins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:42+00:00'
  source_content_hash: a46e5e03cff86243838ead7f2c10d6d16dbb3f29330b06c514f19906a9364477
  reading_scope: full_text
---

# 使用 SCIM 2.0 自动配置用户

Google 介绍基于 SCIM 2.0 的自动用户配置和取消配置，用于 Salesforce.com 等第三方应用。管理员在 Admin console 中新增、修改或删除用户后，相关第三方账户会同步变化，并可查看状态和报告；取消配置时还可设置 Google 账户删除后第三方账户暂停和删除的延迟天数。

**阅读价值：**适合需要统一管理多项 SaaS 账号的组织，可减少手动建号、改号和删号错误，并为数据审查或转移保留时间。

**证据与限制：**发布时支持 Salesforce.com 及其他逐步增加的应用，具体覆盖范围需以当时配置为准；文章描述的是管理流程能力，未提供同步延迟、错误率或安全效果数据。

[原文](https://workspaceupdates.googleblog.com/2016/07/automatically-provision-users-with-scim.html)
