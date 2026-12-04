# 企业管理控制台新增 Claude Code 与 Microsoft 365 加载项管理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-20

博客介绍，管理员当时可在管理 Claude Desktop 的同一控制台中，启用 Claude Code 及 Claude for Microsoft 365 加载项的组织登录，并管理其设置；开发者在终端或 VS Code 登录后，Claude Code 会应用托管设置。登录期间，其 claude.ai 账户的 Remote Control、云会话、语音模式和连接器不可用；这些产品默认关闭组织登录，控制台配置仅对已接入 Enterprise Admin Console 的组织开放测试。

### 用途

可用于评估统一登录和托管设置的部署方式，并提前处理开发者本机配置、成员账户选择及数据流向等管理问题。

### 证据与限制

控制台不能强制从 Claude Code 登录；电脑已有任何 Claude Code 托管设置时，除非设置指明本组织，否则会忽略控制台。可用本机设置文件强制登录，但会使同机 Claude Desktop 停止工作。加载项设置仅适用于登录本组织的成员，成员仍可更改连接或换用其他付费账户；使用个人计划时，提示和文档内容会发送给 Anthropic。加载项不支持 Bedrock Mantle 或自定义 Bedrock base URL。

[原文](https://claude.com/changelog/enterprise-admin-console-adds-products)
