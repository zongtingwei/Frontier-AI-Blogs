# Claude Enterprise 通过 Admin API 管理成员

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-14

博客介绍，当时所有 Claude Enterprise 组织均可使用测试版 Admin API，让 IT 从自有系统完成人员加入和移出。接口支持列出成员、按邮箱查找、修改角色和删除成员，发送或撤回邀请，管理群组及成员关系，并读取自定义角色。

### 用途

便于企业把 Claude Enterprise 的成员、邀请和群组管理接入现有身份管理或自动化流程。

### 证据与限制

该能力处于测试版且面向 Enterprise 组织；自定义角色仅支持读取。群组和自定义角色请求需要指定 beta 请求头，成员和邀请请求不需要。

[原文](https://claude.com/changelog/admin-api-enterprise-user-management)
