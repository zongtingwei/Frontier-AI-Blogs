# Files、Skills 与企业用户管理 API 结束测试

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-19

博客介绍，Files API、Skills API 和 Enterprise 用户管理已作为稳定 API 提供。`/v1/files` 与 `/v1/skills` 不再需要 beta 请求头，旧请求仍兼容，Admin API 的分组和自定义角色端点也不再需要 `ce-user-management`；文件功能另增按页分页和可选过期时间，过期后无法通过 API 获取文件内容。

### 用途

便于按稳定接口构建文件、技能和企业用户管理功能，并控制文件保留期限。

### 证据与限制

文件过期仅说明内容无法再通过 API 检索，未说明其他存储或删除机制。

[原文](https://claude.com/changelog/files-and-skills-apis-out-of-beta)
