# 企业可通过身份提供商统一配置连接器

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

博客介绍，当时管理员可通过身份提供商为整个组织配置 MCP 连接器，首先支持 Okta；连接器只需授权一次，团队便按既有 IdP 群组和角色获得访问权，并在首次打开 Claude 时看到已配置的连接器。管理员还可强制连接器只能通过 IdP 连接，避免个人账户接入工作工具；企业托管授权在 Team 和 Enterprise 计划中处于测试版，需要申请访问。

### 用途

适合当时希望按现有 IdP 群组和角色批量部署 MCP 连接器的企业，减少逐成员配置，并可限制个人账户授权路径。

### 证据与限制

测试版需申请，最初仅明确支持 Okta；博客未列出其他身份提供商的支持时间，也未提供该控制对实际安全事件的防护效果数据。

[原文](https://claude.com/changelog/enterprise-managed-authorization-beta)
