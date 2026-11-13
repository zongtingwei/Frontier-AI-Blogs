# 集中管理 MCP 连接器授权

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

文章介绍企业通过身份提供商集中配置 MCP 连接器：管理员授权后，员工按既有群组和角色继承访问权限，首次登录即可使用，并在 Claude chat、Claude Code 与 Cowork 间保持一致。该机制基于 MCP 开放扩展，支持集中撤权、缩短令牌有效期及强制使用企业身份。文首八月更新称功能已正式发布，并新增 Datadog、Notion 和 Slack 支持。

### 用途

为企业规划连接器接入、员工入离职权限管理及自建 MCP 服务的授权集成提供参考。

### 证据与限制

正文仍保留 Team 和 Enterprise 测试版说明，需与文首后续更新区分；身份提供商及连接器须支持该扩展，文中安全和效率表述未附独立验证。

[原文](https://claude.com/resources/articles/enterprise-managed-auth)
