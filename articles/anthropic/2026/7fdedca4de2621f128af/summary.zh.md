---
article_id: 7fdedca4de2621f128af
source_content_hash: eb544cabbfef2e9de153e85c1502fedc492dd486fe16685ded45755f0af0e84b
generated_at: '2026-12-04T12:17:31+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: eb544cabbfef2e9de153
source_anchor: IT can now onboard and offboard people from its own systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:30+00:00'
  source_content_hash: eb544cabbfef2e9de153e85c1502fedc492dd486fe16685ded45755f0af0e84b
  reading_scope: full_text
---

# Claude Enterprise 通过 Admin API 管理成员

博客介绍，当时所有 Claude Enterprise 组织均可使用测试版 Admin API，让 IT 从自有系统完成人员加入和移出。接口支持列出成员、按邮箱查找、修改角色和删除成员，发送或撤回邀请，管理群组及成员关系，并读取自定义角色。

**阅读价值：**便于企业把 Claude Enterprise 的成员、邀请和群组管理接入现有身份管理或自动化流程。

**证据与限制：**该能力处于测试版且面向 Enterprise 组织；自定义角色仅支持读取。群组和自定义角色请求需要指定 beta 请求头，成员和邀请请求不需要。

[原文](https://claude.com/changelog/admin-api-enterprise-user-management)
