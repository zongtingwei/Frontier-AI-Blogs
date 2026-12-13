# Claude 企业托管授权：通过身份提供方集中管理 MCP 连接器授权

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

博客介绍 Claude 的 Enterprise-managed authorization：管理员通过身份提供方（首发支持 Okta）一次性授权 MCP 连接器，员工首次登录 Claude 时即自动获得连接器访问权限，无需逐个 OAuth 授权。访问权限按 IdP 中的组与角色继承，可在 Claude chat、Claude Code 和 Cowork 中保持一致，并支持通过 IdP 缩短令牌有效期、强制连接器仅经 IdP 连接以区分工作与个人账户。首发支持 Asana、Atlassian、Canva、Figma、Granola、Linear、Supabase 等连接器，并实现 MCP 的 Enterprise-Managed Authorization 开放扩展；HubSpot、Ramp、Webflow 等客户在部署。

### 用途

帮助企业 IT 与安全团队了解如何把 MCP 连接器的授权与撤销并入既有身份管理工作流，实现员工零操作接入；开发者可参考该开放扩展为自己的连接器或身份提供方实现相同标准。

### 证据与限制

文中更新称该功能已正式可用并新增 Datadog、Notion、Slack 支持，但后文又称面向 Team 与 Enterprise 计划客户提供 beta 并需申请访问，状态表述以原文两处内容为准；Okta 为首发身份提供方，其他 IdP 支持尚未上线；客户引言为厂商自述，未经独立验证。

[原文](https://claude.com/resources/articles/enterprise-managed-auth)
