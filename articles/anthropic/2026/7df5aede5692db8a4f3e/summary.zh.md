---
article_id: 7df5aede5692db8a4f3e
source_content_hash: 975298853edbba416e56cfdac8b5005d18854a76273fa7c966d815ea05f63655
generated_at: '2026-12-04T12:16:44+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 975298853edbba416e56
source_anchor: The Files API, the Skills API, and Enterprise user management are now
  out of beta
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:44+00:00'
  source_content_hash: 975298853edbba416e56cfdac8b5005d18854a76273fa7c966d815ea05f63655
  reading_scope: full_text
---

# Files、Skills 与企业用户管理 API 结束测试

博客介绍，Files API、Skills API 和 Enterprise 用户管理已作为稳定 API 提供。`/v1/files` 与 `/v1/skills` 不再需要 beta 请求头，旧请求仍兼容，Admin API 的分组和自定义角色端点也不再需要 `ce-user-management`；文件功能另增按页分页和可选过期时间，过期后无法通过 API 获取文件内容。

**阅读价值：**便于按稳定接口构建文件、技能和企业用户管理功能，并控制文件保留期限。

**证据与限制：**文件过期仅说明内容无法再通过 API 检索，未说明其他存储或删除机制。

[原文](https://claude.com/changelog/files-and-skills-apis-out-of-beta)
